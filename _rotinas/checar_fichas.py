"""Rotina 13: fichas de leitura (números e páginas conferidos contra o texto do estudo, imagens lidas e estrutura).

Sem rede e sem LLM. Faz por programa o que os subagentes e a sessão principal faziam à mão ("confira 5 números no PDF"), e acha o que a leitura
humana deixa passar. Nada é editado: a rotina só aponta, e quem decide é o autor ao reler a ficha (T-ARTIGO-413).

Para cada linha de uma ficha que tem `[V]` (conferido no texto), cita página (`p. 6`, `pp. 12-14`) e não tem `[I]` (inferência nossa), os números
significativos da linha (com parte decimal, com milhar, de 4 ou mais dígitos ou com `%`; fora o que é DOI, arXiv, "Tabela 8.1", data e ano) são
procurados no texto extraído do estudo, na página citada:
  - `FICHA-NUMERO-OUTRA-PAGINA` (AVISO): o número existe no estudo, mas não na página citada (a ficha pode ter citado a página impressa, ou errado);
  - `FICHA-NUMERO-NAO-ACHADO` (AVISO): não está no texto extraído nem no PDF local (se ele estiver na máquina); pode ser número calculado por nós
    com etiqueta errada, ou número que só existe numa figura (se a linha fala em gráfico ou figura, vira INFO);
  - o número que só o PDF tem (tabela que a extração perdeu) conta como conferido.
Também confere:
  - `FICHA-PAGINA-FORA` (AVISO): página citada (citação curta) que não existe no PDF;
  - `FICHA-IMAGEM-ALTO-SEM-LINHA` (AVISO): imagem de valor `alto` do estudo que a ficha não descreve (código de 8 caracteres na tabela de figuras);
  - `FICHA-FIGURAS-SEM-IMAGEM` (AVISO): subseção de figuras cuja tabela não mostra a imagem (primeira coluna `imagem`);
  - `FICHA-SECAO-AUSENTE` (AVISO): falta alguma das 10 seções do modelo;
  - INFO por execução: quantas linhas, quantos números conferidos, e quantos `[NV]` ficaram para o autor.

Um aviso é pista, não prova de erro: o Marker às vezes lê tabela em colunas quebradas, e a ficha às vezes cita a página impressa. Confira com
`python3 -I _rotinas/achar_pagina.py STEM --numero 0,951` (e `--pdf`). `--tabela` mostra a fila de releitura, por ficha.
Para criar uma ficha, use a skill `novo-estudo`.
"""
import json
import os
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _comum as c  # noqa: E402
import achar_pagina as ap  # noqa: E402

NOME = "fichas"
DESCRICAO = "Fichas de leitura: números e páginas conferidos no texto do estudo, imagens `alto` lidas, figuras embutidas e as 10 seções."

FICHAS = os.path.join(ap.DOCS, "05-pesquisa", "fichas-de-leitura")
RE_BLOCO = re.compile(r"<!-- estudo:inicio.*?<!-- estudo:fim -->", re.S)
RE_FIGURA = re.compile(r"gr[áa]fico|figura|fig\.|imagem|slide|mapa|diagrama", re.I)
CABECALHO_FIGURAS = "### Figuras e tabelas em imagem"
SECOES = ["Identificação", "", "", "", "", "", "", "Cálculos e leituras nossas", "", "Para o autor reler"]


def _json(caminho, padrao):
    try:
        return json.load(open(caminho, encoding="utf-8"))
    except (OSError, ValueError):
        return padrao


def linhas_a_conferir(corpo):
    """(número da linha, texto, páginas citadas) das linhas com [V], sem [I], com página e com número significativo; fora a subseção de figuras
    (lida na imagem), a seção 1 (identificação: volume, número do artigo e páginas do veículo não são números do estudo) e a 8 (cálculos nossos)."""
    saida = []
    ignorar = False
    for n, linha in enumerate(corpo.split("\n"), 1):
        if linha.startswith("#"):
            ignorar = linha.startswith(CABECALHO_FIGURAS) or bool(re.match(r"##\s+(?:1|8)\.", linha))
            continue
        if ignorar or "[V]" not in linha or "[I]" in linha:
            continue
        paginas = ap.paginas_de(linha)
        if paginas and ap.numeros_significativos(linha):
            saida.append((n, linha, sorted(paginas)))
    return saida


def conferir_ficha(stem, corpo, col, rel_ficha, tabela):
    """Confere os números de uma ficha e guarda as contagens em `tabela[stem]`."""
    md = os.path.join(ap.MDS, stem + ".md")
    paginas = ap.texto_por_pagina(md)
    if not paginas:
        return
    pdf = None   # carregado só se algum número não for achado no texto extraído
    contagem = {"linhas": 0, "numeros": 0, "ok": 0, "outra": 0, "nao": 0}

    def no_pdf():
        nonlocal pdf
        if pdf is None:
            pdf = ap.texto_do_pdf_por_pagina(os.path.join(ap.PDFS, stem + ".pdf"))
        return pdf

    for n, linha, citadas in linhas_a_conferir(corpo):
        existentes = [p for p in citadas if p in paginas]
        if not existentes:
            continue   # a página citada não existe: FICHA-PAGINA-FORA cuida
        contagem["linhas"] += 1
        alvo = " ".join(paginas[p] for p in existentes)
        outras, nao, fracos = [], [], []
        for num in ap.numeros_significativos(linha):
            contagem["numeros"] += 1
            if ap.numero_na_pagina(num, alvo):
                contagem["ok"] += 1
                continue
            if ap.numero_arredondado(num, linha, alvo):
                contagem["ok"] += 1   # "R$ 1,23 bi" é o arredondamento de "1.231.646.017,64" da página citada
                continue
            achou = sorted(p for p, t in paginas.items() if ap.numero_na_pagina(num, t))
            if not achou:
                pdf_pag = no_pdf()
                if pdf_pag and ap.numero_na_pagina(num, " ".join(pdf_pag.get(p, "") for p in existentes)):
                    contagem["ok"] += 1   # a extração perdeu a tabela; o PDF tem o número na página citada
                    continue
                achou = sorted(p for p, t in pdf_pag.items() if ap.numero_na_pagina(num, t)) if pdf_pag else []
            if ap.numero_fraco(num):
                fracos.append(num)   # "90%" existe em qualquer página: um furo aqui é só dica
            elif achou:
                outras.append(f"{num} (está na p. {', '.join(map(str, achou[:4]))})")
                contagem["outra"] += 1
            else:
                nao.append(num)
                contagem["nao"] += 1
        pags = ", ".join(f"p. {p}" for p in existentes)
        if fracos:
            col.info("FICHA-PERCENTUAL-NAO-ACHADO", rel_ficha, n, f"[{stem}] {pags}: percentual inteiro que não está nessa página: " + ", ".join(f + "%" for f in fracos))
        if outras:
            msg = f"[{stem}] citada {pags}, mas o número está em outra página: " + "; ".join(outras) + " (confira com achar_pagina.py)"
            if RE_FIGURA.search(linha):
                col.info("FICHA-NUMERO-OUTRA-PAGINA", rel_ficha, n, msg + " (a linha fala em figura: o valor pode estar no gráfico da página citada)")
            else:
                col.aviso("FICHA-NUMERO-OUTRA-PAGINA", rel_ficha, n, msg)
        if nao:
            msg = f"[{stem}] {pags}: não achei no texto extraído nem no PDF local: " + ", ".join(nao)
            if RE_FIGURA.search(linha):
                col.info("FICHA-NUMERO-NAO-ACHADO", rel_ficha, n, msg + " (a linha fala em figura: pode estar só na imagem)")
            else:
                col.aviso("FICHA-NUMERO-NAO-ACHADO", rel_ficha, n, msg + " (número nosso com [V]? valor de figura? confira no PDF)")
    tabela[stem] = contagem


def imagens_alto_por_estudo():
    idx = _json(os.path.join(ap.MDS, "imagens", "INDEX.json"), {})
    av = _json(os.path.join(ap.MDS, "imagens", "avaliacao.json"), {}).get("imagens", {})
    saida = {}
    for h, reg in idx.items():
        if av.get(h, {}).get("valor") == "alto":
            for u in reg.get("usos", []):
                saida.setdefault(u["pdf"], []).append((h, u.get("pagina")))
    return saida


def checar(ctx):
    col = c.Coletor(NOME)
    extras = getattr(ctx, "args", None)
    so = getattr(extras, "so", None) if extras else None
    mostrar_tabela = bool(getattr(extras, "tabela", False)) if extras else False
    if not os.path.isdir(FICHAS):
        col.info("FICHA-PASTA", "", 0, "05-pesquisa/fichas-de-leitura/ não existe")
        return col.achados
    altos = imagens_alto_por_estudo()
    tabela, nv_total, n_fichas = {}, 0, 0
    nvs = {}
    for nome in sorted(os.listdir(FICHAS)):
        if not nome.endswith(".md") or nome == "README.md":
            continue
        stem = nome[:-3]
        if so and not any(s.lower() in stem.lower() for s in so):
            continue
        rel = c.rel(os.path.join(FICHAS, nome))
        texto = open(os.path.join(FICHAS, nome), encoding="utf-8").read()
        corpo = RE_BLOCO.sub(lambda m: "\n" * m.group(0).count("\n"), texto)   # o bloco gerado vira linhas em branco: o número da linha continua o do arquivo
        n_fichas += 1
        # as 10 seções do modelo
        for i, titulo in enumerate(SECOES, 1):
            if not re.search(rf"^##\s+{i}\.\s", corpo, re.M):
                col.aviso("FICHA-SECAO-AUSENTE", rel, 0, f"falta a seção {i}" + (f" ({titulo})" if titulo else "") + " do modelo (README das fichas)")
        # páginas e números
        pag_pdf = ap.marcas_de_pagina(os.path.join(ap.MDS, stem + ".md"))
        if pag_pdf:
            fora = ap.paginas_fora_do_pdf(corpo, pag_pdf)
            if fora:
                col.aviso("FICHA-PAGINA-FORA", rel, 0, f"cita página que o PDF não tem ({max(pag_pdf)} páginas): " + ", ".join(f"p. {p}" for p in fora[:8]) + " (paginação do veículo? página de outro estudo?)")
        conferir_ficha(stem, corpo, col, rel, tabela)
        # imagens alto
        if stem in altos:
            faltam = [(h, p) for h, p in altos[stem] if h[:8] not in corpo]
            if faltam:
                col.aviso("FICHA-IMAGEM-ALTO-SEM-LINHA", rel, 0, f"{len(faltam)} de {len(altos[stem])} imagens `alto` sem linha na tabela de figuras: " + ", ".join(f"{h[:8]} (p. {p})" for h, p in faltam[:5]) + " (skill novo-estudo, passos 4 e 5)")
        if CABECALHO_FIGURAS in corpo:
            i0 = corpo.index(CABECALHO_FIGURAS)
            trecho = corpo[i0:].split("\n## ")[0]
            cab = next((l for l in trecho.split("\n") if l.startswith("|")), "")
            if cab and cab.strip().strip("|").split("|")[0].strip().lower() != "imagem":
                col.aviso("FICHA-FIGURAS-SEM-IMAGEM", rel, corpo[:i0].count("\n") + 1, "a tabela de figuras não tem a coluna `imagem` (a figura embutida: `[![rótulo](../referencias-md/imagens/ARQ.png)](...)`)")
        nvs[stem] = corpo.count("[NV]")
        nv_total += nvs[stem]
    soma = {k: sum(t[k] for t in tabela.values()) for k in ("linhas", "numeros", "ok", "outra", "nao")}
    col.info("RESUMO", "05-pesquisa/fichas-de-leitura", 0,
             f"{n_fichas} fichas; {soma['linhas']} linhas [V] com página e número; {soma['numeros']} números, {soma['ok']} achados na página citada, "
             f"{soma['outra']} em outra página, {soma['nao']} não achados; {nv_total} marcas [NV] para o autor reler")
    if mostrar_tabela:
        _imprimir_tabela(tabela, nvs)
    return col.achados


def _imprimir_tabela(tabela, nvs):
    """Fila de releitura: as fichas com mais números fora da página citada, depois as com mais [NV]."""
    linhas = sorted(tabela.items(), key=lambda kv: (-(kv[1]["outra"] + kv[1]["nao"]), -nvs.get(kv[0], 0), kv[0]))
    print(f"\n{'ficha':<58} {'linhas':>6} {'núm.':>5} {'ok':>5} {'outra':>6} {'não':>5} {'[NV]':>5}")
    for stem, t in linhas:
        print(f"{stem[:58]:<58} {t['linhas']:>6} {t['numeros']:>5} {t['ok']:>5} {t['outra']:>6} {t['nao']:>5} {nvs.get(stem, 0):>5}")
    print()


def _extras(parser):
    parser.add_argument("--so", action="append", metavar="STEM", help="só as fichas cujo nome contém STEM (repetível)")
    parser.add_argument("--tabela", action="store_true", help="imprime a fila de releitura por ficha")


if __name__ == "__main__":
    c.executar_cli(NOME, DESCRICAO, checar, extra_args=_extras)
