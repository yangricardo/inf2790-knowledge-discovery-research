/**
 * Formato de `05-pesquisa/vocabulario/indice-termos.json`, gerado por `_rotinas/indexar_termos.py`: o vocabulário,
 * as três categorias de palavras-chave de cada estudo e os termos achados nos títulos das páginas.
 * `scripts/validar-termos.mts` o confere antes de cada build; as páginas importam só os tipos.
 */
import { z } from 'zod';

const texto = z.string().min(1);
const identificador = z.string().regex(/^[a-z0-9]+(-[a-z0-9]+)*$/);
const pagina = z.string().regex(/^[^/].*\.md$/);

export const Casamento = z.strictObject({ id: identificador, forma: texto, trecho: texto });

export const Termo = z.strictObject({
  id: identificador,
  pt: texto,
  en: texto,
  sinonimos: z.array(texto),
  glossario: z.string(),
  grupo: z.enum(['projeto', 'artefatos', 'curadoria', 'integracao', 'arquiteturas', 'governanca', 'descoberta']),
  // termo recusado não chega ao índice
  estado: z.enum(['candidato', 'aprovado']),
  // relações no modelo do SKOS: o outro termo é mais geral, ou está associado (escrito uma vez, vale nos dois sentidos)
  mais_amplo: z.array(identificador),
  relacionado: z.array(identificador),
});

export const EstudoComTermos = z.strictObject({
  titulo: texto,
  nota: pagina.nullable(),
  oficiais: z.array(z.string()),
  inferidas: z.array(z.string()),
  vocabulario: z.array(Casamento),
});

export const PaginaComTermos = z.strictObject({ titulo: texto, vocabulario: z.array(Casamento).min(1) });

const Entrada = z.strictObject({ estudos: z.array(texto), documentos: z.array(texto) });

export const IndiceTermos = z
  .strictObject({
    esquema: z.literal(2),
    gerado_por: texto,
    termos: z.array(Termo).min(1),
    estudos: z.record(z.string(), EstudoComTermos),
    documentos: z.record(pagina, PaginaComTermos),
    por_termo: z.record(identificador, Entrada),
  })
  .superRefine((indice, ctx) => {
    const recusar = (message: string, path: (string | number)[]) => ctx.addIssue({ code: 'custom', message, path });
    const ids = new Set(indice.termos.map((t) => t.id));
    if (ids.size !== indice.termos.length) recusar('identificador de termo repetido', ['termos']);

    // Relações: só entre termos do índice, nunca consigo mesmo, nunca nos dois campos, e sem ciclo em `mais_amplo`.
    const acima = new Map(indice.termos.map((t) => [t.id, t.mais_amplo]));
    const associados = new Set(indice.termos.flatMap((t) => t.relacionado.flatMap((o) => [`${t.id}>${o}`, `${o}>${t.id}`])));
    for (const termo of indice.termos) {
      for (const campo of ['mais_amplo', 'relacionado'] as const) {
        for (const outro of termo[campo]) {
          if (!ids.has(outro)) recusar(`relação com termo desconhecido: ${outro}`, ['termos', termo.id, campo]);
          if (outro === termo.id) recusar(`${termo.id} relacionado consigo mesmo`, ['termos', termo.id, campo]);
        }
      }
      for (const outro of termo.mais_amplo) {
        if (associados.has(`${termo.id}>${outro}`)) recusar(`${outro} é mais amplo e relacionado ao mesmo tempo`, ['termos', termo.id]);
      }
      const vistos = new Set<string>();
      const fila = [...termo.mais_amplo];
      while (fila.length) {
        const atual = fila.pop()!;
        if (atual === termo.id) {
          recusar(`ciclo em mais_amplo a partir de ${termo.id}`, ['termos', termo.id, 'mais_amplo']);
          break;
        }
        if (!vistos.has(atual)) {
          vistos.add(atual);
          fila.push(...(acima.get(atual) ?? []));
        }
      }
    }

    // `por_termo` tem de ser exatamente o inverso de `estudos` e `documentos`.
    const inverso = new Map<string, string>();
    for (const campo of ['estudos', 'documentos'] as const) {
      for (const [chave, item] of Object.entries(indice[campo])) {
        for (const casamento of item.vocabulario) {
          if (!ids.has(casamento.id)) recusar(`termo desconhecido: ${casamento.id}`, [campo, chave]);
          inverso.set(JSON.stringify([casamento.id, campo, chave]), casamento.id);
        }
      }
    }
    const listados = new Set<string>();
    for (const [id, entrada] of Object.entries(indice.por_termo)) {
      for (const campo of ['estudos', 'documentos'] as const) {
        for (const chave of entrada[campo]) {
          const par = JSON.stringify([id, campo, chave]);
          if (!inverso.has(par)) recusar(`${chave} não casa com ${id}`, ['por_termo', id, campo]);
          if (listados.has(par)) recusar(`${chave} repetido em ${id}`, ['por_termo', id, campo]);
          listados.add(par);
        }
      }
    }
    for (const [par, id] of inverso) {
      if (!listados.has(par)) recusar(`falta em por_termo: ${par}`, ['por_termo', id]);
    }
  });

export type IndiceTermos = z.infer<typeof IndiceTermos>;
export type Termo = z.infer<typeof Termo>;
export type Casamento = z.infer<typeof Casamento>;
export type EstudoComTermos = z.infer<typeof EstudoComTermos>;
