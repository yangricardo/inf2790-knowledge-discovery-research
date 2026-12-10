/**
 * Autenticação do site publicado na Vercel (Routing Middleware, arquivo `middleware.ts` na raiz do projeto): página
 * de login própria e cookie de sessão assinado. A Vercel executa esta função antes do cache e antes de servir
 * qualquer arquivo estático, então tudo o que o `build/` contém (páginas, anexos, o índice da busca) exige sessão.
 *
 * Sem sessão válida, qualquer endereço responde 401 com a página de login. O formulário envia usuário e senha a
 * `/__entrar`; se conferem, a resposta grava o cookie e volta ao endereço pedido. `/__sair` apaga o cookie.
 *
 * Duas exceções, só para GET e HEAD, e só para o endereço exato: a entrada do site (`/` e `/index.html`) responde 200
 * com uma página própria, escrita neste arquivo, que embute o seminário de 30 minutos, o de 10 minutos ou o PDF do
 * artigo (um seletor sem script, feito de botões de opção) e leva ao login; e `/apresentacao.html` e
 * `/apresentacao-10min.html` (os dois seminários, copiados para o `build/` por scripts/copiar-indices.mts) são servidos
 * sem sessão, porque são o que a página de entrada embute. O PDF vem do visualizador do Google Drive, permitido só no
 * `frame-src` da página pública. Todo o resto continua fechado, inclusive `/assets/`, onde estão os textos de cada
 * documento. Com sessão, `/` é a página inicial do Docusaurus, com o mesmo seletor. A página própria só existe se o
 * site ficar na raiz do domínio (DOCS_BASE_URL=/).
 *
 * Variáveis de ambiente do projeto na Vercel (marque como sensíveis): `DOCS_USUARIO`, `DOCS_SENHA` e
 * `DOCS_SEGREDO`, um texto aleatório de 32 caracteres ou mais que assina o cookie. Sem as três o site não é
 * servido: a função responde 503 e nunca deixa a requisição passar. A sessão não é guardada no servidor: trocar o
 * usuário, a senha ou o segredo encerra todas. Vale só para o site publicado: `npm start` e `npm run build` não
 * usam este arquivo. O `npm run serve` local passa as requisições por ele (scripts/servir.mts).
 *
 * Só APIs Web (Request, Response, crypto.subtle), sem dependências. Devolver `undefined` deixa a requisição seguir.
 */
declare const process: { env: Record<string, string | undefined> };

const ENTRAR = '/__entrar';
const SAIR = '/__sair';
const VALIDADE_S = 7 * 24 * 60 * 60;
const TITULO = 'Knowledge Discovery Research';
// Endereços abertos (GET e HEAD, caminho exato). O `npm run serve` local tira o ".html" por redirecionamento, daí o segundo.
const INICIO = new Set(['/', '/index.html']);
const APRESENTACAO = '/apresentacao.html';
const APRESENTACAO_CURTA = '/apresentacao-10min.html';
const ABERTOS = new Set([APRESENTACAO, '/apresentacao', APRESENTACAO_CURTA, '/apresentacao-10min']);
// PDF do artigo (v3) na pasta do grupo no Google Drive. O mesmo endereço está no cabeçalho do site (docusaurus.config.ts).
// Cada versão publicada tem o seu arquivo e o seu endereço, que não se troca nem se apaga: uma versão nova entra aqui por commit.
const PDF_DO_ARTIGO = 'https://drive.google.com/file/d/1DERU1jayvv0hbyBM_Cn3Yc23r-CRsMWA/view?usp=sharing';
// O visualizador embutível do Drive para o mesmo arquivo.
const PREVIA_DO_PDF = PDF_DO_ARTIGO.replace(/\/view\?.*$/, '/preview');
const SERVIDOR_DO_PDF = 'https://drive.google.com';
// Mantém o "#seção" do endereço pedido: o redirecionamento depois do login herda o fragmento da ação do formulário.
const SCRIPT = 'if (location.hash) document.forms[0].action += location.hash;';
const CORES = `
:root{color-scheme:light dark;--fundo:#f5f6f7;--cartao:#fff;--texto:#1c1e21;--borda:#c9ccd1;--acao:#1f5f8b;--sobre:#fff;--erro:#a4141d}
@media (prefers-color-scheme:dark){:root{--fundo:#1b1b1d;--cartao:#242526;--texto:#e3e3e3;--borda:#55585d;--acao:#66b3e6;--sobre:#10202b;--erro:#ff9ea3}}
`;
const ESTILO = `${CORES}*{box-sizing:border-box}
body{margin:0;min-height:100vh;display:grid;place-items:center;padding:16px;background:var(--fundo);color:var(--texto);font:16px/1.5 system-ui,sans-serif}
main{width:100%;max-width:360px;padding:32px 28px;background:var(--cartao);border:1px solid var(--borda);border-radius:12px}
h1{margin:0 0 8px;font-size:1.25rem;line-height:1.3}
p{margin:0 0 20px}
.erro{color:var(--erro);font-weight:600}
label{display:block;margin-bottom:4px;font-weight:600}
input{width:100%;margin-bottom:16px;padding:10px 12px;font:inherit;color:inherit;background:transparent;border:1px solid var(--borda);border-radius:8px}
button{width:100%;padding:10px;font:inherit;font-weight:600;color:var(--sobre);background:var(--acao);border:0;border-radius:8px;cursor:pointer}
input:focus-visible,button:focus-visible{outline:3px solid var(--acao);outline-offset:2px}
`;

type Config = { usuario: string; senha: string; segredo: string };

function lerConfig(): Config | null {
  const usuario = process.env.DOCS_USUARIO ?? '';
  const senha = process.env.DOCS_SENHA ?? '';
  const segredo = process.env.DOCS_SEGREDO ?? '';
  return usuario && senha && segredo.length >= 32 ? { usuario, senha, segredo } : null;
}

async function resumo(texto: string): Promise<ArrayBuffer> {
  return crypto.subtle.digest('SHA-256', new TextEncoder().encode(texto));
}

const emBase64 = (bytes: ArrayBuffer): string => btoa(String.fromCharCode(...new Uint8Array(bytes)));

/** Compara em tempo constante: SHA-256 dos dois textos (tamanho fixo), byte a byte, sem parar no primeiro que difere. */
async function iguais(a: string, b: string): Promise<boolean> {
  const [x, y] = (await Promise.all([resumo(a), resumo(b)])).map((r) => new Uint8Array(r));
  let diferenca = 0;
  for (let i = 0; i < x.length; i += 1) diferenca |= x[i] ^ y[i];
  return diferenca === 0;
}

/** Assinatura HMAC-SHA256 do prazo da sessão, presa ao usuário e à senha atuais. */
async function assinar({ usuario, senha, segredo }: Config, expira: number): Promise<string> {
  const codificador = new TextEncoder();
  const algoritmo = { name: 'HMAC', hash: 'SHA-256' };
  const chave = await crypto.subtle.importKey('raw', codificador.encode(segredo), algoritmo, false, ['sign']);
  const dados = codificador.encode(JSON.stringify(['v1', expira, usuario, senha]));
  const assinatura = await crypto.subtle.sign('HMAC', chave, dados);
  return emBase64(assinatura).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
}

/** Em HTTPS o cookie leva `Secure` e o prefixo `__Host-`; o `npm run serve` local, em HTTP, não pode usá-los. */
function cookie(request: Request): { nome: string; atributos: string } {
  const seguro = new URL(request.url).protocol === 'https:' || request.headers.get('x-forwarded-proto') === 'https';
  return {
    nome: seguro ? '__Host-docs_sessao' : 'docs_sessao',
    atributos: `Path=/; HttpOnly; SameSite=Lax${seguro ? '; Secure' : ''}`,
  };
}

/** O cookie é `prazo.assinatura`, com o prazo em segundos desde 1970. */
async function temSessao(request: Request, config: Config): Promise<boolean> {
  const { nome } = cookie(request);
  for (const par of (request.headers.get('cookie') ?? '').split(';')) {
    const i = par.indexOf('=');
    if (i === -1 || par.slice(0, i).trim() !== nome) continue;
    const m = /^(\d{1,12})\.([A-Za-z0-9_-]{43})$/.exec(par.slice(i + 1).trim());
    if (!m) continue;
    const expira = Number(m[1]);
    if (expira > Date.now() / 1000 && (await iguais(m[2], await assinar(config, expira)))) return true;
  }
  return false;
}

/** Só volta para um caminho deste site; qualquer outra coisa vira "/" (evita redirecionar para fora). */
function destinoSeguro(valor: string | null): string {
  if (!valor || !valor.startsWith('/')) return '/';
  const base = 'https://interno.invalid';
  let url: URL;
  try {
    url = new URL(valor, base);
  } catch {
    return '/';
  }
  const fora = url.origin !== base || url.pathname.startsWith('//');
  if (fora || url.pathname === ENTRAR || url.pathname.endsWith(SAIR)) return '/';
  return url.pathname + url.search + url.hash;
}

const escapar = (texto: string): string => texto.replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);

function resposta(status: number, corpo: string | null, cabecalhos: Record<string, string> = {}): Response {
  return new Response(corpo, {
    status,
    headers: { 'Content-Type': 'text/plain; charset=utf-8', 'Cache-Control': 'no-store', ...cabecalhos },
  });
}

async function paginaDeLogin(destino: string, recusado = false): Promise<Response> {
  const html = `<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Entrar | ${TITULO}</title>
<style>${ESTILO}</style>
</head>
<body>
<main>
<h1>${TITULO}</h1>
<p>Documentação de acesso restrito. Entre com o usuário e a senha que você recebeu.</p>
${recusado ? '<p class="erro" role="alert">Usuário ou senha incorretos.</p>\n' : ''}<form method="post" action="${ENTRAR}">
<input type="hidden" name="destino" value="${escapar(destino)}">
<label for="usuario">Usuário</label>
<input id="usuario" name="usuario" autocomplete="username" autocapitalize="none" spellcheck="false" required autofocus>
<label for="senha">Senha</label>
<input id="senha" name="senha" type="password" autocomplete="current-password" required>
<button type="submit">Entrar</button>
</form>
</main>
<script>${SCRIPT}</script>
</body>
</html>
`;
  const politica = [
    "default-src 'none'",
    "style-src 'unsafe-inline'",
    `script-src 'sha256-${emBase64(await resumo(SCRIPT))}'`,
    "form-action 'self'",
    "base-uri 'none'",
    "frame-ancestors 'none'",
  ].join('; ');
  return resposta(401, html, {
    'Content-Type': 'text/html; charset=utf-8',
    'Content-Security-Policy': politica,
    'X-Content-Type-Options': 'nosniff',
  });
}

const ESTILO_INICIO = `${CORES}*{box-sizing:border-box}
body{margin:0;background:var(--fundo);color:var(--texto);font:16px/1.5 system-ui,sans-serif}
a{color:var(--acao)}
header{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px 16px;padding:10px 20px;background:var(--cartao);border-bottom:1px solid var(--borda)}
header strong{font-size:1.05rem}
nav{display:flex;gap:8px}
nav a{padding:6px 14px;font-weight:600;text-decoration:none;border:1px solid var(--acao);border-radius:8px}
nav a.entrar{color:var(--sobre);background:var(--acao)}
nav a:focus-visible{outline:3px solid var(--acao);outline-offset:2px}
main{max-width:1100px;margin:0 auto;padding:24px 20px 40px}
h1{margin:0 0 8px;font-size:1.5rem;line-height:1.3}
p{margin:0 0 16px}
.vistas input{position:absolute;width:1px;height:1px;margin:0;opacity:0}
.seletor{display:inline-flex;flex-wrap:wrap;gap:4px;margin:4px 0 8px;padding:4px;background:var(--cartao);border:1px solid var(--borda);border-radius:10px}
.seletor label{padding:6px 14px;font-weight:600;border-radius:7px;cursor:pointer}
.vista{display:none}
#v30:checked~.q30,#v10:checked~.q10,#vpdf:checked~.qpdf{display:block}
#v30:checked~.seletor label[for=v30],#v10:checked~.seletor label[for=v10],#vpdf:checked~.seletor label[for=vpdf]{color:var(--sobre);background:var(--acao)}
#v30:focus-visible~.seletor label[for=v30],#v10:focus-visible~.seletor label[for=v10],#vpdf:focus-visible~.seletor label[for=vpdf]{outline:3px solid var(--acao);outline-offset:2px}
.quadro{aspect-ratio:16/9;width:100%;margin:8px 0 12px;background:var(--cartao);border:1px solid var(--borda);border-radius:8px;overflow:hidden}
.qpdf .quadro{aspect-ratio:auto;height:min(85vh,900px)}
iframe{display:block;width:100%;height:100%;border:0}
.nota{color:var(--texto);opacity:.8;font-size:.95rem}
`;

/**
 * Entrada pública do site: o seminário de 30 minutos, o de 10 minutos ou o PDF do artigo embutidos, com um seletor
 * feito só de CSS (botões de opção escondidos e rótulos), o link do PDF e o caminho para o login. Os dois quadros
 * que não estão à vista têm `loading="lazy"` e `display:none`, então o navegador só os carrega ao escolhê-los.
 */
function paginaInicial(): Response {
  const html = `<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>${TITULO}</title>
<style>${ESTILO_INICIO}</style>
</head>
<body>
<header>
<strong>${TITULO}</strong>
<nav aria-label="Acesso">
<a href="${PDF_DO_ARTIGO}" target="_blank" rel="noopener noreferrer">Baixar o artigo (PDF, v3)</a>
<a class="entrar" href="${ENTRAR}">Entrar</a>
</nav>
</header>
<main>
<h1>Descoberta de conhecimento e curadoria de dados com grandes modelos de linguagem</h1>
<div class="vistas" role="radiogroup" aria-label="O que mostrar">
<input type="radio" name="vista" id="v30" checked>
<input type="radio" name="vista" id="v10">
<input type="radio" name="vista" id="vpdf">
<div class="seletor">
<label for="v30">Seminário (30 min)</label>
<label for="v10">Seminário (10 min)</label>
<label for="vpdf">Artigo (PDF)</label>
</div>
<section class="vista q30" aria-label="Seminário de 30 minutos">
<p>Seminário de 30 minutos da pesquisa (INF2790, PUC-Rio). Use as setas do teclado para passar os slides.</p>
<div class="quadro"><iframe src="${APRESENTACAO}" title="Seminário de 30 minutos" allowfullscreen></iframe></div>
<p><a href="${APRESENTACAO}">Abrir a apresentação em tela cheia</a></p>
</section>
<section class="vista q10" aria-label="Seminário de 10 minutos">
<p>Versão curta do mesmo seminário, de cerca de 10 minutos. Use as setas do teclado para passar os slides.</p>
<div class="quadro"><iframe src="${APRESENTACAO_CURTA}" title="Seminário de 10 minutos" loading="lazy" allowfullscreen></iframe></div>
<p><a href="${APRESENTACAO_CURTA}">Abrir a apresentação em tela cheia</a></p>
</section>
<section class="vista qpdf" aria-label="Artigo em PDF">
<p>Artigo completo (v3), no visualizador do Google Drive.</p>
<div class="quadro"><iframe src="${PREVIA_DO_PDF}" title="Artigo em PDF (v3)" loading="lazy" allowfullscreen></iframe></div>
<p><a href="${PDF_DO_ARTIGO}" target="_blank" rel="noopener noreferrer">Abrir o PDF no Drive</a></p>
</section>
</div>
<p class="nota">A documentação do projeto (estudos, termos, grafo e anexos) é de acesso restrito: use <a href="${ENTRAR}">Entrar</a> com o usuário e a senha que você recebeu.</p>
</main>
</body>
</html>
`;
  const politica = [
    "default-src 'none'",
    "style-src 'unsafe-inline'",
    `frame-src 'self' ${SERVIDOR_DO_PDF}`,
    "base-uri 'none'",
    "form-action 'none'",
    "frame-ancestors 'none'",
  ].join('; ');
  return resposta(200, html, {
    'Content-Type': 'text/html; charset=utf-8',
    'Content-Security-Policy': politica,
    'X-Content-Type-Options': 'nosniff',
  });
}

async function entrar(request: Request, config: Config): Promise<Response> {
  let dados: URLSearchParams;
  try {
    dados = new URLSearchParams(await request.text());
  } catch {
    dados = new URLSearchParams();
  }
  const destino = destinoSeguro(dados.get('destino'));
  // Os dois são comparados sempre, para o tempo não revelar qual dos dois falhou.
  const [usuarioOk, senhaOk] = await Promise.all([
    iguais(dados.get('usuario') ?? '', config.usuario),
    iguais(dados.get('senha') ?? '', config.senha),
  ]);
  if (!usuarioOk || !senhaOk) {
    console.warn(`credencial recusada (${request.headers.get('x-forwarded-for') ?? 'origem desconhecida'})`);
    return paginaDeLogin(destino, true);
  }
  const expira = Math.floor(Date.now() / 1000) + VALIDADE_S;
  const { nome, atributos } = cookie(request);
  return resposta(303, null, {
    Location: destino,
    'Set-Cookie': `${nome}=${expira}.${await assinar(config, expira)}; ${atributos}; Max-Age=${VALIDADE_S}`,
  });
}

export default async function middleware(request: Request): Promise<Response | undefined> {
  const config = lerConfig();
  if (!config) {
    return resposta(
      503,
      'Autenticacao nao configurada: o site nao e servido sem DOCS_USUARIO, DOCS_SENHA e DOCS_SEGREDO (32 caracteres ou mais).\n',
    );
  }

  const url = new URL(request.url);
  // `endsWith`: o link "Sair" do menu leva o endereço base do site na frente, se houver um.
  if (url.pathname.endsWith(SAIR)) {
    const { nome, atributos } = cookie(request);
    return resposta(303, null, { Location: '/', 'Set-Cookie': `${nome}=; ${atributos}; Max-Age=0` });
  }
  if (url.pathname === ENTRAR) {
    return request.method === 'POST' ? entrar(request, config) : paginaDeLogin('/');
  }
  const leitura = request.method === 'GET' || request.method === 'HEAD';
  if (leitura && ABERTOS.has(url.pathname)) return undefined;
  if (await temSessao(request, config)) return undefined;
  if (leitura && INICIO.has(url.pathname)) return paginaInicial();
  return paginaDeLogin(destinoSeguro(url.pathname + url.search));
}
