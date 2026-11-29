import React, {type ReactNode} from 'react';
import Link from '@docusaurus/Link';
import ChipTermo from '../ChipTermo';
import {useIndiceTermos} from '../../dados/indiceTermos';
import type {Casamento, Termo} from '../../../esquema-termos.mts';
import styles from './styles.module.css';

/**
 * Palavras-chave no cabeçalho do documento. Numa ficha de estudo, três categorias separadas: as declaradas pelo artigo,
 * as inferidas na leitura e os termos do vocabulário achados nelas. Nas demais páginas, os termos do vocabulário achados
 * no título e nos subtítulos. Os dados vêm do índice de termos, no navegador; sem ele, a seção não aparece.
 */
function Palavras({itens, vazio}: {itens: string[]; vazio: string}) {
  if (!itens.length) return <span className={styles.vazio}>{vazio}</span>;
  return <>{itens.map((k) => <span key={k} className={styles.palavra}>{k}</span>)}</>;
}

function Vocabulario({casamentos, termos}: {casamentos: Casamento[]; termos: Map<string, Termo>}) {
  if (!casamentos.length) return <span className={styles.vazio}>nenhum termo casou</span>;
  return (
    <>
      {casamentos.map((c) => {
        const termo = termos.get(c.id);
        return termo ? <ChipTermo key={c.id} termo={termo} casamento={c} /> : null;
      })}
    </>
  );
}

export default function TermosDoDocumento({fonte}: {fonte: string}): ReactNode {
  const {dados} = useIndiceTermos();
  if (!dados) return null;
  // `metadata.source` chega como "@site/../05-pesquisa/...": o índice usa o caminho relativo à raiz da documentação.
  const caminho = fonte.replace(/^@site\/\.\.\//, '');
  const estudo = Object.values(dados.estudos).find((e) => e.nota === caminho);
  const pagina = dados.documentos[caminho];
  if (!estudo && !pagina) return null;
  const termos = new Map(dados.termos.map((t) => [t.id, t]));
  const casamentos = (estudo ?? pagina).vocabulario;
  const nota = (
    <p className={styles.nota}>
      Borda tracejada: termo candidato, proposto por modelo local e ainda sem aprovação; passe o cursor para ver por que casou.{' '}
      <Link to="/termos">Todos os termos</Link>
    </p>
  );

  if (!estudo) {
    return (
      <details className={styles.caixa}>
        <summary>Termos do vocabulário no título e nos subtítulos ({casamentos.length})</summary>
        <div className={styles.corpo}>
          <Vocabulario casamentos={casamentos} termos={termos} />
          {nota}
        </div>
      </details>
    );
  }
  return (
    <aside className={styles.caixa} aria-label="Palavras-chave do estudo">
      <dl className={styles.grade}>
        <dt>Do artigo</dt>
        <dd><Palavras itens={estudo.oficiais} vazio="nenhuma registrada" /></dd>
        <dt>Inferidas na leitura</dt>
        <dd><Palavras itens={estudo.inferidas} vazio="nenhuma registrada" /></dd>
        <dt>Vocabulário</dt>
        <dd><Vocabulario casamentos={casamentos} termos={termos} /></dd>
      </dl>
      {nota}
    </aside>
  );
}
