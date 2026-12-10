import React, {useState, type ReactNode} from 'react';
import useBaseUrl from '@docusaurus/useBaseUrl';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import styles from './styles.module.css';

type Vista = 'longa' | 'curta' | 'pdf';

/**
 * O que a página inicial embute, à escolha: o seminário de 30 minutos (o que abre), o de 10 minutos ou o PDF do
 * artigo no visualizador do Google Drive. Os HTML (autocontidos) são copiados para `static/apresentacao.html` e
 * `static/apresentacao-10min.html` por `scripts/copiar-indices.mts`; o middleware os serve também sem login, porque a
 * entrada pública do site os embute. O endereço do PDF vem de `customFields.pdfDoArtigo` (docusaurus.config.ts). Cada
 * quadro só é montado quando escolhido pela primeira vez, e depois fica montado (escondido) para não reiniciar.
 */
export default function ApresentacaoEmbutida(): ReactNode {
  const {siteConfig} = useDocusaurusContext();
  const pdf = String(siteConfig.customFields?.pdfDoArtigo ?? '');
  const previa = pdf.replace(/\/view\?.*$/, '/preview');
  const longa = useBaseUrl('/apresentacao.html');
  const curta = useBaseUrl('/apresentacao-10min.html');
  const [vista, setVista] = useState<Vista>('longa');
  const [abertas, setAbertas] = useState<Vista[]>(['longa']);

  const escolher = (v: Vista) => {
    setVista(v);
    setAbertas((a) => (a.includes(v) ? a : [...a, v]));
  };

  const opcoes: {id: Vista; rotulo: string}[] = [
    {id: 'longa', rotulo: 'Seminário (30 min)'},
    {id: 'curta', rotulo: 'Seminário (10 min)'},
    ...(pdf ? [{id: 'pdf' as const, rotulo: 'Artigo (PDF)'}] : []),
  ];

  const quadro = (id: Vista, titulo: string, endereco: string, legenda: ReactNode, alto = false) =>
    abertas.includes(id) && (
      <div key={id} hidden={vista !== id}>
        <div className={alto ? `${styles.quadro} ${styles.alto}` : styles.quadro}>
          <iframe src={endereco} title={titulo} allowFullScreen />
        </div>
        <p className={styles.legenda}>{legenda}</p>
      </div>
    );

  return (
    <section className={styles.bloco} aria-label="Seminário e artigo">
      <div className={styles.seletor} role="radiogroup" aria-label="O que mostrar">
        {opcoes.map(({id, rotulo}) => (
          <label key={id} className={vista === id ? `${styles.opcao} ${styles.ativa}` : styles.opcao}>
            <input type="radio" name="vista-inicial" checked={vista === id} onChange={() => escolher(id)} />
            {rotulo}
          </label>
        ))}
      </div>
      {quadro(
        'longa',
        'Seminário de 30 minutos',
        longa,
        <>
          Seminário de 30 minutos (use as setas do teclado). <a href={longa}>Abrir em tela cheia</a>.
        </>,
      )}
      {quadro(
        'curta',
        'Seminário de 10 minutos',
        curta,
        <>
          Versão curta do mesmo seminário, de cerca de 10 minutos (use as setas do teclado).{' '}
          <a href={curta}>Abrir em tela cheia</a>.
        </>,
      )}
      {pdf &&
        quadro(
          'pdf',
          'Artigo em PDF (v3)',
          previa,
          <>
            Artigo completo (v3), no visualizador do Google Drive.{' '}
            <a href={pdf} target="_blank" rel="noopener noreferrer">
              Abrir o PDF no Drive
            </a>
            .
          </>,
          true,
        )}
    </section>
  );
}
