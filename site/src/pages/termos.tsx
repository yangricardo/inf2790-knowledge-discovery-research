import React, {useMemo, useState} from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import {useHistory, useLocation} from '@docusaurus/router';
import ChipTermo from '../components/ChipTermo';
import RelacoesDoTermo from '../components/RelacoesDoTermo';
import {rotaDaPagina, useIndiceTermos} from '../dados/indiceTermos';
import styles from './estudos.module.css';
import proprio from './termos.module.css';
import type {IndiceTermos, Termo} from '../../esquema-termos.mts';

/**
 * Lista o vocabulário e o que cada termo alcança: estudos (pelas palavras-chave) e páginas (pelo título e subtítulos).
 * O termo aberto fica no endereço (`/termos?termo=<id>`). Mostra por que cada item casou, para o autor achar as formas
 * que trazem ruído antes de aprovar ou recusar em `05-pesquisa/vocabulario/vocabulario.toml`.
 */
type Linha = Termo & {estudos: number; paginas: number};

const normalizar = (s: string) => s.normalize('NFKD').replace(/[\u0300-\u036f]/g, '').toLowerCase();

function Detalhe({dados, termo, fechar}: {dados: IndiceTermos; termo: Termo; fechar: () => void}) {
  const entrada = dados.por_termo[termo.id] ?? {estudos: [], documentos: []};
  const estudos = entrada.estudos.map((stem) => ({chave: stem, ...dados.estudos[stem], caminho: dados.estudos[stem].nota}));
  const paginas = entrada.documentos.map((caminho) => ({chave: caminho, ...dados.documentos[caminho], caminho}));
  const formas = new Map<string, number>();
  for (const item of [...estudos, ...paginas]) {
    const casamento = item.vocabulario.find((c) => c.id === termo.id);
    if (casamento) formas.set(casamento.forma, (formas.get(casamento.forma) ?? 0) + 1);
  }
  const lista = (titulo: string, itens: typeof paginas | typeof estudos) => (
    <div>
      <h3>{titulo} ({itens.length})</h3>
      {itens.length === 0 && <p className={styles.fino}>nenhum item casou</p>}
      <ul>
        {itens.map((item) => (
          <li key={item.chave}>
            {item.caminho ? <Link to={rotaDaPagina(item.caminho)}>{item.titulo}</Link> : item.titulo}
            <div className={styles.fino}>relacionado a “{item.vocabulario.find((c) => c.id === termo.id)?.trecho}”</div>
          </li>
        ))}
      </ul>
    </div>
  );
  return (
    <section className={proprio.detalhe} aria-label={`Termo ${termo.pt}`}>
      <div className={proprio.topo}>
        <h2>{termo.pt}</h2>
        <button type="button" className="button button--sm button--secondary" onClick={fechar}>Fechar</button>
      </div>
      <p>
        Em inglês: <strong>{termo.en}</strong>. Grupo: {termo.grupo}. Estado: <strong>{termo.estado}</strong>
        {termo.estado === 'candidato' && ' (sem aprovação)'}.
        {termo.glossario && <> No <Link to="/01-visao-geral/glossario">glossário</Link> como “{termo.glossario}”.</>}
      </p>
      <p>Sinônimos: {termo.sinonimos.length ? termo.sinonimos.join('; ') : 'nenhum'}.</p>
      <RelacoesDoTermo dados={dados} id={termo.id} />
      {formas.size > 0 && (
        <p>
          Formas que casaram:{' '}
          {[...formas].sort((a, b) => b[1] - a[1]).map(([forma, n]) => <span key={forma} className={styles.badge}>{forma} · {n}</span>)}
        </p>
      )}
      <p className={proprio.acoes}>
        <Link className="button button--sm button--primary" to={`/grafo?termo=${termo.id}`}>Ver no grafo</Link>
        {estudos.length > 0 && <Link className="button button--sm button--secondary" to={`/estudos?termo=${termo.id}`}>Filtrar a tabela de estudos</Link>}
      </p>
      <div className={proprio.colunas}>
        {lista('Estudos', estudos)}
        {lista('Páginas', paginas)}
      </div>
    </section>
  );
}

export default function Termos() {
  const {dados, erro} = useIndiceTermos();
  const local = useLocation();
  const historico = useHistory();
  const [texto, setTexto] = useState('');
  const [grupo, setGrupo] = useState('');
  const [estado, setEstado] = useState('');
  const [soLigados, setSoLigados] = useState(true);
  const [alfabetica, setAlfabetica] = useState(false);
  const escolhido = new URLSearchParams(local.search).get('termo') ?? '';
  const abrir = (id: string) => {
    historico.replace({...local, search: id ? `?termo=${id}` : ''});
    if (id) window.scrollTo({top: 0});
  };

  const linhas = useMemo<Linha[]>(
    () => (dados?.termos ?? []).map((t) => ({...t, estudos: dados?.por_termo[t.id]?.estudos.length ?? 0, paginas: dados?.por_termo[t.id]?.documentos.length ?? 0})),
    [dados],
  );
  const busca = normalizar(texto.trim());
  const visiveis = linhas
    .filter((t) => {
      if (grupo && t.grupo !== grupo) return false;
      if (estado && t.estado !== estado) return false;
      if (soLigados && t.estudos + t.paginas === 0) return false;
      return !busca || normalizar(`${t.id} ${t.pt} ${t.en} ${t.sinonimos.join(' ')}`).includes(busca);
    })
    .sort((a, b) => (alfabetica ? 0 : b.estudos + b.paginas - (a.estudos + a.paginas)) || a.pt.localeCompare(b.pt, 'pt-BR'));
  const termo = dados?.termos.find((t) => t.id === escolhido);
  const grupos = [...new Set(linhas.map((t) => t.grupo))].sort();

  return (
    <Layout title="Termos" description="Vocabulário bilíngue da pesquisa e os estudos e páginas que cada termo alcança">
      <main className={`container margin-vert--lg ${styles.pagina}`}>
        <h1>Termos do vocabulário</h1>
        <p>
          <Link to="/05-pesquisa/vocabulario/">Vocabulário bilíngue</Link> de termos candidatos. A <Link to="/05-pesquisa/experimentos/03-vocabulario-bilingue">hipótese 3</Link>, sobre o acerto, foi encerrada como não validada.
          Um termo candidato foi proposto por um modelo local ou pelo assistente e <strong>não foi aprovado</strong>. Cada ligação é de <strong>assunto relacionado</strong>, não necessariamente o mesmo conceito: numa amostra julgada de 30 casamentos nos estudos, 4 eram o mesmo conceito, 25 um assunto relacionado e 1 outro assunto. Nas páginas a regra não foi testada. Um termo casa
          quando uma forma dele aparece numa palavra-chave de um estudo ou num título ou subtítulo de uma página.
        </p>
        {erro && <div className="alert alert--danger">Não consegui carregar o índice de termos ({erro}). Rode <code>npm run copiar-indices</code>.</div>}
        {!dados && !erro && <p>Carregando o índice…</p>}
        {dados && (
          <>
            {escolhido && !termo && <div className="alert alert--warning">Não há termo “{escolhido}” no índice.</div>}
            {termo && <Detalhe dados={dados} termo={termo} fechar={() => abrir('')} />}
            <div className={styles.resumo}>
              <span><b>{linhas.length}</b> termos</span>
              <span><b>{linhas.filter((t) => t.estado === 'aprovado').length}</b> aprovados</span>
              <span><b>{linhas.filter((t) => t.estudos + t.paginas > 0).length}</b> com algum item</span>
              <span><b>{visiveis.length}</b> na lista</span>
            </div>
            <div className={styles.filtros}>
              <input type="search" placeholder="Buscar por rótulo em português, em inglês ou sinônimo" value={texto} onChange={(e) => setTexto(e.target.value)} />
              <select value={grupo} onChange={(e) => setGrupo(e.target.value)} aria-label="Grupo">
                <option value="">Todos os grupos</option>
                {grupos.map((g) => <option key={g} value={g}>{g}</option>)}
              </select>
              <select value={estado} onChange={(e) => setEstado(e.target.value)} aria-label="Estado">
                <option value="">Candidatos e aprovados</option>
                <option value="candidato">Só candidatos</option>
                <option value="aprovado">Só aprovados</option>
              </select>
              <label><input type="checkbox" checked={soLigados} onChange={(e) => setSoLigados(e.target.checked)} /> só com algum item</label>
              <label><input type="checkbox" checked={alfabetica} onChange={(e) => setAlfabetica(e.target.checked)} /> ordem alfabética</label>
            </div>
            <div className={styles.tabela}>
              <table>
                <thead>
                  <tr><th>Termo</th><th>Em inglês</th><th>Grupo</th><th>Estudos</th><th>Páginas</th></tr>
                </thead>
                <tbody>
                  {visiveis.map((t) => (
                    <tr key={t.id}>
                      <td><ChipTermo termo={t} ativo={t.id === escolhido} aoClicar={() => abrir(t.id)} /></td>
                      <td>{t.en}</td>
                      <td>{t.grupo}</td>
                      <td>{t.estudos}</td>
                      <td>{t.paginas}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </>
        )}
      </main>
    </Layout>
  );
}
