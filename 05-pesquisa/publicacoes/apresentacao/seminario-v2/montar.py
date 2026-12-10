#!/usr/bin/env python3
"""Monta o HTML único do seminário (artigo v2) a partir de fonte/.

Só biblioteca padrão. Rodar de dentro do repositório:

    python3 -I 05-pesquisa/publicacoes/apresentacao/seminario-v2/montar.py                 # versão de 30 min -> seminario-v2.html
    python3 -I 05-pesquisa/publicacoes/apresentacao/seminario-v2/montar.py --versao 10     # versão de 10 min -> seminario-v2-10min.html
    python3 -I 05-pesquisa/publicacoes/apresentacao/seminario-v2/montar.py --so fc --saida /caminho/teste-fc.html

Peças:
  fonte/base.css     estilo comum (palco fixo de 1280x720, identidade visual da PUC-Rio, cores com significado fixo)
  fonte/fontes.css   Inter e Lora em base64 (@font-face), para o arquivo abrir sem rede
  fonte/brasao.png   brasão da PUC-Rio, embutido como data URI no lugar de __BRASAO__ em base.css
  fonte/motor.js     navegação, escala do palco, passos, barra de seções, #check
  fonte/slides.html  slides de conteúdo; {{anim:xx}} marca onde entra uma animação
  fonte/anim-xx.html uma animação por arquivo (<style>, <section>, <script>), ids com o prefixo xx-
  data-m10 em cada slide: "1" entra na versão de 10 min; "merge" e "0" ficam só nos 30 min (o conteúdo de "merge" entra no slide
  vizinho por trechos de comentário 10min, que só existem na versão de 10 min; os de 30min só na de 30)
  Cabeçalho: o montar.py envolve o primeiro <h1> de cada slide (menos a capa) em <div class="hd"> com a pílula da seção e põe o brasão.
  {{cit:chave|página|rótulo}} vira "Sobrenome et al. (ano), página", lido de latex/artigo-outlook-v2/refs.bib
  {{qr:endereço|rótulo}} vira um código QR em SVG (gerar_qr.py, sem biblioteca externa); {{foto:nome|descrição}} embute fonte/img/nome.png
"""
import argparse
import base64
import importlib.util
import json
import re
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
FONTE = RAIZ / "fonte"
BIB = RAIZ.parents[1] / "latex" / "artigo-outlook-v2" / "refs.bib"
SAIDA_PADRAO = RAIZ / "seminario-v2.html"
SAIDA_10MIN = RAIZ / "seminario-v2-10min.html"

# prefixo, título, seção da barra (usados só se o arquivo da animação ainda não existe)
ANIMS = [
    ("fc", "Das fórmulas ao corpus", "metodo"),
    ("hz", "O harness", "metodo"),
    ("an", "O que é uma skill", "metodo"),
    ("sk", "As skills, por etapa", "metodo"),
    ("sa", "Uma skill em ação: anotar-estudo", "metodo"),
    ("nk", "O que ainda não é skill", "metodo"),
    ("fs", "Ficha de leitura e síntese preliminar", "metodo"),
    ("ov", "Três ondas do vocabulário", "mapeamento"),
    ("pk", "Palavras-chave ao longo dos anos", "mapeamento"),
]

# seções da barra: chave de data-sec, rótulo (a barra e a pílula acima do título usam o mesmo texto)
SECOES = [("abertura", "Abertura"), ("metodo", "Método"), ("mapeamento", "Mapeamento"), ("estudos", "Estudos"), ("fechamento", "Fechamento")]

ACENTOS = {'"': "\u0308", "'": "\u0301", "`": "\u0300", "^": "\u0302", "~": "\u0303"}


def tex_para_texto(s):
    s = re.sub(r"\{\\ss\}", "ß", s)
    s = re.sub(r"\{\\c\{?([A-Za-z])\}?\}", lambda m: unicodedata.normalize("NFC", m.group(1) + "\u0327"), s)
    s = re.sub(r"\\c\s+([A-Za-z])", lambda m: unicodedata.normalize("NFC", m.group(1) + "\u0327"), s)
    s = re.sub(
        r"\{?\\([\"'`^~])\{?\\?([A-Za-z])\}?\}?",
        lambda m: unicodedata.normalize("NFC", m.group(2) + ACENTOS[m.group(1)]),
        s,
    )
    return re.sub(r"[{}]", "", s).strip()


def campo(corpo, nome):
    m = re.search(r"\b" + nome + r"\s*=\s*", corpo)
    if not m:
        return None
    i = m.end()
    if corpo[i] == "{":
        n, j = 1, i + 1
        while n and j < len(corpo):
            n += {"{": 1, "}": -1}.get(corpo[j], 0)
            j += 1
        return corpo[i + 1 : j - 1]
    m2 = re.match(r'"([^"]*)"|(\d+)', corpo[i:])
    return (m2.group(1) or m2.group(2)) if m2 else None


def ler_bib():
    texto = BIB.read_text(encoding="utf8")
    entradas = {}
    for bloco in re.split(r"\n(?=@)", texto):
        m = re.match(r"@\w+\{([^,\s]+),", bloco)
        if m:
            entradas[m.group(1)] = bloco
    return entradas


BIBS = ler_bib()


def rotulo(chave, pagina="", extra=""):
    bloco = BIBS.get(chave)
    if bloco is None:
        raise SystemExit(f"chave ausente em refs.bib: {chave}")
    autores = re.sub(r"\s+", " ", campo(bloco, "author") or "")
    ano = campo(bloco, "year") or "s.d."
    partes = [a.strip() for a in autores.split(" and ")]
    mais = partes[-1] == "others" or len(partes) > 2
    partes = [a for a in partes if a != "others"]
    sobrenomes = []
    for a in partes[:2]:
        a = tex_para_texto(a)
        sobrenomes.append(a.split(",")[0].strip() if "," in a else a.split()[-1])
    if len(partes) == 1 and not mais:
        nome = sobrenomes[0]
    elif len(partes) == 2 and not mais:
        nome = f"{sobrenomes[0]} e {sobrenomes[1]}"
    else:
        nome = f"{sobrenomes[0]} et al."
    ano_txt = f"{ano}, {extra}" if extra else ano
    return f"{nome} ({ano_txt})" + (f", {pagina}" if pagina else "")


def expandir_cit(html):
    def troca(m):
        chave, pagina, extra = (m.group(1), m.group(2) or "", m.group(3) or "")
        return f'<span class="cit">{rotulo(chave, pagina, extra)}</span>'

    return re.sub(r"\{\{cit:([^|}]+)(?:\|([^|}]*))?(?:\|([^}]*))?\}\}", troca, html)


def expandir_midia(html):
    """{{qr:endereço|rótulo}} vira o SVG do código QR; {{foto:nome|descrição}} embute fonte/img/nome.png como data URI."""
    # com python3 -I a pasta do script não entra no sys.path: o módulo vizinho é carregado pelo caminho
    spec = importlib.util.spec_from_file_location("gerar_qr", RAIZ / "gerar_qr.py")
    gerar_qr = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gerar_qr)

    def foto(m):
        dados = base64.b64encode((FONTE / "img" / f"{m.group(1)}.png").read_bytes()).decode()
        alt = (m.group(2) or "").replace("&", "&amp;").replace('"', "&quot;")
        return f'<img class="foto" data-foto="{m.group(1)}" alt="{alt}" src="data:image/png;base64,{dados}">'

    html = re.sub(r"\{\{qr:([^|}]+)(?:\|([^}]*))?\}\}", lambda m: gerar_qr.svg(m.group(1), m.group(2) or ""), html)
    return re.sub(r"\{\{foto:([\w-]+)(?:\|([^}]*))?\}\}", foto, html)


def ler(nome):
    return (FONTE / nome).read_text(encoding="utf8")


def fragmento(prefixo):
    arq = FONTE / f"anim-{prefixo}.html"
    if not arq.exists():
        return None
    t = arq.read_text(encoding="utf8")
    estilo = "\n".join(re.findall(r"<style>(.*?)</style>", t, re.S))
    secao = re.search(r"<section.*?</section>", t, re.S)
    js = "\n".join(re.findall(r"<script>(.*?)</script>", t, re.S))
    if not secao:
        raise SystemExit(f"{arq.name}: sem <section>")
    return estilo, secao.group(0), js


def placeholder(prefixo, titulo, sec):
    return (
        f'<section class="slide ph" data-sec="{sec}" data-m10="{1 if prefixo == "fc" else 0}">'
        f'<h1>▶ {titulo}</h1><p class="lede">Animação (placeholder): {prefixo}</p></section>'
    )


def aplicar_versao(html, versao):
    """Mantém só os trechos e slides da versão pedida ("30" ou "10")."""
    if versao == "10":
        html = re.sub(r"<!--30min-->.*?<!--/30min-->", "", html, flags=re.S)
        html = html.replace("<!--10min-->", "").replace("<!--/10min-->", "")
        secoes = re.findall(r"<section.*?</section>", html, re.S)
        mantidas = [s for s in secoes if re.match(r'<section[^>]*\bdata-m10="1"', s)]
        if not mantidas:
            raise SystemExit("nenhum slide marcado com data-m10=1")
        return "\n".join(mantidas)
    html = re.sub(r"<!--10min-->.*?<!--/10min-->", "", html, flags=re.S)
    return html.replace("<!--30min-->", "").replace("<!--/30min-->", "")


def moldura(html):
    """Pílula da seção, título e brasão em cada slide de conteúdo; a capa já traz o seu brasão."""
    rotulos = dict(SECOES)

    def secao(m):
        abre, corpo = m.group(1), m.group(2)
        if re.search(r'class="[^"]*\bcover\b', abre):
            return m.group(0)
        sec = re.search(r'data-sec="(\w+)"', abre)
        rot = rotulos[sec.group(1)] if sec else ""
        corpo = re.sub(
            r"(<h1[^>]*>.*?</h1>)",
            lambda h: f'<div class="hd"><span class="eyebrow">{rot}</span>{h.group(1)}</div><i class="emb"></i>',
            corpo,
            count=1,
            flags=re.S,
        )
        return f"{abre}{corpo}</section>"

    html = re.sub(r"(<section[^>]*>)(.*?)</section>", secao, html, flags=re.S)
    return re.sub(r'(<footer class="fonte">)(Fonte[^:<]{0,30}:)', r"\1<b>\2</b>", html)


def montar(so=None, versao="30"):
    brasao = "data:image/png;base64," + base64.b64encode((FONTE / "brasao.png").read_bytes()).decode()
    css = ler("base.css").replace("__BRASAO__", brasao)
    fontes = ler("fontes.css")
    js_anim = []
    slides_html = ler("slides.html")
    estilos_anim = []

    def troca_anim(m):
        prefixo = m.group(1)
        if so and prefixo != so:
            return ""
        frag = fragmento(prefixo)
        if frag is None:
            titulo, sec = next((t, s) for p, t, s in ANIMS if p == prefixo)
            return placeholder(prefixo, titulo, sec)
        estilo, secao, js = frag
        estilos_anim.append(estilo)
        js_anim.append(js)
        return secao

    slides_html = re.sub(r"\{\{anim:(\w+)\}\}", troca_anim, slides_html)
    if so:
        # só a animação pedida: descarta os demais slides
        achados = re.findall(r"<section.*?</section>", slides_html, re.S)
        slides_html = "\n".join(s for s in achados if f'data-anim="{so}"' in s)
        if not slides_html:
            raise SystemExit(f"animação {so} não encontrada")
    if not so:
        slides_html = aplicar_versao(slides_html, versao)
    slides_html = moldura(expandir_midia(expandir_cit(slides_html)))
    motor = ler("motor.js")
    titulo_doc = "Seminário INF2790: Technology Outlook" + (", versão de 10 minutos" if versao == "10" else "")
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titulo_doc}</title>
<style>
{fontes}
{css}
{chr(10).join(estilos_anim)}
</style>
</head>
<body>
<div id="stage">
{slides_html}
</div>
<script>window.ANIM = {{}}; window.SECS = {json.dumps(SECOES, ensure_ascii=False)};</script>
<script>
{chr(10).join(js_anim)}
</script>
<script>
{motor}
</script>
</body>
</html>
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--so", choices=[p for p, _, _ in ANIMS], help="gera só a animação indicada (para testar isolada)")
    ap.add_argument("--versao", choices=["30", "10"], default="30", help="duração planejada da fala (padrão: 30)")
    ap.add_argument("--saida", type=Path, default=None)
    args = ap.parse_args()
    if args.so and args.versao == "10":
        raise SystemExit("--so e --versao 10 não combinam: --so gera só a animação, sem escolher slides")
    padrao = SAIDA_10MIN if args.versao == "10" else SAIDA_PADRAO
    saida = args.saida or (padrao if not args.so else RAIZ / f"teste-{args.so}.html")
    saida.write_text(montar(args.so, args.versao), encoding="utf8")
    print(f"gravado: {saida} ({saida.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    sys.exit(main())
