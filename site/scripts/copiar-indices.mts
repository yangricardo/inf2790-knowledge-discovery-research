// Copia os índices lidos pelas páginas: os dos estudos (gerados por _rotinas/indexar_estudos.py) para static/estudos/, de onde a
// página /estudos os lê, o dos recursos de IA para static/ia/ (lido por /recursos-ia) e o dos termos para static/termos/
// (lido por /termos, /grafo, /estudos e pelo cabeçalho dos documentos).
// Roda sozinho antes de `npm start` e de `npm run build` (prestart e prebuild); as pastas de destino não são versionadas.
import {copyFileSync, existsSync, mkdirSync} from 'node:fs';
import {dirname, join} from 'node:path';
import {fileURLToPath} from 'node:url';

const aqui = dirname(fileURLToPath(import.meta.url));
const origem = join(aqui, '..', '..', '05-pesquisa', 'referencias-md');
const destino = join(aqui, '..', 'static', 'estudos');
mkdirSync(destino, {recursive: true});
let n = 0;
for (const arquivo of ['indice.json', 'lacunas.json']) {
  const de = join(origem, arquivo);
  if (existsSync(de)) {
    copyFileSync(de, join(destino, arquivo));
    n += 1;
  } else {
    console.warn(`copiar-indices: ${de} não existe (rode _rotinas/indexar_estudos.py)`);
  }
}
console.log(`copiar-indices: ${n} arquivo(s) em static/estudos/`);

const termos = join(aqui, '..', '..', '05-pesquisa', 'vocabulario', 'indice-termos.json');
const destinoTermos = join(aqui, '..', 'static', 'termos');
if (existsSync(termos)) {
  mkdirSync(destinoTermos, {recursive: true});
  copyFileSync(termos, join(destinoTermos, 'indice-termos.json'));
  console.log('copiar-indices: indice-termos.json em static/termos/');
} else {
  console.warn(`copiar-indices: ${termos} não existe (rode _rotinas/indexar_termos.py)`);
}

const recursos = join(aqui, '..', '..', '05-pesquisa', 'recursos-de-ia', 'recursos.json');
const destinoIA = join(aqui, '..', 'static', 'ia');
if (existsSync(recursos)) {
  mkdirSync(destinoIA, {recursive: true});
  copyFileSync(recursos, join(destinoIA, 'recursos.json'));
  console.log('copiar-indices: recursos.json em static/ia/');
} else {
  console.warn(`copiar-indices: ${recursos} não existe`);
}
