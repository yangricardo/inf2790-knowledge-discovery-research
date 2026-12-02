"""Gráficos em SVG, só com a biblioteca padrão. Uma cor para quantidade, uma rampa da mesma cor para o mapa de calor;
o fundo é sempre claro, porque o arquivo é mostrado como imagem e não enxerga o tema do site."""
from xml.sax.saxutils import escape

LARGURA = 760
MARGEM = 20
TINTA, TINTA2, GRADE, BASE = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
COR, COR_CLARA = "#257de0", "#84b9f3"
RAMPA = ("#cce3fd", "#b6d5f8", "#9dc8f7", "#84b9f3", "#6aabf1", "#519ced", "#338ced", "#257de0", "#2370cd", "#1b64be",
         "#1757ac", "#0f4a96", "#0e3d7e")
VAZIO = "#f4f4f4"
FONTE = "system-ui, -apple-system, 'Segoe UI', sans-serif"


def numero(n) -> str:
    return f"{n:,}".replace(",", ".")


def porcento(x: float, casas: int = 0) -> str:
    return f"{x * 100:.{casas}f}%".replace(".", ",")


def cortar(texto: str, maximo: int) -> str:
    return texto if len(texto) <= maximo else texto[: maximo - 1].rstrip() + "…"


def texto(x, y, conteudo, tam=12, cor=TINTA, ancora="start", peso=400, extra="") -> str:
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{tam}" fill="{cor}" text-anchor="{ancora}" '
            f'font-weight="{peso}"{extra}>{escape(str(conteudo))}</text>')


def retangulo(x, y, w, h, cor, dica="") -> str:
    titulo = f"<title>{escape(dica)}</title>" if dica else ""
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{max(h, 0):.1f}" fill="{cor}">{titulo}</rect>'


def barra_direita(x, y, w, h, cor, dica="") -> str:
    """Barra horizontal com a ponta dos dados arredondada e a base reta."""
    r = min(4.0, w, h / 2)
    titulo = f"<title>{escape(dica)}</title>" if dica else ""
    return (f'<path fill="{cor}" d="M{x:.1f},{y:.1f}h{max(w - r, 0):.1f}q{r:.1f},0 {r:.1f},{r:.1f}v{h - 2 * r:.1f}'
            f'q0,{r:.1f} {-r:.1f},{r:.1f}h{-max(w - r, 0):.1f}z">{titulo}</path>')


def coluna(x, y, w, h, cor, dica="") -> str:
    r = min(4.0, h, w / 2)
    titulo = f"<title>{escape(dica)}</title>" if dica else ""
    return (f'<path fill="{cor}" d="M{x:.1f},{y + h:.1f}v{-max(h - r, 0):.1f}q0,{-r:.1f} {r:.1f},{-r:.1f}h{w - 2 * r:.1f}'
            f'q{r:.1f},0 {r:.1f},{r:.1f}v{max(h - r, 0):.1f}z">{titulo}</path>')


def moldura(titulo: str, subtitulo: str, corpo: list, altura: float, rodape: str, largura: int = LARGURA) -> str:
    total = altura + (26 if rodape else 8)
    partes = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {largura} {total:.0f}" width="{largura}" '
              f'height="{total:.0f}" role="img" font-family="{FONTE}">',
              f"<title>{escape(titulo)}</title>", f"<desc>{escape(subtitulo)}</desc>",
              f'<rect x="0.5" y="0.5" width="{largura - 1}" height="{total - 1:.0f}" rx="8" fill="#ffffff" stroke="#e3e3e3"/>',
              texto(MARGEM, 28, titulo, 16, peso=600), texto(MARGEM, 47, subtitulo, 12, TINTA2)]
    partes += corpo
    if rodape:
        partes.append(texto(MARGEM, total - 10, rodape, 10.5, TINTA2))
    return "\n".join(partes) + "\n</svg>\n"


def barras(titulo: str, subtitulo: str, itens: list, rodape: str = "", cor: str = COR, de: int = 0) -> str:
    """Barras horizontais ordenadas. `itens` é [(rótulo, valor)]; com `de`, cada valor ganha a fração desse total."""
    largura_rotulo = min(max((len(r) for r, _ in itens), default=0) * 6.4 + 10, 330)
    x0 = MARGEM + largura_rotulo
    espaco = LARGURA - x0 - MARGEM - (96 if de else 58)
    maior = max((v for _, v in itens), default=0) or 1
    corpo, y = [], 64
    for rotulo, valor in itens:
        comprimento = espaco * valor / maior
        ponta = numero(valor) + (f"  ({porcento(valor / de)})" if de else "")
        corpo.append(texto(x0 - 8, y + 12, cortar(rotulo, 52), 12, ancora="end"))
        corpo.append(barra_direita(x0, y, comprimento, 16, cor, f"{rotulo}: {ponta}"))
        corpo.append(texto(x0 + comprimento + 6, y + 12, ponta, 11.5, TINTA2))
        y += 24
    corpo.append(f'<line x1="{x0}" y1="60" x2="{x0}" y2="{y - 4}" stroke="{BASE}" stroke-width="1"/>')
    return moldura(titulo, subtitulo, corpo, y, rodape)


def cascata(titulo: str, subtitulo: str, inicio: tuple, retiradas: list, fim: tuple, rodape: str = "") -> str:
    """De um total a outro, um corte por linha. As retiradas têm de fechar a conta."""
    if inicio[1] - sum(v for _, v in retiradas) != fim[1]:
        raise ValueError("a cascata não fecha: as retiradas não levam do início ao fim")
    linhas = [(inicio[0], inicio[1], 0, inicio[1], COR, numero(inicio[1]))]
    resto = inicio[1]
    for rotulo, v in retiradas:
        linhas.append((rotulo, v, resto - v, resto, COR_CLARA, f"−{numero(v)}"))
        resto -= v
    linhas.append((fim[0], fim[1], 0, fim[1], COR, numero(fim[1])))
    x0 = MARGEM + max(len(r[0]) for r in linhas) * 6.4 + 10
    espaco = LARGURA - x0 - MARGEM - 64
    corpo, y = [], 64
    for rotulo, valor, de_, ate, cor, ponta in linhas:
        corpo.append(texto(x0 - 8, y + 12, rotulo, 12, ancora="end"))
        corpo.append(retangulo(x0 + espaco * de_ / inicio[1], y, espaco * (ate - de_) / inicio[1], 16, cor,
                               f"{rotulo}: {numero(valor)}"))
        corpo.append(texto(x0 + espaco * ate / inicio[1] + 6, y + 12, ponta, 11.5, TINTA2))
        y += 26
    return moldura(titulo, subtitulo, corpo, y, rodape)


def passo_do_eixo(maior: int) -> int:
    for passo in (1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000, 50000):
        if maior / passo <= 4.5:
            return passo
    return 100000


def quadro_de_colunas(x0, y0, w, h, categorias, valores, maior, parciais, rotulos_x, rotular) -> list:
    passo = passo_do_eixo(maior)
    topo = passo * -(-maior // passo) if maior else 1
    corpo = []
    for marca in range(0, topo + 1, passo):
        y = y0 + h - h * marca / topo
        corpo.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{x0 + w}" y2="{y:.1f}" stroke="{BASE if not marca else GRADE}" '
                     'stroke-width="1"/>')
        corpo.append(texto(x0 - 6, y + 4, numero(marca), 10.5, TINTA2, "end"))
    faixa = w / len(categorias)
    largura = min(24.0, faixa - 3)
    for i, (categoria, valor) in enumerate(zip(categorias, valores)):
        x = x0 + faixa * i + (faixa - largura) / 2
        alto = h * valor / topo
        if valor:
            corpo.append(coluna(x, y0 + h - alto, largura, alto, COR_CLARA if categoria in parciais else COR,
                                f"{categoria}: {numero(valor)}"))
        if categoria in rotulos_x:
            corpo.append(texto(x + largura / 2, y0 + h + 15, categoria, 10.5, TINTA2, "middle"))
        if categoria in rotular and valor:
            corpo.append(texto(x + largura / 2, y0 + h - alto - 5, numero(valor), 10.5, TINTA, "middle"))
    return corpo


def colunas(titulo: str, subtitulo: str, categorias: list, valores: list, parciais=(), rodape: str = "") -> str:
    maximo = categorias[valores.index(max(valores))]
    rotular = {maximo, *parciais}
    corpo = quadro_de_colunas(MARGEM + 40, 72, LARGURA - 2 * MARGEM - 44, 220, categorias, valores, max(valores), set(parciais),
                              set(categorias), rotular)
    return moldura(titulo, subtitulo, corpo, 316, rodape)


def multiplos(titulo: str, subtitulo: str, categorias: list, paineis: list, parciais=(), rodape: str = "") -> str:
    """Um quadro por painel [(nome, valores)], todos com o mesmo eixo, dois por linha."""
    maior = max(max(valores) for _, valores in paineis)
    largura = (LARGURA - 2 * MARGEM - 24) / 2
    cada_x = {c for i, c in enumerate(categorias) if (len(categorias) - 1 - i) % 3 == 0}
    corpo = []
    for n, (nome, valores) in enumerate(paineis):
        x = MARGEM + (n % 2) * (largura + 24)
        y = 66 + (n // 2) * 176
        corpo.append(texto(x, y + 10, f"{nome} ({numero(sum(valores))})", 12.5, peso=600))
        pico = categorias[valores.index(max(valores))]
        corpo += quadro_de_colunas(x + 36, y + 28, largura - 38, 110, categorias, valores, maior, set(parciais), cada_x, {pico})
    return moldura(titulo, subtitulo, corpo, 66 + -(-len(paineis) // 2) * 176, rodape)


def calor(titulo: str, subtitulo: str, linhas: list, colunas_: list, matriz: list, formato=numero, rodape: str = "",
          cabecalho_extra: list | None = None) -> str:
    """Mapa de calor com o valor escrito em cada célula. `None` na matriz deixa a célula em branco."""
    largura_rotulo = min(max(len(r) for r in linhas) * 6.4 + 10, 300)
    x0 = MARGEM + largura_rotulo
    celula = min((LARGURA - x0 - MARGEM) / len(colunas_), 64)
    maior = max((v for linha in matriz for v in linha if v is not None), default=0) or 1
    topo = 78 if cabecalho_extra else 66
    corpo = []
    for j, nome in enumerate(colunas_):
        corpo.append(texto(x0 + celula * j + celula / 2, 68, nome, 10.5, TINTA2, "middle"))
        if cabecalho_extra:
            corpo.append(texto(x0 + celula * j + celula / 2, 81, cabecalho_extra[j], 10, TINTA2, "middle"))
    y = topo + 8
    for rotulo, valores in zip(linhas, matriz):
        corpo.append(texto(x0 - 8, y + 15, cortar(rotulo, 46), 11.5, ancora="end"))
        for j, valor in enumerate(valores):
            if valor is None:
                continue
            nivel = min(int(valor / maior * (len(RAMPA) - 1) + 0.5), len(RAMPA) - 1)
            cor = RAMPA[nivel] if valor else VAZIO
            corpo.append(retangulo(x0 + celula * j + 1, y + 1, celula - 2, 20, cor,
                                   f"{rotulo} × {colunas_[j]}: {formato(valor)}"))
            corpo.append(texto(x0 + celula * j + celula / 2, y + 15, formato(valor), 10.5,
                               "#ffffff" if valor and nivel >= 7 else TINTA, "middle"))
        y += 22
    return moldura(titulo, subtitulo, corpo, y + 4, rodape)


def interseccoes(titulo: str, subtitulo: str, conjuntos: list, combinacoes: list, rodape: str = "") -> str:
    """Quantos itens estão exatamente em cada combinação de conjuntos [(nomes, valor)], com os pontos da combinação."""
    passo = 74
    x_pontos = MARGEM + 6
    x0 = x_pontos + passo * len(conjuntos) + 8
    espaco = LARGURA - x0 - MARGEM - 58
    maior = max(v for _, v in combinacoes) or 1
    corpo = [texto(x_pontos + passo * j + passo / 2, 68, nome, 10.5, TINTA2, "middle") for j, nome in enumerate(conjuntos)]
    y = 78
    for membros, valor in combinacoes:
        centros = [x_pontos + passo * j + passo / 2 for j, nome in enumerate(conjuntos) if nome in membros]
        if len(centros) > 1:
            corpo.append(f'<line x1="{centros[0]}" y1="{y + 8}" x2="{centros[-1]}" y2="{y + 8}" stroke="{TINTA}" stroke-width="2"/>')
        for j, nome in enumerate(conjuntos):
            corpo.append(f'<circle cx="{x_pontos + passo * j + passo / 2}" cy="{y + 8}" r="5" '
                         f'fill="{TINTA if nome in membros else GRADE}"/>')
        comprimento = espaco * valor / maior
        corpo.append(barra_direita(x0, y, comprimento, 16, COR, f"{' + '.join(membros)}: {numero(valor)}"))
        corpo.append(texto(x0 + comprimento + 6, y + 12, numero(valor), 11.5, TINTA2))
        y += 22
    return moldura(titulo, subtitulo, corpo, y, rodape)
