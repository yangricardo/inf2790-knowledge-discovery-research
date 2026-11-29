// Tela de julgamento das amostras (/julgar), só em localhost: no `npm start` e no site compilado para um endereço local, que
// o `npm run serve` serve. Num build da Vercel, de integração contínua ou com endereço público o plugin não registra nada:
// nem a página, nem as âncoras de página; o postbuild confere isso. Quem lê e grava os arquivos TOML é a rotina
// _rotinas/julgamentos.py; aqui só se confere quem pede e o formato do pedido.
import {execFile} from 'node:child_process';
import type {IncomingMessage, ServerResponse} from 'node:http';
import {join} from 'node:path';
import type {LoadContext, Plugin} from '@docusaurus/types';

/** Prefixo do endereço de leitura e gravação, servido pelo servidor de desenvolvimento e pelo `npm run serve`. */
export const ENDERECO = '/__julgamentos';
const NOME_LOCAL = /^(localhost|127\.0\.0\.1|\[::1\])(:\d{1,5})?$/;
const DA_PROPRIA_MAQUINA = new Set(['127.0.0.1', '::1', '::ffff:127.0.0.1']);
const TAMANHO_MAXIMO = 8192;

export const ENDERECO_PADRAO = 'http://localhost:3000';
const MAQUINA_LOCAL = new Set(['localhost', '127.0.0.1', '[::1]']);

/**
 * A tela entra no site? No `npm start`, sempre (o servidor é desta máquina). Num build, só quando o endereço do site é local
 * e a compilação não é da Vercel nem de integração contínua.
 */
export function modoLocal(
  endereco: string = process.env.DOCS_URL || ENDERECO_PADRAO,
  comando: string | undefined = process.argv[2],
  ambiente: Record<string, string | undefined> = process.env,
): boolean {
  if (comando === 'start') return true;
  if (ambiente.VERCEL || ambiente.VERCEL_ENV || ambiente.CI) return false;
  try {
    return MAQUINA_LOCAL.has(new URL(endereco).hostname);
  } catch {
    return false;
  }
}

export type Executar = (args: string[]) => Promise<{codigo: number; saida: string}>;

export function executarRotina(raiz: string, ambiente: NodeJS.ProcessEnv = process.env): Executar {
  return (args) =>
    new Promise((resolver) => {
      execFile(
        'python3',
        ['-I', join(raiz, '_rotinas', 'julgamentos.py'), ...args],
        {cwd: raiz, env: ambiente, maxBuffer: 20 * 1024 * 1024, timeout: 60_000},
        (erro, saida, falha) =>
          resolver({
            codigo: erro ? (typeof erro.code === 'number' ? erro.code : 1) : 0,
            saida: saida || JSON.stringify({erro: falha || String(erro)}),
          }),
      );
    });
}

class Recusa extends Error {
  readonly estado: number;
  constructor(estado: number, mensagem: string) {
    super(mensagem);
    this.estado = estado;
  }
}

function exigir(valor: unknown, formato: RegExp, nome: string): string {
  if (typeof valor !== 'string' && typeof valor !== 'number') throw new Recusa(400, `falta ${nome}`);
  if (!formato.test(String(valor))) throw new Recusa(400, `${nome} em formato não aceito`);
  return String(valor);
}

const FOLHA = /^[a-z0-9]{1,8}$/;
const NUMERO = /^\d{1,4}$/;
// Começa por letra ou número: nada que a rotina possa ler como opção ou como caminho.
const ESTUDO = /^[A-Za-z0-9][A-Za-z0-9._-]{0,119}$/;

function argumentos(caminho: string, q: URLSearchParams): string[] {
  const folha = () => exigir(q.get('id'), FOLHA, 'a folha');
  switch (caminho) {
    case '/folhas':
      return ['folhas'];
    case '/folha':
      return ['folha', folha()];
    case '/pagina':
      return ['pagina', folha(), exigir(q.get('estudo'), ESTUDO, 'o estudo'), exigir(q.get('n'), NUMERO, 'a página')];
    case '/ocorrencias':
      return ['ocorrencias', folha(), exigir(q.get('n'), NUMERO, 'o caso')];
    default:
      throw new Recusa(404, 'endereço desconhecido');
  }
}

function corpo(pedido: IncomingMessage): Promise<string> {
  return new Promise((resolver, rejeitar) => {
    let texto = '';
    pedido.setEncoding('utf8');
    pedido.on('data', (parte: string) => {
      // Passado o limite, o resto é lido e descartado: fechar a conexão impediria a resposta.
      if (texto.length > TAMANHO_MAXIMO) return;
      texto += parte;
      if (texto.length > TAMANHO_MAXIMO) rejeitar(new Recusa(413, 'pedido grande demais'));
    });
    pedido.on('end', () => resolver(texto));
    pedido.on('error', rejeitar);
  });
}

async function argumentosDaGravacao(pedido: IncomingMessage, lido?: string): Promise<string[]> {
  if (lido !== undefined && lido.length > TAMANHO_MAXIMO) throw new Recusa(413, 'pedido grande demais');
  let dados: Record<string, unknown>;
  try {
    dados = JSON.parse(lido ?? (await corpo(pedido))) as Record<string, unknown>;
  } catch (erro) {
    if (erro instanceof Recusa) throw erro;
    throw new Recusa(400, 'o corpo não é JSON');
  }
  const {valor = '', nota = ''} = dados ?? {};
  if (typeof valor !== 'string' || valor.length > 40) throw new Recusa(400, 'resposta em formato não aceito');
  if (typeof nota !== 'string' || nota.length > 1000) throw new Recusa(400, 'nota em formato não aceito');
  // `--opcao=valor` para que um texto começado por hífen continue sendo texto.
  return ['gravar', exigir(dados.folha, FOLHA, 'a folha'), exigir(dados.n, NUMERO, 'o caso'), `--valor=${valor}`, `--nota=${nota}`];
}

/**
 * Trata os pedidos sob `ENDERECO`. O servidor de desenvolvimento do Docusaurus aceita qualquer nome de máquina e libera
 * qualquer origem, por isso aqui só passa o pedido feito nesta máquina, pelo nome local e pela própria tela. `lido` é o
 * corpo que o servidor já tenha consumido (o `npm run serve` lê o de todo POST antes de conferir a sessão).
 */
export function criarTratador(executar: Executar) {
  // As gravações entram em fila: cada uma lê o arquivo que a anterior deixou.
  let fila: Promise<unknown> = Promise.resolve();
  return async function tratar(pedido: IncomingMessage, resposta: ServerResponse, lido?: string): Promise<void> {
    const responder = (estado: number, texto: string) => {
      resposta.statusCode = estado;
      resposta.setHeader('content-type', 'application/json; charset=utf-8');
      resposta.setHeader('cache-control', 'no-store');
      resposta.end(texto);
    };
    try {
      const nome = pedido.headers.host ?? '';
      if (!DA_PROPRIA_MAQUINA.has(pedido.socket.remoteAddress ?? '') || !NOME_LOCAL.test(nome))
        throw new Recusa(403, 'só nesta máquina, pelo endereço local');
      const origem = pedido.headers.origin;
      const mesmaOrigem = origem === `http://${nome}` || origem === `https://${nome}`;
      if (origem !== undefined && !mesmaOrigem) throw new Recusa(403, 'origem recusada');
      const url = new URL(pedido.url ?? '/', 'http://local');
      let resultado: {codigo: number; saida: string};
      if (url.pathname === '/gravar') {
        if (pedido.method !== 'POST') throw new Recusa(405, 'a gravação é por POST');
        if (!mesmaOrigem || pedido.headers['x-julgamento'] !== '1' || !pedido.headers['content-type']?.startsWith('application/json'))
          throw new Recusa(403, 'a gravação só aceita pedidos da própria tela');
        const args = await argumentosDaGravacao(pedido, lido);
        const vez = fila.then(() => executar(args));
        fila = vez.catch(() => undefined);
        resultado = await vez;
      } else {
        if (pedido.method !== 'GET') throw new Recusa(405, 'só leitura');
        resultado = await executar(argumentos(url.pathname, url.searchParams));
      }
      responder(resultado.codigo === 0 ? 200 : resultado.codigo === 2 ? 400 : 500, resultado.saida);
    } catch (erro) {
      const estado = erro instanceof Recusa ? erro.estado : 500;
      responder(estado, JSON.stringify({erro: erro instanceof Error ? erro.message : String(erro)}));
    }
  };
}

type No = {type: string; value?: string; children?: No[]; data?: {hProperties?: Record<string, string>}};

/** Dá um `id` ("pagina-46") à marca "página 46 do PDF" do texto extraído, para os endereços levarem até ela. */
export function ancorasDePagina() {
  const textoDe = (no: No): string => no.value ?? (no.children ?? []).map(textoDe).join('');
  return (arvore: No): void => {
    const visitar = (no: No) => {
      if (no.type === 'paragraph' && no.children?.length === 1 && no.children[0].type === 'emphasis') {
        const achado = /^página (\d+) do PDF$/.exec(textoDe(no));
        if (achado) no.data = {...no.data, hProperties: {...no.data?.hProperties, id: `pagina-${achado[1]}`}};
      }
      no.children?.forEach(visitar);
    };
    visitar(arvore);
  };
}

type ServidorDeDesenvolvimento = {app: {use: (prefixo: string, tratador: (pedido: IncomingMessage, resposta: ServerResponse) => Promise<void>) => void}};

export default function julgamentosLocal(
  {siteDir, baseUrl, siteConfig}: LoadContext,
  _opcoes?: unknown,
  ativo: boolean = modoLocal(siteConfig.url),
): Plugin {
  if (!ativo) return {name: 'julgamentos-local'};
  const raiz = join(siteDir, '..');
  return {
    name: 'julgamentos-local',
    getClientModules: () => [join(siteDir, 'src', 'julgar', 'ancora.ts')],
    async contentLoaded({actions}) {
      actions.addRoute({path: `${baseUrl}julgar`, component: '@site/src/julgar/Julgar.tsx', exact: true});
    },
    configureWebpack(_configuracao, noServidor) {
      if (noServidor) return {};
      // O Docusaurus junta este `devServer` à configuração dele. A lista vazia é somada à lista padrão: o tratador entra
      // antes dela, direto no servidor.
      return {
        devServer: {
          setupMiddlewares: (_lista: unknown[], servidor: ServidorDeDesenvolvimento) => {
            const tratar = criarTratador(executarRotina(raiz));
            // Só os dois argumentos: o Express passa um terceiro (`next`), que o tratador leria como o corpo já lido.
            servidor.app.use(ENDERECO, (pedido, resposta) => tratar(pedido, resposta));
            return [];
          },
        },
      } as object;
    },
  };
}
