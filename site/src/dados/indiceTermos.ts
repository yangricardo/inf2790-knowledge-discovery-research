import {useEffect, useState} from 'react';
import useBaseUrl from '@docusaurus/useBaseUrl';
import type {IndiceTermos} from '../../esquema-termos.mts';

/**
 * Lê `static/termos/indice-termos.json` no navegador, uma vez por visita: o cabeçalho de cada documento e as páginas
 * /estudos, /termos e /grafo usam o mesmo pedido. O formato é conferido antes do build (`scripts/validar-termos.mts`).
 */
const pedidos = new Map<string, Promise<IndiceTermos>>();

function buscar(url: string): Promise<IndiceTermos> {
  let pedido = pedidos.get(url);
  if (!pedido) {
    pedido = fetch(url).then((r) => (r.ok ? (r.json() as Promise<IndiceTermos>) : Promise.reject(new Error(`HTTP ${r.status}`))));
    pedido.catch(() => pedidos.delete(url)); // um erro não fica guardado: a próxima página tenta de novo
    pedidos.set(url, pedido);
  }
  return pedido;
}

export function useIndiceTermos(): {dados: IndiceTermos | null; erro: string | null} {
  const url = useBaseUrl('/termos/indice-termos.json');
  const [dados, setDados] = useState<IndiceTermos | null>(null);
  const [erro, setErro] = useState<string | null>(null);
  useEffect(() => {
    let ativo = true;
    buscar(url)
      .then((d) => ativo && setDados(d))
      .catch((e) => ativo && setErro(String(e)));
    return () => {
      ativo = false;
    };
  }, [url]);
  return {dados, erro};
}

/** Rota do site de um caminho `.md` relativo à raiz da documentação. */
export function rotaDaPagina(caminho: string): string {
  return '/' + caminho.replace(/(^|\/)README\.md$/, '$1').replace(/\.md$/, '');
}
