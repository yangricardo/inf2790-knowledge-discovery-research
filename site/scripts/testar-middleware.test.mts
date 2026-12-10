// Testes da autenticação do site (middleware.ts): página de login e cookie de sessão. Rodam com `npm test`;
// precisam de Node 24 ou superior, que executa TypeScript sem compilar (a Vercel compila por conta própria).
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import test from 'node:test';

import middleware from '../middleware.ts';

/** Chama o middleware numa requisição que ele tem de responder (e não deixar seguir). */
async function responder(requisicao: Request): Promise<Response> {
  const resposta = await middleware(requisicao);
  assert.ok(resposta, 'o middleware deixou a requisição seguir');
  return resposta;
}

type Variaveis = Record<string, string | undefined>;

const AMBIENTE = {
  DOCS_USUARIO: 'leitor-teste',
  DOCS_SENHA: 'senha-de-teste-bem-longa',
  DOCS_SEGREDO: 'segredo-de-teste-com-mais-de-32-caracteres',
};
const SITE = 'https://docs.exemplo.test';
const LOCAL = 'http://127.0.0.1:3000';
const DIA_MS = 24 * 60 * 60 * 1000;

/** Roda `fn` com as três variáveis definidas (as de `mudancas` substituem; `undefined` apaga) e restaura depois. */
async function comAmbiente<T>(mudancas: Variaveis, fn: () => Promise<T>): Promise<T> {
  const valores = { ...AMBIENTE, ...mudancas };
  const antes = Object.fromEntries(Object.keys(valores).map((chave) => [chave, process.env[chave]]));
  const aplicar = (objeto: Variaveis) => {
    for (const [chave, valor] of Object.entries(objeto)) {
      if (valor === undefined) delete process.env[chave];
      else process.env[chave] = valor;
    }
  };
  aplicar(valores);
  try {
    return await fn();
  } finally {
    aplicar(antes);
  }
}
const configurado = (fn: () => Promise<void>) => () => comAmbiente({}, fn);

interface Pedido {
  metodo?: string;
  cabecalhos?: Record<string, string>;
  corpo?: string;
  origem?: string;
}
type Opcoes = Pick<Pedido, 'cabecalhos' | 'origem'>;

const pedido = (caminho = '/', { metodo = 'GET', cabecalhos = {}, corpo, origem = SITE }: Pedido = {}) =>
  new Request(`${origem}${caminho}`, { method: metodo, headers: cabecalhos, body: corpo });
const formulario = (campos: Record<string, string>, { cabecalhos = {}, origem }: Opcoes = {}) =>
  pedido('/__entrar', {
    metodo: 'POST',
    origem,
    cabecalhos: { 'content-type': 'application/x-www-form-urlencoded', ...cabecalhos },
    corpo: new URLSearchParams(campos).toString(),
  });
const certos = (extras: Record<string, string> = {}) => ({
  usuario: AMBIENTE.DOCS_USUARIO,
  senha: AMBIENTE.DOCS_SENHA,
  destino: '/',
  ...extras,
});
const entrar = (extras?: Record<string, string>, opcoes?: Opcoes) => responder(formulario(certos(extras), opcoes));
const cabecalho = (r: Response, nome: string): string => r.headers.get(nome) ?? '';
const cookieDe = (r: Response) => cabecalho(r, 'set-cookie').split(';')[0];
// O caminho padrão é um endereço fechado: `/` é a entrada pública e responde 200 mesmo com um cookie inválido.
const comCookie = (cookie: string, caminho = '/estudos', origem = SITE) => pedido(caminho, { cabecalhos: { cookie }, origem });

test('login certo: volta ao endereço pedido e grava um cookie protegido', configurado(async () => {
  const r = await entrar({ destino: '/05-pesquisa/?q=1#estudos' });
  assert.equal(r.status, 303);
  assert.equal(r.headers.get('location'), '/05-pesquisa/?q=1#estudos');
  assert.equal(r.headers.get('cache-control'), 'no-store');
  assert.match(
    cabecalho(r, 'set-cookie'),
    /^__Host-docs_sessao=\d+\.[\w-]{43}; Path=\/; HttpOnly; SameSite=Lax; Secure; Max-Age=604800$/,
  );
}));

test('com o cookie da sessão a requisição segue (undefined), junto de outros cookies', configurado(async () => {
  const cookie = cookieDe(await entrar());
  for (const caminho of ['/', '/search-index.json', '/assets/files/x.pdf']) {
    assert.equal(await middleware(comCookie(`outro=1; ${cookie}; mais=2`, caminho)), undefined, caminho);
  }
}));

test('em HTTP local o cookie vai sem Secure e sem __Host-, e funciona', configurado(async () => {
  const r = await entrar({}, { origem: LOCAL });
  assert.match(cabecalho(r, 'set-cookie'), /^docs_sessao=[^;]+; Path=\/; HttpOnly; SameSite=Lax; Max-Age=604800$/);
  assert.equal(await middleware(comCookie(cookieDe(r), '/', LOCAL)), undefined);
}));

test('atrás de um proxy HTTPS o cookie volta a ser protegido', configurado(async () => {
  const r = await entrar({}, { origem: LOCAL, cabecalhos: { 'x-forwarded-proto': 'https' } });
  assert.match(cabecalho(r, 'set-cookie'), /^__Host-docs_sessao=.+; Secure; /);
}));

test('sem sessão: 401 com a página de login, sem desafio Basic e sem cache', configurado(async () => {
  const r = await responder(pedido('/pesquisa/x?y=1&copy=2'));
  assert.equal(r.status, 401);
  assert.equal(r.headers.get('www-authenticate'), null);
  assert.equal(r.headers.get('cache-control'), 'no-store');
  assert.match(cabecalho(r, 'content-type'), /^text\/html/);
  const html = await r.text();
  assert.match(html, /<form method="post" action="\/__entrar">/);
  assert.match(html, /name="destino" value="\/pesquisa\/x\?y=1&#38;copy=2"/);
  assert.match(html, /autocomplete="current-password"/);
  assert.ok(!html.includes('Usuário ou senha incorretos'));
}));

test('a política de conteúdo autoriza só o script da própria página', configurado(async () => {
  const r = await responder(pedido('/estudos'));
  const script = /<script>([^<]*)<\/script>/.exec(await r.text())?.[1] ?? '';
  const resumo = createHash('sha256').update(script).digest('base64');
  const politica = cabecalho(r, 'content-security-policy');
  assert.ok(politica.includes(`script-src 'sha256-${resumo}'`), politica);
  assert.match(politica, /default-src 'none'/);
  assert.match(politica, /form-action 'self'/);
  assert.match(politica, /frame-ancestors 'none'/);
}));

test('o cabeçalho Basic não abre mais o site', configurado(async () => {
  const basic = `Basic ${Buffer.from(`${AMBIENTE.DOCS_USUARIO}:${AMBIENTE.DOCS_SENHA}`).toString('base64')}`;
  assert.equal((await responder(pedido('/estudos', { cabecalhos: { authorization: basic } }))).status, 401);
}));

const recusas: [string, Record<string, string>][] = [
  ['senha errada', certos({ senha: 'errada' })],
  ['usuário errado', certos({ usuario: 'outro' })],
  ['usuário com outra caixa', certos({ usuario: AMBIENTE.DOCS_USUARIO.toUpperCase() })],
  ['senha vazia', certos({ senha: '' })],
  ['senha com um caractere a mais', certos({ senha: `${AMBIENTE.DOCS_SENHA}x` })],
  ['senha com um caractere a menos', certos({ senha: AMBIENTE.DOCS_SENHA.slice(0, -1) })],
  ['formulário sem campos', {}],
];
for (const [nome, campos] of recusas) {
  test(`recusa: ${nome}`, configurado(async () => {
    const r = await responder(formulario(campos));
    assert.equal(r.status, 401);
    assert.equal(r.headers.get('set-cookie'), null);
    assert.match(await r.text(), /role="alert">Usuário ou senha incorretos\./);
  }));
}

test('recusa: corpo que não é formulário', configurado(async () => {
  const r = await responder(pedido('/__entrar', { metodo: 'POST', corpo: JSON.stringify(certos()) }));
  assert.equal(r.status, 401);
  assert.equal(r.headers.get('set-cookie'), null);
}));

test('a senha pode conter acentos, espaços e sinais do formulário', () => {
  const senha = 'sênha com ãcentos & sinais=+:%';
  return comAmbiente({ DOCS_SENHA: senha }, async () => {
    assert.equal((await entrar({ senha })).status, 303);
    assert.equal((await entrar({ senha: senha.replace('+', ' ') })).status, 401);
  });
});

test('cookie alterado, incompleto ou com outro nome não abre o site', configurado(async () => {
  const [nome, valor] = cookieDe(await entrar()).split('=');
  const [prazo, assinatura] = valor.split('.');
  const trocada = `${assinatura.slice(0, -2)}${assinatura.at(-2) === 'A' ? 'B' : 'A'}${assinatura.at(-1)}`;
  for (const cookie of [
    `${nome}=${Number(prazo) + 1}.${assinatura}`,
    `${nome}=${prazo}.${trocada}`,
    `${nome}=${prazo}.${assinatura.slice(0, -1)}`,
    `${nome}=${prazo}`,
    `${nome}=`,
    `${nome}=qualquer-coisa`,
    `docs_sessao=${valor}`,
  ]) {
    assert.equal((await responder(comCookie(cookie))).status, 401, cookie);
  }
}));

test('a sessão vale sete dias', configurado(async () => {
  const agora = Date.now;
  const entrarHa = async (dias: number) => {
    Date.now = () => agora() - dias * DIA_MS;
    try {
      return cookieDe(await entrar());
    } finally {
      Date.now = agora;
    }
  };
  assert.equal(await middleware(comCookie(await entrarHa(6.9))), undefined);
  assert.equal((await responder(comCookie(await entrarHa(7.1)))).status, 401);
}));

test('trocar o usuário, a senha ou o segredo encerra a sessão', async () => {
  const cookie = await comAmbiente({}, async () => cookieDe(await entrar()));
  for (const mudanca of [
    { DOCS_USUARIO: 'outro-leitor' },
    { DOCS_SENHA: 'outra-senha-bem-longa' },
    { DOCS_SEGREDO: 'outro-segredo-com-mais-de-32-caracteres' },
  ]) {
    await comAmbiente(mudanca, async () => {
      assert.equal((await responder(comCookie(cookie))).status, 401, Object.keys(mudanca)[0]);
    });
  }
});

test('todos os métodos e caminhos exigem sessão, inclusive anexos, o texto dos documentos e o índice da busca', configurado(async () => {
  const fechados = [
    '/search-index.json',
    '/assets/files/x.pdf',
    '/assets/js/main.js',
    '/estudos',
    '/nao-existe',
    '/..%2f.env',
    '/__entrar/x',
  ];
  for (const metodo of ['GET', 'HEAD', 'OPTIONS', 'POST', 'PUT']) {
    for (const caminho of fechados) {
      const r = await responder(pedido(caminho, { metodo }));
      assert.equal(r.status, 401, `${metodo} ${caminho}`);
    }
  }
  // A entrada do site é a única exceção entre os caminhos, e só para leitura.
  for (const metodo of ['OPTIONS', 'POST', 'PUT']) {
    assert.equal((await responder(pedido('/', { metodo }))).status, 401, `${metodo} /`);
  }
}));

/** Endereço do PDF no Drive, como está escrito em docusaurus.config.ts (o cabeçalho do site). */
function pdfDoCabecalho(): string {
  const config = readFileSync(new URL('../docusaurus.config.ts', import.meta.url), 'utf8');
  const achado = /const PDF_DO_ARTIGO = '([^']+)'/.exec(config);
  assert.ok(achado, 'docusaurus.config.ts não define PDF_DO_ARTIGO');
  return achado[1];
}

test('a entrada do site é pública: seminário embutido, link do PDF e caminho para o login', configurado(async () => {
  for (const caminho of ['/', '/index.html', '/?utm=1']) {
    for (const metodo of ['GET', 'HEAD']) {
      const r = await responder(pedido(caminho, { metodo }));
      assert.equal(r.status, 200, `${metodo} ${caminho}`);
      assert.equal(r.headers.get('set-cookie'), null);
      assert.equal(r.headers.get('cache-control'), 'no-store');
      assert.match(cabecalho(r, 'content-type'), /^text\/html/);
    }
  }
  const html = await (await responder(pedido('/'))).text();
  assert.match(html, /<iframe src="\/apresentacao\.html"/);
  assert.match(html, /<a class="entrar" href="\/__entrar">Entrar<\/a>/);
  const pdf = /<a href="(https:\/\/drive\.google\.com\/file\/d\/[^"]+)" target="_blank" rel="noopener noreferrer">/.exec(html)?.[1];
  assert.equal(pdf, pdfDoCabecalho(), 'o PDF da página pública difere do cabeçalho do Docusaurus');
  assert.ok(!html.includes('<script'), 'a página pública não tem script');
  assert.ok(!html.includes('<form'), 'a página pública não tem formulário');
}));

test('a página pública tem o seletor de três vistas: seminário de 30 min (aberto), de 10 min e o PDF no visualizador do Drive', configurado(async () => {
  const html = await (await responder(pedido('/'))).text();
  // três botões de opção do mesmo grupo, só o primeiro marcado, cada um com o seu rótulo
  const opcoes = [...html.matchAll(/<input type="radio" name="vista" id="(v30|v10|vpdf)"( checked)?>/g)];
  assert.deepEqual(opcoes.map((m) => m[1]), ['v30', 'v10', 'vpdf']);
  assert.deepEqual(opcoes.map((m) => Boolean(m[2])), [true, false, false]);
  for (const id of ['v30', 'v10', 'vpdf']) assert.match(html, new RegExp(`<label for="${id}">`));
  // o de 10 minutos e o PDF só carregam quando escolhidos
  assert.match(html, /<iframe src="\/apresentacao-10min\.html"[^>]*loading="lazy"/);
  const previa = pdfDoCabecalho().replace(/\/view\?.*$/, '/preview');
  assert.match(previa, /^https:\/\/drive\.google\.com\/file\/d\/[A-Za-z0-9_-]+\/preview$/);
  assert.ok(html.includes(`<iframe src="${previa}"`), 'o PDF embutido não é a prévia do mesmo arquivo do cabeçalho');
  assert.match(html, new RegExp(`<iframe src="${previa.replace(/[.*+?^${}()|[\]\\/]/g, '\\$&')}"[^>]*loading="lazy"`));
  // a prévia é do arquivo de que o cabeçalho trata: o mesmo ID
  assert.equal(previa.split('/')[5], pdfDoCabecalho().split('/')[5]);
}));

test('a página pública só deixa embutir as próprias apresentações e a prévia do Drive, e não carrega nada de fora', configurado(async () => {
  const politica = cabecalho(await responder(pedido('/')), 'content-security-policy');
  assert.match(politica, /default-src 'none'/);
  assert.match(politica, /frame-src 'self' https:\/\/drive\.google\.com(;|$)/);
  assert.match(politica, /frame-ancestors 'none'/);
  assert.match(politica, /form-action 'none'/);
  assert.ok(!politica.includes('script-src'), politica);
  // o único servidor de fora é o do PDF
  const fora = [...politica.matchAll(/https?:\/\/[^\s;]+/g)].map((m) => m[0]);
  assert.deepEqual(fora, ['https://drive.google.com'], politica);
}));

test('as apresentações passam sem sessão, só em GET e HEAD e só nos endereços exatos', configurado(async () => {
  for (const nome of ['apresentacao', 'apresentacao-10min']) {
    for (const metodo of ['GET', 'HEAD']) {
      for (const caminho of [`/${nome}.html`, `/${nome}`, `/${nome}.html?x=1`]) {
        assert.equal(await middleware(pedido(caminho, { metodo })), undefined, `${metodo} ${caminho}`);
      }
    }
    for (const metodo of ['POST', 'PUT', 'OPTIONS']) {
      assert.equal((await responder(pedido(`/${nome}.html`, { metodo }))).status, 401, `${metodo} ${nome}`);
    }
    for (const caminho of [
      `/${nome}.html/`,
      `/${nome}/`,
      `/${nome}/x`,
      `/${nome}.htm`,
      `/${nome}.html.map`,
      `/${nome[0].toUpperCase()}${nome.slice(1)}.html`,
      `/x/${nome}.html`,
      `//${nome}.html`,
      `/${nome}.html%2f..%2fassets%2fjs%2fmain.js`,
      `/${nome}.html/../assets/js/main.js`,
    ]) {
      assert.equal((await responder(pedido(caminho))).status, 401, caminho);
    }
  }
  // nada parecido com os dois nomes passa
  for (const caminho of ['/apresentacao-30min.html', '/apresentacao-10min', '/apresentacao-10min.pdf', '/artigo.pdf']) {
    const passa = (await middleware(pedido(caminho))) === undefined;
    assert.equal(passa, caminho === '/apresentacao-10min', caminho);
  }
}));

test('com sessão a entrada é a do Docusaurus; sem as variáveis nada é público', async () => {
  const cookie = await comAmbiente({}, async () => cookieDe(await entrar()));
  await comAmbiente({}, async () => {
    for (const caminho of ['/', '/index.html']) assert.equal(await middleware(comCookie(cookie, caminho)), undefined, caminho);
  });
  await comAmbiente({ DOCS_SEGREDO: undefined }, async () => {
    for (const caminho of ['/', '/apresentacao.html']) assert.equal((await responder(pedido(caminho))).status, 503, caminho);
  });
});

test('GET /__entrar mostra o formulário sem gravar cookie', configurado(async () => {
  const r = await responder(pedido('/__entrar'));
  assert.equal(r.status, 401);
  assert.equal(r.headers.get('set-cookie'), null);
  assert.match(await r.text(), /name="destino" value="\/"/);
}));

test('/__sair apaga o cookie e volta ao início, com ou sem endereço base', configurado(async () => {
  const cookie = cookieDe(await entrar());
  for (const caminho of ['/__sair', '/base/__sair']) {
    const r = await responder(comCookie(cookie, caminho));
    assert.equal(r.status, 303);
    assert.equal(r.headers.get('location'), '/');
    assert.match(cabecalho(r, 'set-cookie'), /^__Host-docs_sessao=; Path=\/; HttpOnly; SameSite=Lax; Secure; Max-Age=0$/);
  }
}));

test('o destino depois do login nunca sai do site', configurado(async () => {
  for (const destino of [
    '//mal.test',
    '//mal.test/x',
    'https://mal.test/x',
    '/\\mal.test',
    '/\t/mal.test',
    '/.//mal.test',
    '/a/..//mal.test',
    '//[',
    'javascript:alert(1)',
    'mal.test',
    '',
    '/__entrar',
    '/__sair',
  ]) {
    assert.equal((await entrar({ destino })).headers.get('location'), '/', JSON.stringify(destino));
  }
  assert.equal((await entrar({ destino: '/ação?x=1#y' })).headers.get('location'), '/a%C3%A7%C3%A3o?x=1#y');
}));

test('o endereço pedido não injeta HTML na página de login', configurado(async () => {
  const ataque = '/"><script>alert(1)</script>?q="><script>alert(2)</script>';
  for (const r of [await responder(pedido(ataque)), await responder(formulario(certos({ senha: 'x', destino: ataque })))]) {
    assert.ok(!(await r.text()).includes('<script>alert'));
  }
}));

test('sem as três variáveis o site não é servido (503), nem com o formulário certo', async () => {
  for (const mudanca of [
    { DOCS_USUARIO: undefined },
    { DOCS_SENHA: '' },
    { DOCS_SEGREDO: undefined },
    { DOCS_SEGREDO: 'curto' },
  ]) {
    await comAmbiente(mudanca, async () => {
      for (const r of [await responder(pedido()), await entrar()]) {
        assert.equal(r.status, 503, JSON.stringify(mudanca));
        assert.equal(r.headers.get('set-cookie'), null);
        assert.equal(r.headers.get('cache-control'), 'no-store');
      }
    });
  }
});

test('as respostas não repetem a senha, o segredo nem a tentativa', configurado(async () => {
  const respostas = [
    await entrar(),
    await entrar({ senha: 'tentativa-secreta' }),
    await responder(pedido()),
    await responder(pedido('/estudos')),
  ];
  for (const r of respostas) {
    const tudo = `${await r.text()} ${[...r.headers].flat().join(' ')}`;
    for (const segredo of [AMBIENTE.DOCS_SENHA, AMBIENTE.DOCS_SEGREDO, 'tentativa-secreta']) {
      assert.ok(!tudo.includes(segredo), `vazou: ${segredo}`);
    }
  }
}));
