import React, {useEffect, useRef, useState} from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import useBaseUrl from '@docusaurus/useBaseUrl';
import {useColorMode} from '@docusaurus/theme-common';

/**
 * Mapa do espaço latente do corpus (hipótese 11). O mapa é um HTML autocontido gerado por
 * `_rotinas/experimentos/h11_espaco_latente.py --mapa --site` em `static/espaco-latente/mapa.html`, com título, ano,
 * bases, buscas e DOI de cada obra, sem resumos. Aqui ele entra num iframe que segue o tema do site (`?tema=`).
 */
function Mapa() {
  const {colorMode} = useColorMode();
  const endereco = useBaseUrl('/espaco-latente/mapa.html');
  const quadro = useRef<HTMLIFrameElement>(null);
  const [altura, setAltura] = useState(1180);
  // O mapa avisa a altura de cada aba (postMessage), para a página não ter rolagem dentro do iframe.
  useEffect(() => {
    const ouvir = (e: MessageEvent) => {
      if (e.source !== quadro.current?.contentWindow || e.data?.tipo !== 'altura-mapa') return;
      const h = Number(e.data.altura);
      if (Number.isFinite(h) && h > 200 && h < 10000) setAltura(Math.ceil(h) + 8);
    };
    window.addEventListener('message', ouvir);
    return () => window.removeEventListener('message', ouvir);
  }, []);
  return (
    <iframe
      ref={quadro}
      key={colorMode}
      src={`${endereco}?tema=${colorMode}`}
      title="Mapa do espaço latente do corpus"
      style={{width: '100%', height: altura, border: 0, display: 'block'}}
      loading="lazy"
    />
  );
}

export default function EspacoLatente(): React.JSX.Element {
  return (
    <Layout title="Espaço latente" description="Novos agrupamentos do corpus no espaço latente dos embeddings (hipótese 11)">
      <main style={{padding: '1.5rem 0 2rem'}}>
        <div className="container">
          <h1>Espaço latente do corpus</h1>
          <p>
            Cada estudo é um ponto: título, palavras-chave e resumo viram um único vetor, projetado em poucas dimensões e
            agrupado por densidade. O método, os critérios e os limites estão na{' '}
            <Link to="/05-pesquisa/experimentos/11-embeddings-clusters-espaco-latente">hipótese 11</Link>.
          </p>
        </div>
        <Mapa />
      </main>
    </Layout>
  );
}
