import React, {useEffect, useMemo, useRef, useState, type CSSProperties} from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import {useHistory, useLocation} from '@docusaurus/router';
import {useColorMode} from '@docusaurus/theme-common';
import ChipTermo from '../components/ChipTermo';
import {rotaDaPagina, useIndiceTermos} from '../dados/indiceTermos';
import {grafoDoTermo, type Aresta, type No} from '../dados/grafo';
import {relacoesDo} from '../dados/relacoes';
import styles from './estudos.module.css';
import proprio from './termos.module.css';

/**
 * Grafo de um termo do vocabulário (cytoscape, carregado só no navegador): o termo no centro, os estudos e as páginas que
 * ele alcança, os termos que o vocabulário relaciona a ele e, se pedido, outros termos que esses itens têm em comum. Clicar num estudo ou numa página abre o
 * documento; clicar num termo troca o centro. O termo fica no endereço (`/grafo?termo=<id>`).
 */
const CORES = {
  claro: {texto: '#1c1e21', linha: '#8d949e', termo: '#1f5f8b', estudo: '#2e8540', pagina: '#b7791f', vizinho: '#7c5cbf', relacao: '#c0392b', fundo: '#ffffff'},
  escuro: {texto: '#e3e3e3', linha: '#8d949e', termo: '#66b3e6', estudo: '#6fcf7f', pagina: '#f0b454', vizinho: '#b39ddb', relacao: '#ff8a80', fundo: '#1b1b1d'},
};

/** Desenho e legenda. Fica num componente próprio porque o tema só pode ser lido dentro do `Layout`. */
function Desenho({nos, arestas, aoEscolher}: {nos: No[]; arestas: Aresta[]; aoEscolher: (no: No) => void}) {
  const {colorMode} = useColorMode();
  const cores = colorMode === 'dark' ? CORES.escuro : CORES.claro;
  const caixa = useRef<HTMLDivElement>(null);
  const escolher = useRef(aoEscolher);
  escolher.current = aoEscolher;
  const voltarAoTodo = useRef(() => {});
  const [falha, setFalha] = useState<string | null>(null);

  useEffect(() => {
    let ativo = true;
    let destruir = () => {};
    import('cytoscape')
      .then(({default: cytoscape}) => {
        if (!ativo || !caixa.current) return;
        const grafo = cytoscape({
          container: caixa.current,
          elements: [
            ...nos.map((n) => ({group: 'nodes' as const, data: {id: n.id, rotulo: n.rotulo, tipo: n.tipo}})),
            ...arestas.map((a) => ({group: 'edges' as const, data: {id: a.id, source: a.source, target: a.target, vizinho: a.vizinho ? 1 : 0, relacao: a.relacao ?? ''}})),
          ],
          style: [
            {selector: 'node', style: {label: 'data(rotulo)', color: cores.texto, 'font-size': 10, 'text-valign': 'bottom', 'text-margin-y': 3,
              'min-zoomed-font-size': 6, 'text-outline-color': cores.fundo, 'text-outline-width': 2, width: 14, height: 14}},
            {selector: 'node[tipo = "termo"]', style: {'background-color': cores.termo, width: 40, height: 40, 'font-size': 15, 'font-weight': 'bold'}},
            {selector: 'node[tipo = "estudo"]', style: {'background-color': cores.estudo}},
            {selector: 'node[tipo = "pagina"]', style: {'background-color': cores.pagina, shape: 'rectangle'}},
            {selector: 'node[tipo = "vizinho"]', style: {'background-color': cores.vizinho, shape: 'diamond', width: 24, height: 24, 'font-size': 12}},
            {selector: 'edge', style: {width: 1, 'line-color': cores.linha, opacity: 0.55, 'curve-style': 'straight'}},
            {selector: 'edge[vizinho = 1]', style: {opacity: 0.18}},
            {selector: 'node[tipo = "relacao"]', style: {'background-color': cores.relacao, shape: 'hexagon', width: 28, height: 28, 'font-size': 13}},
            {selector: 'edge[relacao != ""]', style: {width: 2.5, opacity: 0.9, 'line-color': cores.relacao, label: 'data(relacao)', color: cores.texto,
              'font-size': 9, 'text-rotation': 'autorotate', 'text-outline-color': cores.fundo, 'text-outline-width': 2, 'min-zoomed-font-size': 6}},
          ],
          layout: {name: 'preset'},
          maxZoom: 3,
          minZoom: 0.1,
        });
        const porId = new Map(nos.map((n) => [n.id, n]));
        grafo.on('tap', 'node', (evento) => {
          const no = porId.get(evento.target.id());
          if (no) escolher.current(no);
        });
        // Força dirigida numa caixa com a proporção da tela, para o desenho aproveitar a largura; em tela estreita as
        // distâncias encolhem. O enquadramento é refeito no fim do arranjo e quando a caixa muda de tamanho.
        const {clientWidth: w, clientHeight: h} = caixa.current;
        const escala = Math.min(1, w / 1000);
        const enquadrar = () => {
          grafo.resize();
          grafo.fit(undefined, 24);
        };
        const arranjo = grafo.layout({name: 'cose', animate: false, padding: 24, nodeDimensionsIncludeLabels: true, gravity: 0.4,
          idealEdgeLength: () => 40 + 70 * escala, nodeRepulsion: () => 4000 + 16000 * escala, boundingBox: {x1: 0, y1: 0, w, h}});
        arranjo.one('layoutstop', enquadrar);
        voltarAoTodo.current = enquadrar;
        arranjo.run();
        const observador = new ResizeObserver(enquadrar);
        observador.observe(caixa.current);
        destruir = () => {
          observador.disconnect();
          grafo.destroy();
        };
      })
      .catch((e) => ativo && setFalha(String(e)));
    return () => {
      ativo = false;
      destruir();
    };
  }, [nos, arestas, cores]);

  if (falha) return <div className="alert alert--danger">Não consegui desenhar o grafo ({falha}). A lista abaixo tem os mesmos itens.</div>;
  const legenda = (nome: string, cor: string, classe = '') => <span className={classe} style={{'--cor': cor} as CSSProperties}>{nome}</span>;
  return (
    <>
      <div ref={caixa} className={proprio.grafo} role="img" aria-label={`Grafo com ${nos.length} nós; a lista abaixo tem os mesmos itens`} />
      <div className={proprio.legenda}>
        {legenda('termo escolhido', cores.termo, proprio.redondo)}
        {legenda('estudo', cores.estudo, proprio.redondo)}
        {legenda('página', cores.pagina)}
        {legenda('outro termo em comum', cores.vizinho, proprio.losango)}
        {legenda('relação no vocabulário', cores.relacao)}
        {legenda(`${nos.length} nós, ${arestas.length} ligações`, 'transparent')}
      </div>
      <p className={proprio.ajuda}>
        Arraste para mover; role sobre o desenho para aproximar.{' '}
        <button type="button" className="button button--sm button--secondary" onClick={() => voltarAoTodo.current()}>Ver o grafo inteiro</button>
      </p>
    </>
  );
}

export default function Grafo() {
  const {dados, erro} = useIndiceTermos();
  const local = useLocation();
  const historico = useHistory();
  const [paginas, setPaginas] = useState(true);
  const [vizinhos, setVizinhos] = useState(true);
  const escolhido = new URLSearchParams(local.search).get('termo') ?? '';
  const trocar = (id: string) => historico.replace({...local, search: id ? `?termo=${id}` : ''});

  const ligados = useMemo(() => {
    const total = (id: string) => (dados?.por_termo[id]?.estudos.length ?? 0) + (dados?.por_termo[id]?.documentos.length ?? 0);
    return (dados?.termos ?? []).map((t) => ({...t, total: total(t.id)})).filter((t) => t.total > 0 || relacoesDo(dados!, t.id).length > 0);
  }, [dados]);
  const grafo = useMemo(
    () => (dados && escolhido ? grafoDoTermo(dados, escolhido, {paginas, vizinhos}) : {nos: [], arestas: []}),
    [dados, escolhido, paginas, vizinhos],
  );
  const termo = dados?.termos.find((t) => t.id === escolhido);
  const abrir = (no: No) => {
    if (no.termo) trocar(no.termo);
    else if (no.caminho) historico.push(rotaDaPagina(no.caminho));
  };

  return (
    <Layout title="Grafo de termos" description="Grafo dos estudos e páginas ligados a cada termo do vocabulário">
      <main className={`container margin-vert--lg ${styles.pagina}`}>
        <h1>Grafo de termos</h1>
        <p>
          Escolha um termo para ver o que ele alcança. As ligações são de assunto relacionado, com termos candidatos que podem trazer ruído; a{' '}
          <Link to={escolhido ? `/termos?termo=${escolhido}` : '/termos'}>página de termos</Link> mostra por que cada item casou.
        </p>
        {erro && <div className="alert alert--danger">Não consegui carregar o índice de termos ({erro}). Rode <code>npm run copiar-indices</code>.</div>}
        {!dados && !erro && <p>Carregando o índice…</p>}
        {dados && (
          <>
            <div className={proprio.controles}>
              <select value={termo ? escolhido : ''} onChange={(e) => trocar(e.target.value)} aria-label="Termo">
                <option value="">Escolha um termo</option>
                {[...ligados].sort((a, b) => a.pt.localeCompare(b.pt, 'pt-BR')).map((t) => (
                  <option key={t.id} value={t.id}>{t.pt} ({t.total}){t.estado === 'candidato' ? ', candidato' : ''}</option>
                ))}
              </select>
              <label><input type="checkbox" checked={paginas} onChange={(e) => setPaginas(e.target.checked)} /> mostrar páginas</label>
              <label><input type="checkbox" checked={vizinhos} onChange={(e) => setVizinhos(e.target.checked)} /> mostrar outros termos em comum</label>
            </div>
            {escolhido && !grafo.nos.length && <div className="alert alert--warning">O termo “{escolhido}” não existe ou não alcança nenhum item.</div>}
            {!escolhido && (
              <>
                <p>Termos com mais itens:</p>
                <div className={proprio.sugestoes}>
                  {[...ligados].sort((a, b) => b.total - a.total).slice(0, 20).map((t) => <ChipTermo key={t.id} termo={t} aoClicar={() => trocar(t.id)} />)}
                </div>
              </>
            )}
            {grafo.nos.length > 0 && (
              <>
                <Desenho nos={grafo.nos} arestas={grafo.arestas} aoEscolher={abrir} />
                <details>
                  <summary>Os mesmos itens em lista</summary>
                  <ul>
                    {grafo.nos.slice(1).map((n) => (
                      <li key={n.id}>
                        {n.termo ? <button type="button" className="button button--link button--sm" onClick={() => trocar(n.termo!)}>{n.relacao ?? 'termo'}: {n.titulo}</button>
                          : n.caminho ? <><Link to={rotaDaPagina(n.caminho)}>{n.titulo}</Link> <span className={styles.fino}>{n.tipo === 'estudo' ? 'estudo' : 'página'}</span></>
                            : n.titulo}
                      </li>
                    ))}
                  </ul>
                </details>
              </>
            )}
          </>
        )}
      </main>
    </Layout>
  );
}
