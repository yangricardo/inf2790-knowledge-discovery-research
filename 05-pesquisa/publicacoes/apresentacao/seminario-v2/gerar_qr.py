#!/usr/bin/env python3
"""Código QR em SVG, só com a biblioteca padrão (modo bytes, correção M, versões 1 a 6, até 106 caracteres).

Usado pelo montar.py na macro {{qr:endereço}}. Direto, para ver a matriz de um endereço:

    python3 -I 05-pesquisa/publicacoes/apresentacao/seminario-v2/gerar_qr.py https://exemplo.org/

O desenho segue a ISO/IEC 18004: padrões de localização, alinhamento e sincronismo, blocos de Reed-Solomon sobre GF(256) com o
polinômio 0x11D, máscara escolhida pela menor penalidade e os 15 bits de formato com BCH e máscara 0x5412.
A leitura foi conferida com o leitor de QR do macOS (CoreImage), um endereço de cada tamanho.
"""
import sys

# nível M: (codewords de correção por bloco, [(blocos, codewords de dados por bloco), ...])
BLOCOS_M = {
    1: (10, [(1, 16)]),
    2: (16, [(1, 28)]),
    3: (26, [(1, 44)]),
    4: (18, [(2, 32)]),
    5: (24, [(2, 43)]),
    6: (16, [(4, 27)]),
}
BITS_NIVEL_M = 0  # indicador do nível M no campo de formato

EXP = [0] * 512
LOG = [0] * 256
_x = 1
for _i in range(255):
    EXP[_i] = _x
    LOG[_x] = _i
    _x <<= 1
    if _x & 0x100:
        _x ^= 0x11D
for _i in range(255, 512):
    EXP[_i] = EXP[_i - 255]


def _mul(a, b):
    return 0 if a == 0 or b == 0 else EXP[LOG[a] + LOG[b]]


def _gerador(grau):
    g = [1]
    for i in range(grau):
        novo = [0] * (len(g) + 1)
        for j, c in enumerate(g):
            novo[j] ^= c
            novo[j + 1] ^= _mul(c, EXP[i])
        g = novo
    return g


def _resto(dados, grau):
    g = _gerador(grau)
    r = list(dados) + [0] * grau
    for i in range(len(dados)):
        c = r[i]
        if c:
            for j in range(1, len(g)):
                r[i + j] ^= _mul(g[j], c)
    return r[len(dados):]


def _codewords(dados_bytes, versao):
    ec, grupos = BLOCOS_M[versao]
    total = sum(n * d for n, d in grupos)
    bits = "0100" + format(len(dados_bytes), "08b") + "".join(format(b, "08b") for b in dados_bytes)
    bits += "0" * min(4, total * 8 - len(bits))
    bits += "0" * (-len(bits) % 8)
    cw = [int(bits[i:i + 8], 2) for i in range(0, len(bits), 8)]
    pad = (0xEC, 0x11)
    while len(cw) < total:
        cw.append(pad[(len(cw) - len(bits) // 8) % 2])
    blocos, pos = [], 0
    for n, d in grupos:
        for _ in range(n):
            blocos.append(cw[pos:pos + d])
            pos += d
    eccs = [_resto(b, ec) for b in blocos]
    saida = []
    for i in range(max(len(b) for b in blocos)):
        for b in blocos:
            if i < len(b):
                saida.append(b[i])
    for i in range(ec):
        for e in eccs:
            saida.append(e[i])
    return saida


def _mascara(m, x, y):
    return [
        (x + y) % 2 == 0,
        y % 2 == 0,
        x % 3 == 0,
        (x + y) % 3 == 0,
        (x // 3 + y // 2) % 2 == 0,
        x * y % 2 + x * y % 3 == 0,
        (x * y % 2 + x * y % 3) % 2 == 0,
        ((x + y) % 2 + x * y % 3) % 2 == 0,
    ][m]


def _formato(mod, fn, n, mascara):
    dados = (BITS_NIVEL_M << 3) | mascara
    r = dados
    for _ in range(10):
        r = (r << 1) ^ ((r >> 9) * 0x537)
    bits = ((dados << 10) | r) ^ 0x5412

    def b(i):
        return (bits >> i) & 1 == 1

    def pôr(x, y, v):
        mod[y][x] = v
        fn[y][x] = True

    for i in range(0, 6):
        pôr(8, i, b(i))
    pôr(8, 7, b(6))
    pôr(8, 8, b(7))
    pôr(7, 8, b(8))
    for i in range(9, 15):
        pôr(14 - i, 8, b(i))
    for i in range(0, 8):
        pôr(n - 1 - i, 8, b(i))
    for i in range(8, 15):
        pôr(8, n - 15 + i, b(i))
    pôr(8, n - 8, True)


def _penalidade(mod, n):
    p = 0
    linhas = [row for row in mod] + [[mod[y][x] for y in range(n)] for x in range(n)]
    for lin in linhas:
        corrida = 1
        for i in range(1, n):
            if lin[i] == lin[i - 1]:
                corrida += 1
                if corrida == 5:
                    p += 3
                elif corrida > 5:
                    p += 1
            else:
                corrida = 1
        s = "".join("1" if v else "0" for v in lin)
        for padrao in ("10111010000", "00001011101"):
            i = s.find(padrao)
            while i != -1:
                p += 40
                i = s.find(padrao, i + 1)
    for y in range(n - 1):
        for x in range(n - 1):
            if mod[y][x] == mod[y][x + 1] == mod[y + 1][x] == mod[y + 1][x + 1]:
                p += 3
    escuros = sum(v for lin in mod for v in lin)
    total = n * n
    p += ((abs(escuros * 20 - total * 10) + total - 1) // total - 1) * 10
    return p


def matriz(texto):
    """Lista de linhas de booleanos (True = módulo escuro), sem a zona de silêncio."""
    dados = texto.encode("utf8")
    versao = next((v for v in BLOCOS_M if len(dados) <= sum(n * d for n, d in BLOCOS_M[v][1]) - 2), None)
    if versao is None:
        raise ValueError(f"endereço longo demais para as versões 1 a 6 ({len(dados)} bytes)")
    n = 17 + 4 * versao
    mod = [[False] * n for _ in range(n)]
    fn = [[False] * n for _ in range(n)]

    def pôr(x, y, v):
        if 0 <= x < n and 0 <= y < n:
            mod[y][x] = v
            fn[y][x] = True

    for i in range(n):
        pôr(6, i, i % 2 == 0)
        pôr(i, 6, i % 2 == 0)
    for cx, cy in ((3, 3), (n - 4, 3), (3, n - 4)):
        for dy in range(-4, 5):
            for dx in range(-4, 5):
                pôr(cx + dx, cy + dy, max(abs(dx), abs(dy)) not in (2, 4))
    if versao >= 2:
        # nas versões 2 a 6 há um só padrão de alinhamento; os outros três cantos já são dos padrões de localização
        cx = cy = n - 7
        for dy in range(-2, 3):
            for dx in range(-2, 3):
                pôr(cx + dx, cy + dy, max(abs(dx), abs(dy)) != 1)
    _formato(mod, fn, n, 0)

    cw = _codewords(dados, versao)
    i = 0
    for direita in range(n - 1, 0, -2):
        if direita <= 6:
            direita -= 1  # a coluna 6 é a do sincronismo: os pares passam a (5,4), (3,2), (1,0)
        for vert in range(n):
            for j in range(2):
                x = direita - j
                y = (n - 1 - vert) if ((direita + 1) & 2) == 0 else vert
                if not fn[y][x] and i < len(cw) * 8:
                    mod[y][x] = (cw[i >> 3] >> (7 - (i & 7))) & 1 == 1
                    i += 1

    melhor = None
    for m in range(8):
        for y in range(n):
            for x in range(n):
                if not fn[y][x] and _mascara(m, x, y):
                    mod[y][x] = not mod[y][x]
        _formato(mod, fn, n, m)
        p = _penalidade(mod, n)
        if melhor is None or p < melhor[0]:
            melhor = (p, m)
        for y in range(n):
            for x in range(n):
                if not fn[y][x] and _mascara(m, x, y):
                    mod[y][x] = not mod[y][x]
    for y in range(n):
        for x in range(n):
            if not fn[y][x] and _mascara(melhor[1], x, y):
                mod[y][x] = not mod[y][x]
    _formato(mod, fn, n, melhor[1])
    return mod


def svg(texto, rotulo="", cor="#1a1a1a", silencio=3):
    """SVG quadrado com fundo branco e zona de silêncio; os módulos são um só traçado, em corridas horizontais."""
    m = matriz(texto)
    n = len(m)
    lado = n + 2 * silencio
    partes = []
    for y, lin in enumerate(m):
        x = 0
        while x < n:
            if lin[x]:
                f = x
                while f < n and lin[f]:
                    f += 1
                partes.append(f"M{x + silencio} {y + silencio}h{f - x}v1h-{f - x}z")
                x = f
            else:
                x += 1
    r = rotulo.replace("&", "&amp;").replace('"', "&quot;")
    return (
        f'<svg class="qr" viewBox="0 0 {lado} {lado}" role="img" aria-label="{r}" shape-rendering="crispEdges">'
        f'<rect width="{lado}" height="{lado}" fill="#ffffff"/><path d="{"".join(partes)}" fill="{cor}"/></svg>'
    )


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    for lin in matriz(sys.argv[1]):
        print("".join("██" if v else "  " for v in lin))
