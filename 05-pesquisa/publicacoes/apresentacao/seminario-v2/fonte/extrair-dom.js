/* Extrator do DOM para a exportação em PowerPoint e Google Slides (usado só por exportar_slides.py; não entra no HTML do seminário).
   Roda dentro do Chrome headless, depois do motor: passa por cada slide e cada passo e escreve, em <pre id="extr">, um JSON com primitivas
   em px do palco de 1280x720: caixas (fundo, borda, cantos), linhas de texto com estilo por trecho, traçados e elementos de SVG, imagem do brasão.
   O texto vem linha a linha (como o Chrome quebrou); quem decide a largura das caixas e a quebra no destino é o exportar_slides.py. */
(function () {
  'use strict';
  var stage = document.getElementById('stage');
  var slides = Array.prototype.slice.call(stage.querySelectorAll('.slide'));
  var ANIM = window.ANIM || {};
  var st = document.createElement('style');
  st.textContent = '*,*::before,*::after{transition:none!important;animation:none!important}[data-hp]::before,[data-hp]::after{content:none!important}';
  document.head.appendChild(st);
  stage.style.transform = 'translate(-50%,-50%) scale(1)';
  var sr = stage.getBoundingClientRect();
  var K = 0;
  function key(e) { if (e.__k == null) e.__k = ++K; return e.__k; }
  function r1(v) { return Math.round(v * 100) / 100; }
  function rc(e) { var r = e.getBoundingClientRect(); return { x: r1(r.left - sr.left), y: r1(r.top - sr.top), w: r1(r.width), h: r1(r.height) }; }
  function maxStep(s) {
    var a = s.dataset.anim;
    if (a) return ANIM[a] ? ANIM[a].steps.length : 0;
    return s.querySelector('.b1') ? 1 : 0;
  }
  function cor(s) {
    var m = s && s.match(/rgba?\(([^)]+)\)/);
    if (!m) return null;
    var p = m[1].split(/[ ,\/]+/).filter(Boolean).map(parseFloat);
    var h = function (v) { var x = Math.max(0, Math.min(255, Math.round(v))).toString(16); return x.length < 2 ? '0' + x : x; };
    return { c: (h(p[0]) + h(p[1]) + h(p[2])).toUpperCase(), a: p.length > 3 ? p[3] : 1 };
  }
  function oculto(cs) { return cs.display === 'none' || cs.visibility === 'hidden'; }

  /* pseudo-elementos (::before e ::after com conteúdo) viram <span> reais, uma vez por slide, para poderem ser medidos */
  function materializar(root) {
    var els = Array.prototype.slice.call(root.querySelectorAll('*'));
    els.unshift(root);
    els.forEach(function (e) {
      if (e.closest('svg') || e.hasAttribute('data-pseudo')) return;
      ['::before', '::after'].forEach(function (p) {
        var c = getComputedStyle(e, p), ct = c.content;
        if (!ct || ct === 'none' || ct === 'normal') return;
        var sp = document.createElement('span');
        sp.setAttribute('data-pseudo', p);
        for (var k = 0; k < c.length; k++) sp.style.setProperty(c[k], c.getPropertyValue(c[k]));
        var m = ct.match(/^"([\s\S]*)"$/);
        sp.textContent = m ? m[1].replace(/\\(.)/g, '$1') : '';
        if (p === '::before') e.insertBefore(sp, e.firstChild); else e.appendChild(sp);
        e.setAttribute('data-hp', '1');
      });
    });
  }

  /* ---------- caixas ---------- */
  function emitBox(e, cs, op, out) {
    var r = rc(e);
    if (e.classList.contains('emb')) { out.push({ k: key(e) + 'i', t: 'img', x: r.x, y: r.y, w: r.w, h: r.h, src: 'brasao', a: op }); return; }
    if (r.w < 0.5 || r.h < 0.5) return;
    var lados = ['Top', 'Right', 'Bottom', 'Left'];
    var bg = cor(cs.backgroundColor), temBg = bg && bg.a > 0.01;
    var bw = lados.map(function (s) { var z = cs['border' + s + 'Style']; return z === 'none' || z === 'hidden' ? 0 : parseFloat(cs['border' + s + 'Width']); });
    var bc = lados.map(function (s) { return cor(cs['border' + s + 'Color']); });
    var bs = lados.map(function (s) { return cs['border' + s + 'Style']; });
    var rad = ['TopLeft', 'TopRight', 'BottomRight', 'BottomLeft'].map(function (s) { return Math.min(parseFloat(cs['border' + s + 'Radius']) || 0, Math.min(r.w, r.h) / 2); });
    var uni = bw[0] > 0 && bw.every(function (w) { return w === bw[0]; }) && bc.every(function (c, i) { return c && c.c === bc[0].c && c.a === bc[0].a && bs[i] === bs[0]; });
    var dash = function (s) { return s === 'dashed' ? 'dash' : s === 'dotted' ? 'sysDot' : null; };
    if (temBg || uni) {
      var o = { k: key(e), t: 'box', x: r.x, y: r.y, w: r.w, h: r.h, r: rad, fill: temBg ? { c: bg.c, a: r1(bg.a * op) } : null, ln: null };
      if (uni) {
        var b = bw[0];
        o.ln = { w: b, c: bc[0].c, a: r1(bc[0].a * op), d: dash(bs[0]) };
        o.x += b / 2; o.y += b / 2; o.w -= b; o.h -= b;
        o.r = rad.map(function (v) { return Math.max(0, v - b / 2); });
      }
      out.push(o);
    }
    if (!uni) {
      lados.forEach(function (s, i) {
        if (!(bw[i] > 0) || !bc[i] || bc[i].a < 0.01) return;
        var w = bw[i], cm;
        if (i === 0) cm = [['M', r.x, r.y + w / 2], ['L', r.x + r.w, r.y + w / 2]];
        else if (i === 2) cm = [['M', r.x, r.y + r.h - w / 2], ['L', r.x + r.w, r.y + r.h - w / 2]];
        else if (i === 1) cm = [['M', r.x + r.w - w / 2, r.y], ['L', r.x + r.w - w / 2, r.y + r.h]];
        else cm = [['M', r.x + w / 2, r.y], ['L', r.x + w / 2, r.y + r.h]];
        out.push({ k: key(e) + 'b' + i, t: 'path', cm: cm, ln: { w: w, c: bc[i].c, a: r1(bc[i].a * op), d: dash(bs[i]) }, fill: null });
      });
    }
  }

  /* ---------- texto ---------- */
  function estilo(cs, op) {
    var c = cor(cs.color) || { c: '1A1A1A', a: 1 };
    var fam = (cs.fontFamily.split(',')[0] || '').replace(/["']/g, '').trim();
    var ls = parseFloat(cs.letterSpacing); if (isNaN(ls)) ls = 0;
    return { f: fam, s: parseFloat(cs.fontSize), w: parseInt(cs.fontWeight, 10) || 400, i: cs.fontStyle === 'italic', c: c.c, a: r1(c.a * op), ls: r1(ls), up: cs.textTransform === 'uppercase' };
  }
  function skey(s) { return [s.f, s.s, s.w, s.i, s.c, s.a, s.ls, s.up].join('|'); }
  function linhas(nodes) {
    var chars = [];
    nodes.forEach(function (nd) {
      var txt = nd.node.textContent, rg = document.createRange();
      for (var i = 0; i < txt.length; i++) {
        rg.setStart(nd.node, i); rg.setEnd(nd.node, i + 1);
        var rs = rg.getClientRects();
        if (!rs.length) continue;
        var q = rs[0];
        if (q.width <= 0.01) continue;
        var ch = txt[i]; if (/\s/.test(ch)) ch = ' ';
        if (nd.s.up) ch = ch.toUpperCase();
        chars.push({ ch: ch, l: q.left - sr.left, t: q.top - sr.top, r: q.right - sr.left, b: q.bottom - sr.top, s: nd.s });
      }
    });
    var L = [], cur = null;
    chars.forEach(function (c) {
      var mid = (c.t + c.b) / 2;
      if (cur && mid >= cur.t && mid <= cur.b) { cur.t = Math.min(cur.t, c.t); cur.b = Math.max(cur.b, c.b); cur.l = Math.min(cur.l, c.l); cur.r = Math.max(cur.r, c.r); cur.cs.push(c); }
      else { cur = { t: c.t, b: c.b, l: c.l, r: c.r, cs: [c] }; L.push(cur); }
    });
    L.forEach(function (ln) {
      while (ln.cs.length && ln.cs[0].ch === ' ') ln.cs.shift();
      while (ln.cs.length && ln.cs[ln.cs.length - 1].ch === ' ') ln.cs.pop();
      if (ln.cs.length) { ln.l = Math.min.apply(null, ln.cs.map(function (c) { return c.l; })); ln.r = Math.max.apply(null, ln.cs.map(function (c) { return c.r; })); }
    });
    L = L.filter(function (ln) { return ln.cs.length; });
    return L.map(function (ln, i) {
      var runs = [], last = null;
      ln.cs.forEach(function (c) {
        var kk = skey(c.s);
        if (last && last.k === kk) last.t += c.ch;
        else { last = { k: kk, t: c.ch, f: c.s.f, s: c.s.s, w: c.s.w, i: c.s.i, c: c.s.c, a: c.s.a, ls: c.s.ls }; runs.push(last); }
      });
      runs.forEach(function (x) { delete x.k; });
      var nx = 0;
      if (L[i + 1]) { var cs2 = L[i + 1].cs; for (var j = 0; j < cs2.length && cs2[j].ch !== ' '; j++) nx += cs2[j].r - cs2[j].l; }
      var sp = 0; for (var q = 0; q < ln.cs.length; q++) if (ln.cs[q].ch === ' ') { sp = ln.cs[q].r - ln.cs[q].l; break; }
      return { x: r1(ln.l), y: r1(ln.t), w: r1(ln.r - ln.l), h: r1(ln.b - ln.t), runs: runs, nx: r1(nx), sp: r1(sp) };
    });
  }
  function emitTexto(e, cs, op, seg, out, n) {
    if (!seg.length) return;
    var ls = linhas(seg);
    if (!ls.length) return;
    var al = cs.textAlign;
    out.push({ k: key(e) + 't' + n, t: 'text', al: al === 'center' ? 'ctr' : (al === 'right' || al === 'end') ? 'r' : 'l', lines: ls });
  }

  /* ---------- SVG ---------- */
  function tokens(d) { return d.match(/[MmLlHhVvCcSsQqTtAaZz]|-?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?/g) || []; }
  function arco(x1, y1, rx, ry, phi, fa, fs, x2, y2) {
    var out = [];
    if (rx === 0 || ry === 0) return [['L', x2, y2]];
    var sp = Math.sin(phi * Math.PI / 180), cp = Math.cos(phi * Math.PI / 180);
    var dx = (x1 - x2) / 2, dy = (y1 - y2) / 2;
    var x1p = cp * dx + sp * dy, y1p = -sp * dx + cp * dy;
    rx = Math.abs(rx); ry = Math.abs(ry);
    var lam = x1p * x1p / (rx * rx) + y1p * y1p / (ry * ry);
    if (lam > 1) { rx *= Math.sqrt(lam); ry *= Math.sqrt(lam); }
    var num = rx * rx * ry * ry - rx * rx * y1p * y1p - ry * ry * x1p * x1p, den = rx * rx * y1p * y1p + ry * ry * x1p * x1p;
    var co = (fa === fs ? -1 : 1) * Math.sqrt(Math.max(0, num / den));
    var cxp = co * rx * y1p / ry, cyp = -co * ry * x1p / rx;
    var cx = cp * cxp - sp * cyp + (x1 + x2) / 2, cy = sp * cxp + cp * cyp + (y1 + y2) / 2;
    var ang = function (ux, uy, vx, vy) { var a = Math.atan2(ux * vy - uy * vx, ux * vx + uy * vy); return a; };
    var t1 = ang(1, 0, (x1p - cxp) / rx, (y1p - cyp) / ry);
    var dt = ang((x1p - cxp) / rx, (y1p - cyp) / ry, (-x1p - cxp) / rx, (-y1p - cyp) / ry);
    if (!fs && dt > 0) dt -= 2 * Math.PI; else if (fs && dt < 0) dt += 2 * Math.PI;
    var n = Math.max(1, Math.ceil(Math.abs(dt) / (Math.PI / 2) - 1e-9)), dd = dt / n, k = 4 / 3 * Math.tan(dd / 4);
    for (var i = 0; i < n; i++) {
      var a1 = t1 + i * dd, a2 = a1 + dd;
      var p = function (a) { var x = rx * Math.cos(a), y = ry * Math.sin(a); return [cp * x - sp * y + cx, sp * x + cp * y + cy]; };
      var q = function (a) { var x = -rx * Math.sin(a), y = ry * Math.cos(a); return [cp * x - sp * y, sp * x + cp * y]; };
      var P1 = p(a1), P2 = p(a2), D1 = q(a1), D2 = q(a2);
      out.push(['C', P1[0] + k * D1[0], P1[1] + k * D1[1], P2[0] - k * D2[0], P2[1] - k * D2[1], P2[0], P2[1]]);
    }
    return out;
  }
  function caminho(d) {
    var t = tokens(d), i = 0, cmd = '', x = 0, y = 0, sx = 0, sy = 0, px = null, py = null, out = [];
    function num() { return parseFloat(t[i++]); }
    while (i < t.length) {
      if (/[A-Za-z]/.test(t[i])) cmd = t[i++];
      var rel = cmd === cmd.toLowerCase(), C = cmd.toUpperCase(), a, b, c, dd, e1, f1;
      if (C === 'Z') { out.push(['Z']); x = sx; y = sy; px = py = null; continue; }
      if (C === 'M') { a = num(); b = num(); if (rel) { a += x; b += y; } x = sx = a; y = sy = b; out.push(['M', x, y]); cmd = rel ? 'l' : 'L'; px = py = null; }
      else if (C === 'L') { a = num(); b = num(); if (rel) { a += x; b += y; } x = a; y = b; out.push(['L', x, y]); px = py = null; }
      else if (C === 'H') { a = num(); if (rel) a += x; x = a; out.push(['L', x, y]); px = py = null; }
      else if (C === 'V') { a = num(); if (rel) a += y; y = a; out.push(['L', x, y]); px = py = null; }
      else if (C === 'C') { a = num(); b = num(); c = num(); dd = num(); e1 = num(); f1 = num(); if (rel) { a += x; b += y; c += x; dd += y; e1 += x; f1 += y; } out.push(['C', a, b, c, dd, e1, f1]); px = c; py = dd; x = e1; y = f1; }
      else if (C === 'S') { c = num(); dd = num(); e1 = num(); f1 = num(); if (rel) { c += x; dd += y; e1 += x; f1 += y; } a = px == null ? x : 2 * x - px; b = py == null ? y : 2 * y - py; out.push(['C', a, b, c, dd, e1, f1]); px = c; py = dd; x = e1; y = f1; }
      else if (C === 'Q') { a = num(); b = num(); e1 = num(); f1 = num(); if (rel) { a += x; b += y; e1 += x; f1 += y; } out.push(['C', x + 2 / 3 * (a - x), y + 2 / 3 * (b - y), e1 + 2 / 3 * (a - e1), f1 + 2 / 3 * (b - f1), e1, f1]); px = a; py = b; x = e1; y = f1; }
      else if (C === 'T') { e1 = num(); f1 = num(); if (rel) { e1 += x; f1 += y; } a = px == null ? x : 2 * x - px; b = py == null ? y : 2 * y - py; out.push(['C', x + 2 / 3 * (a - x), y + 2 / 3 * (b - y), e1 + 2 / 3 * (a - e1), f1 + 2 / 3 * (b - f1), e1, f1]); px = a; py = b; x = e1; y = f1; }
      else if (C === 'A') { var rx = num(), ry = num(), ph = num(), fa = num(), fs = num(); e1 = num(); f1 = num(); if (rel) { e1 += x; f1 += y; } arco(x, y, rx, ry, ph, fa, fs, e1, f1).forEach(function (s) { out.push(s); }); x = e1; y = f1; px = py = null; }
      else { i++; }
    }
    return out;
  }
  function visitSvg(svg, op, out) {
    Array.prototype.forEach.call(svg.querySelectorAll('*'), function (e) {
      var tag = e.tagName.toLowerCase();
      if (!/^(path|line|polyline|polygon|circle|ellipse|rect|text)$/.test(tag)) return;
      if (e.closest('defs,clipPath,mask,marker,pattern,symbol')) return;
      var o = op;
      for (var n = e; n && n !== svg; n = n.parentNode) {
        var c = getComputedStyle(n);
        if (c.display === 'none') return;
        o *= parseFloat(c.opacity);
      }
      if (o < 0.02) return;
      var cs = getComputedStyle(e), m = e.getScreenCTM();
      if (!m) return;
      var P = function (x, y) { return [r1(m.a * x + m.c * y + m.e - sr.left), r1(m.b * x + m.d * y + m.f - sr.top)]; };
      var esc = Math.sqrt(Math.abs(m.a * m.d - m.b * m.c));
      var fill = cs.fill === 'none' ? null : cor(cs.fill), stroke = cs.stroke === 'none' ? null : cor(cs.stroke);
      var fo = parseFloat(cs.fillOpacity), so = parseFloat(cs.strokeOpacity);
      var ln = null;
      if (stroke && parseFloat(cs.strokeWidth) > 0) {
        var da = cs.strokeDasharray, hid = false, dash = null;
        if (da && da !== 'none') {
          if (e.getAttribute('pathLength')) { hid = parseFloat(cs.strokeDashoffset) >= parseFloat(e.getAttribute('pathLength')) - 1e-6; }
          else { dash = 'dash'; }
        }
        if (!hid) ln = { w: r1(parseFloat(cs.strokeWidth) * esc), c: stroke.c, a: r1(stroke.a * so * o), d: dash, cap: cs.strokeLinecap };
        else if (!fill) return;
      }
      var fl = fill ? { c: fill.c, a: r1(fill.a * fo * o) } : null;
      if (!ln && !fl && tag !== 'text') return;
      var k = key(e);
      if (tag === 'text') {
        var r = rc(e), s = estilo(cs, o), ta = cs.textAnchor;
        s.s = r1(parseFloat(cs.fontSize) * esc);
        if (fill) { s.c = fill.c; s.a = r1(fill.a * fo * o); }
        var tx = e.textContent.replace(/\s+/g, ' ').trim();
        if (!tx || r.w < 0.5) return;
        out.push({ k: k, t: 'text', al: ta === 'middle' ? 'ctr' : ta === 'end' ? 'r' : 'l', lines: [{ x: r.x, y: r.y, w: r.w, h: r.h, runs: [{ t: s.up ? tx.toUpperCase() : tx, f: s.f, s: s.s, w: s.w, i: s.i, c: s.c, a: s.a, ls: s.ls }], nx: 0, sp: 0 }] });
        return;
      }
      var cm = [], tr = function (sg) { var q = [sg[0]]; for (var j = 1; j < sg.length; j += 2) { var p = P(sg[j], sg[j + 1]); q.push(p[0], p[1]); } return q; };
      var axis = Math.abs(m.b) < 1e-6 && Math.abs(m.c) < 1e-6;
      if (tag === 'circle' || tag === 'ellipse') {
        var cx = parseFloat(e.getAttribute('cx') || 0), cy = parseFloat(e.getAttribute('cy') || 0);
        var rx = parseFloat(e.getAttribute(tag === 'circle' ? 'r' : 'rx')), ry = parseFloat(e.getAttribute(tag === 'circle' ? 'r' : 'ry'));
        if (axis) { var c0 = P(cx - rx, cy - ry), c1 = P(cx + rx, cy + ry); out.push({ k: k, t: 'ell', x: Math.min(c0[0], c1[0]), y: Math.min(c0[1], c1[1]), w: Math.abs(c1[0] - c0[0]), h: Math.abs(c1[1] - c0[1]), fill: fl, ln: ln }); return; }
        cm = [['M', cx + rx, cy]]; arco(cx + rx, cy, rx, ry, 0, 0, 1, cx - rx, cy).forEach(function (s) { cm.push(s); }); arco(cx - rx, cy, rx, ry, 0, 0, 1, cx + rx, cy).forEach(function (s) { cm.push(s); }); cm.push(['Z']);
      } else if (tag === 'rect') {
        var x = parseFloat(e.getAttribute('x') || 0), y = parseFloat(e.getAttribute('y') || 0), w = parseFloat(e.getAttribute('width')), h = parseFloat(e.getAttribute('height'));
        var rr = parseFloat(e.getAttribute('rx') || e.getAttribute('ry') || 0);
        if (axis) { var a0 = P(x, y), a1 = P(x + w, y + h); var rw = Math.abs(a1[0] - a0[0]), rh = Math.abs(a1[1] - a0[1]), rs = Math.min(rr * esc, rw / 2, rh / 2); out.push({ k: k, t: 'box', x: Math.min(a0[0], a1[0]), y: Math.min(a0[1], a1[1]), w: rw, h: rh, r: [rs, rs, rs, rs], fill: fl, ln: ln }); return; }
        cm = [['M', x, y], ['L', x + w, y], ['L', x + w, y + h], ['L', x, y + h], ['Z']];
      } else if (tag === 'line') {
        cm = [['M', parseFloat(e.getAttribute('x1') || 0), parseFloat(e.getAttribute('y1') || 0)], ['L', parseFloat(e.getAttribute('x2') || 0), parseFloat(e.getAttribute('y2') || 0)]];
      } else if (tag === 'polyline' || tag === 'polygon') {
        var pts = (e.getAttribute('points') || '').trim().split(/[\s,]+/).map(parseFloat);
        for (var q = 0; q + 1 < pts.length; q += 2) cm.push([q ? 'L' : 'M', pts[q], pts[q + 1]]);
        if (tag === 'polygon') cm.push(['Z']);
      } else cm = caminho(e.getAttribute('d') || '');
      if (!cm.length) return;
      out.push({ k: k, t: 'path', cm: cm.map(tr), fill: fl, ln: ln });
    });
  }

  /* ---------- árvore ---------- */
  function visit(e, opAcc, out) {
    var cs = getComputedStyle(e);
    if (oculto(cs)) return;
    var op = opAcc * parseFloat(cs.opacity);
    if (op < 0.02) return;
    var tag = e.tagName.toLowerCase();
    if (tag === 'svg') { visitSvg(e, op, out); return; }
    if (tag === 'script' || tag === 'style') return;
    if (tag === 'img' && e.getAttribute('data-foto')) { var ri = rc(e); out.push({ k: key(e) + 'f', t: 'img', x: ri.x, y: ri.y, w: ri.w, h: ri.h, src: e.getAttribute('data-foto'), a: op }); return; }
    if (cs.display !== 'contents') emitBox(e, cs, op, out);
    var seg = [], nseg = 0;
    function flush() { emitTexto(e, cs, op, seg, out, nseg++); seg = []; }
    function rec(node) {
      for (var n = node.firstChild; n; n = n.nextSibling) {
        if (n.nodeType === 3) {
          if (n.textContent.length) seg.push({ node: n, s: estilo(getComputedStyle(node), op) });
        } else if (n.nodeType === 1) {
          var c2 = getComputedStyle(n);
          if (oculto(c2) || parseFloat(c2.opacity) < 0.02 && n !== e) continue;
          var tg = n.tagName.toLowerCase();
          if (c2.display === 'inline' && tg !== 'svg') {
            if (parseFloat(c2.opacity) < 1) { /* inline com opacidade própria: trata como bloco */ flush(); visit(n, op, out); }
            else rec(n);
          } else { flush(); visit(n, op, out); }
        }
      }
    }
    rec(e);
    flush();
  }

  /* ---------- varredura ---------- */
  var res = { slides: [] };
  slides.forEach(function (s, i) {
    window.seminario.go(i, 0, false);
    if (!s.__mat) { materializar(s); s.__mat = 1; }
    var m = maxStep(s), passos = [];
    for (var p = 0; p <= m; p++) {
      window.seminario.go(i, p, false);
      var out = [];
      out.push({ k: 'faixa', t: 'box', x: 0, y: 0, w: 8, h: 720, r: [0, 0, 0, 0], fill: { c: '00E6F3', a: 1 }, ln: null });
      visit(document.getElementById('secbar'), 1, out);
      visit(s, 1, out);
      passos.push(out);
    }
    res.slides.push({ i: i, sec: s.dataset.sec, cover: s.classList.contains('cover'), ms: m, passos: passos });
  });
  var pre = document.createElement('pre');
  pre.id = 'extr';
  pre.textContent = JSON.stringify(res);
  document.body.appendChild(pre);
})();
