import React from 'react';
import Content from '@theme-original/DocItem/Content';
import {useDoc} from '@docusaurus/plugin-content-docs/client';
import MetadadosOKF from '@site/src/components/MetadadosOKF';

/** Põe o cabeçalho OKF (front matter) acima do conteúdo de cada documento; ver `src/components/MetadadosOKF`. */
export default function ContentWrapper(props) {
  const {metadata, frontMatter: fmDoMDX} = useDoc();
  // `metadata.frontMatter` traz o cabeçalho inteiro (o `frontMatter` do módulo MDX pode vir vazio)
  const frontMatter = {...(fmDoMDX || {}), ...(metadata.frontMatter || {})};
  return (
    <>
      <MetadadosOKF frontMatter={frontMatter} idDoc={metadata.id} />
      <Content {...props} />
    </>
  );
}
