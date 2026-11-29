// Link "Editar" das páginas: abre o arquivo no editor do GitHub, direto no ramo publicado (`master`).
// Sem link no que não se edita à mão.

const SEM_EDICAO: RegExp[] = [
  /^atas\//, // fonte original, nunca editada
  /(^|\/)referencias-md\//, // texto extraído dos PDFs, gerado
  /(^|\/)fontes-abertas\//, // cópias de repositórios de terceiros
  /^05-pesquisa\/mapa-de-estudos\.md$/, // gerado a partir dos estudos (lacunas-fora-do-escopo tem reflexão escrita à mão)
  /^05-pesquisa\/referencias-pdf\/PROVENIENCIA\.md$/, // gerado
  /^_progresso\/TODO-MASTER\.md$/, // gerado a partir dos TODO de cada trilha
];

/** Endereço de edição de um documento, ou `undefined` quando a página não deve oferecer edição. */
export function enderecoDeEdicao(repositorio: string, caminho: string): string | undefined {
  if (SEM_EDICAO.some((rx) => rx.test(caminho))) return undefined;
  const base = repositorio.replace(/\/$/, '');
  return `${base}/edit/master/${caminho.split('/').map(encodeURIComponent).join('/')}`;
}
