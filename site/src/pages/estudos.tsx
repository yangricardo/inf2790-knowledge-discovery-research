import React, {useEffect, useMemo, useState} from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import useBaseUrl from '@docusaurus/useBaseUrl';
import styles from './estudos.module.css';
import type {Estudo, Indice} from '../tipos/indices';

type Linha = Estudo & {stem: string};
type Coluna = 'pontos' | 'ano' | 'citacoes' | 'estudo' | 'revisao';

/**
 * Página complementar do Docusaurus: navega pelo índice dos estudos de referência (`indice.json`, gerado por
 * `_rotinas/indexar_estudos.py` e copiado para `static/estudos/` por `scripts/copiar-indices.mjs` antes de cada build).
 * Sem dependência nova: só React. Filtra por texto, palavra-chave, lacuna, oportunidade, estado da ficha e **revisão humana**; ordena por
 * pontuação, ano, citações ou revisão. A pontuação é provisória e a fórmula está em `pontuacao_pesos` do próprio JSON.
 *
 * Revisão humana: `anotacao.revisao_humana` do índice. Fica `false` até o autor reler a ficha e a anotação do estudo e rodar
 * `python3 -I _rotinas/indexar_estudos.py --revisar STEM`; uma anotação nova volta a `false`. O filtro vai para o endereço
 * (`/estudos?revisao=pendente` ou `?revisao=revisada`), então a lista de releitura pode ser guardada e compartilhada.
 */
const revisada = (e: Estudo) => Boolean(e.anotacao && e.anotacao.revisao_humana);
const COLUNAS: Record<Coluna, (e: Linha) => number | string> = {
  pontos: (e) => e.pontuacao.total,
  ano: (e) => e.ano || 0,
  citacoes: (e) => e.citado_em.latex.length,
  estudo: (e) => e.stem,
  revisao: (e) => (revisada(e) ? 1 : 0),
};
const REVISOES = ['pendente', 'revisada'];

function urlDaNota(caminho: string | null) {
  return caminho ? '/' + caminho.replace(/\.md$/, '') : null;
}

export default function Estudos() {
  const urlIndice = useBaseUrl('/estudos/indice.json');
  const [dados, setDados] = useState<Indice | null>(null);
  const [erro, setErro] = useState<string | null>(null);
  const [texto, setTexto] = useState('');
  const [palavra, setPalavra] = useState('');
  const [lacuna, setLacuna] = useState('');
  const [oportunidade, setOportunidade] = useState('');
  const [soFicha, setSoFicha] = useState(false);
  const [soAnotados, setSoAnotados] = useState(false);
  const [revisao, setRevisao] = useState('');
  const [ordem, setOrdem] = useState<{col: Coluna; dir: number}>({col: 'pontos', dir: -1});

  // O filtro de revisão lê e grava `?revisao=` no endereço (só no navegador: o build estático não tem `window`).
  useEffect(() => {
    const valor = new URLSearchParams(window.location.search).get('revisao');
    if (valor && REVISOES.includes(valor)) setRevisao(valor);
  }, []);
  const trocarRevisao = (valor: string) => {
    setRevisao(valor);
    const url = new URL(window.location.href);
    if (valor) url.searchParams.set('revisao', valor);
    else url.searchParams.delete('revisao');
    window.history.replaceState(null, '', url);
  };

  useEffect(() => {
    fetch(urlIndice)
      .then((r) => (r.ok ? (r.json() as Promise<Indice>) : Promise.reject(new Error(`HTTP ${r.status}`))))
      .then(setDados)
      .catch((e) => setErro(String(e)));
  }, [urlIndice]);

  const estudos = useMemo<Linha[]>(
    () => (dados ? Object.entries(dados.estudos).map(([stem, e]) => ({stem, ...e})) : []),
    [dados],
  );

  const visiveis = useMemo(() => {
    const t = texto.trim().toLowerCase();
    const lista = estudos.filter((e) => {
      const kws = [...e.palavras_chave.oficiais, ...e.palavras_chave.inferidas];
      if (t && !`${e.stem} ${e.titulo} ${e.autores} ${kws.join(' ')} ${e.contribuicao}`.toLowerCase().includes(t)) return false;
      if (palavra && !kws.map((k) => k.toLowerCase()).includes(palavra)) return false;
      if (lacuna && !(e.ancora_de.includes(lacuna) || e.lacunas.some((x) => x.id === lacuna))) return false;
      if (oportunidade && !e.oportunidades.some((id) => dados?.oportunidades[id]?.escopo === oportunidade)) return false;
      if (soFicha && !e.estado.tem_ficha) return false;
      if (soAnotados && !e.estado.tem_contribuicao) return false;
      if (revisao === 'pendente' && revisada(e)) return false;
      if (revisao === 'revisada' && !revisada(e)) return false;
      return true;
    });
    const f = COLUNAS[ordem.col];
    return lista.sort((a, b) => (f(a) > f(b) ? 1 : f(a) < f(b) ? -1 : a.stem.localeCompare(b.stem)) * ordem.dir);
  }, [estudos, texto, palavra, lacuna, oportunidade, soFicha, soAnotados, revisao, ordem, dados]);

  const ordenarPor = (col: Coluna) => setOrdem((o) => ({col, dir: o.col === col ? -o.dir : col === 'estudo' ? 1 : -1}));
  const seta = (col: Coluna) => (ordem.col === col ? (ordem.dir > 0 ? ' ▲' : ' ▼') : '');

  return (
    <Layout title="Estudos" description="Navegação pelo índice dos estudos de referência: pontuação, lacunas, oportunidades e palavras-chave">
      <main className={`container margin-vert--lg ${styles.pagina}`}>
        <h1>Estudos de referência</h1>
        <p>
          Índice gerado de <code>referencias-md/indice.json</code>. Cada estudo leva à sua <strong>ficha de leitura</strong>; a pontuação é provisória e
          a fórmula está no <Link to="/05-pesquisa/mapa-de-estudos">mapa dos estudos</Link>. Itens fora do escopo:{' '}
          <Link to="/05-pesquisa/lacunas-fora-do-escopo">lacunas e oportunidades fora do escopo</Link>.
        </p>
        {erro && <div className="alert alert--danger">Não consegui carregar o índice ({erro}). Rode <code>npm run copiar-indices</code>.</div>}
        {!dados && !erro && <p>Carregando o índice…</p>}
        {dados && (
          <>
            <div className={styles.resumo}>
              <span><b>{estudos.length}</b> estudos</span>
              <span><b>{estudos.filter((e) => e.estado.tem_ficha).length}</b> com ficha ou nota</span>
              <span><b>{estudos.filter((e) => e.estado.tem_contribuicao).length}</b> anotados</span>
              <span title="o autor releu a ficha e a anotação"><b>{estudos.filter(revisada).length}</b> com revisão humana</span>
              <span><b>{estudos.filter((e) => !revisada(e)).length}</b> a reler</span>
              <span><b>{Object.keys(dados.lacunas).length}</b> lacunas</span>
              <span><b>{Object.keys(dados.oportunidades).length}</b> oportunidades</span>
              <span><b>{visiveis.length}</b> na lista</span>
            </div>
            <div className={styles.filtros}>
              <input type="search" placeholder="Buscar por título, autor, palavra-chave ou contribuição" value={texto} onChange={(e) => setTexto(e.target.value)} />
              <select value={lacuna} onChange={(e) => setLacuna(e.target.value)} aria-label="Lacuna">
                <option value="">Todas as lacunas</option>
                {Object.entries(dados.lacunas).map(([id, l]) => (
                  <option key={id} value={id}>{id}: {l.titulo.slice(0, 70)}</option>
                ))}
              </select>
              <select value={oportunidade} onChange={(e) => setOportunidade(e.target.value)} aria-label="Oportunidade">
                <option value="">Qualquer oportunidade</option>
                <option value="dentro">Oportunidade dentro do escopo</option>
                <option value="fora">Oportunidade fora do escopo</option>
              </select>
              <select value={revisao} onChange={(e) => trocarRevisao(e.target.value)} aria-label="Revisão humana">
                <option value="">Revisão humana: todas</option>
                <option value="pendente">Revisão humana: pendente (a reler)</option>
                <option value="revisada">Revisão humana: feita pelo autor</option>
              </select>
              <label><input type="checkbox" checked={soFicha} onChange={(e) => setSoFicha(e.target.checked)} /> com ficha</label>
              <label><input type="checkbox" checked={soAnotados} onChange={(e) => setSoAnotados(e.target.checked)} /> anotados</label>
              {(palavra || texto || lacuna || oportunidade || soFicha || soAnotados || revisao) && (
                <button className="button button--sm button--secondary" onClick={() => { setTexto(''); setPalavra(''); setLacuna(''); setOportunidade(''); setSoFicha(false); setSoAnotados(false); trocarRevisao(''); }}>Limpar</button>
              )}
            </div>
            {palavra && <p>Palavra-chave: <span className={styles.chipAtivo}>{palavra}</span></p>}
            <div className={styles.tabela}>
              <table>
                <thead>
                  <tr>
                    <th onClick={() => ordenarPor('estudo')}>Estudo{seta('estudo')}</th>
                    <th onClick={() => ordenarPor('ano')}>Ano{seta('ano')}</th>
                    <th onClick={() => ordenarPor('pontos')}>Pontos{seta('pontos')}</th>
                    <th onClick={() => ordenarPor('citacoes')}>Citações LaTeX{seta('citacoes')}</th>
                    <th onClick={() => ordenarPor('revisao')} title="o autor releu a ficha e a anotação">Revisão{seta('revisao')}</th>
                    <th>Lacunas</th>
                    <th>Oportunidades</th>
                    <th>Palavras-chave</th>
                    <th>Fonte</th>
                  </tr>
                </thead>
                <tbody>
                  {visiveis.map((e) => {
                    const nota = urlDaNota(e.ficha || e.nota_alternativa);
                    const kws = [...e.palavras_chave.oficiais, ...e.palavras_chave.inferidas];
                    return (
                      <tr key={e.stem}>
                        <td>
                          {nota ? <Link to={nota}>{e.titulo}</Link> : e.titulo}
                          <div className={styles.fino}>{e.stem}{nota ? '' : ' (sem ficha)'}</div>
                          {e.contribuicao && <div className={styles.contrib}>{e.contribuicao}</div>}
                        </td>
                        <td>{e.ano || '—'}</td>
                        <td title={JSON.stringify(e.pontuacao.componentes)}>{e.pontuacao.total}</td>
                        <td>{e.citado_em.latex.length}</td>
                        <td>
                          {revisada(e) ? (
                            <span className={`${styles.badge} ${styles.revisada}`} title={`relida pelo autor${e.anotacao?.revisado_em ? ' em ' + e.anotacao.revisado_em : ''}`}>revisada</span>
                          ) : (
                            <span className={`${styles.badge} ${styles.pendente}`} title={`anotação de ${e.anotacao ? e.anotacao.anotado_por || 'origem não registrada' : 'ninguém'}, sem releitura do autor`}>a reler</span>
                          )}
                        </td>
                        <td>
                          {e.ancora_de.map((id) => <span key={'a' + id} className={styles.badge} title="âncora da lacuna">{id}</span>)}
                          {e.lacunas.map((x) => <span key={x.id} className={`${styles.badge} ${styles[x.relacao]}`} title={x.evidencia}>{x.id} {x.relacao}</span>)}
                        </td>
                        <td>{e.oportunidades.map((id) => <span key={id} className={`${styles.badge} ${styles[dados.oportunidades[id]?.escopo ?? '']}`} title={dados.oportunidades[id]?.titulo}>{id}</span>)}</td>
                        <td>
                          {kws.slice(0, 6).map((k) => (
                            <button key={k} className={styles.chip} onClick={() => setPalavra(k.toLowerCase())}>{k}</button>
                          ))}
                        </td>
                        <td>{e.fonte.url_pdf ? <a href={e.fonte.url_pdf} target="_blank" rel="noreferrer">original</a> : '—'}</td>
                      </tr>
                    );
                  })}
                </tbody>
              </table>
            </div>
          </>
        )}
      </main>
    </Layout>
  );
}
