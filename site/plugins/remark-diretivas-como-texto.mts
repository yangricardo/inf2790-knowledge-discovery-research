// O Markdown do Docusaurus lê ":Nome[rótulo]" e ":Nome{...}" como diretiva. Quando nenhum plugin a trata, o ":Nome"
// e os colchetes somem da página, o que apagava trechos de texto extraído de PDF ("s1:Event[...]"). Aqui a diretiva
// de texto sem tratamento volta a ser o texto escrito. As de bloco ("::" e ":::") continuam gerando o aviso do build.

/** O que o plugin lê de um nó da árvore (mdast com as diretivas do remark-directive). */
export interface No {
  type: string;
  name?: string;
  value?: string;
  children?: No[];
  /** Preenchido quando outro plugin já tratou a diretiva. */
  data?: unknown;
  attributes?: Record<string, unknown> | null;
  position?: { start: { offset?: number }; end: { offset?: number } };
}

function restaurar(no: No, fonte: string): void {
  if (!no.children) return;
  no.children = no.children.flatMap((filho): No[] => {
    restaurar(filho, fonte);
    if (filho.type !== 'textDirective' || filho.data) return [filho];
    const rotulo = filho.children ?? [];
    if (Object.keys(filho.attributes ?? {}).length === 0 && rotulo.length > 0) {
      // Mantém os filhos do rótulo, para a formatação dentro dos colchetes continuar valendo.
      return [{ type: 'text', value: `:${filho.name}[` }, ...rotulo, { type: 'text', value: ']' }];
    }
    if (!filho.position) return [filho];
    return [{ type: 'text', value: fonte.slice(filho.position.start.offset, filho.position.end.offset) }];
  });
}

export default function remarkDiretivasComoTexto() {
  return (arvore: No, arquivo: { value?: unknown }): void => restaurar(arvore, String(arquivo.value));
}
