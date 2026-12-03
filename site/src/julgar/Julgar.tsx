/**
 * Tela de julgamento das amostras, só em localhost (a rota é criada por plugins/julgamentos-local.mts).
 * Um caso por vez, com o conteúdo original ao lado; cada resposta é gravada no arquivo TOML da amostra pela rotina
 * _rotinas/julgamentos.py. A folha e o caso abertos ficam no endereço (`/julgar?folha=h8&caso=7`).
 */
import React, {type ReactNode, useCallback, useEffect, useRef, useState} from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import {useHistory, useLocation} from '@docusaurus/router';
import useIsBrowser from '@docusaurus/useIsBrowser';
import styles from './julgar.module.css';

// A verificação depois do build procura esta marca: ela não pode existir no site gerado.
const MARCA = 'tela-de-julgamento-somente-local';
const MAQUINA_LOCAL = ['localhost', '127.0.0.1', '[::1]'];
const BASE = '/__julgamentos';

type Resumo = {id: string; titulo: string; arquivo: string; total: number; respondidos: number};
type Estudo = {id: string; titulo: string; ficha: string | null; texto: string | null};
// Obra que o projeto não anotou: só título, resumo guardado e endereços públicos.
type Obra = {titulo: string; resumo: string; enderecos: [string, string][]};
type PaginaComTermo = {pagina: number; mencoes: number; pdf: string | null};
type Caso = {
  n: number;
  pergunta: string;
  campos: [string, string][];
  resposta: string;
  nota: string;
  julgado_em: string;
  estudo: Estudo | null;
  pagina: number | null;
  trecho: string;
  paginas_com_o_termo: PaginaComTermo[];
  realce: string[];
  ocorrencias?: boolean;
  sem_termo?: boolean;
  externa?: Obra;
};
type Folha = Resumo & {
  casos: Caso[];
  valores: string[];
  instrucao: string;
  definicoes: [string, string][];
  pagina_da_hipotese: string;
  rotulo_da_pagina: string;
};
type Pagina = {
  estudo: string;
  pagina: number;
  pdf: string | null;
  texto: string;
  anterior: number | null;
  proxima: number | null;
  linhas: {texto: string; titulo: boolean; referencia: boolean}[];
};
type Ocorrencias = {n: number; expressoes: {expressao: string; estudos: number; primeiros: (Estudo & {mencoes: number; paginas: PaginaComTermo[]})[]}[]};
type Gravado = {n: number; resposta: string; nota: string; julgado_em: string; total: number; respondidos: number};

async function pedir<T>(caminho: string, opcoes?: RequestInit): Promise<T> {
  const r = await fetch(BASE + caminho, opcoes);
  const dados = await r.json().catch(() => ({erro: `resposta ${r.status}`}));
  if (!r.ok || dados.erro) throw new Error(dados.erro ?? `resposta ${r.status}`);
  return dados as T;
}

const mensagem = (erro: unknown) => (erro instanceof Error ? erro.message : String(erro));
// A página 0 é o que vem antes da primeira marca de página do texto extraído.
const rotuloDaPagina = (n: number) => (n ? `p. ${n}` : 'início');
const escapar = (s: string) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

/** Expressão que acha qualquer das formas ("taxonom*" casa o começo da palavra), ignorando a pontuação entre palavras. */
function expressao(formas: string[], inteiras: boolean): RegExp | null {
  const partes = formas
    .map((f) => {
      const palavras = f.match(/[\p{L}\p{N}]+/gu) ?? [];
      if (!palavras.length) return '';
      return palavras.map(escapar).join('[^\\p{L}\\p{N}]+') + (f.endsWith('*') ? '\\p{L}*' : inteiras ? '(?![\\p{L}\\p{N}])' : '');
    })
    .filter(Boolean)
    .sort((a, b) => b.length - a.length);
  return partes.length ? new RegExp(`(?<![\\p{L}\\p{N}])(?:${partes.join('|')})`, 'giu') : null;
}

type Faixa = [number, number];

/** O texto da linha com o trecho copiado (forte) e as formas do termo (leve) marcados. */
function Marcado({texto, trecho, formas}: {texto: string; trecho: Faixa | null; formas: RegExp | null}) {
  const termos: Faixa[] = formas ? [...texto.matchAll(formas)].map((m) => [m.index, m.index + m[0].length]) : [];
  const cortes = [...new Set([0, texto.length, ...(trecho ?? []), ...termos.flat()])].sort((a, b) => a - b);
  return (
    <>
      {cortes.slice(0, -1).map((de, i) => {
        const ate = cortes[i + 1];
        const parte = texto.slice(de, ate);
        if (trecho && de >= trecho[0] && ate <= trecho[1]) return <mark key={de} className={styles.trecho} data-trecho>{parte}</mark>;
        return termos.some(([a, b]) => de >= a && ate <= b) ? <mark key={de} className={styles.termo} data-termo>{parte}</mark> : parte;
      })}
    </>
  );
}

/** Onde o trecho copiado cai em cada linha da página (ele pode atravessar a quebra de linha). */
function faixasDoTrecho(linhas: string[], trecho: string): (Faixa | null)[] {
  const palavras = trecho.match(/[\p{L}\p{N}]+/gu) ?? [];
  const achado = palavras.length ? new RegExp(palavras.map(escapar).join('[^\\p{L}\\p{N}]+'), 'iu').exec(linhas.join('\n')) : null;
  let inicio = 0;
  return linhas.map((linha) => {
    const de = inicio;
    inicio += linha.length + 1;
    if (!achado) return null;
    const a = Math.max(0, achado.index - de);
    const b = Math.min(linha.length, achado.index + achado[0].length - de);
    return a < b ? [a, b] : null;
  });
}

function Links({caso, pagina}: {caso: Caso; pagina: Pagina | null}) {
  const estudo = caso.estudo;
  return (
    <ul className={styles.links}>
      {pagina?.pdf && <li><a href={pagina.pdf} target="_blank" rel="noreferrer">PDF original, página {pagina.pagina}</a></li>}
      {pagina && <li><Link to={pagina.texto} target="_blank">Texto extraído no site</Link></li>}
      {estudo?.ficha && <li><Link to={estudo.ficha} target="_blank">Ficha de leitura</Link></li>}
    </ul>
  );
}

/** O original de uma obra que o projeto não anotou. Só endereço `https` vira ligação. */
function Externa({obra}: {obra: Obra}) {
  return (
    <>
      <ul className={styles.links}>
        {obra.enderecos
          .filter(([, endereco]) => endereco.startsWith('https://'))
          .map(([rotulo, endereco]) => (
            <li key={endereco}><a href={endereco} target="_blank" rel="noreferrer">{rotulo}</a></li>
          ))}
      </ul>
      <div className={styles.texto}>
        <p>{obra.resumo || 'Esta obra não tem resumo guardado.'}</p>
      </div>
    </>
  );
}

function Original({folha, caso}: {folha: string; caso: Caso}) {
  const [alvo, setAlvo] = useState(caso.estudo && caso.pagina !== null ? {estudo: caso.estudo, pagina: caso.pagina} : null);
  const [pagina, setPagina] = useState<Pagina | null>(null);
  const [ocorrencias, setOcorrencias] = useState<Ocorrencias | null>(null);
  const [procurando, setProcurando] = useState(false);
  const [erro, setErro] = useState('');
  const quadro = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!alvo) return;
    let vale = true;
    setErro('');
    pedir<Pagina>(`/pagina?id=${folha}&estudo=${encodeURIComponent(alvo.estudo.id)}&n=${alvo.pagina}`)
      .then((p) => vale && setPagina(p))
      .catch((e) => vale && setErro(mensagem(e)));
    return () => {
      vale = false;
    };
  }, [folha, alvo]);

  // Rola o quadro do texto até o trecho copiado; sem ele, até a primeira ocorrência das formas procuradas.
  useEffect(() => {
    const caixa = quadro.current;
    if (!caixa) return;
    const marca = caixa.querySelector<HTMLElement>('[data-trecho]') ?? caixa.querySelector<HTMLElement>('[data-termo]');
    caixa.scrollTop = marca ? marca.getBoundingClientRect().top - caixa.getBoundingClientRect().top + caixa.scrollTop - 80 : 0;
    // Na lista de ocorrências o endereço clicado pode estar bem abaixo do quadro: traz o quadro para a vista.
    if (caso.ocorrencias) caixa.scrollIntoView({block: 'nearest'});
  }, [pagina, caso.ocorrencias]);

  const doCaso = Boolean(pagina && caso.estudo && pagina.estudo === caso.estudo.id);
  // Sem os sinais de título do Markdown; o destaque é calculado sobre o texto como ele aparece.
  const textos = pagina?.linhas.map((l) => (l.titulo ? l.texto.replace(/^#+\s*/, '') : l.texto)) ?? [];
  const faixas = faixasDoTrecho(textos, doCaso && pagina?.pagina === caso.pagina ? caso.trecho : '');
  const formas = expressao(caso.realce, false);

  const procurar = () => {
    setProcurando(true);
    pedir<Ocorrencias>(`/ocorrencias?id=${folha}&n=${caso.n}`)
      .then(setOcorrencias)
      .catch((e) => setErro(mensagem(e)))
      .finally(() => setProcurando(false));
  };

  return (
    <section className={styles.original} aria-label="Conteúdo original">
      <h2>Conteúdo original</h2>
      <Links caso={caso} pagina={pagina} />
      {(folha === 'h5' || folha === 'h9b') && <p className={styles.estado}>Nesta folha a ficha e o vocabulário ficam de fora: revelariam de onde veio o par.</p>}
      {!caso.estudo && !caso.ocorrencias && !caso.externa && <p>Este caso não está ligado a um estudo com texto extraído.</p>}
      {caso.externa && <Externa obra={caso.externa} />}
      {caso.estudo && caso.paginas_com_o_termo.length > 0 && (
        <p className={styles.paginas}>
          Páginas do estudo que usam o termo:{' '}
          {caso.paginas_com_o_termo.map((p) => (
            <button
              type="button"
              key={p.pagina}
              className={`${styles.chip} ${doCaso && pagina?.pagina === p.pagina ? styles.aberto : ''}`}
              onClick={() => setAlvo({estudo: caso.estudo!, pagina: p.pagina})}>
              {rotuloDaPagina(p.pagina)} <small>({p.mencoes})</small>
              {p.pagina === caso.pagina && caso.trecho ? ' · citada' : ''}
            </button>
          ))}
        </p>
      )}
      {caso.estudo && !caso.paginas_com_o_termo.length && !caso.ocorrencias && !caso.sem_termo && <p>O texto extraído deste estudo não usa o termo.</p>}
      {erro && <p className={styles.erro} role="alert">{erro}</p>}
      {pagina && alvo && (
        <>
          <div className={styles.navegacao}>
            <button type="button" className="button button--sm button--secondary" disabled={pagina.anterior === null}
              onClick={() => setAlvo({...alvo, pagina: pagina.anterior!})}>
              Página anterior
            </button>
            <span>{alvo.estudo.titulo}: {pagina.pagina ? `página ${pagina.pagina}` : 'início do texto'}</span>
            <button type="button" className="button button--sm button--secondary" disabled={pagina.proxima === null}
              onClick={() => setAlvo({...alvo, pagina: pagina.proxima!})}>
              Próxima página
            </button>
          </div>
          <div className={styles.texto} ref={quadro}>
            {pagina.linhas.map((l, i) => (
              <p key={i} className={`${l.titulo ? styles.titulo : ''} ${l.referencia ? styles.referencia : ''}`}>
                <Marcado texto={textos[i]} trecho={faixas[i]} formas={formas} />
              </p>
            ))}
          </div>
        </>
      )}
      {caso.ocorrencias && (
        <div className={styles.ocorrencias}>
          {!ocorrencias && (
            <button type="button" className="button button--sm button--secondary" onClick={procurar} disabled={procurando}>
              {procurando ? 'Procurando nos textos…' : 'Ver onde as expressões aparecem'}
            </button>
          )}
          {ocorrencias?.expressoes.map((x) => (
            <div key={x.expressao}>
              <h3>“{x.expressao}”: {x.estudos ? `${x.estudos} estudo(s)` : 'em nenhum texto extraído'}</h3>
              <ul>
                {x.primeiros.map((e) => (
                  <li key={e.id}>
                    {e.titulo} ({e.mencoes}):{' '}
                    {e.paginas.map((p) => (
                      <button type="button" key={p.pagina} className={styles.chip} onClick={() => setAlvo({estudo: e, pagina: p.pagina})}>
                        {rotuloDaPagina(p.pagina)}
                      </button>
                    ))}
                  </li>
                ))}
              </ul>
            </div>
          ))}
        </div>
      )}
    </section>
  );
}

function Resposta({folha, caso, aoGravar}: {folha: Folha; caso: Caso; aoGravar: (idFolha: string, g: Gravado) => void}) {
  const [nota, setNota] = useState(caso.nota);
  const [estado, setEstado] = useState('');
  const [erro, setErro] = useState('');

  const gravar = useCallback(
    (valor: string) => {
      setErro('');
      setEstado('Gravando…');
      pedir<Gravado>('/gravar', {
        method: 'POST',
        headers: {'content-type': 'application/json', 'x-julgamento': '1'},
        body: JSON.stringify({folha: folha.id, n: caso.n, valor, nota}),
      })
        .then((g) => {
          aoGravar(folha.id, g);
          setEstado(`Gravado em ${folha.arquivo}`);
        })
        .catch((e) => {
          setEstado('');
          setErro(`Não gravado: ${mensagem(e)}`);
        });
    },
    [folha.id, folha.arquivo, caso.n, nota, aoGravar],
  );

  useEffect(() => {
    const tecla = (e: KeyboardEvent) => {
      const onde = e.target as HTMLElement;
      if (e.metaKey || e.ctrlKey || e.altKey || e.repeat || /^(INPUT|TEXTAREA|SELECT)$/.test(onde.tagName)) return;
      const valor = folha.valores[Number(e.key) - 1];
      if (valor) gravar(valor);
    };
    window.addEventListener('keydown', tecla);
    return () => window.removeEventListener('keydown', tecla);
  }, [folha.valores, gravar]);

  return (
    <div>
      <div className={styles.valores} role="group" aria-label="Resposta">
        {folha.valores.map((v, i) => (
          <button type="button" key={v} aria-pressed={caso.resposta === v}
            className={`button ${caso.resposta === v ? 'button--primary' : 'button--outline button--primary'}`} onClick={() => gravar(v)}>
            <kbd>{i + 1}</kbd> {v}
          </button>
        ))}
      </div>
      <label className={styles.nota}>
        Nota (opcional)
        <textarea value={nota} maxLength={1000} rows={2} onChange={(e) => setNota(e.target.value)} />
      </label>
      <div className={styles.navegacao}>
        <button type="button" className="button button--sm button--secondary" onClick={() => gravar(caso.resposta)} disabled={nota === caso.nota}>
          Salvar nota
        </button>
        <button type="button" className="button button--sm button--link" onClick={() => gravar('')} disabled={!caso.resposta}>
          Limpar resposta
        </button>
      </div>
      <p className={styles.estado} role="status">
        {estado || (caso.julgado_em ? `Respondido em ${caso.julgado_em.slice(0, 16).replace('T', ' ')}` : 'Sem resposta')}
      </p>
      {erro && <p className={styles.erro} role="alert">{erro}</p>}
    </div>
  );
}

/** A tela só funciona aberta por um endereço local; em qualquer outro, não pede nada ao servidor. */
export default function Julgar(): ReactNode {
  const noNavegador = useIsBrowser();
  const local = noNavegador && MAQUINA_LOCAL.includes(window.location.hostname);
  return (
    <Layout title="Julgar (local)" description="Julgamento das amostras, só em localhost" noFooter>
      <main className={styles.pagina} data-marca={MARCA}>
        {local && <Julgamentos />}
        {noNavegador && !local && <p>Esta tela só funciona em localhost.</p>}
      </main>
    </Layout>
  );
}

function Julgamentos() {
  const local = useLocation();
  const historico = useHistory();
  const q = new URLSearchParams(local.search);
  const idFolha = q.get('folha') ?? 'h8';
  const [resumos, setResumos] = useState<Resumo[]>([]);
  const [folha, setFolha] = useState<Folha | null>(null);
  const [erro, setErro] = useState('');

  const abrir = useCallback(
    (f: string, n?: number) => historico.replace({...local, search: `?folha=${f}${n ? `&caso=${n}` : ''}`}),
    [historico, local],
  );

  useEffect(() => {
    pedir<{folhas: Resumo[]}>('/folhas').then((d) => setResumos(d.folhas)).catch((e) => setErro(mensagem(e)));
  }, []);

  useEffect(() => {
    let vale = true;
    setFolha(null);
    setErro('');
    pedir<Folha>(`/folha?id=${encodeURIComponent(idFolha)}`)
      .then((f) => vale && setFolha(f))
      .catch((e) => vale && setErro(mensagem(e)));
    return () => {
      vale = false;
    };
  }, [idFolha]);

  const pedido = Number(q.get('caso'));
  const caso = folha?.casos.find((c) => c.n === pedido) ?? folha?.casos.find((c) => !c.resposta) ?? folha?.casos[0];
  // Fixa no endereço o caso aberto: sem isso, responder levaria sozinho ao próximo sem resposta.
  useEffect(() => {
    if (folha && caso && pedido !== caso.n) abrir(folha.id, caso.n);
  }, [folha, caso, pedido, abrir]);

  const aoGravar = useCallback((idGravado: string, g: Gravado) => {
    // A resposta pode chegar depois de trocada a folha: só a folha em que ela foi dada muda.
    setFolha((f) =>
      f && f.id === idGravado
        ? {...f, respondidos: g.respondidos, casos: f.casos.map((c) => (c.n === g.n ? {...c, resposta: g.resposta, nota: g.nota, julgado_em: g.julgado_em} : c))}
        : f);
    setResumos((todos) => todos.map((r) => (r.id === idGravado ? {...r, respondidos: g.respondidos} : r)));
  }, []);

  const i = folha && caso ? folha.casos.indexOf(caso) : -1;
  const proximoSemResposta = folha && [...folha.casos.slice(i + 1), ...folha.casos.slice(0, Math.max(i, 0))].find((c) => !c.resposta);

  return (
    <>
      <header className={styles.cabecalho}>
        <h1>Julgamentos</h1>
        <div className={styles.folhas} role="tablist">
          {resumos.map((r) => (
            <button type="button" role="tab" key={r.id} aria-selected={r.id === idFolha}
              className={`button button--sm ${r.id === idFolha ? 'button--primary' : 'button--secondary'}`} onClick={() => abrir(r.id)}>
              {r.titulo} · {r.respondidos} de {r.total}
            </button>
          ))}
        </div>
      </header>
      {erro && <p className={styles.erro} role="alert">{erro}</p>}
      {!folha && !erro && <p>Lendo a amostra e os textos…</p>}
      {folha && caso && (
        <div className={styles.colunas}>
          <nav className={styles.lista} aria-label="Casos">
            <p>{folha.respondidos} de {folha.total} respondidos</p>
            <div className={styles.numeros}>
              {folha.casos.map((c) => (
                <button type="button" key={c.n} onClick={() => abrir(folha.id, c.n)} aria-current={c.n === caso.n}
                  title={c.resposta || 'sem resposta'} className={c.resposta ? styles.respondido : ''}>
                  {c.n}
                </button>
              ))}
            </div>
            <button type="button" className="button button--sm button--secondary button--block" disabled={!proximoSemResposta}
              onClick={() => proximoSemResposta && abrir(folha.id, proximoSemResposta.n)}>
              Próximo sem resposta
            </button>
            <p><Link to={folha.pagina_da_hipotese} target="_blank">{folha.rotulo_da_pagina}</Link></p>
          </nav>
          <section className={styles.caso} aria-label="Caso">
            <div className={styles.navegacao}>
              <button type="button" className="button button--sm button--secondary" disabled={i <= 0} onClick={() => abrir(folha.id, folha.casos[i - 1].n)}>
                Anterior
              </button>
              <h2>Caso {caso.n} de {folha.total}</h2>
              <button type="button" className="button button--sm button--secondary" disabled={i >= folha.casos.length - 1}
                onClick={() => abrir(folha.id, folha.casos[i + 1].n)}>
                Próximo
              </button>
            </div>
            {caso.estudo && <p className={styles.estudo}>{caso.estudo.titulo}</p>}
            {caso.externa && <p className={styles.estudo}>{caso.externa.titulo}</p>}
            <dl>
              {caso.campos.map(([rotulo, valor]) => (
                <React.Fragment key={rotulo}>
                  <dt>{rotulo}</dt>
                  <dd>{valor}</dd>
                </React.Fragment>
              ))}
            </dl>
            <p><strong>{caso.pergunta}</strong></p>
            <Resposta key={`${folha.id}-${caso.n}`} folha={folha} caso={caso} aoGravar={aoGravar} />
            <details open>
              <summary>Como julgar</summary>
              <p>{folha.instrucao}</p>
              {folha.definicoes.length > 0 && (
                <ol>
                  {folha.definicoes.map(([t, d]) => (
                    <li key={t}><strong>{t}</strong>: {d}</li>
                  ))}
                </ol>
              )}
            </details>
          </section>
          <Original key={`${folha.id}-${caso.n}-original`} folha={folha.id} caso={caso} />
        </div>
      )}
    </>
  );
}
