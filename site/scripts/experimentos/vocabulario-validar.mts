// Hipótese 1: valida o JSON de vocabulário; sai com 1 se o arquivo estiver corrompido ou fora do esquema.
// Uso, de dentro de site/: node scripts/experimentos/vocabulario-validar.mts ARQUIVO.json
import { readFileSync } from 'node:fs';
import { z } from 'zod';
import { Vocabulario } from './vocabulario-esquema.mts';

const arquivo = process.argv[2];
if (!arquivo) {
  console.error('uso: node scripts/experimentos/vocabulario-validar.mts ARQUIVO.json');
  process.exit(2);
}

let dados: unknown;
try {
  dados = JSON.parse(readFileSync(arquivo, 'utf8'));
} catch (erro) {
  console.error(`vocabulário: JSON inválido em ${arquivo}: ${erro instanceof Error ? erro.message : String(erro)}`);
  process.exit(1);
}

const resultado = Vocabulario.safeParse(dados);
if (!resultado.success) {
  console.error(`vocabulário: ${arquivo} fora do esquema`);
  console.error(z.prettifyError(resultado.error));
  process.exit(1);
}
console.log(`vocabulário: ${resultado.data.termo.length} termos válidos`);
