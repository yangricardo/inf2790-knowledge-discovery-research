// Testes da autenticação do site (middleware.ts): página de login e cookie de sessão. Rodam com `npm test`;
// precisam de Node 22.18 ou superior, que executa TypeScript sem compilar (a Vercel compila por conta própria).
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import test from 'node:test';

const { default: middleware } = await import('../middleware.ts');

const AMBIENTE = {
  DOCS_USUARIO: 'leitor-teste',
  DOCS_SENHA: 'senha-de-teste-bem-longa',
  DOCS_SEGREDO: 'segredo-de-teste-com-mais-de-32-caracteres',
};
const SITE = 'https://docs.exemplo.test';
const LOCAL = 'http://127.0.0.1:3000';
const DIA_MS = 24 * 60 * 60 * 1000;

/** Roda `fn` com as três variáveis definidas (as de `mudancas` substituem; `undefined` apaga) e restaura depois. */
async function comAmbiente(mudancas, fn) {
  const valores = { ...AMBIENTE, ...mudancas };
  const antes = Object.fromEntries(Object.keys(valores).map((chave) => [chave, process.env[chave]]));
  const aplicar = (objeto) => {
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
const configurado = (fn) => () => comAmbiente({}, fn);

const pedido = (caminho = '/', { metodo = 'GET', cabecalhos = {}, corpo, origem = SITE } = {}) =>
  new Request(`${origem}${caminho}`, { method: metodo, headers: cabecalhos, body: corpo });
const formulario = (campos, { cabecalhos = {}, origem } = {}) =>
  pedido('/__entrar', {
    metodo: 'POST',
    origem,
    cabecalhos: { 'content-type': 'application/x-www-form-urlencoded', ...cabecalhos },
    corpo: new URLSearchParams(campos).toString(),
  });
const certos = (extras = {}) => ({
  usuario: AMBIENTE.DOCS_USUARIO,
  senha: AMBIENTE.DOCS_SENHA,
  destino: '/',
  ...extras,
});
const entrar = (extras, opcoes) => middleware(formulario(certos(extras), opcoes));
const cookieDe = (r) => r.headers.get('set-cookie').split(';')[0];
const comCookie = (cookie, caminho = '/', origem = SITE) => pedido(caminho, { cabecalhos: { cookie }, origem });

test('login certo: volta ao endereço pedido e grava um cookie protegido', configurado(async () => {
  const r = await entrar({ destino: '/03-dados/?q=1#camadas' });
  assert.equal(r.status, 303);
  assert.equal(r.headers.get('location'), '/03-dados/?q=1#camadas');
  assert.equal(r.headers.get('cache-control'), 'no-store');
  assert.match(
    r.headers.get('set-cookie'),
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
  assert.match(r.headers.get('set-cookie'), /^docs_sessao=[^;]+; Path=\/; HttpOnly; SameSite=Lax; Max-Age=604800$/);
  assert.equal(await middleware(comCookie(cookieDe(r), '/', LOCAL)), undefined);
}));

test('atrás de um proxy HTTPS o cookie volta a ser protegido', configurado(async () => {
  const r = await entrar({}, { origem: LOCAL, cabecalhos: { 'x-forwarded-proto': 'https' } });
  assert.match(r.headers.get('set-cookie'), /^__Host-docs_sessao=.+; Secure; /);
}));

test('sem sessão: 401 com a página de login, sem desafio Basic e sem cache', configurado(async () => {
  const r = await middleware(pedido('/pesquisa/x?y=1&copy=2'));
  assert.equal(r.status, 401);
  assert.equal(r.headers.get('www-authenticate'), null);
  assert.equal(r.headers.get('cache-control'), 'no-store');
  assert.match(r.headers.get('content-type'), /^text\/html/);
  const html = await r.text();
  assert.match(html, /<form method="post" action="\/__entrar">/);
  assert.match(html, /name="destino" value="\/pesquisa\/x\?y=1&#38;copy=2"/);
  assert.match(html, /autocomplete="current-password"/);
  assert.ok(!html.includes('Usuário ou senha incorretos'));
}));

test('a política de conteúdo autoriza só o script da própria página', configurado(async () => {
  const r = await middleware(pedido());
  const script = /<script>([^<]*)<\/script>/.exec(await r.text())[1];
  const resumo = createHash('sha256').update(script).digest('base64');
  const politica = r.headers.get('content-security-policy');
  assert.ok(politica.includes(`script-src 'sha256-${resumo}'`), politica);
  assert.match(politica, /default-src 'none'/);
  assert.match(politica, /form-action 'self'/);
  assert.match(politica, /frame-ancestors 'none'/);
}));

test('o cabeçalho Basic não abre mais o site', configurado(async () => {
  const basic = `Basic ${Buffer.from(`${AMBIENTE.DOCS_USUARIO}:${AMBIENTE.DOCS_SENHA}`).toString('base64')}`;
  assert.equal((await middleware(pedido('/', { cabecalhos: { authorization: basic } }))).status, 401);
}));

for (const [nome, campos] of [
  ['senha errada', certos({ senha: 'errada' })],
  ['usuário errado', certos({ usuario: 'outro' })],
  ['usuário com outra caixa', certos({ usuario: AMBIENTE.DOCS_USUARIO.toUpperCase() })],
  ['senha vazia', certos({ senha: '' })],
  ['senha com um caractere a mais', certos({ senha: `${AMBIENTE.DOCS_SENHA}x` })],
  ['senha com um caractere a menos', certos({ senha: AMBIENTE.DOCS_SENHA.slice(0, -1) })],
  ['formulário sem campos', {}],
]) {
  test(`recusa: ${nome}`, configurado(async () => {
    const r = await middleware(formulario(campos));
    assert.equal(r.status, 401);
    assert.equal(r.headers.get('set-cookie'), null);
    assert.match(await r.text(), /role="alert">Usuário ou senha incorretos\./);
  }));
}

test('recusa: corpo que não é formulário', configurado(async () => {
  const r = await middleware(pedido('/__entrar', { metodo: 'POST', corpo: JSON.stringify(certos()) }));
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
    assert.equal((await middleware(comCookie(cookie))).status, 401, cookie);
  }
}));

test('a sessão vale sete dias', configurado(async () => {
  const agora = Date.now;
  const entrarHa = async (dias) => {
    Date.now = () => agora() - dias * DIA_MS;
    try {
      return cookieDe(await entrar());
    } finally {
      Date.now = agora;
    }
  };
  assert.equal(await middleware(comCookie(await entrarHa(6.9))), undefined);
  assert.equal((await middleware(comCookie(await entrarHa(7.1)))).status, 401);
}));

test('trocar o usuário, a senha ou o segredo encerra a sessão', async () => {
  const cookie = await comAmbiente({}, async () => cookieDe(await entrar()));
  for (const mudanca of [
    { DOCS_USUARIO: 'outro-leitor' },
    { DOCS_SENHA: 'outra-senha-bem-longa' },
    { DOCS_SEGREDO: 'outro-segredo-com-mais-de-32-caracteres' },
  ]) {
    await comAmbiente(mudanca, async () => {
      assert.equal((await middleware(comCookie(cookie))).status, 401, Object.keys(mudanca)[0]);
    });
  }
});

test('todos os métodos e caminhos exigem sessão, inclusive anexos e o índice da busca', configurado(async () => {
  for (const metodo of ['GET', 'HEAD', 'OPTIONS', 'POST', 'PUT']) {
    for (const caminho of ['/', '/search-index.json', '/assets/files/x.pdf', '/nao-existe', '/..%2f.env', '/__entrar/x']) {
      const r = await middleware(pedido(caminho, { metodo }));
      assert.equal(r.status, 401, `${metodo} ${caminho}`);
    }
  }
}));

test('GET /__entrar mostra o formulário sem gravar cookie', configurado(async () => {
  const r = await middleware(pedido('/__entrar'));
  assert.equal(r.status, 401);
  assert.equal(r.headers.get('set-cookie'), null);
  assert.match(await r.text(), /name="destino" value="\/"/);
}));

test('/__sair apaga o cookie e volta ao início, com ou sem endereço base', configurado(async () => {
  const cookie = cookieDe(await entrar());
  for (const caminho of ['/__sair', '/base/__sair']) {
    const r = await middleware(comCookie(cookie, caminho));
    assert.equal(r.status, 303);
    assert.equal(r.headers.get('location'), '/');
    assert.match(r.headers.get('set-cookie'), /^__Host-docs_sessao=; Path=\/; HttpOnly; SameSite=Lax; Secure; Max-Age=0$/);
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
  for (const r of [await middleware(pedido(ataque)), await middleware(formulario(certos({ senha: 'x', destino: ataque })))]) {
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
      for (const r of [await middleware(pedido()), await entrar()]) {
        assert.equal(r.status, 503, JSON.stringify(mudanca));
        assert.equal(r.headers.get('set-cookie'), null);
        assert.equal(r.headers.get('cache-control'), 'no-store');
      }
    });
  }
});

test('as respostas não repetem a senha, o segredo nem a tentativa', configurado(async () => {
  const respostas = [await entrar(), await entrar({ senha: 'tentativa-secreta' }), await middleware(pedido())];
  for (const r of respostas) {
    const tudo = `${await r.text()} ${[...r.headers].flat().join(' ')}`;
    for (const segredo of [AMBIENTE.DOCS_SENHA, AMBIENTE.DOCS_SEGREDO, 'tentativa-secreta']) {
      assert.ok(!tudo.includes(segredo), `vazou: ${segredo}`);
    }
  }
}));
