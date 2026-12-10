import React, {type ReactNode} from 'react';
import useBaseUrl from '@docusaurus/useBaseUrl';
import styles from './styles.module.css';

/**
 * O seminário de 30 minutos embutido na página inicial. O HTML (autocontido) é copiado para `static/apresentacao.html`
 * por `scripts/copiar-indices.mts`; o middleware o serve também sem login, porque a entrada pública do site o embute.
 */
export default function ApresentacaoEmbutida(): ReactNode {
  const endereco = useBaseUrl('/apresentacao.html');
  return (
    <section className={styles.bloco} aria-label="Seminário de 30 minutos">
      <div className={styles.quadro}>
        <iframe src={endereco} title="Seminário de 30 minutos" loading="lazy" allowFullScreen />
      </div>
      <p className={styles.legenda}>
        Seminário de 30 minutos (use as setas do teclado). <a href={endereco}>Abrir em tela cheia</a>.
      </p>
    </section>
  );
}
