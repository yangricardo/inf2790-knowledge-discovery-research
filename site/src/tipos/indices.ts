/**
 * Formato dos índices que as páginas leem no navegador, só com os campos que elas usam.
 * `conferir-indices.ts` faz o `tsc` conferir os arquivos de verdade contra estes tipos.
 */

/** `05-pesquisa/referencias-md/indice.json`, gerado por `_rotinas/indexar_estudos.py`. */
export interface Indice {
  estudos: Record<string, Estudo>;
  lacunas: Record<string, { titulo: string }>;
  oportunidades: Record<string, { titulo: string; escopo: string }>;
}

export interface Estudo {
  titulo: string;
  autores: string;
  ano: number | null;
  contribuicao: string;
  ficha: string | null;
  nota_alternativa: string | null;
  fonte: { url_pdf: string | null };
  palavras_chave: { oficiais: string[]; inferidas: string[] };
  pontuacao: { total: number; componentes: object };
  citado_em: { latex: object[] };
  estado: { tem_ficha: boolean; tem_contribuicao: boolean };
  anotacao?: { revisao_humana: boolean; revisado_em: string | null; anotado_por: string | null } | null;
  lacunas: { id: string; relacao: string; evidencia: string }[];
  ancora_de: string[];
  oportunidades: string[];
}

/** `05-pesquisa/recursos-de-ia/recursos.json`. */
export interface Recursos {
  atualizado: string;
  etapas: { id: string; nome: string }[];
  recursos: Recurso[];
  momentos: Momento[];
}

export interface Recurso {
  id: string;
  nome: string;
  tipo: string;
  etapa: string;
  para: string;
  onde: string | null;
  aciona: string;
  evidencia: string;
  etiqueta: string;
}

export interface Momento {
  data: string;
  categoria: string;
  titulo: string;
  recursos: string[];
  onde: string | null;
  etiqueta: string;
}
