// Teste do caminho inteiro do vocabulário (hipótese 1): esquema, em zod, do JSON que _rotinas/vocabulario.py gera.
// Uso, de dentro de site/: node scripts/experimentos/caminho-esquema.mts ARQUIVO.json   (sai com 1 se recusar)
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { z } from 'zod';

const texto = z.string().min(1);

export const Termo = z.strictObject({
  id: z.string().regex(/^[a-z0-9]+(-[a-z0-9]+)*$/),
  pt: texto,
  en: texto,
  sinonimos: z.array(texto),
  glossario: z.string(),
  grupo: z.enum(['projeto', 'artefatos', 'curadoria', 'integracao', 'arquiteturas', 'governanca', 'descoberta']),
  origem: z.array(texto).min(1),
  estado: z.enum(['candidato', 'aprovado', 'recusado']),
  peso: z.int(),
  ambiguo: z.boolean(),
  proposto_por: texto.optional(),
  nota: z.string().optional(),
  mais_amplo: z.array(texto).optional(),
  relacionado: z.array(texto).optional(),
});

export const Vocabulario = z
  .strictObject({ versao: z.int(), criado_em: z.iso.date(), termo: z.array(Termo).min(1) })
  .refine((v) => new Set(v.termo.map((t) => t.id)).size === v.termo.length, { message: 'identificador de termo repetido', path: ['termo'] });

export type Vocabulario = z.infer<typeof Vocabulario>;

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const arquivo = process.argv[2];
  if (!arquivo) {
    console.error('uso: node scripts/experimentos/caminho-esquema.mts ARQUIVO.json');
    process.exit(2);
  }
  let dados: unknown;
  try {
    dados = JSON.parse(readFileSync(arquivo, 'utf8'));
  } catch (erro) {
    console.error(`vocabulário: JSON inválido: ${erro instanceof Error ? erro.message : String(erro)}`);
    process.exit(1);
  }
  const resultado = Vocabulario.safeParse(dados);
  if (!resultado.success) {
    console.error(z.prettifyError(resultado.error));
    process.exit(1);
  }
  console.log(`vocabulário: ${resultado.data.termo.length} termos válidos`);
}
