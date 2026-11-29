// Hipótese 1: esquema, em zod, do JSON de vocabulário gerado a partir do TOML. Dados de ensaio.
import { z } from 'zod';

export const Termo = z.strictObject({
  id: z.string().regex(/^[a-z0-9]+(-[a-z0-9]+)*$/),
  pt: z.string().min(1),
  en: z.string().min(1),
  sinonimos: z.array(z.string().min(1)),
  glossario: z.string(),
  grupo: z.enum(['artefatos', 'curadoria', 'integracao', 'arquiteturas', 'governanca', 'descoberta']),
  origem: z.array(z.string().min(1)).min(1),
  estado: z.enum(['candidato', 'aprovado', 'recusado']),
  peso: z.int(),
  ambiguo: z.boolean(),
  nota: z.string().optional(),
});

export const Vocabulario = z
  .strictObject({ versao: z.int(), criado_em: z.iso.date(), termo: z.array(Termo).min(1) })
  .refine((v) => new Set(v.termo.map((t) => t.id)).size === v.termo.length, { message: 'identificador de termo repetido', path: ['termo'] });

export type Vocabulario = z.infer<typeof Vocabulario>;
