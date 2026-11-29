// Hipótese 1 (05-pesquisa/experimentos): lê arquivos TOML com o smol-toml e imprime, em JSON, a árvore com o tipo de
// cada valor, no mesmo formato que _rotinas/experimentos/toml_comparar.py produz com o tomllib.
// Uso, de dentro de site/: node scripts/experimentos/toml-leitura.mts ARQUIVO...
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { parse, TomlDate } from 'smol-toml';

export type No =
  | { t: 'texto' | 'inteiro' | 'decimal' | 'data-hora' | 'data' | 'hora'; v: string }
  | { t: 'booleano'; v: boolean }
  | { t: 'lista'; v: No[] }
  | { t: 'tabela'; v: Record<string, No> };

export function marcar(valor: unknown): No {
  if (typeof valor === 'string') return { t: 'texto', v: valor };
  if (typeof valor === 'bigint') return { t: 'inteiro', v: valor.toString() };
  if (typeof valor === 'number') return { t: 'decimal', v: String(valor) };
  if (typeof valor === 'boolean') return { t: 'booleano', v: valor };
  if (valor instanceof TomlDate) {
    const t = valor.isTime() ? 'hora' : valor.isDate() ? 'data' : 'data-hora';
    return { t, v: valor.toISOString() };
  }
  if (Array.isArray(valor)) return { t: 'lista', v: valor.map(marcar) };
  if (valor !== null && typeof valor === 'object') {
    return { t: 'tabela', v: Object.fromEntries(Object.entries(valor).map(([chave, v]) => [chave, marcar(v)])) };
  }
  throw new Error(`tipo não previsto: ${typeof valor}`);
}

/** Lê um arquivo recusando UTF-8 inválido, como o tomllib; `integersAsBigInt` mantém inteiro diferente de decimal. */
export function lerToml(caminho: string): No {
  const texto = new TextDecoder('utf-8', { fatal: true }).decode(readFileSync(caminho));
  return marcar(parse(texto, { integersAsBigInt: true }));
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const saida = process.argv.slice(2).map((arquivo) => {
    try {
      return { arquivo, ok: true as const, arvore: lerToml(arquivo) };
    } catch (erro) {
      const mensagem = erro instanceof Error ? erro.message : String(erro);
      return { arquivo, ok: false as const, erro: mensagem.split('\n')[0] };
    }
  });
  console.log(JSON.stringify(saida));
}
