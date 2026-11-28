import React, {useEffect, useMemo, useState} from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import useBaseUrl from '@docusaurus/useBaseUrl';
import styles from './estudos.module.css';
import type {Recurso, Recursos} from '../tipos/indices';

/**
 * Índice filtrável dos recursos de IA da pesquisa. Lê `recursos.json` (fonte única, em `05-pesquisa/recursos-de-ia/`),
 * copiado para `static/ia/` por `scripts/copiar-indices.mjs` antes de cada build. Cruza recurso e momento nos dois sentidos:
 * clicar num recurso mostra os momentos em que ele aparece; o filtro vai para o endereço (`/recursos-ia?recurso=graphify`).
 * Só vira link o caminho que é página do site (Markdown das pastas publicadas); o resto aparece como caminho no repositório.
 */
const PUBLICADOS = /^(0[1-5]-[^/]+\/|_progresso\/|_rotinas\/|atas\/|[^/]+\.md$)/;
const TIPOS: Record<string, string> = {skill: 'Skill', rotina: 'Rotina', ferramenta: 'Ferramenta', modelo: 'Modelo', conector: 'Conector', habito: 'Hábito'};
const SIGNIFICADO: Record<string, string> = {V: 'dá para conferir no repositório', D: 'só há registro fora do repositório', NV: 'não verificado', I: 'inferido'};

function pagina(caminho: string | null) {
  if (!caminho || !caminho.endsWith('.md') || !PUBLICADOS.test(caminho)) return null;
  return '/' + caminho.replace(/(^|\/)README\.md$/, '$1').replace(/\.md$/, '');
}

function Onde({caminho}: {caminho: string | null}) {
  if (!caminho) return <span className={styles.fino}>fora do repositório</span>;
  const rota = pagina(caminho);
  const nome = caminho.split('/').pop();
  return rota ? <Link to={rota}>{nome}</Link> : <code title="caminho no repositório dos documentos">{caminho}</code>;
}

function Etiqueta({e}: {e: string}) {
  return <span className={`${styles.badge} ${e === 'V' ? styles.revisada : styles.pendente}`} title={SIGNIFICADO[e]}>{e}</span>;
}

export default function RecursosIA() {
  const url = useBaseUrl('/ia/recursos.json');
  const [dados, setDados] = useState<Recursos | null>(null);
  const [erro, setErro] = useState<string | null>(null);
  const [texto, setTexto] = useState('');
  const [tipo, setTipo] = useState('');
  const [etapa, setEtapa] = useState('');
  const [etiqueta, setEtiqueta] = useState('');
  const [categoria, setCategoria] = useState('');
  const [recurso, setRecurso] = useState('');

  useEffect(() => {
    const valor = new URLSearchParams(window.location.search).get('recurso');
    if (valor) setRecurso(valor);
  }, []);
  const escolher = (id: string) => {
    setRecurso(id);
    const u = new URL(window.location.href);
    if (id) u.searchParams.set('recurso', id);
    else u.searchParams.delete('recurso');
    window.history.replaceState(null, '', u);
  };

  useEffect(() => {
    fetch(url)
      .then((r) => (r.ok ? (r.json() as Promise<Recursos>) : Promise.reject(new Error(`HTTP ${r.status}`))))
      .then(setDados)
      .catch((e) => setErro(String(e)));
  }, [url]);

  const porId = useMemo<Record<string, Recurso>>(() => Object.fromEntries((dados?.recursos || []).map((r) => [r.id, r])), [dados]);
  const etapas = useMemo<Record<string, string>>(() => Object.fromEntries((dados?.etapas || []).map((e) => [e.id, e.nome])), [dados]);
  const t = texto.trim().toLowerCase();

  const recursos = (dados?.recursos || []).filter((r) => {
    if (recurso && r.id !== recurso) return false;
    if (tipo && r.tipo !== tipo) return false;
    if (etapa && r.etapa !== etapa) return false;
    if (etiqueta && r.etiqueta !== etiqueta) return false;
    return !t || `${r.nome} ${r.para} ${r.evidencia} ${r.onde || ''}`.toLowerCase().includes(t);
  });
  const momentos = (dados?.momentos || [])
    .filter((m) => {
      if (recurso && !m.recursos.includes(recurso)) return false;
      if (categoria && m.categoria !== categoria) return false;
      if (etiqueta && m.etiqueta !== etiqueta) return false;
      return !t || `${m.titulo} ${m.categoria} ${m.recursos.map((i) => porId[i]?.nome).join(' ')}`.toLowerCase().includes(t);
    })
    .sort((a, b) => a.data.localeCompare(b.data));
  const categorias = [...new Set((dados?.momentos || []).map((m) => m.categoria))].sort();
  const vezes = (id: string) => (dados?.momentos || []).filter((m) => m.recursos.includes(id)).length;
  const filtrado = texto || tipo || etapa || etiqueta || categoria || recurso;

  return (
    <Layout title="Recursos de IA" description="Índice filtrável dos recursos de inteligência artificial usados na pesquisa e dos momentos de uso">
      <main className={`container margin-vert--lg ${styles.pagina}`}>
        <h1>Recursos de IA</h1>
        <p>
          Skills, rotinas, ferramentas, modelos, conectores e hábitos da pesquisa, cruzados com os momentos em que foram usados. O texto que explica
          a área está na <Link to="/05-pesquisa/recursos-de-ia/">visão geral</Link>, e os <Link to="/05-pesquisa/recursos-de-ia/momentos">momentos</Link>{' '}
          incluem a situação do PRISMA e as lacunas de registro.
        </p>
        {erro && <div className="alert alert--danger">Não consegui carregar o índice ({erro}). Rode <code>npm run copiar-indices</code>.</div>}
        {!dados && !erro && <p>Carregando o índice…</p>}
        {dados && (
          <>
            <div className={styles.resumo}>
              <span><b>{dados.recursos.length}</b> recursos</span>
              <span><b>{dados.momentos.length}</b> momentos</span>
              <span>recursos na lista: <b>{recursos.length}</b></span>
              <span>momentos na lista: <b>{momentos.length}</b></span>
              <span>índice de {dados.atualizado}</span>
            </div>
            <div className={styles.filtros}>
              <input type="search" placeholder="Buscar por nome, finalidade, evidência ou acontecimento" value={texto} onChange={(e) => setTexto(e.target.value)} />
              <select value={recurso} onChange={(e) => escolher(e.target.value)} aria-label="Recurso">
                <option value="">Todos os recursos</option>
                {dados.recursos.map((r) => <option key={r.id} value={r.id}>{r.nome}</option>)}
              </select>
              <select value={tipo} onChange={(e) => setTipo(e.target.value)} aria-label="Tipo">
                <option value="">Todos os tipos</option>
                {Object.entries(TIPOS).map(([id, nome]) => <option key={id} value={id}>{nome}</option>)}
              </select>
              <select value={etapa} onChange={(e) => setEtapa(e.target.value)} aria-label="Etapa">
                <option value="">Todas as etapas</option>
                {dados.etapas.map((e) => <option key={e.id} value={e.id}>{e.nome}</option>)}
              </select>
              <select value={categoria} onChange={(e) => setCategoria(e.target.value)} aria-label="Categoria do momento">
                <option value="">Todos os momentos</option>
                {categorias.map((c) => <option key={c} value={c}>{c}</option>)}
              </select>
              <select value={etiqueta} onChange={(e) => setEtiqueta(e.target.value)} aria-label="Evidência">
                <option value="">Qualquer evidência</option>
                <option value="V">V: dá para conferir no repositório</option>
                <option value="D">D: só fora do repositório</option>
              </select>
              {filtrado && (
                <button className="button button--sm button--secondary" onClick={() => { setTexto(''); setTipo(''); setEtapa(''); setEtiqueta(''); setCategoria(''); escolher(''); }}>Limpar</button>
              )}
            </div>

            <h2>Recursos</h2>
            <div className={styles.tabela}>
              <table>
                <thead>
                  <tr><th>Recurso</th><th>Tipo</th><th>Etapa</th><th>Para que serve</th><th>Onde está</th><th>Quem aciona</th><th>Evidência</th><th>Momentos</th></tr>
                </thead>
                <tbody>
                  {recursos.map((r) => (
                    <tr key={r.id}>
                      <td><strong>{r.nome}</strong></td>
                      <td>{TIPOS[r.tipo]}</td>
                      <td>{etapas[r.etapa]}</td>
                      <td>{r.para}</td>
                      <td><Onde caminho={r.onde} /></td>
                      <td>{r.aciona}</td>
                      <td><Etiqueta e={r.etiqueta} />{r.evidencia}</td>
                      <td>{vezes(r.id) ? <button className={styles.chip} onClick={() => escolher(r.id)}>{vezes(r.id)} momento(s)</button> : '—'}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>

            <h2>Momentos</h2>
            <div className={styles.tabela}>
              <table>
                <thead>
                  <tr><th>Data</th><th>Categoria</th><th>O que aconteceu</th><th>Recursos</th><th>Registro</th></tr>
                </thead>
                <tbody>
                  {momentos.map((m) => (
                    <tr key={m.data + m.titulo}>
                      <td style={{whiteSpace: 'nowrap'}}>{m.data}</td>
                      <td>{m.categoria}</td>
                      <td>{m.titulo}</td>
                      <td>{m.recursos.length ? m.recursos.map((i) => <button key={i} className={styles.chip} onClick={() => escolher(i)}>{porId[i]?.nome || i}</button>) : '—'}</td>
                      <td><Etiqueta e={m.etiqueta} /><Onde caminho={m.onde} /></td>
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
