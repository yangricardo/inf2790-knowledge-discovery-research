import type {IndiceTermos} from '../../esquema-termos.mts';

/**
 * Relações de um termo, no modelo do SKOS. O vocabulário grava só um sentido (`mais_amplo`, e `relacionado` uma vez);
 * o outro sentido é deduzido aqui. Relação não é sinônimo: não conta como casamento de palavra-chave.
 */
export type TipoDeRelacao = 'mais amplo' | 'mais específico' | 'relacionado';

export interface Relacao {
  id: string;
  tipo: TipoDeRelacao;
}

const ORDEM: TipoDeRelacao[] = ['mais amplo', 'mais específico', 'relacionado'];

export function relacoesDo(indice: IndiceTermos, id: string): Relacao[] {
  const termo = indice.termos.find((t) => t.id === id);
  if (!termo) return [];
  const achadas = new Map<string, TipoDeRelacao>();
  const guardar = (outro: string, tipo: TipoDeRelacao) => {
    if (!achadas.has(outro)) achadas.set(outro, tipo);
  };
  for (const outro of termo.mais_amplo) guardar(outro, 'mais amplo');
  for (const t of indice.termos) if (t.mais_amplo.includes(id)) guardar(t.id, 'mais específico');
  for (const outro of termo.relacionado) guardar(outro, 'relacionado');
  for (const t of indice.termos) if (t.relacionado.includes(id)) guardar(t.id, 'relacionado');
  return [...achadas]
    .map(([outro, tipo]) => ({id: outro, tipo}))
    .sort((a, b) => ORDEM.indexOf(a.tipo) - ORDEM.indexOf(b.tipo) || a.id.localeCompare(b.id));
}
