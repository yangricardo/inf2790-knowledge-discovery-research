#!/usr/bin/env python3
"""Exporta o seminário (HTML) para .pptx com formas nativas, que o Google Slides converte ao importar.

Só biblioteca padrão e o Chrome (o mesmo dos testes). Rodar de dentro do repositório:

    python3 -I 05-pesquisa/publicacoes/apresentacao/seminario-v2/exportar_slides.py --versao 30
    python3 -I 05-pesquisa/publicacoes/apresentacao/seminario-v2/exportar_slides.py --versao 10
    python3 -I .../exportar_slides.py --versao 30 --so 15,20 --saida /caminho/piloto.pptx      # só alguns slides (piloto)
    python3 -I .../exportar_slides.py --versao 30 --quadros                                    # um slide por passo, sem animação

Como funciona:
  1. monta o HTML do seminário na versão pedida (montar.py) e injeta fonte/extrair-dom.js; o Chrome headless percorre cada slide e cada
     passo e devolve primitivas em px do palco de 1280x720 (caixas, linhas de texto com estilo, traçados e elementos de SVG, brasão);
  2. este arquivo junta os passos de cada slide numa só lista de formas (cada forma sabe em que passos aparece) e escreve o OOXML:
     texto em caixas editáveis (parágrafo com largura segura para a mesma quebra de linha; se não houver largura segura, quebras explícitas),
     caixas com cantos, traçados em custGeom, brasão e fotos como imagem;
  3. cada passo que entra ou sai vira uma animação de esmaecer, por clique; com --quadros, cada passo vira um slide.

Limites conhecidos: sombras dos cartões e cortes por overflow não são exportados; o negrito de peso 600 vira negrito comum.
"""
import argparse
import html
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
FONTE = RAIZ / "fonte"
PXE = 9525  # EMU por px (1280 px = 12192000 EMU)
FONTES_OK = {"Inter", "Lora"}
FOLGA = 1.03  # folga de largura em caixas de uma linha


def e(px):
    return int(round(px * PXE))


def esc(s):
    return html.escape(s, quote=False)


# ---------------------------------------------------------------- extração
def chrome():
    for c in (os.environ.get("CHROME"), "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", shutil.which("google-chrome"), shutil.which("chromium")):
        if c and Path(c).exists():
            return c
    raise SystemExit("Chrome não encontrado (defina CHROME com o caminho do executável)")


def extrair(versao):
    saida = Path(tempfile.mkdtemp(prefix="extrair-"))
    deck = saida / "deck.html"
    subprocess.run([sys.executable, "-I", str(RAIZ / "montar.py"), "--versao", versao, "--saida", str(deck)], check=True, capture_output=True)
    js = (FONTE / "extrair-dom.js").read_text(encoding="utf8")
    t = deck.read_text(encoding="utf8").replace("</body>", '<script>window.addEventListener("load",function(){setTimeout(function(){\n' + js + "\n},300)});</script></body>")
    deck.write_text(t, encoding="utf8")
    r = subprocess.run(
        [chrome(), "--headless=new", "--disable-gpu", "--window-size=1280,720", "--virtual-time-budget=180000", "--dump-dom", f"file://{deck}"],
        capture_output=True, text=True, timeout=600,
    )
    i = r.stdout.rfind('<pre id="extr">')
    if i < 0:
        raise SystemExit("o extrator não devolveu resultado")
    j = r.stdout.find("</pre>", i)
    dados = json.loads(html.unescape(r.stdout[i + 15 : j]))
    shutil.rmtree(saida, ignore_errors=True)
    return dados


# ---------------------------------------------------------------- junção dos passos
def unir(passos):
    """Une as listas de primitivas dos passos: cada primitiva única guarda o conjunto de passos em que aparece, na ordem do DOM."""
    mestre, idx = [], {}
    for p, lista in enumerate(passos):
        ancora = -1
        for prim in lista:
            sig = json.dumps(prim, sort_keys=True)
            if sig in idx:
                ancora = mestre.index(idx[sig])
                idx[sig]["passos"].add(p)
                continue
            novo = {"prim": prim, "passos": {p}}
            idx[sig] = novo
            mestre.insert(ancora + 1, novo)
            ancora += 1
    return mestre


def intervalos(passos):
    s = sorted(passos)
    out, ini, ant = [], s[0], s[0]
    for v in s[1:]:
        if v != ant + 1:
            out.append((ini, ant))
            ini = v
        ant = v
    out.append((ini, ant))
    return out


# ---------------------------------------------------------------- OOXML
NS = (
    'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
    'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
    'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"'
)


def cor(c, a=1.0):
    al = "" if a >= 0.995 else f'<a:alpha val="{int(round(max(0, a) * 100000))}"/>'
    return f'<a:srgbClr val="{c}">{al}</a:srgbClr>' if al else f'<a:srgbClr val="{c}"/>'


def preench(f):
    return "<a:noFill/>" if not f else f"<a:solidFill>{cor(f['c'], f['a'])}</a:solidFill>"


def linha(ln, redondo=False):
    if not ln:
        return "<a:ln><a:noFill/></a:ln>"
    cap = {"round": "rnd", "square": "sq"}.get(ln.get("cap"), "flat")
    dash = f'<a:prstDash val="{ln["d"]}"/>' if ln.get("d") else ""
    junta = "<a:round/>" if redondo else ""
    return f'<a:ln w="{max(1, e(ln["w"]))}" cap="{cap}"><a:solidFill>{cor(ln["c"], ln["a"])}</a:solidFill>{dash}{junta}</a:ln>'


def xfrm(x, y, w, h):
    return f'<a:xfrm><a:off x="{e(x)}" y="{e(y)}"/><a:ext cx="{max(0, e(w))}" cy="{max(0, e(h))}"/></a:xfrm>'


def caminho_xml(cm, x0, y0, w, h, fechar_auto=False, sem_preench=False):
    """cm: lista de ['M',x,y] ['L',x,y] ['C',x1,y1,x2,y2,x,y] ['Z'] em px do palco; x0,y0 origem da caixa; w,h em px."""
    pt = lambda x, y: f'<a:pt x="{e(x - x0)}" y="{e(y - y0)}"/>'
    corpo = []
    for s in cm:
        if s[0] == "M":
            corpo.append(f"<a:moveTo>{pt(s[1], s[2])}</a:moveTo>")
        elif s[0] == "L":
            corpo.append(f"<a:lnTo>{pt(s[1], s[2])}</a:lnTo>")
        elif s[0] == "C":
            corpo.append(f"<a:cubicBezTo>{pt(s[1], s[2])}{pt(s[3], s[4])}{pt(s[5], s[6])}</a:cubicBezTo>")
        elif s[0] == "Z":
            corpo.append("<a:close/>")
    nf = ' fill="none"' if sem_preench else ""
    return (
        '<a:custGeom><a:avLst/><a:gdLst/><a:ahLst/><a:cxnLst/><a:rect l="0" t="0" r="r" b="b"/>'
        f'<a:pathLst><a:path w="{max(1, e(w))}" h="{max(1, e(h))}"{nf}>{"".join(corpo)}</a:path></a:pathLst></a:custGeom>'
    )


def retangulo_arredondado(x, y, w, h, r):
    """Caminho de um retângulo com raios [tl, tr, br, bl] (arcos como curvas de Bézier)."""
    tl, tr, br, bl = r
    k = 0.5523
    cm = [["M", x + tl, y], ["L", x + w - tr, y]]
    if tr:
        cm.append(["C", x + w - tr + tr * k, y, x + w, y + tr - tr * k, x + w, y + tr])
    cm.append(["L", x + w, y + h - br])
    if br:
        cm.append(["C", x + w, y + h - br + br * k, x + w - br + br * k, y + h, x + w - br, y + h])
    cm.append(["L", x + bl, y + h])
    if bl:
        cm.append(["C", x + bl - bl * k, y + h, x, y + h - bl + bl * k, x, y + h - bl])
    cm.append(["L", x, y + tl])
    if tl:
        cm.append(["C", x, y + tl - tl * k, x + tl - tl * k, y, x + tl, y])
    cm.append(["Z"])
    return cm


class Slide:
    def __init__(self):
        self.formas = []  # xml de cada forma, na ordem
        self.rels = []  # (rId, alvo) de imagens
        self.n = 1  # próximo id
        self.com_texto = {}  # spid -> tem preenchimento

    def novo_id(self):
        self.n += 1
        return self.n

    def add(self, xml_fn):
        sid = self.novo_id()
        self.formas.append(xml_fn(sid))
        return sid


def sp(sid, nome, geom, fill, ln, tx="", redondo=False, txbox=False):
    c = ' txBox="1"' if txbox else ""
    return (
        f'<p:sp><p:nvSpPr><p:cNvPr id="{sid}" name="{esc(nome)}"/><p:cNvSpPr{c}/><p:nvPr/></p:nvSpPr>'
        f"<p:spPr>{geom}{fill}{ln}</p:spPr>{tx}</p:sp>"
    )


def forma_caixa(prim, nome):
    x, y, w, h = prim["x"], prim["y"], prim["w"], prim["h"]
    r = prim.get("r") or [0, 0, 0, 0]
    fill, ln = preench(prim.get("fill")), linha(prim.get("ln"))
    menor = min(w, h)
    if not any(r):
        geom = xfrm(x, y, w, h) + '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'
    elif max(r) - min(r) < 0.5:
        adj = int(round(min(0.5, r[0] / menor) * 100000)) if menor else 0
        geom = xfrm(x, y, w, h) + f'<a:prstGeom prst="roundRect"><a:avLst><a:gd name="adj" fmla="val {adj}"/></a:avLst></a:prstGeom>'
    else:
        geom = xfrm(x, y, w, h) + caminho_xml(retangulo_arredondado(x, y, w, h, r), x, y, w, h)
    return lambda sid: sp(sid, nome, geom, fill, ln)


def forma_elipse(prim, nome):
    geom = xfrm(prim["x"], prim["y"], prim["w"], prim["h"]) + '<a:prstGeom prst="ellipse"><a:avLst/></a:prstGeom>'
    return lambda sid: sp(sid, nome, geom, preench(prim.get("fill")), linha(prim.get("ln")))


def forma_caminho(prim, nome):
    xs, ys = [], []
    for s in prim["cm"]:
        v = s[1:]
        xs += v[0::2]
        ys += v[1::2]
    ln = prim.get("ln")
    pad = (ln["w"] / 2 if ln else 0)
    x0, y0, x1, y1 = min(xs), min(ys), max(xs), max(ys)
    w, h = x1 - x0, y1 - y0
    if w < 1:
        x0, w = x0 - 0.5, 1
    if h < 1:
        y0, h = y0 - 0.5, 1
    geom = xfrm(x0, y0, w, h) + caminho_xml(prim["cm"], x0, y0, w, h, sem_preench=not prim.get("fill"))
    return lambda sid: sp(sid, nome, geom, preench(prim.get("fill")), linha(ln, redondo=True))


def run_xml(r):
    fam = r["f"] if r["f"] in FONTES_OK else "Inter"
    sz = max(100, int(round(r["s"] * 75)))
    b = "1" if r["w"] >= 600 else "0"
    i = "1" if r["i"] else "0"
    spc = int(round(r["ls"] * 75))
    return (
        f'<a:rPr lang="pt-BR" sz="{sz}" b="{b}" i="{i}" spc="{spc}" dirty="0"><a:solidFill>{cor(r["c"], r["a"])}</a:solidFill>'
        f'<a:latin typeface="{fam}"/><a:ea typeface="{fam}"/><a:cs typeface="{fam}"/></a:rPr>'
    )


def forma_texto(prim, nome):
    ls = prim["lines"]
    n = len(ls)
    al = prim["al"]
    xmin = min(l["x"] for l in ls)
    xmax = max(l["x"] + l["w"] for l in ls)
    maxw = xmax - xmin
    base = 1.2 * max(r["s"] for r in ls[0]["runs"])  # no Google Slides, 100% de espaçamento = 1,2 vez o corpo (medido no piloto)
    y = ls[0]["y"]
    quebras = False
    pct = 100000
    passo = base
    if n == 1:
        W = maxw * FOLGA + 2
        wrap = "none"
    else:
        passo = (ls[-1]["y"] - ls[0]["y"]) / (n - 1)
        if passo > 0 and abs(passo / base - 1) > 0.01:
            pct = int(round(passo / base * 100000))
            # abaixo de 100% o destino sobe a primeira linha; acima de 100% ela fica no topo (medido no piloto)
            y += max(0.0, 1 - passo / base) * base
        baixo = maxw * 1.012 + 0.5
        cima = min((l["w"] + l["sp"] + l["nx"]) for l in ls[:-1] if l["nx"] > 0) if any(l["nx"] > 0 for l in ls[:-1]) else 1e9
        cima = cima * 0.992
        if baixo < cima and cima < 1e8:
            W = (baixo + min(cima, baixo + 60)) / 2
            wrap = "square"
        elif cima >= 1e8:
            W = baixo + 20
            wrap = "square"
        else:
            W = maxw * FOLGA + 2
            wrap = "none"
            quebras = True
    if al == "ctr":
        x = (xmin + xmax) / 2 - W / 2
    elif al == "r":
        x = xmax - W
    else:
        x = xmin
    H = (ls[-1]["y"] + ls[-1]["h"]) - ls[0]["y"] + 2
    spc_xml = f'<a:lnSpc><a:spcPct val="{pct}"/></a:lnSpc>' if pct != 100000 else ""
    pars = []
    runs = []
    for k, l in enumerate(ls):
        for r in l["runs"]:
            runs.append(f"<a:r>{run_xml(r)}<a:t>{esc(r['t'])}</a:t></a:r>")
        if k < n - 1:
            ult = l["runs"][-1]["t"]
            if quebras:
                runs.append(f"<a:br>{run_xml(l['runs'][-1])}</a:br>")
            elif not re.search(r"[-–]$", ult):
                # a quebra do Chrome foi num espaço: o parágrafo precisa dele
                runs.append(f"<a:r>{run_xml(l['runs'][-1])}<a:t> </a:t></a:r>")
    pars.append(f'<a:p><a:pPr algn="{al}">{spc_xml}<a:spcBef><a:spcPts val="0"/></a:spcBef></a:pPr>{"".join(runs)}</a:p>')
    tx = (
        f'<p:txBody><a:bodyPr wrap="{wrap}" lIns="0" tIns="0" rIns="0" bIns="0" anchor="t" rtlCol="0"><a:noAutofit/></a:bodyPr><a:lstStyle/>{"".join(pars)}</p:txBody>'
    )
    geom = xfrm(x, y, W, H) + '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'
    return lambda sid: sp(sid, nome, geom, "<a:noFill/>", "<a:ln><a:noFill/></a:ln>", tx=tx, txbox=True)


def forma_imagem(prim, nome, slide):
    rid = f"rId{len(slide.rels) + 2}"
    slide.rels.append((rid, f"../media/{prim['src']}.png"))
    x, y, w, h = prim["x"], prim["y"], prim["w"], prim["h"]
    return lambda sid: (
        f'<p:pic><p:nvPicPr><p:cNvPr id="{sid}" name="{esc(nome)}"/><p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr/></p:nvPicPr>'
        f'<p:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>'
        f'<p:spPr>{xfrm(x, y, w, h)}<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>'
    )


def construir(prim, nome, slide):
    t = prim["t"]
    if t == "box":
        return forma_caixa(prim, nome)
    if t == "ell":
        return forma_elipse(prim, nome)
    if t == "path":
        return forma_caminho(prim, nome)
    if t == "text":
        return forma_texto(prim, nome)
    if t == "img":
        return forma_imagem(prim, nome, slide)
    raise ValueError(t)


def efeito(sid, spid, entra, primeiro, grp):
    tipo = "entr" if entra else "exit"
    nodo = "clickEffect" if primeiro else "withEffect"
    vis = "visible" if entra else "hidden"
    atraso = 0 if entra else 499
    transicao = "in" if entra else "out"
    return (
        f'<p:par><p:cTn id="{sid}" presetID="10" presetClass="{tipo}" presetSubtype="0" fill="hold" {grp}nodeType="{nodo}">'
        '<p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
        f'<p:set><p:cBhvr><p:cTn id="{sid + 1}" dur="1" fill="hold"><p:stCondLst><p:cond delay="{atraso}"/></p:stCondLst></p:cTn>'
        f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr>'
        f'<p:to><p:strVal val="{vis}"/></p:to></p:set>'
        f'<p:animEffect transition="{transicao}" filter="fade"><p:cBhvr><p:cTn id="{sid + 2}" dur="500"/>'
        f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cBhvr></p:animEffect>'
        "</p:childTnLst></p:cTn></p:par>"
    )


def timing(cliques, texto_ids):
    """cliques: {n: [(spid, entra)]}; devolve o <p:timing>."""
    if not cliques:
        return ""
    cid = 3
    pares = []
    for n in sorted(cliques):
        ef = []
        for k, (spid, entra) in enumerate(cliques[n]):
            grp = 'grpId="0" ' if spid in texto_ids else ""
            ef.append(efeito(cid + 3, spid, entra, k == 0, grp))
            cid += 3
        pares.append(
            f'<p:par><p:cTn id="{cid + 1}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst>'
            f'<p:par><p:cTn id="{cid + 2}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>{"".join(ef)}</p:childTnLst></p:cTn></p:par>'
            "</p:childTnLst></p:cTn></p:par>"
        )
        cid += 3
    animados = sorted({spid for l in cliques.values() for spid, _ in l} & texto_ids)
    bld = "".join(f'<p:bldP spid="{s}" grpId="0" animBg="1"/>' for s in animados)
    bld = f"<p:bldLst>{bld}</p:bldLst>" if bld else ""
    return (
        '<p:timing><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>'
        '<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>'
        + "".join(pares)
        + "</p:childTnLst></p:cTn>"
        '<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
        '<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst>'
        "</p:seq></p:childTnLst></p:cTn></p:par></p:tnLst>" + bld + "</p:timing>"
    )


def slide_xml(sl, cliques=None, texto_ids=None):
    tm = timing(cliques or {}, texto_ids or set())
    return (
        f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:sld {NS}><p:cSld><p:bg><p:bgPr><a:solidFill><a:srgbClr val="FFFFFF"/></a:solidFill><a:effectLst/></p:bgPr></p:bg>'
        '<p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
        '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>'
        + "".join(sl.formas)
        + f"</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>{tm}</p:sld>"
    )


def slide_rels(sl):
    r = '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>'
    for rid, alvo in sl.rels:
        r += f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="{alvo}"/>'
    return f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">{r}</Relationships>'


# ---------------------------------------------------------------- slides a partir dos dados
def slide_animado(dados_slide, nome_slide):
    mestre = unir(dados_slide["passos"])
    m = dados_slide["ms"]
    sl = Slide()
    cliques, texto_ids = {}, set()
    for k, item in enumerate(mestre):
        prim = item["prim"]
        nome = f"{nome_slide} · f{k + 1}"
        spid = sl.add(construir(prim, nome, sl))
        if prim["t"] == "text":
            texto_ids.add(spid)
        for a, b in intervalos(item["passos"]):
            if a > 0:
                cliques.setdefault(a, []).append((spid, True))
            if b < m:
                cliques.setdefault(b + 1, []).append((spid, False))
    return sl, cliques, texto_ids


def slide_quadro(lista, nome_slide):
    sl = Slide()
    for k, prim in enumerate(lista):
        sl.add(construir(prim, f"{nome_slide} · f{k + 1}", sl))
    return sl


# ---------------------------------------------------------------- pacote
THEME = (
    f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="PUC-Rio"><a:themeElements>'
    '<a:clrScheme name="PUC-Rio"><a:dk1><a:srgbClr val="1A1A1A"/></a:dk1><a:lt1><a:srgbClr val="FFFFFF"/></a:lt1><a:dk2><a:srgbClr val="005C63"/></a:dk2><a:lt2><a:srgbClr val="E1F3F4"/></a:lt2>'
    '<a:accent1><a:srgbClr val="00A3AC"/></a:accent1><a:accent2><a:srgbClr val="2457C5"/></a:accent2><a:accent3><a:srgbClr val="2E8B3D"/></a:accent3>'
    '<a:accent4><a:srgbClr val="E09A00"/></a:accent4><a:accent5><a:srgbClr val="C2412F"/></a:accent5><a:accent6><a:srgbClr val="5B6670"/></a:accent6>'
    '<a:hlink><a:srgbClr val="2457C5"/></a:hlink><a:folHlink><a:srgbClr val="5B6670"/></a:folHlink></a:clrScheme>'
    '<a:fontScheme name="PUC-Rio"><a:majorFont><a:latin typeface="Lora"/><a:ea typeface=""/><a:cs typeface=""/></a:majorFont><a:minorFont><a:latin typeface="Inter"/><a:ea typeface=""/><a:cs typeface=""/></a:minorFont></a:fontScheme>'
    '<a:fmtScheme name="PUC-Rio"><a:fillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:fillStyleLst>'
    '<a:lnStyleLst><a:ln w="6350"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln><a:ln w="12700"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln><a:ln w="19050"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln></a:lnStyleLst>'
    '<a:effectStyleLst><a:effectStyle><a:effectLst/></a:effectStyle><a:effectStyle><a:effectLst/></a:effectStyle><a:effectStyle><a:effectLst/></a:effectStyle></a:effectStyleLst>'
    '<a:bgFillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:bgFillStyleLst></a:fmtScheme>'
    "</a:themeElements></a:theme>"
)
ARV = '<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>'
MASTER = (
    f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:sldMaster {NS}><p:cSld><p:bg><p:bgPr><a:solidFill><a:srgbClr val="FFFFFF"/></a:solidFill><a:effectLst/></p:bgPr></p:bg><p:spTree>{ARV}</p:spTree></p:cSld>'
    '<p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/>'
    '<p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/></p:sldLayoutIdLst>'
    '<p:txStyles><p:titleStyle><a:lvl1pPr><a:defRPr sz="4000"/></a:lvl1pPr></p:titleStyle><p:bodyStyle><a:lvl1pPr><a:defRPr sz="1800"/></a:lvl1pPr></p:bodyStyle><p:otherStyle><a:lvl1pPr><a:defRPr sz="1800"/></a:lvl1pPr></p:otherStyle></p:txStyles></p:sldMaster>'
)
LAYOUT = (
    f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:sldLayout {NS} type="blank" preserve="1"><p:cSld name="Em branco"><p:spTree>{ARV}</p:spTree></p:cSld>'
    '<p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sldLayout>'
)
REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"


def pacote(saida, slides, titulo):
    """slides: lista de (Slide, cliques, texto_ids)."""
    n = len(slides)
    ct = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Default Extension="png" ContentType="image/png"/>'
        '<Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>'
        '<Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>'
        '<Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>'
        '<Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>'
        '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>'
        '<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>'
        + "".join(f'<Override PartName="/ppt/slides/slide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>' for i in range(1, n + 1))
        + "</Types>"
    )
    rels = (
        f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        f'<Relationship Id="rId1" Type="{REL}/officeDocument" Target="ppt/presentation.xml"/>'
        '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>'
        f'<Relationship Id="rId3" Type="{REL}/extended-properties" Target="docProps/app.xml"/></Relationships>'
    )
    pres = (
        f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:presentation {NS}><p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/></p:sldMasterIdLst>'
        "<p:sldIdLst>" + "".join(f'<p:sldId id="{255 + i}" r:id="rId{i + 1}"/>' for i in range(1, n + 1)) + "</p:sldIdLst>"
        '<p:sldSz cx="12192000" cy="6858000"/><p:notesSz cx="6858000" cy="9144000"/></p:presentation>'
    )
    prels = (
        f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="{REL}/slideMaster" Target="slideMasters/slideMaster1.xml"/>'
        + "".join(f'<Relationship Id="rId{i + 1}" Type="{REL}/slide" Target="slides/slide{i}.xml"/>' for i in range(1, n + 1))
        + f'<Relationship Id="rId{n + 2}" Type="{REL}/theme" Target="theme/theme1.xml"/></Relationships>'
    )
    mrels = (
        f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="{REL}/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>'
        f'<Relationship Id="rId2" Type="{REL}/theme" Target="../theme/theme1.xml"/></Relationships>'
    )
    lrels = f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="{REL}/slideMaster" Target="../slideMasters/slideMaster1.xml"/></Relationships>'
    core = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/" '
        'xmlns:dcterms="http://purl.org/dc/terms/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
        f"<dc:title>{esc(titulo)}</dc:title><dc:creator>Grupo 4</dc:creator></cp:coreProperties>"
    )
    app = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"><Application>exportar_slides.py</Application></Properties>'
    with zipfile.ZipFile(saida, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", ct)
        z.writestr("_rels/.rels", rels)
        z.writestr("docProps/core.xml", core)
        z.writestr("docProps/app.xml", app)
        z.writestr("ppt/presentation.xml", pres)
        z.writestr("ppt/_rels/presentation.xml.rels", prels)
        z.writestr("ppt/slideMasters/slideMaster1.xml", MASTER)
        z.writestr("ppt/slideMasters/_rels/slideMaster1.xml.rels", mrels)
        z.writestr("ppt/slideLayouts/slideLayout1.xml", LAYOUT)
        z.writestr("ppt/slideLayouts/_rels/slideLayout1.xml.rels", lrels)
        z.writestr("ppt/theme/theme1.xml", THEME)
        z.writestr("ppt/media/brasao.png", (FONTE / "brasao.png").read_bytes())
        for alvo in sorted({a for sl, _, _ in slides for _, a in sl.rels} - {"../media/brasao.png"}):
            nome = alvo.rsplit("/", 1)[-1]  # fotos dos slides, de fonte/img/
            z.writestr(f"ppt/media/{nome}", (FONTE / "img" / nome).read_bytes())
        for i, (sl, cliques, textos) in enumerate(slides, 1):
            z.writestr(f"ppt/slides/slide{i}.xml", slide_xml(sl, cliques, textos))
            z.writestr(f"ppt/slides/_rels/slide{i}.xml.rels", slide_rels(sl))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--versao", choices=["30", "10"], default="30")
    ap.add_argument("--so", default="", help="números dos slides (1 a N), separados por vírgula; vazio = todos")
    ap.add_argument("--quadros", action="store_true", help="um slide por passo, sem animação")
    ap.add_argument("--saida", type=Path, default=None)
    ap.add_argument("--dados", type=Path, default=None, help="usa um JSON de extração já gravado em vez de rodar o Chrome")
    ap.add_argument("--gravar-dados", type=Path, default=None, help="grava o JSON da extração (para depurar)")
    a = ap.parse_args()
    dados = json.loads(a.dados.read_text()) if a.dados else extrair(a.versao)
    if a.gravar_dados:
        a.gravar_dados.write_text(json.dumps(dados))
    quais = {int(v) for v in a.so.split(",") if v.strip()} if a.so else None
    slides = []
    for s in dados["slides"]:
        num = s["i"] + 1
        if quais and num not in quais:
            continue
        nome = f"Slide {num}"
        if a.quadros:
            for p, lista in enumerate(s["passos"]):
                slides.append((slide_quadro(lista, f"{nome}.{p}"), None, None))
        else:
            sl, cl, tx = slide_animado(s, nome)
            slides.append((sl, cl, tx))
    titulo = "Seminário INF2790: Technology Outlook" + (" (10 min)" if a.versao == "10" else " (30 min)")
    saida = a.saida or (RAIZ / "google-slides" / f"seminario-{a.versao}min.pptx")
    saida.parent.mkdir(parents=True, exist_ok=True)
    pacote(saida, slides, titulo)
    print(f"gravado: {saida} ({saida.stat().st_size / 1024:.0f} KB, {len(slides)} slides)")


if __name__ == "__main__":
    sys.exit(main())
