// Roda depois de `npm run build` (postbuild). A tela de julgamento é só de localhost: num build para publicar (Vercel,
// integração contínua ou endereço público) a compilação falha se a página /julgar ou a marca da tela aparecerem. Num build
// para esta máquina, avisa que a pasta build/ não é para publicar.
import {existsSync, readdirSync, readFileSync} from 'node:fs';
import {dirname, join, relative} from 'node:path';
import {fileURLToPath} from 'node:url';
import {modoLocal} from '../plugins/julgamentos-local.mts';

export const MARCA = 'tela-de-julgamento-somente-local';

export function vestigios(pasta: string): string[] {
  const achados: string[] = [];
  if (existsSync(join(pasta, 'julgar')) || existsSync(join(pasta, 'julgar.html'))) achados.push('há uma página /julgar');
  for (const item of readdirSync(pasta, {recursive: true, withFileTypes: true})) {
    if (!item.isFile() || !/\.(js|html)$/.test(item.name)) continue;
    const caminho = join(item.parentPath, item.name);
    if (readFileSync(caminho, 'utf8').includes(MARCA)) achados.push(`a marca está em ${relative(pasta, caminho)}`);
  }
  return achados;
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const build = join(dirname(fileURLToPath(import.meta.url)), '..', 'build');
  const achados = vestigios(build);
  if (modoLocal(undefined, 'build')) {
    console.log(
      achados.length
        ? 'verificar-julgar: build para esta máquina, com a tela de julgamento (/julgar); não publique esta pasta build/'
        : 'verificar-julgar: AVISO build para esta máquina sem a tela de julgamento',
    );
  } else if (achados.length) {
    console.error(`verificar-julgar: a tela de julgamento entrou num build para publicar:\n  ${achados.slice(0, 10).join('\n  ')}`);
    process.exit(1);
  } else {
    console.log('verificar-julgar: build para publicar, sem a tela de julgamento');
  }
}
