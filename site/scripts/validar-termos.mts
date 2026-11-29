// Confere o índice de termos antes do build (prebuild): formato, referências entre as partes e se cada página citada
// existe e entra no site. Uso, de dentro de site/: node scripts/validar-termos.mts [ARQUIVO.json]   (sai com 1 se recusar)
import { existsSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { z } from 'zod';
import { entraNoSite, RAIZ } from '../escopo.mts';
import { IndiceTermos } from '../esquema-termos.mts';

/** Lista de problemas do índice; vazia quando ele pode ser publicado. */
export function problemas(dados: unknown, raiz: string = RAIZ): string[] {
  const resultado = IndiceTermos.safeParse(dados);
  if (!resultado.success) return [z.prettifyError(resultado.error)];
  const paginas = [
    ...Object.keys(resultado.data.documentos),
    ...Object.values(resultado.data.estudos).flatMap((e) => (e.nota ? [e.nota] : [])),
  ];
  return paginas
    .filter((p) => !existsSync(join(raiz, p)) || !entraNoSite(join(RAIZ, p)))
    .map((p) => `página citada não existe ou não entra no site: ${p}`);
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const arquivo = process.argv[2] ?? join(RAIZ, '05-pesquisa', 'vocabulario', 'indice-termos.json');
  let dados: unknown;
  try {
    dados = JSON.parse(readFileSync(arquivo, 'utf8'));
  } catch (erro) {
    console.error(`validar-termos: não li ${arquivo}: ${erro instanceof Error ? erro.message : String(erro)}`);
    process.exit(1);
  }
  const achados = problemas(dados);
  if (achados.length) {
    console.error(`validar-termos: índice recusado (${arquivo})\n${achados.slice(0, 20).join('\n')}`);
    process.exit(1);
  }
  const indice = dados as IndiceTermos;
  console.log(`validar-termos: ${indice.termos.length} termos, ${Object.keys(indice.estudos).length} estudos e ${Object.keys(indice.documentos).length} páginas válidos`);
}
