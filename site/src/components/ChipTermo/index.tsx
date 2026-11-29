import React from 'react';
import Link from '@docusaurus/Link';
import type {Casamento, Termo} from '../../../esquema-termos.mts';
import styles from './styles.module.css';

/** "candidato" ou "aprovado", e por que o termo foi ligado ao item, para a pessoa poder discordar. A ligação é de
 *  assunto relacionado: a hipótese 3 não validou que a palavra e o termo sejam o mesmo conceito. */
export function explicacao(termo: Termo, casamento?: Casamento): string {
  const estado = termo.estado === 'aprovado' ? 'termo aprovado' : 'termo candidato, sem aprovação';
  const motivo = casamento ? `; assunto relacionado a "${casamento.trecho}" (casou a forma "${casamento.forma}")` : '';
  return `${termo.pt} / ${termo.en}: ${estado}${motivo}`;
}

/** Termo do vocabulário: borda tracejada enquanto é candidato, cheia quando o autor aprova. */
export default function ChipTermo({termo, casamento, ativo, aoClicar}: {termo: Termo; casamento?: Casamento; ativo?: boolean; aoClicar?: () => void}) {
  const classe = `${styles.termo} ${termo.estado === 'aprovado' ? styles.aprovado : styles.candidato} ${ativo ? styles.ativo : ''}`;
  if (aoClicar) {
    return (
      <button type="button" className={classe} title={explicacao(termo, casamento)} onClick={aoClicar} aria-pressed={ativo}>
        {termo.pt}
      </button>
    );
  }
  return (
    <Link className={classe} title={explicacao(termo, casamento)} to={`/termos?termo=${termo.id}`}>
      {termo.pt}
    </Link>
  );
}
