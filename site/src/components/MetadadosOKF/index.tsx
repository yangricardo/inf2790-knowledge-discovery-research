import React, {type ReactNode} from 'react';
import Link from '@docusaurus/Link';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import styles from './styles.module.css';

/**
 * Cabeçalho do documento no site: mostra o front matter misto (Open Knowledge Format v0.3 e campos do projeto) que, sem isto, o Docusaurus
 * esconde. O front matter continua sendo escrito por `_rotinas/gerar_cabecalhos.py`; aqui só se exibe: tipo, status, datas, primeiro commit,
 * autores, fontes (URLs e documentos do site, com link) e, em "Todos os campos", cada chave do cabeçalho.
 */
/** Campos do cabeçalho que o componente mostra; os demais aparecem na tabela "Todos os campos". */
export interface Cabecalho {
  type?: string;
  status?: string;
  trilha?: string;
  onda?: string | number;
  atualizado?: string;
  responsavel?: string;
  generated?: {by?: string};
  sources?: unknown;
  'x-kdr-criado'?: string;
  'x-kdr-primeiro-commit'?: string;
  'x-kdr-autores'?: string | string[];
  'commit-codigo'?: string;
  'commit-wiki'?: string;
  [chave: string]: unknown;
}

interface Fonte {
  rotulo: string;
  url: string | null;
  externo?: boolean;
}

const ROTULOS: Record<string, string> = {
  titulo: 'Título (projeto)', trilha: 'Trilha', onda: 'Onda', status: 'Status', 'commit-codigo': 'Commit do código', 'commit-wiki': 'Commit da wiki',
  atualizado: 'Atualizado', responsavel: 'Responsável', type: 'Tipo (OKF)', title: 'Título (OKF)', description: 'Descrição', tags: 'Tags', sources: 'Fontes',
  generated: 'Gerado por', 'x-kdr-criado': 'Criado em', 'x-kdr-primeiro-commit': 'Primeiro commit', 'x-kdr-autores': 'Autores',
};
const PRINCIPAIS = new Set(['type', 'status', 'trilha', 'onda', 'x-kdr-criado', 'atualizado', 'x-kdr-primeiro-commit', 'x-kdr-autores',
  'commit-codigo', 'commit-wiki', 'responsavel', 'sources', 'title', 'description', 'tags', 'titulo', 'sidebar_label']);

function normalizar(caminho: string): string[] {
  const partes: string[] = [];
  for (const p of caminho.split('/')) {
    if (p === '..') partes.pop();
    else if (p && p !== '.') partes.push(p);
  }
  return partes;
}

/** Fonte -> {rotulo, url, externo}; caminho relativo de outro .md vira rota do site; o resto (PDF, código, JSON) fica só como texto. */
function resolverFonte(fonte: unknown, idDoc: string): Fonte | null {
  const bruto = typeof fonte === 'string' ? fonte : (fonte as {resource?: string} | null)?.resource;
  if (!bruto) return null;
  if (/^https?:\/\//.test(bruto)) {
    return {rotulo: bruto.replace(/^https?:\/\//, '').slice(0, 70), url: bruto, externo: true};
  }
  const base = idDoc.split('/').slice(0, -1);
  const alvo = normalizar([...base, ...bruto.split('#')[0].split('/')].join('/'));
  const rel = alvo.join('/');
  if (rel.endsWith('.md')) {
    const rota = rel.endsWith('/README.md') ? '/' + alvo.slice(0, -1).join('/') + '/' : '/' + rel.slice(0, -3);
    return {rotulo: bruto, url: rota, externo: false};
  }
  return {rotulo: bruto, url: null, externo: false};
}

function Selo({children, classe}: {children: ReactNode; classe?: string}) {
  return <span className={`${styles.selo} ${classe || ''}`}>{children}</span>;
}

/** O YAML lê `2026-11-28` como data, e ela chega como `2026-11-28T00:00:00.000Z`: volta a aparecer como no arquivo. */
function valorTexto(v: unknown): string {
  if (v instanceof Date) return valorTexto(v.toISOString());
  if (Array.isArray(v)) return v.map((x) => (typeof x === 'object' ? JSON.stringify(x) : String(x))).join(', ');
  if (v && typeof v === 'object') return JSON.stringify(v);
  return String(v).replace(/^(\d{4}-\d{2}-\d{2})T00:00:00(\.000)?Z$/, '$1');
}

export default function MetadadosOKF({frontMatter, idDoc}: {frontMatter?: Cabecalho; idDoc: string}) {
  const {siteConfig} = useDocusaurusContext();
  const repos = (siteConfig.customFields?.repositorios ?? {}) as {docs?: string; pipeline?: string};
  const fm: Cabecalho = frontMatter ?? {};
  const temOKF = fm.type || fm.sources || fm['x-kdr-criado'] || fm['x-kdr-primeiro-commit'];
  if (!temOKF && !fm.status && !fm.trilha) return null;
  const fontes = (Array.isArray(fm.sources) ? fm.sources : []).map((s) => resolverFonte(s, idDoc)).filter((f) => f !== null);
  const autores = Array.isArray(fm['x-kdr-autores']) ? fm['x-kdr-autores'].join(', ') : fm['x-kdr-autores'];
  const commitDocs = fm['x-kdr-primeiro-commit'];
  const commitCodigo = fm['commit-codigo'];
  const outros = Object.keys(fm).filter((k) => !PRINCIPAIS.has(k));
  const todos = Object.keys(fm).filter((k) => k !== 'sidebar_label');
  const status = fm.status ? String(fm.status) : null;

  return (
    <aside className={styles.caixa} aria-label="Metadados do documento">
      <div className={styles.topo}>
        {fm.type && <span className={styles.tipo} title="Campo `type` do Open Knowledge Format">{fm.type}</span>}
        {status && <Selo classe={styles[`st_${status.replace(/[^a-z]/gi, '')}`]}>{status}</Selo>}
        {fm.trilha && <Selo>trilha {fm.trilha}</Selo>}
        {fm.onda !== undefined && <Selo>onda {String(fm.onda)}</Selo>}
        {fm.generated && fm.generated.by && <Selo classe={styles.gerado}>gerado por {fm.generated.by}</Selo>}
        <span className={styles.okf}>cabeçalho OKF v0.3</span>
      </div>
      <dl className={styles.grade}>
        {fm['x-kdr-criado'] && (<><dt>Criado em</dt><dd>{valorTexto(fm['x-kdr-criado'])}</dd></>)}
        {fm.atualizado && (<><dt>Atualizado</dt><dd>{valorTexto(fm.atualizado)}</dd></>)}
        {commitDocs && (<><dt>Primeiro commit</dt><dd>{repos.docs ? <a href={`${repos.docs}/commit/${commitDocs}`} target="_blank" rel="noreferrer"><code>{String(commitDocs)}</code></a> : <code>{String(commitDocs)}</code>}</dd></>)}
        {autores && (<><dt>Autores</dt><dd>{autores}</dd></>)}
        {commitCodigo && (<><dt>Código fixado</dt><dd>{repos.pipeline ? <a href={`${repos.pipeline}/commit/${commitCodigo}`} target="_blank" rel="noreferrer"><code>{String(commitCodigo)}</code></a> : <code>{String(commitCodigo)}</code>}</dd></>)}
        {fm['commit-wiki'] && (<><dt>Wiki fixada</dt><dd><code>{String(fm['commit-wiki'])}</code></dd></>)}
        {fm.responsavel && (<><dt>Responsável</dt><dd>{fm.responsavel}</dd></>)}
      </dl>
      {fontes.length > 0 && (
        <div className={styles.fontes}>
          <strong>Fontes:</strong>
          <ul>
            {fontes.map((f, i) => (
              <li key={i}>
                {f.url ? (f.externo ? <a href={f.url} target="_blank" rel="noreferrer">{f.rotulo}</a> : <Link to={f.url}>{f.rotulo}</Link>) : <code>{f.rotulo}</code>}
              </li>
            ))}
          </ul>
        </div>
      )}
      <details className={styles.todos}>
        <summary>Todos os campos do cabeçalho ({todos.length})</summary>
        <table>
          <tbody>
            {todos.map((k) => (
              <tr key={k}>
                <th scope="row" title={k}>{ROTULOS[k] || k}</th>
                <td>{k === 'description' ? valorTexto(fm[k]) : <code>{valorTexto(fm[k]).slice(0, 400)}</code>}</td>
              </tr>
            ))}
          </tbody>
        </table>
        {outros.length > 0 && <p className={styles.nota}>Campos do projeto fora do padrão OKF: {outros.join(', ')}.</p>}
      </details>
    </aside>
  );
}
