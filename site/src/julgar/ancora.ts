// Só em localhost (carregado por plugins/julgamentos-local.mts): quando o endereço pede uma marca de página do texto
// extraído (#pagina-46), rola até ela. Numa aba nova o texto ainda não está na tela quando o navegador procura a marca, e
// as figuras que chegam depois a empurram; por isso a posição é conferida por alguns segundos, até a pessoa mexer na página.
const ALTURA_DA_BARRA = 80;
const TENTATIVAS = 30;
const INTERVALO = 250;
const FOLGA = 40;

export function onRouteDidUpdate({location}: {location: {hash: string}}): void {
  const id = /^#(pagina-\d+)$/.exec(location.hash)?.[1];
  if (!id) return;
  let restam = TENTATIVAS;
  let parar = false;
  const mexeu = () => {
    parar = true;
  };
  const sinais = ['wheel', 'touchstart', 'keydown', 'mousedown'] as const;
  sinais.forEach((s) => window.addEventListener(s, mexeu, {passive: true}));
  const conferir = () => {
    const marca = document.getElementById(id);
    if (marca && !parar && Math.abs(marca.getBoundingClientRect().top - ALTURA_DA_BARRA) > FOLGA) {
      marca.style.scrollMarginTop = `${ALTURA_DA_BARRA}px`;
      marca.scrollIntoView();
    }
    if (!parar && --restam > 0) window.setTimeout(conferir, INTERVALO);
    else sinais.forEach((s) => window.removeEventListener(s, mexeu));
  };
  window.setTimeout(conferir, INTERVALO);
}
