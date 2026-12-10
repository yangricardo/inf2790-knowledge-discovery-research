import React, {type ReactNode} from 'react';
import Content from '@theme-original/DocItem/Content';
import type ContentType from '@theme/DocItem/Content';
import {useDoc} from '@docusaurus/plugin-content-docs/client';
import type {WrapperProps} from '@docusaurus/types';
import MetadadosOKF, {type Cabecalho} from '@site/src/components/MetadadosOKF';
import TermosDoDocumento from '@site/src/components/TermosDoDocumento';
import ApresentacaoEmbutida from '@site/src/components/ApresentacaoEmbutida';

/** Põe acima do conteúdo de cada documento o cabeçalho OKF (front matter; `src/components/MetadadosOKF`) e os termos
 *  ligados a ele (`src/components/TermosDoDocumento`). Na página inicial (slug "/") entra também o seminário embutido
 *  (`src/components/ApresentacaoEmbutida`). */
export default function ContentWrapper(props: WrapperProps<typeof ContentType>): ReactNode {
  const {metadata, frontMatter: fmDoMDX} = useDoc();
  // `metadata.frontMatter` traz o cabeçalho inteiro (o `frontMatter` do módulo MDX pode vir vazio)
  const frontMatter = {...(fmDoMDX || {}), ...(metadata.frontMatter || {})} as Cabecalho;
  return (
    <>
      <MetadadosOKF frontMatter={frontMatter} idDoc={metadata.id} />
      {/* `key`: ao trocar de página o componente recomeça, sem mostrar os termos da anterior */}
      <TermosDoDocumento key={metadata.id} fonte={metadata.source} />
      {metadata.slug === '/' && <ApresentacaoEmbutida />}
      <Content {...props} />
    </>
  );
}
