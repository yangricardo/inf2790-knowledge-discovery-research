// Só para o `tsc` (nada aqui entra no site): se o formato de um índice mudar, a checagem de tipos falha no build,
// antes de a página quebrar no navegador.
import estudos from '../../../05-pesquisa/referencias-md/indice.json' with { type: 'json' };
import recursos from '../../../05-pesquisa/recursos-de-ia/recursos.json' with { type: 'json' };
import type { Indice, Recursos } from './indices.ts';

estudos satisfies Indice;
recursos satisfies Recursos;
