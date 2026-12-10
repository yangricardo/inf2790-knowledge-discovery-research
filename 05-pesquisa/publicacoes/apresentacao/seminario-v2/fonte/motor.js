/* Motor único: palco fixo 1280x720 escalado para a tela, passos em array, barra de seções no topo.
   Teclas: → ↓ PageDown espaço Enter N = avançar · ← ↑ PageUp Backspace P = voltar · Home/End · F = tela cheia · B ou . = tela preta · ? ou H = ajuda.
   Clique no palco avança; clique na barra de cima salta para a seção. Endereço #N ou #N.S abre o slide N no passo S.
   #check percorre todos os slides e passos e lista estouros e sobreposições (uso de quem monta o arquivo).
   Cada animação registra window.ANIM[xx] = { prefix: 'xx', steps: [ { on:[ids], off:[ids], set:{id:{prop:valor}}, num:{id:valor}, text:{id:'...'} } ] }
   e usa ids com o prefixo xx-. */
(function () {
  'use strict';
  var W = 1280, H = 720;
  var stage = document.getElementById('stage');
  var slides = Array.prototype.slice.call(stage.querySelectorAll('.slide'));
  var ANIM = window.ANIM || {};
  var SECS = window.SECS || [['abertura', 'Abertura'], ['metodo', 'Método'], ['mapeamento', 'Mapeamento'], ['estudos', 'Estudos'], ['fechamento', 'Fechamento']];
  var cur = 0, step = 0;

  /* ---------- escala ---------- */
  function fit() {
    var s = Math.min(window.innerWidth / W, window.innerHeight / H);
    stage.style.transform = 'translate(-50%,-50%) scale(' + s + ')';
  }
  window.addEventListener('resize', fit);

  /* ---------- barra de seções ---------- */
  var bar = document.createElement('div');
  bar.id = 'secbar';
  var segs = {};
  SECS.forEach(function (s) {
    if (!slides.some(function (x) { return x.dataset.sec === s[0]; })) return;
    var d = document.createElement('div');
    d.className = 'seg';
    d.innerHTML = '<span>' + s[1] + '</span><i class="fill"></i>';
    d.addEventListener('click', function (e) {
      e.stopPropagation();
      go(slides.findIndex(function (x) { return x.dataset.sec === s[0]; }), 0);
    });
    bar.appendChild(d);
    segs[s[0]] = d;
  });
  stage.appendChild(bar);
  var hud = document.createElement('div');
  hud.id = 'hud';
  stage.appendChild(hud);
  var blank = document.createElement('div');
  blank.id = 'blank';
  stage.appendChild(blank);
  var help = document.createElement('div');
  help.id = 'help';
  help.innerHTML = '<div><kbd>→</kbd> <kbd>espaço</kbd> avança · <kbd>←</kbd> volta<br><kbd>Home</kbd> <kbd>End</kbd> primeiro e último<br><kbd>F</kbd> tela cheia · <kbd>B</kbd> tela preta<br><kbd>?</kbd> esta ajuda · <kbd>Esc</kbd> fecha<br>Clique na barra de cima: salta de seção</div>';
  stage.appendChild(help);

  function paintBar() {
    var sec = slides[cur].dataset.sec;
    var idx = SECS.map(function (s) { return s[0]; });
    Object.keys(segs).forEach(function (k) {
      var d = segs[k];
      var dentro = slides.filter(function (x) { return x.dataset.sec === k; });
      d.classList.toggle('act', k === sec);
      d.classList.toggle('done', idx.indexOf(k) < idx.indexOf(sec));
      var f = d.querySelector('.fill');
      if (k === sec) f.style.width = ((dentro.indexOf(slides[cur]) + 1) / dentro.length * 100) + '%';
      else f.style.width = '';
    });
    var m = maxStep(cur), pontos = '';
    for (var i = 1; i <= m; i++) pontos += '<i class="' + (i <= step ? 'd' : '') + (i === step ? ' c' : '') + '"></i>';
    hud.innerHTML = (m ? '<span class="pd">' + pontos + '</span>' : '') + '<span>' + (cur + 1) + ' / ' + slides.length + '</span>';
  }

  /* ---------- passos ---------- */
  function maxStep(i) {
    var s = slides[i], a = s.dataset.anim;
    if (a) return ANIM[a] ? ANIM[a].steps.length : 0;
    return s.querySelector('.b1') ? 1 : 0;
  }
  function el(id) {
    var e = document.getElementById(id);
    if (!e) console.warn('id ausente: ' + id);
    return e;
  }
  function parseV(e) { return parseFloat(e.getAttribute('data-v') || '0'); }
  function fmt(v, dec) {
    return v.toLocaleString('pt-BR', { minimumFractionDigits: dec, maximumFractionDigits: dec });
  }
  function setNum(e, target, animate) {
    var dec = parseInt(e.getAttribute('data-dec') || '0', 10);
    if (e._raf) cancelAnimationFrame(e._raf);
    var from = e._cur == null ? parseV(e) : e._cur;
    if (!animate || from === target) { e._cur = target; e.textContent = fmt(target, dec); return; }
    var t0 = null, dur = 750;
    (function tick(t) {
      if (t0 === null) t0 = t;
      var k = Math.min(1, (t - t0) / dur), ease = 1 - Math.pow(1 - k, 3);
      var v = from + (target - from) * ease;
      e._cur = v;
      e.textContent = fmt(k === 1 ? target : v, dec);
      if (k < 1) e._raf = requestAnimationFrame(tick);
    })(performance.now());
  }
  function prep(a) {
    if (a._ready) return;
    a._ready = true;
    a.steps.forEach(function (st) {
      Object.keys(st.set || {}).forEach(function (id) {
        var e = el(id); if (!e) return;
        e._orig = e._orig || {};
        Object.keys(st.set[id]).forEach(function (k) { if (!(k in e._orig)) e._orig[k] = e.style[k]; });
      });
      Object.keys(st.text || {}).forEach(function (id) {
        var e = el(id); if (e && e._t0 == null) e._t0 = e.textContent;
      });
    });
  }
  function applyAnim(s, n, animate) {
    var a = ANIM[s.dataset.anim];
    if (!a) return;
    prep(a);
    var pre = a.prefix + '-';
    Array.prototype.forEach.call(s.querySelectorAll('[id^="' + pre + '"]'), function (e) {
      e.classList.remove('on');
      if (e._orig) Object.keys(e._orig).forEach(function (k) { e.style[k] = e._orig[k]; });
      if (e._t0 != null) e.textContent = e._t0;
    });
    var nums = {};
    for (var i = 0; i < n; i++) {
      var st = a.steps[i];
      (st.on || []).forEach(function (id) { var e = el(id); if (e) e.classList.add('on'); });
      (st.off || []).forEach(function (id) { var e = el(id); if (e) e.classList.remove('on'); });
      Object.keys(st.set || {}).forEach(function (id) { var e = el(id); if (e) Object.assign(e.style, st.set[id]); });
      Object.keys(st.text || {}).forEach(function (id) { var e = el(id); if (e) e.textContent = st.text[id]; });
      Object.keys(st.num || {}).forEach(function (id) { nums[id] = st.num[id]; });
    }
    var agora = n > 0 ? (a.steps[n - 1].num || {}) : {};
    Array.prototype.forEach.call(s.querySelectorAll('[data-v]'), function (e) {
      if (e.id.indexOf(pre) !== 0) return;
      var alvo = e.id in nums ? nums[e.id] : parseV(e);
      setNum(e, alvo, animate && (e.id in agora));
    });
  }
  function render(animate) {
    var s = slides[cur];
    slides.forEach(function (x, i) { x.classList.toggle('active', i === cur); });
    if (s.dataset.anim) applyAnim(s, step, animate);
    else Array.prototype.forEach.call(s.querySelectorAll('.b1'), function (e) { e.classList.toggle('on', step >= 1); });
    paintBar();
  }
  function go(i, s, animate) {
    cur = Math.max(0, Math.min(slides.length - 1, i));
    step = Math.max(0, Math.min(maxStep(cur), s || 0));
    render(!!animate);
    try { history.replaceState(null, '', '#' + (cur + 1) + (step ? '.' + step : '')); } catch (e) { /* arquivo local */ }
  }
  function next() {
    if (step < maxStep(cur)) { step++; render(true); try { history.replaceState(null, '', '#' + (cur + 1) + '.' + step); } catch (e) {} }
    else if (cur < slides.length - 1) go(cur + 1, 0);
  }
  function prev() {
    if (step > 0) { step--; render(false); try { history.replaceState(null, '', '#' + (cur + 1) + (step ? '.' + step : '')); } catch (e) {} }
    else if (cur > 0) go(cur - 1, maxStep(cur - 1));
  }

  /* ---------- entrada ---------- */
  document.addEventListener('keydown', function (e) {
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    var k = e.key;
    if (['ArrowRight', 'ArrowDown', 'PageDown', ' ', 'Enter', 'n', 'N'].indexOf(k) >= 0) { e.preventDefault(); next(); }
    else if (['ArrowLeft', 'ArrowUp', 'PageUp', 'Backspace', 'p', 'P'].indexOf(k) >= 0) { e.preventDefault(); prev(); }
    else if (k === 'Home') { e.preventDefault(); go(0, 0); }
    else if (k === 'End') { e.preventDefault(); go(slides.length - 1, maxStep(slides.length - 1)); }
    else if (k === 'f' || k === 'F') {
      if (document.fullscreenElement) document.exitFullscreen(); else document.documentElement.requestFullscreen();
    }
    else if (k === 'b' || k === 'B' || k === '.') { blank.classList.toggle('show'); }
    else if (k === '?' || k === 'h' || k === 'H') { help.classList.toggle('show'); }
    else if (k === 'Escape') { blank.classList.remove('show'); help.classList.remove('show'); }
  });
  stage.addEventListener('click', function (e) { if (e.shiftKey) prev(); else next(); });
  var x0 = null;
  stage.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
  stage.addEventListener('touchend', function (e) {
    if (x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0; x0 = null;
    if (Math.abs(dx) > 40) { if (dx < 0) next(); else prev(); }
  });

  /* ---------- conferência de layout (#check) ---------- */
  function check() {
    var out = [];
    stage.style.transform = 'translate(-50%,-50%) scale(1)';
    var sr = stage.getBoundingClientRect();
    function visivel(e) {
      for (var n = e; n && n !== stage; n = n.parentElement) {
        var cs = getComputedStyle(n);
        if (cs.display === 'none' || cs.visibility === 'hidden' || parseFloat(cs.opacity) < 0.05) return false;
      }
      return true;
    }
    function rc(e) { var r = e.getBoundingClientRect(); return { x: r.left - sr.left, y: r.top - sr.top, w: r.width, h: r.height }; }
    function nome(e) { return e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (e.className && typeof e.className === 'string' ? '.' + e.className.trim().split(/\s+/).join('.') : ''); }
    slides.forEach(function (s, i) {
      var m = maxStep(i);
      for (var st = 0; st <= m; st++) {
        cur = i; step = st; render(false);
        var tag = 'slide ' + (i + 1) + '.' + st;
        var capa = s.classList.contains('cover');
        var todos = Array.prototype.slice.call(s.querySelectorAll('*')).filter(function (e) {
          return !(e.closest('svg') && e.tagName.toLowerCase() !== 'svg' && e.tagName.toLowerCase() !== 'text' && e.tagName.toLowerCase() !== 'tspan') && visivel(e) && e.getBoundingClientRect().width > 0;
        });
        var fonte = s.querySelector('.fonte');
        var limite = 692;
        if (fonte && visivel(fonte)) limite = rc(fonte).y - 4;
        todos.forEach(function (e) {
          if (e.closest('.fonte')) return;
          var r = rc(e);
          if (r.x < -1 || r.x + r.w > W + 1) out.push(tag + ' fora na horizontal: ' + nome(e));
          if (!capa && r.y < 118 && !e.closest('.hd') && !e.classList.contains('emb') && e !== s) out.push(tag + ' invade o cabeçalho (y=' + Math.round(r.y) + '): ' + nome(e));
          if (r.y + r.h > limite + 1 && !e.classList.contains('slide')) out.push(tag + ' passa do limite inferior (' + Math.round(r.y + r.h) + ' > ' + Math.round(limite) + '): ' + nome(e));
          var tn = e.tagName.toLowerCase();
          if (tn !== 'svg' && tn !== 'text' && tn !== 'tspan' && (e.scrollWidth > e.clientWidth + 2 || e.scrollHeight > e.clientHeight + 14) && getComputedStyle(e).display !== 'inline') {
            out.push(tag + ' conteúdo maior que a caixa: ' + nome(e) + ' (' + e.scrollWidth + 'x' + e.scrollHeight + ' em ' + e.clientWidth + 'x' + e.clientHeight + ')');
          }
        });
        if (fonte && visivel(fonte)) {
          var rf = rc(fonte);
          if (rf.y < 0 || rf.y + rf.h > 700) out.push(tag + ' rodapé de fonte fora do lugar');
        }
        var folhas = todos.filter(function (e) {
          var tn = e.tagName.toLowerCase();
          if (tn === 'svg') return false;
          var txt = Array.prototype.some.call(e.childNodes, function (n) { return n.nodeType === 3 && n.textContent.trim(); });
          return txt;
        });
        for (var a = 0; a < folhas.length; a++) {
          for (var b = a + 1; b < folhas.length; b++) {
            if (folhas[a].contains(folhas[b]) || folhas[b].contains(folhas[a])) continue;
            var ra = rc(folhas[a]), rb = rc(folhas[b]);
            var ix = Math.min(ra.x + ra.w, rb.x + rb.w) - Math.max(ra.x, rb.x);
            var iy = Math.min(ra.y + ra.h, rb.y + rb.h) - Math.max(ra.y, rb.y);
            if (ix > 2 && iy > 2 && ix * iy > 40) out.push(tag + ' sobreposição: ' + nome(folhas[a]) + ' × ' + nome(folhas[b]));
          }
        }
      }
    });
    var pre = document.createElement('pre');
    pre.id = 'check-out';
    pre.textContent = 'CHECK ' + (out.length ? out.length + ' achados\n' + out.join('\n') : 'sem achados');
    document.body.appendChild(pre);
    return out;
  }

  /* ---------- início ---------- */
  fit();
  var h = location.hash.replace('#', '');
  if (h === 'check') { check(); }
  else {
    var m = h.match(/^(\d+)(?:\.(\d+))?$/);
    if (m) go(parseInt(m[1], 10) - 1, m[2] ? parseInt(m[2], 10) : 0);
    else go(0, 0);
  }
  window.seminario = { go: go, next: next, prev: prev, check: check };
})();
