#!/usr/bin/env node

/**
 * Serve o site gerado (`build/`) na sua máquina, com a mesma página de login da Vercel. É o que `npm run serve`
 * executa.
 *
 * Cada requisição passa primeiro por `middleware.ts`, o mesmo arquivo que a Vercel executa em produção, e só
 * então chega aos arquivos de `build/`. Assim a conferência local usa o código que será publicado. Na Vercel este
 * script não é usado.
 *
 * Só aqui existe também o endereço da tela de julgamento (`/julgar`), depois do login: ver plugins/julgamentos-local.mts.
 *
 * Usuário e senha vêm de `DOCS_USUARIO` e `DOCS_SENHA`, do ambiente ou do arquivo `.env.servidor` (ignorado pelo
 * Git; modelo em `.env.servidor.exemplo`). Variáveis já definidas no ambiente têm prioridade sobre as do arquivo.
 * Sem os dois valores o servidor não sobe. `DOCS_SEGREDO`, que assina o cookie de sessão, é opcional aqui: sem
 * ele o servidor gera um a cada execução, e as sessões caem quando ele reinicia.
 *
 * Opcionais: `--port` ou `DOCS_PORTA` (3000), `--host` ou `DOCS_HOST` (127.0.0.1) e `DOCS_BASE_URL` (/), o mesmo
 * valor usado no `npm run build`. Precisa de Node 24 ou superior (executa o TypeScript sem compilar).
 *
 * Este servidor não criptografa nada: fora de 127.0.0.1, ponha-o atrás de HTTPS.
 */
import crypto from 'node:crypto';
import fs from 'node:fs';
import http, { type IncomingMessage, type ServerResponse } from 'node:http';
import path from 'node:path';
import compression from 'compression';
import serveHandler from 'serve-handler';
import { criarTratador, ENDERECO, executarRotina } from '../plugins/julgamentos-local.mts';

const SITE = path.resolve(import.meta.dirname, '..');
const BUILD = path.join(SITE, 'build');
const ARQUIVO_ENV = path.join(SITE, '.env.servidor');
const ENDERECOS_LOCAIS = new Set(['127.0.0.1', 'localhost', '::1']);
const LIMITE_CORPO = 16 * 1024;

function falhar(mensagem: string): never {
  console.error(`Erro: ${mensagem}`);
  process.exit(1);
}

function opcao(nome: string, padrao: string): string {
  const i = process.argv.indexOf(`--${nome}`);
  return i !== -1 && process.argv[i + 1] ? process.argv[i + 1] : padrao;
}

/** Converte a requisição do Node na Request padrão que o middleware da Vercel recebe. */
function paraRequest(req: IncomingMessage, host: string, porta: number, corpo?: Buffer<ArrayBuffer>): Request {
  const cabecalhos = new Headers();
  for (const [nome, valor] of Object.entries(req.headers)) {
    for (const item of Array.isArray(valor) ? valor : [valor]) if (item !== undefined) cabecalhos.append(nome, item);
  }
  if (!cabecalhos.has('x-forwarded-for')) cabecalhos.set('x-forwarded-for', req.socket.remoteAddress || '');
  const url = `http://${req.headers.host || `${host}:${porta}`}${req.url}`;
  return new Request(url, { method: req.method, headers: cabecalhos, body: corpo });
}

/** Lê o corpo de um POST (o formulário de login). Devolve `null` se passar do limite, lendo até o fim mesmo assim. */
async function lerCorpo(req: IncomingMessage): Promise<Buffer<ArrayBuffer> | null> {
  const partes: Buffer[] = [];
  let total = 0;
  for await (const parte of req) {
    total += parte.length;
    if (total <= LIMITE_CORPO) partes.push(parte);
  }
  return total <= LIMITE_CORPO ? Buffer.concat(partes) : null;
}

async function principal() {
  if (typeof process.loadEnvFile === 'function' && fs.existsSync(ARQUIVO_ENV)) {
    process.loadEnvFile(ARQUIVO_ENV);
  }

  const usuario = process.env.DOCS_USUARIO || '';
  const senha = process.env.DOCS_SENHA || '';
  if (!usuario || !senha) {
    falhar(
      'defina DOCS_USUARIO e DOCS_SENHA (no ambiente ou em site/.env.servidor, a partir de .env.servidor.exemplo). ' +
        'O servidor não sobe sem autenticação.',
    );
  }
  if (senha.length < 12) console.warn('Aviso: use uma senha de pelo menos 12 caracteres.');
  if (!process.env.DOCS_SEGREDO) {
    process.env.DOCS_SEGREDO = crypto.randomBytes(32).toString('hex');
    console.log('DOCS_SEGREDO não definido: usando um temporário (as sessões caem quando o servidor reiniciar).');
  } else if (process.env.DOCS_SEGREDO.length < 32) {
    falhar('DOCS_SEGREDO precisa de pelo menos 32 caracteres.');
  }

  const porta = Number(opcao('port', process.env.DOCS_PORTA || '3000'));
  if (!Number.isInteger(porta) || porta < 1 || porta > 65535) falhar('porta inválida.');
  const host = opcao('host', process.env.DOCS_HOST || '127.0.0.1');
  let baseUrl = process.env.DOCS_BASE_URL || '/';
  if (!baseUrl.startsWith('/')) baseUrl = `/${baseUrl}`;
  if (!baseUrl.endsWith('/')) baseUrl += '/';

  if (!fs.existsSync(path.join(BUILD, 'index.html'))) falhar('não há build/. Rode `npm run build` antes.');
  if (!ENDERECOS_LOCAIS.has(host)) {
    console.warn(`Aviso: ouvindo em ${host} sem TLS; senha e cookie trafegam sem criptografia. Use HTTPS na frente.`);
  }

  const { default: middleware } = await import('../middleware.ts');

  // Os tipos do pacote são os do Express; aqui ele roda sobre o servidor do Node.
  const comprimir = compression() as unknown as (req: IncomingMessage, res: ServerResponse, depois: () => void) => void;

  // Lê e grava as amostras de julgamento desta cópia do repositório; confere por conta própria quem está pedindo.
  const julgamentos = criarTratador(executarRotina(path.join(SITE, '..')));

  const servidor = http.createServer(async (req, res) => {
    let resposta;
    let corpo;
    try {
      corpo = req.method === 'POST' ? await lerCorpo(req) : undefined;
      if (corpo === null) {
        res.writeHead(413, { 'Content-Type': 'text/plain; charset=utf-8' });
        res.end('Requisição grande demais.\n');
        return;
      }
      resposta = await middleware(paraRequest(req, host, porta, corpo));
    } catch (erro) {
      console.error(erro);
      res.writeHead(500, { 'Content-Type': 'text/plain; charset=utf-8' });
      res.end('Erro interno.\n');
      return;
    }
    if (resposta) {
      res.writeHead(resposta.status, Object.fromEntries(resposta.headers));
      res.end(req.method === 'HEAD' ? undefined : await resposta.text());
      return;
    }
    // Daqui em diante a sessão já foi conferida pelo middleware.
    if (req.url?.startsWith(`${ENDERECO}/`)) {
      req.url = req.url.slice(ENDERECO.length);
      await julgamentos(req, res, corpo?.toString('utf8'));
      return;
    }
    comprimir(req, res, () => {
      const endereco = req.url ?? '/';
      if (!endereco.startsWith(baseUrl)) {
        res.writeHead(302, { Location: baseUrl });
        res.end();
        return;
      }
      req.url = endereco.replace(baseUrl, '/');
      serveHandler(req, res, {
        cleanUrls: true,
        public: BUILD,
        directoryListing: false,
        headers: [
          {
            source: '**',
            headers: [
              { key: 'Cache-Control', value: 'private, max-age=0, must-revalidate' },
              { key: 'X-Content-Type-Options', value: 'nosniff' },
            ],
          },
        ],
      });
    });
  });

  servidor.on('error', (erro: NodeJS.ErrnoException) => {
    falhar(erro.code === 'EADDRINUSE' ? `a porta ${porta} já está em uso.` : erro.message);
  });

  servidor.listen(porta, host, () => {
    console.log(`Servindo build/ com página de login em http://${host}:${porta}${baseUrl}`);
  });

  for (const sinal of ['SIGINT', 'SIGTERM']) {
    process.on(sinal, () => servidor.close(() => process.exit(0)));
  }
}

principal().catch((erro: Error) => falhar(erro.message));
