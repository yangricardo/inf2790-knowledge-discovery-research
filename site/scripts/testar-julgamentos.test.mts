// Testes da tela de julgamento (só localhost): o que o servidor recusa, a gravação pela rotina Python sobre cópias
// inventadas e a ausência num build para publicar. Rodam com `npm test`; nada nas amostras do repositório é alterado.
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {dirname, join} from 'node:path';
import {PassThrough} from 'node:stream';
import test from 'node:test';
import {fileURLToPath} from 'node:url';
import julgamentosLocal, {ancorasDePagina, criarTratador, executarRotina, modoLocal, type Executar} from '../plugins/julgamentos-local.mts';
import {MARCA, vestigios} from './verificar-julgar.mts';

const SITE = join(dirname(fileURLToPath(import.meta.url)), '..');
const RAIZ = join(SITE, '..');
// Dois testes leem um estudo de verdade do índice; num repositório ainda sem estudos eles são pulados.
const TEXTOS = join(RAIZ, '05-pesquisa', 'referencias-md');
const ESTUDOS: Record<string, {titulo: string}> = JSON.parse(readFileSync(join(TEXTOS, 'indice.json'), 'utf8')).estudos ?? {};
const ESTUDO = Object.keys(ESTUDOS).find(
  (s) => existsSync(join(TEXTOS, `${s}.md`)) && /taxonomy/i.test(readFileSync(join(TEXTOS, `${s}.md`), 'utf8')),
);
const SEM_ESTUDO = !ESTUDO && 'não há estudo com texto no índice';
const AMOSTRA = `# comentário que precisa ficar
# segunda linha

[[par]]
n = 1
tipo = "sinonimo"
termo = "a"
expressao = "b"
rotulo = ""

[[par]]
n = 2
tipo = "sinonimo"
termo = "c"
expressao = "d"
rotulo = ""
`;

type Pedido = {url: string; method?: string; headers?: Record<string, string>; corpo?: string; de?: string};

async function chamar(executar: Executar, p: Pedido) {
  const pedido = Object.assign(new PassThrough(), {
    url: p.url,
    method: p.method ?? 'GET',
    headers: {host: 'localhost:3001', ...p.headers},
    socket: {remoteAddress: p.de ?? '::1'},
  });
  const cabecalhos: Record<string, string> = {};
  let fim: (v: string) => void;
  const corpo = new Promise<string>((resolver) => (fim = resolver));
  const resposta = {statusCode: 0, setHeader: (n: string, v: string) => (cabecalhos[n] = v), end: (t: string) => fim(t)};
  const tratando = criarTratador(executar)(pedido as never, resposta as never);
  pedido.end(p.corpo ?? '');
  await tratando;
  return {estado: resposta.statusCode, dados: JSON.parse(await corpo), cabecalhos};
}

const gravacao = (extra: Partial<Pedido> = {}, dados: object = {folha: 'h5', n: 1, valor: 'sim', nota: ''}): Pedido => ({
  url: '/gravar',
  method: 'POST',
  headers: {origin: 'http://localhost:3001', 'x-julgamento': '1', 'content-type': 'application/json'},
  corpo: JSON.stringify(dados),
  ...extra,
});

function registrar() {
  const chamadas: string[][] = [];
  const executar: Executar = async (args) => {
    chamadas.push(args);
    return {codigo: 0, saida: '{"ok": true}'};
  };
  return {chamadas, executar};
}

test('o servidor recusa o que não vem desta máquina, pelo nome local e da própria tela', async () => {
  const {chamadas, executar} = registrar();
  const base = gravacao();
  const casos: [string, Pedido, number][] = [
    ['outra máquina', gravacao({de: '192.168.0.9'}), 403],
    ['nome de fora', {url: '/folhas', headers: {host: 'exemplo.test:3001'}}, 403],
    ['origem de outro site', {url: '/folhas', headers: {origin: 'https://exemplo.test'}}, 403],
    ['gravação sem origem', gravacao({headers: {'x-julgamento': '1', 'content-type': 'application/json'}}), 403],
    ['gravação sem o cabeçalho da tela', gravacao({headers: {origin: 'http://localhost:3001', 'content-type': 'application/json'}}), 403],
    ['gravação como formulário', gravacao({headers: {...base.headers, 'content-type': 'text/plain'}}), 403],
    ['gravação por GET', {url: '/gravar'}, 405],
    ['leitura por POST', {url: '/folhas', method: 'POST'}, 405],
    ['corpo que não é JSON', gravacao({corpo: 'x'}), 400],
    ['corpo grande demais', gravacao({corpo: 'x'.repeat(9000)}), 413],
    ['folha com caminho', gravacao({}, {folha: '../x', n: 1, valor: 'sim'}), 400],
    ['caso que não é número', gravacao({}, {folha: 'h5', n: '1 --x', valor: 'sim'}), 400],
    ['estudo que parece opção', {url: '/pagina?id=h8&estudo=--help&n=1'}, 400],
    ['estudo com caminho', {url: '/pagina?id=h8&estudo=..%2F..%2FAGENTS&n=1'}, 400],
    ['endereço desconhecido', {url: '/outro'}, 404],
  ];
  for (const [nome, pedido, estado] of casos) assert.equal((await chamar(executar, pedido)).estado, estado, nome);
  assert.deepEqual(chamadas, [], 'nenhum pedido recusado chega à rotina');
});

test('o pedido aceito chega à rotina com os argumentos separados', async () => {
  const {chamadas, executar} = registrar();
  const lido = await chamar(executar, {url: '/pagina?id=h8&estudo=Autor-2000-estudo-30&n=46'});
  const gravado = await chamar(executar, gravacao({}, {folha: 'h5', n: 2, valor: 'não', nota: '--valor=sim'}));
  assert.deepEqual([lido.estado, gravado.estado], [200, 200]);
  assert.equal(lido.cabecalhos['cache-control'], 'no-store');
  assert.deepEqual(chamadas, [
    ['pagina', 'h8', 'Autor-2000-estudo-30', '46'],
    ['gravar', 'h5', '2', '--valor=não', '--nota=--valor=sim'],
  ]);
});

test('a rotina grava só a resposta, a nota e a data, e recusa o que está fora da lista', async () => {
  const pasta = mkdtempSync(join(tmpdir(), 'julgamentos-'));
  try {
    const arquivo = join(pasta, 'h5-pares.toml');
    writeFileSync(arquivo, AMOSTRA);
    const executar = executarRotina(RAIZ, {...process.env, JULGAMENTOS_DIR: pasta});
    const nota = 'com "aspas", \\ barra e\nsegunda linha';
    const ok = await chamar(executar, gravacao({}, {folha: 'h5', n: 2, valor: 'não', nota}));
    assert.equal(ok.estado, 200, JSON.stringify(ok.dados));
    assert.deepEqual([ok.dados.resposta, ok.dados.nota, ok.dados.respondidos, ok.dados.total], ['não', nota, 1, 2]);
    const depois = readFileSync(arquivo, 'utf8');
    assert.ok(depois.startsWith(AMOSTRA.slice(0, AMOSTRA.lastIndexOf('rotulo'))), 'o resto do arquivo não muda');
    assert.match(depois, /rotulo = "não"\nnota_do_autor = ".*"\njulgado_em = "\d{4}-\d{2}-\d{2}T[\d:+-]+"\n$/);
    for (const dados of [{folha: 'h5', n: 1, valor: 'talvez'}, {folha: 'h5', n: 3, valor: 'sim'}, {folha: 'h9', n: 1, valor: 'sim'}]) {
      assert.equal((await chamar(executar, gravacao({}, dados))).estado, 400, JSON.stringify(dados));
    }
    assert.equal(readFileSync(arquivo, 'utf8'), depois, 'a recusa não grava');
    assert.equal((await chamar(executar, gravacao({}, {folha: 'h5', n: 2, valor: ''}))).estado, 200);
    assert.equal(readFileSync(arquivo, 'utf8'), AMOSTRA, 'limpar a resposta devolve o arquivo original');
  } finally {
    rmSync(pasta, {recursive: true, force: true});
  }
});

test('na hipótese 5 a tela não recebe a ficha nem o vocabulário, que revelariam a origem do par', {skip: SEM_ESTUDO}, () => {
  const pasta = mkdtempSync(join(tmpdir(), 'julgamentos-'));
  try {
    const titulo: string = ESTUDOS[ESTUDO!].titulo;
    writeFileSync(
      join(pasta, 'h5-pares.toml'),
      `[[par]]\nn = 1\ntipo = "aplicacao"\ntermo = "taxonomy"\nestudo = ${JSON.stringify(titulo)}\ncontribuicao = "c"\nrotulo = ""\n`,
    );
    const saida = execFileSync('python3', ['-I', join(RAIZ, '_rotinas', 'julgamentos.py'), 'folha', 'h5'], {env: {...process.env, JULGAMENTOS_DIR: pasta}});
    const [caso] = JSON.parse(saida.toString()).casos;
    assert.equal(caso.estudo.id, ESTUDO);
    assert.deepEqual([caso.estudo.ficha, caso.realce], [null, ['taxonomy']]);
    assert.ok(!JSON.stringify(caso).includes('/termos') && !JSON.stringify(caso).includes('fichas-de-leitura'));
    assert.ok(caso.paginas_com_o_termo.length > 0);
  } finally {
    rmSync(pasta, {recursive: true, force: true});
  }
});

test('na relevância dos estudos o caso abre o texto sem palavras-chave nem buscas, e grava na escala', {skip: SEM_ESTUDO}, async () => {
  const pasta = mkdtempSync(join(tmpdir(), 'julgamentos-'));
  try {
    const arquivo = join(pasta, 'relevancia-outlook.toml');
    writeFileSync(arquivo, `[[semente]]\nn = 1\nestudo = ${JSON.stringify(ESTUDO)}\ntitulo = "t"\nrelevancia = ""\n`);
    const ambiente = {...process.env, JULGAMENTOS_DIR: pasta};
    const saida = execFileSync('python3', ['-I', join(RAIZ, '_rotinas', 'julgamentos.py'), 'folha', 'outlook'], {env: ambiente});
    const folha = JSON.parse(saida.toString());
    const [caso] = folha.casos;
    assert.deepEqual([folha.rotulo_da_pagina, folha.valores], ['Página das buscas', ['central', 'apoio', 'periférico', 'fora', 'dúvida']]);
    assert.equal(caso.estudo.id, ESTUDO);
    assert.deepEqual([caso.sem_termo, caso.realce, caso.paginas_com_o_termo], [true, [], []]);
    assert.ok(Number.isInteger(caso.pagina), 'abre uma página do texto');
    assert.deepEqual(caso.campos.map(([rotulo]: [string]) => rotulo).filter((r: string) => !['Ano', 'Veículo'].includes(r)), []);
    const executar = executarRotina(RAIZ, ambiente);
    const ok = await chamar(executar, gravacao({}, {folha: 'outlook', n: 1, valor: 'periférico', nota: ''}));
    assert.deepEqual([ok.estado, ok.dados.respondidos], [200, 1], JSON.stringify(ok.dados));
    assert.equal((await chamar(executar, gravacao({}, {folha: 'outlook', n: 1, valor: 'sim', nota: ''}))).estado, 400);
    assert.match(readFileSync(arquivo, 'utf8'), /relevancia = "periférico"/);
  } finally {
    rmSync(pasta, {recursive: true, force: true});
  }
});

test('na leitura das candidatas o caso traz título, resumo e endereços, sem dizer por que a obra entrou', async () => {
  const pasta = mkdtempSync(join(tmpdir(), 'julgamentos-'));
  try {
    const arquivo = join(pasta, 'leitura-candidatas.toml');
    writeFileSync(arquivo, '[[obra]]\nn = 1\nobra_id = "O-1"\nchaves = ["doi:10.1000/a"]\nrelevancia = ""\n');
    writeFileSync(join(pasta, 'leitura-origem.json'), '{"O-1": ["segredo-da-origem"]}');
    writeFileSync(
      join(pasta, 'obras.csv'),
      'obra_id,titulo,ano,tipo,veiculo,resumo,faixa,doi,arxiv_id,openalex_id,s2_id\n' +
        'O-1,"\'=Título que parece fórmula",2025,Artigo,Revista X,Resumo inventado.,consolidada,10.1000/a b,2501.00001,javascript:alert(1),\n',
    );
    const ambiente = {...process.env, JULGAMENTOS_DIR: pasta, BIBLIOTECA_DIR: pasta};
    const rotina = (...args: string[]) => JSON.parse(execFileSync('python3', ['-I', join(RAIZ, '_rotinas', 'julgamentos.py'), ...args], {env: ambiente}).toString());
    const folha = rotina('folha', 'leitura');
    const [caso] = folha.casos;
    assert.deepEqual(folha.valores, ['central', 'apoio', 'periférico', 'fora', 'dúvida']);
    assert.deepEqual([caso.externa.titulo, caso.externa.resumo, caso.estudo], ['=Título que parece fórmula', 'Resumo inventado.', null]);
    // identificador fora do formato não vira endereço
    assert.deepEqual(caso.externa.enderecos, [['arXiv', 'https://arxiv.org/abs/2501.00001']]);
    assert.deepEqual(caso.campos.map(([rotulo]: [string]) => rotulo), ['Ano', 'Onde saiu', 'Tipo']);
    assert.ok(!JSON.stringify(folha).includes('segredo-da-origem') && !JSON.stringify(folha).includes('consolidada'));
    const executar = executarRotina(RAIZ, ambiente);
    const ok = await chamar(executar, gravacao({}, {folha: 'leitura', n: 1, valor: 'apoio', nota: ''}));
    assert.deepEqual([ok.estado, ok.dados.respondidos], [200, 1], JSON.stringify(ok.dados));
    assert.match(readFileSync(arquivo, 'utf8'), /relevancia = "apoio"/);
  } finally {
    rmSync(pasta, {recursive: true, force: true});
  }
});

test('uma folha suspensa abre só para leitura e recusa qualquer gravação', async () => {
  const pasta = mkdtempSync(join(tmpdir(), 'julgamentos-'));
  try {
    const arquivo = join(pasta, 'h9b-pares.toml');
    const suspensa = `suspensa = "em teste"\n${AMOSTRA}`;
    writeFileSync(arquivo, suspensa);
    const ambiente = {...process.env, JULGAMENTOS_DIR: pasta};
    const rotina = (...args: string[]) => JSON.parse(execFileSync('python3', ['-I', join(RAIZ, '_rotinas', 'julgamentos.py'), ...args], {env: ambiente}).toString());
    assert.match(rotina('folhas').folhas[0].titulo, /\(suspensa\)$/);
    const folha = rotina('folha', 'h9b');
    assert.match(folha.titulo, /\(suspensa\)$/);
    assert.match(folha.instrucao, /^Folha suspensa em teste\./);
    assert.equal(folha.casos.length, 2);
    const executar = executarRotina(RAIZ, ambiente);
    for (const valor of ['sim', '']) {
      const recusa = await chamar(executar, gravacao({}, {folha: 'h9b', n: 1, valor, nota: 'x'}));
      assert.equal(recusa.estado, 400, JSON.stringify(recusa.dados));
      assert.match(recusa.dados.erro, /suspensa/);
    }
    assert.equal(readFileSync(arquivo, 'utf8'), suspensa, 'o arquivo não muda');
  } finally {
    rmSync(pasta, {recursive: true, force: true});
  }
});

test('gravações simultâneas não se atropelam', async () => {
  const pasta = mkdtempSync(join(tmpdir(), 'julgamentos-'));
  try {
    writeFileSync(join(pasta, 'h5-pares.toml'), AMOSTRA);
    const tratar = criarTratador(executarRotina(RAIZ, {...process.env, JULGAMENTOS_DIR: pasta}));
    const enviar = (n: number) => {
      const p = gravacao({}, {folha: 'h5', n, valor: 'sim', nota: ''});
      const pedido = Object.assign(new PassThrough(), {url: p.url, method: p.method, headers: {host: 'localhost:3001', ...p.headers}, socket: {remoteAddress: '::1'}});
      const feito = tratar(pedido as never, {statusCode: 0, setHeader: () => undefined, end: () => undefined} as never);
      pedido.end(p.corpo);
      return feito;
    };
    await Promise.all([enviar(1), enviar(2)]);
    const saida = execFileSync('python3', ['-I', join(RAIZ, '_rotinas', 'julgamentos.py'), 'folhas'], {env: {...process.env, JULGAMENTOS_DIR: pasta}});
    assert.equal(JSON.parse(saida.toString()).folhas[0].respondidos, 2);
  } finally {
    rmSync(pasta, {recursive: true, force: true});
  }
});

test('a tela entra no `start` e no build para esta máquina, nunca num build para publicar', () => {
  for (const endereco of ['http://localhost:3000', 'http://127.0.0.1:8080', 'http://[::1]:3000'])
    assert.equal(modoLocal(endereco, 'build', {}), true, endereco);
  assert.equal(modoLocal('https://exemplo.test', 'start', {VERCEL: '1'}), true, 'o servidor de desenvolvimento é desta máquina');
  const publicar: [string, string, Record<string, string>][] = [
    ['endereço público', 'https://curadoria.exemplo.test', {}],
    ['nome parecido com local', 'http://localhost.exemplo.test', {}],
    ['endereço inválido', 'nada', {}],
    ['Vercel', 'http://localhost:3000', {VERCEL: '1'}],
    ['ambiente da Vercel', 'http://localhost:3000', {VERCEL_ENV: 'production'}],
    ['integração contínua', 'http://localhost:3000', {CI: 'true'}],
  ];
  for (const [nome, endereco, ambiente] of publicar) assert.equal(modoLocal(endereco, 'build', ambiente), false, nome);
});

test('fora de localhost o plugin não registra nada', () => {
  const contexto = {siteDir: SITE, baseUrl: '/', siteConfig: {url: 'https://exemplo.test'}} as never;
  assert.deepEqual(Object.keys(julgamentosLocal(contexto, undefined, false)), ['name']);
  assert.deepEqual(Object.keys(julgamentosLocal(contexto, undefined, true)).sort(), ['configureWebpack', 'contentLoaded', 'getClientModules', 'name']);
});

test('o corpo já lido pelo servidor local também é conferido', async () => {
  const {chamadas, executar} = registrar();
  const p = gravacao();
  const enviar = async (lido: string) => {
    const pedido = {url: p.url, method: p.method, headers: {host: 'localhost:3000', ...p.headers, origin: 'http://localhost:3000'}, socket: {remoteAddress: '127.0.0.1'}};
    const resposta = {statusCode: 0, setHeader: () => undefined, end: () => undefined};
    await criarTratador(executar)(pedido as never, resposta as never, lido);
    return resposta.statusCode;
  };
  assert.deepEqual([await enviar(p.corpo!), await enviar('x'), await enviar('x'.repeat(9000))], [200, 400, 413]);
  assert.deepEqual(chamadas, [['gravar', 'h5', '1', '--valor=sim', '--nota=']]);
});

test('no servidor de desenvolvimento o Express chama o tratador com um terceiro argumento, e a gravação vale', async () => {
  const pasta = mkdtempSync(join(tmpdir(), 'julgamentos-'));
  const anterior = process.env.JULGAMENTOS_DIR;
  process.env.JULGAMENTOS_DIR = pasta;
  try {
    writeFileSync(join(pasta, 'h5-pares.toml'), AMOSTRA);
    // O tratador como o plugin o registra no servidor, e chamado como o Express chama: pedido, resposta e `next`.
    type Registrado = (pedido: unknown, resposta: unknown, proximo: () => void) => unknown;
    let registrado: Registrado | undefined;
    const plugin = julgamentosLocal({siteDir: SITE, baseUrl: '/', siteConfig: {url: 'http://localhost:3000'}} as never, undefined, true);
    const config = plugin.configureWebpack!({} as never, false, {} as never, undefined) as unknown as {
      devServer: {setupMiddlewares: (lista: unknown[], servidor: unknown) => unknown[]};
    };
    config.devServer.setupMiddlewares([], {app: {use: (_prefixo: string, tratador: Registrado) => (registrado = tratador)}});
    const p = gravacao({}, {folha: 'h5', n: 1, valor: 'sim', nota: ''});
    const pedido = Object.assign(new PassThrough(), {url: p.url, method: p.method, headers: {host: 'localhost:3001', ...p.headers, origin: 'http://localhost:3001'}, socket: {remoteAddress: '::1'}});
    let fim: (texto: string) => void;
    const corpo = new Promise<string>((resolver) => (fim = resolver));
    const resposta = {statusCode: 0, setHeader: () => undefined, end: (texto: string) => fim(texto)};
    registrado!(pedido, resposta, () => assert.fail('o tratador responde por conta própria'));
    pedido.end(p.corpo);
    const dados = JSON.parse(await corpo);
    assert.deepEqual([resposta.statusCode, dados.resposta], [200, 'sim'], JSON.stringify(dados));
  } finally {
    if (anterior === undefined) delete process.env.JULGAMENTOS_DIR;
    else process.env.JULGAMENTOS_DIR = anterior;
    rmSync(pasta, {recursive: true, force: true});
  }
});

test('a verificação do build acha a página e a marca', () => {
  const pasta = mkdtempSync(join(tmpdir(), 'build-'));
  try {
    mkdirSync(join(pasta, 'assets'));
    writeFileSync(join(pasta, 'assets', 'a.js'), 'nada');
    assert.deepEqual(vestigios(pasta), []);
    writeFileSync(join(pasta, 'assets', 'b.js'), `x="${MARCA}"`);
    mkdirSync(join(pasta, 'julgar'));
    assert.equal(vestigios(pasta).length, 2);
    assert.ok(readFileSync(join(SITE, 'src', 'julgar', 'Julgar.tsx'), 'utf8').includes(`'${MARCA}'`), 'a tela carrega a mesma marca');
  } finally {
    rmSync(pasta, {recursive: true, force: true});
  }
});

test('a marca de página do texto extraído ganha um endereço', () => {
  const marca = {type: 'paragraph', children: [{type: 'emphasis', children: [{type: 'link', children: [{type: 'text', value: 'página 46 do PDF'}]}]}]};
  const comum = {type: 'paragraph', children: [{type: 'text', value: 'página 46 do PDF'}]};
  const arvore = {type: 'root', children: [marca, comum]};
  ancorasDePagina()(arvore);
  assert.deepEqual((marca as {data?: unknown}).data, {hProperties: {id: 'pagina-46'}});
  assert.equal((comum as {data?: unknown}).data, undefined);
});
