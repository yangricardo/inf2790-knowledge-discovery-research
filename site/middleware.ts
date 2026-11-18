/**
 * Autenticação HTTP Basic do site publicado na Vercel (Routing Middleware, arquivo `middleware.ts` na raiz do
 * projeto). A Vercel executa esta função antes do cache e antes de servir qualquer arquivo estático, então tudo
 * o que o `build/` contém (páginas, anexos, o índice da busca) exige usuário e senha.
 *
 * Usuário e senha vêm das variáveis de ambiente `DOCS_USUARIO` e `DOCS_SENHA` do projeto na Vercel (marque como
 * sensíveis e crie para os ambientes em que o site é publicado). Sem as duas, o site não é servido: a função
 * responde 503 e nunca deixa a requisição passar. A senha vale só para o site publicado: `npm start` e
 * `npm run build` não usam este arquivo. O `npm run serve` local passa as requisições por ele (scripts/servir.js).
 *
 * Só APIs Web (Request, Response, crypto.subtle), sem dependências. Devolver `undefined` deixa a requisição seguir.
 */
declare const process: { env: Record<string, string | undefined> };

const REALM = 'Documentacao do pipeline de registros';

async function resumo(texto: string): Promise<Uint8Array> {
  return new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(texto)));
}

/** Compara em tempo constante: SHA-256 dos dois textos (tamanho fixo), byte a byte, sem parar no primeiro que difere. */
async function iguais(a: string, b: string): Promise<boolean> {
  const [x, y] = await Promise.all([resumo(a), resumo(b)]);
  let diferenca = 0;
  for (let i = 0; i < x.length; i += 1) diferenca |= x[i] ^ y[i];
  return diferenca === 0;
}

/** Lê `Authorization: Basic base64(usuario:senha)`. A senha pode conter ":"; o usuário não (RFC 7617). */
function lerCredencial(request: Request): { usuario: string; senha: string } | null {
  const m = /^Basic +([A-Za-z0-9+/=]+)$/i.exec(request.headers.get('authorization') ?? '');
  if (!m) return null;
  let texto: string;
  try {
    const bytes = Uint8Array.from(atob(m[1]), (c) => c.charCodeAt(0));
    texto = new TextDecoder('utf-8', { fatal: true }).decode(bytes);
  } catch {
    return null;
  }
  const i = texto.indexOf(':');
  if (i === -1) return null;
  return { usuario: texto.slice(0, i), senha: texto.slice(i + 1) };
}

function resposta(status: number, corpo: string, cabecalhos: Record<string, string> = {}): Response {
  return new Response(corpo, {
    status,
    headers: { 'Content-Type': 'text/plain; charset=utf-8', 'Cache-Control': 'no-store', ...cabecalhos },
  });
}

export default async function middleware(request: Request): Promise<Response | undefined> {
  const usuario = process.env.DOCS_USUARIO ?? '';
  const senha = process.env.DOCS_SENHA ?? '';
  if (!usuario || !senha || usuario.includes(':')) {
    return resposta(503, 'Autenticacao nao configurada: o site nao e servido sem DOCS_USUARIO e DOCS_SENHA.\n');
  }

  const credencial = lerCredencial(request);
  if (credencial) {
    // Os dois são comparados sempre, para o tempo não revelar qual dos dois falhou.
    const [usuarioOk, senhaOk] = await Promise.all([iguais(credencial.usuario, usuario), iguais(credencial.senha, senha)]);
    if (usuarioOk && senhaOk) return undefined;
    console.warn(`credencial recusada (${request.headers.get('x-forwarded-for') ?? 'origem desconhecida'})`);
  }

  return resposta(401, 'Autenticação necessária.\n', {
    'WWW-Authenticate': `Basic realm="${REALM}", charset="UTF-8"`,
  });
}
