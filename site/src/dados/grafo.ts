import type {IndiceTermos} from '../../esquema-termos.mts';

/** Nós e arestas do grafo de um termo: os estudos e as páginas ligados a ele e, se pedido, os termos que eles têm em comum. */
export interface No {
  id: string;
  tipo: 'termo' | 'estudo' | 'pagina' | 'vizinho';
  rotulo: string;
  /** Título completo, para a lista e para a dica. */
  titulo: string;
  /** Caminho `.md` da nota ou da página, quando houver. */
  caminho: string | null;
  /** Identificador do termo, nos nós de termo. */
  termo: string | null;
}

export interface Aresta {
  id: string;
  source: string;
  target: string;
  vizinho: boolean;
}

export interface Opcoes {
  paginas: boolean;
  vizinhos: boolean;
}

/** Um termo vizinho precisa aparecer em pelo menos dois itens mostrados; entram os mais frequentes. */
export const MAXIMO_DE_VIZINHOS = 12;

const cortar = (s: string, n: number) => (s.length > n ? s.slice(0, n - 1) + '…' : s);

export function grafoDoTermo(indice: IndiceTermos, id: string, opcoes: Opcoes): {nos: No[]; arestas: Aresta[]} {
  const termos = new Map(indice.termos.map((t) => [t.id, t]));
  const centro = termos.get(id);
  const entrada = indice.por_termo[id];
  if (!centro || !entrada) return {nos: [], arestas: []};
  const noCentro = `termo:${id}`;
  const nos: No[] = [{id: noCentro, tipo: 'termo', rotulo: centro.pt, titulo: `${centro.pt} / ${centro.en}`, caminho: null, termo: id}];
  const arestas: Aresta[] = [];
  const termosDoItem: [string, string[]][] = [];
  const ligar = (de: string, para: string, vizinho: boolean) => arestas.push({id: `${de}>${para}`, source: de, target: para, vizinho});

  for (const stem of entrada.estudos) {
    const estudo = indice.estudos[stem];
    const no = `estudo:${stem}`;
    nos.push({id: no, tipo: 'estudo', rotulo: cortar(stem.split('-').slice(0, 3).join('-'), 24), titulo: estudo.titulo, caminho: estudo.nota, termo: null});
    ligar(noCentro, no, false);
    termosDoItem.push([no, estudo.vocabulario.map((c) => c.id)]);
  }
  for (const caminho of opcoes.paginas ? entrada.documentos : []) {
    const pagina = indice.documentos[caminho];
    const no = `pagina:${caminho}`;
    nos.push({id: no, tipo: 'pagina', rotulo: cortar(pagina.titulo, 28), titulo: pagina.titulo, caminho, termo: null});
    ligar(noCentro, no, false);
    termosDoItem.push([no, pagina.vocabulario.map((c) => c.id)]);
  }
  if (!opcoes.vizinhos) return {nos, arestas};

  const contagem = new Map<string, number>();
  for (const [, ids] of termosDoItem) {
    for (const outro of ids) if (outro !== id) contagem.set(outro, (contagem.get(outro) ?? 0) + 1);
  }
  const vizinhos = [...contagem]
    .filter(([, n]) => n >= 2)
    .sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]))
    .slice(0, MAXIMO_DE_VIZINHOS)
    .map(([outro]) => outro);
  for (const outro of vizinhos) {
    const termo = termos.get(outro);
    if (!termo) continue;
    const no = `termo:${outro}`;
    nos.push({id: no, tipo: 'vizinho', rotulo: termo.pt, titulo: `${termo.pt} / ${termo.en}`, caminho: null, termo: outro});
    for (const [item, ids] of termosDoItem) if (ids.includes(outro)) ligar(no, item, true);
  }
  return {nos, arestas};
}
