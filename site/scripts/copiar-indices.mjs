// Copia os índices dos estudos (gerados por _rotinas/indexar_estudos.py) para static/estudos/, de onde a página /estudos os lê.
// Roda sozinho antes de `npm start` e de `npm run build` (prestart e prebuild); a pasta de destino não é versionada.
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
