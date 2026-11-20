#!/usr/bin/env python3
"""Acha a página de um trecho ou de um número no texto extraído de um estudo (ou no PDF local) e é a biblioteca de página das rotinas
`graphify_estudos.py` e `checar_fichas.py`.

Por que existe: a ficha cita "p. 11", e a página certa é a do PDF, não a impressa. Antes de escrever `[V]` com página, ache a página aqui.
O texto extraído (`referencias-md/STEM.md`) marca o começo de cada página com `*[página N do PDF](...#page=N)*`; o PDF local
(`referencias-pdf/STEM.pdf`, fora do git) é lido com `pdftotext -layout` quando o texto extraído perdeu uma tabela.

Uso (de dentro de inf2790-knowledge-discovery-research/, com `python3 -I`):
  python3 -I _rotinas/achar_pagina.py Exemplo 'hallucination' 'Tabela 8'        # padrão (regex, sem diferenciar maiúsculas) -> página e contexto
  python3 -I _rotinas/achar_pagina.py Exemplo --numero 0,951 0.500               # número: 0,951 acha 0.951; 8.722.515,67 acha 8,722,515.67
  python3 -I _rotinas/achar_pagina.py Exemplo --pdf 'Direct LLM'                 # no PDF local, em vez do texto extraído
  python3 -I _rotinas/achar_pagina.py Exemplo --paginas                          # quantas páginas o texto extraído tem
  opções: --contexto N (caracteres em volta, padrão 170), --max N (ocorrências por padrão, padrão 3)
STEM pode ser parte do nome; se casar com mais de um estudo, a rotina lista e para.
"""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys

DOCS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MDS = os.path.join(DOCS, "05-pesquisa", "referencias-md")
PDFS = os.path.join(DOCS, "05-pesquisa", "referencias-pdf")

RE_MARCA = re.compile(r"^\*\[página (\d+) do PDF\]\(([^)]*)\)")
RE_PAG = re.compile(r"(?<![A-Za-z])pp?\.\s*(\d+)(?:\s*(?:[-–]|\ba\b)\s*(\d+))?((?:\s*(?:,|e)\s*\d+(?:\s*(?:[-–]|\ba\b)\s*\d+)?)*)")   # p. 6, pp. 5-7, pp. 5 a 7, p. 2, 4 e 9
RE_NUM = re.compile(r"(\d+)(?:\s*(?:[-–]|\ba\b)\s*(\d+))?")
RE_TAG = re.compile(r"<[^>]+>")
RE_TOKEN_NUMERO = re.compile(r"(?<![\w.,-])\d+(?:[.,]\d+)*")
# o que parece número e não é: DOI, arXiv, número de ato ou processo ("014.922/2021-5", "10.180/2001"), "Tabela 8.1", "seção 4.2", versão "v2.0"
RE_NAO_NUMERO = re.compile(
    r"10\.\d{4,9}/\S+|\b\d[\d.]*/\d{2,4}(?:-\d)?\b|\b\d{4}\.\d{4,5}(?:v\d+)?\b|"
    r"\b(?:tabelas?|figuras?|fig\.|seç(?:ão|ões)|secs?\.|table|section|eq\.|equaç(?:ão|ões)|anexo|apêndice|quadro|capítulo|item|itens|slide|slides)\s+\d+(?:\.\d+)*|"
    r"\bcc[\s-]by(?:[\s-][a-z]{2})*\s+\d+(?:\.\d+)?|\b(?:gpt|claude|llama|qwen|gemini|mistral|opus|sonnet|haiku|gemma|bert|python|v|versão|version)[\s-]*\d+(?:\.\d+)*",
    re.I)
RE_DIGITOS_SOLTOS = re.compile(r"(?<![\w.,])[\d.](?: [\d.]){2,}(?![\w.])")   # dígitos separados por espaço (fórmula mal lida pelo Marker)
ESPACOS_FINOS = "  "
SEP_MILHAR = f"(?:[.,]\\s?|[{ESPACOS_FINOS} ])?"   # milhar: ponto, vírgula, vírgula com espaço (o Marker faz "11, 656") ou espaço


# ----------------------------------------------------------------------------------------------------------------------
# páginas
# ----------------------------------------------------------------------------------------------------------------------
def paginas_de(texto: str, largura: int = 12, descartar_largas: bool = False) -> set:
    """Páginas citadas num texto: `p. 6`, `pp. 12-14`, `p. 2-3, 17-19`, `p. 9-10 e p. 12`. Faixa mais larga que `largura` conta só a
    primeira página (ou nenhuma, com `descartar_largas`, que é o modo dos diagnósticos: faixa larga costuma ser a paginação do veículo)."""
    paginas: set = set()
    for m in RE_PAG.finditer(texto):
        for a, b in [(m.group(1), m.group(2))] + RE_NUM.findall(m.group(3) or ""):
            ini = int(a)
            fim = int(b) if b else ini
            if ini <= fim <= ini + largura:
                paginas.update(range(ini, fim + 1))
            elif not descartar_largas:
                paginas.add(ini)
    return paginas


def paginas_fora_do_pdf(texto: str, existentes) -> list:
    """Páginas que o texto cita (só citação curta, faixa de até 6 páginas) e que não existem no PDF. Número de 4 dígitos e página 0 são ano ou
    paginação do veículo e ficam de fora: é uma lista de suspeitas para conferir, não de erros."""
    return sorted(p for p in paginas_de(texto, largura=6, descartar_largas=True) if p not in existentes and 0 < p < 1000)


def tirar_citacoes_de_pagina(texto: str) -> str:
    """O texto sem as citações de página (`p. 6`, `pp. 12-14`): o número da página não é um número do estudo."""
    return RE_PAG.sub(" ", texto)


def marcas_de_pagina(caminho: str) -> dict:
    """{página: (linha, url)} das marcas `*[página N do PDF](url#page=N)*` do texto extraído. A marca N abre a página N."""
    marcas: dict = {}
    if not os.path.exists(caminho):
        return marcas
    with open(caminho, encoding="utf-8", errors="replace") as f:
        for n, linha in enumerate(f, 1):
            m = RE_MARCA.match(linha)
            if m:
                marcas.setdefault(int(m.group(1)), (n, m.group(2)))
    return marcas


def texto_por_pagina(caminho: str) -> dict:
    """{página: texto} do texto extraído (tags HTML das tabelas viram espaço; o que vem antes da marca 1 é o cabeçalho e não entra)."""
    if not os.path.exists(caminho):
        return {}
    texto = open(caminho, encoding="utf-8", errors="replace").read()
    partes = re.split(r"^\*\[página (\d+) do PDF\]\([^)]*\)\*[ \t]*$", texto, flags=re.M)
    return {int(partes[i]): normalizar(partes[i + 1]) for i in range(1, len(partes) - 1, 2)}


def texto_do_pdf_por_pagina(pdf: str) -> dict:
    """{página: texto} do PDF local, por `pdftotext -layout` (só no PDF que está na máquina; devolve {} se não existir ou sem pdftotext)."""
    if not os.path.exists(pdf):
        return {}
    try:
        saida = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True, timeout=120).stdout
    except (OSError, subprocess.SubprocessError):
        return {}
    return {i + 1: normalizar(p) for i, p in enumerate(saida.split("\f")[:-1])}


def _sem_matematica(m: "re.Match[str]") -> str:
    return re.sub(r"\\(?:mathbf|mathrm|text|textbf)|[{}\s]", "", m.group(1))


def normalizar(texto: str) -> str:
    """Texto de uma página em uma linha: tags HTML das tabelas viram espaço, e o número que o Marker leu como fórmula (`$0 . 7 9$`,
    `$\\mathbf { 0 . 7 8 }$`) volta a ser número (`0.79`)."""
    texto = re.sub(r"\$([^$]{1,80})\$", _sem_matematica, RE_TAG.sub(" ", texto))
    texto = re.sub(r"\s+", " ", texto).strip()
    return RE_DIGITOS_SOLTOS.sub(lambda m: m.group(0).replace(" ", "") if "." in m.group(0) else m.group(0), texto)   # "8 7 . 4 9" -> "87.49"


# ----------------------------------------------------------------------------------------------------------------------
# números
# ----------------------------------------------------------------------------------------------------------------------
def numeros_significativos(texto: str) -> list:
    """Números de uma frase que valem a conferência no texto do estudo: com parte decimal, com agrupamento de milhar, de 4 ou mais dígitos
    (menos o ano) ou com `%`. Inteiros pequenos (1, 12, 300) aparecem em qualquer página e não provam nada. Fora: citações de página,
    identificadores com hífen (LAC-06, F-25), datas e anos."""
    sem_pag = RE_NAO_NUMERO.sub(" ", tirar_citacoes_de_pagina(texto))
    sem_datas = re.sub(r"\b\d{1,2}/\d{1,2}(?:/\d{2,4})?\b", " ", sem_pag)
    achados = []
    for m in RE_TOKEN_NUMERO.finditer(sem_datas):
        tok = m.group(0).rstrip(".,")
        digitos = re.sub(r"\D", "", tok)
        tem_sep = bool(re.search(r"[.,]", tok))
        com_pct = sem_datas[m.end():m.end() + 2].strip().startswith("%")
        if re.fullmatch(r"(19|20)\d\d", tok) or re.fullmatch(r"\d\.\d", tok):   # ano; "4.1" (seção, versão): a ficha escreve decimal com vírgula
            continue
        if tem_sep or len(digitos) >= 4 or com_pct:
            achados.append(tok)
    return list(dict.fromkeys(achados))


def padrao_numero(token: str):
    """Expressão que acha o número `token` no texto de um PDF, qualquer que seja a convenção: `0,951` acha `0.951`; `8.722.515,67` acha
    `8,722,515.67` e `8 722 515.67`. Separador seguido de exatamente 3 dígitos (e não precedido de `0`) é de milhar e aceita espaço fino;
    os demais são decimais e aceitam só ponto ou vírgula."""
    partes = re.split(r"([.,])", token)
    pat = ""
    if len(partes) > 2 and partes[0] == "0":   # "0,2072" também aparece como ".2072" (sem o zero) em muito artigo
        partes[0] = ""
        pat = "0?"
    for i, p in enumerate(partes):
        if p in (".", ","):
            seguinte = partes[i + 1] if i + 1 < len(partes) else ""
            anterior = partes[i - 1] if i > 0 else ""
            milhar = len(seguinte) == 3 and anterior.lstrip("0") != "" and i > 0
            pat += SEP_MILHAR if milhar else "[.,]"
        elif len(partes) == 1 and len(p) >= 4:   # 7688 também se escreve 7.688 ou 7,688
            pat += re.sub(r"(?<=\d)(?=(?:\d{3})+$)", lambda m: SEP_MILHAR, p)
        else:
            pat += re.escape(p)
    return re.compile(r"(?<!\d)" + pat + r"(?!\d)")


def numero_fraco(token: str) -> bool:
    """Inteiro pequeno (até 3 dígitos, sem separador): só entra na conferência porque veio com `%`, e aparece em qualquer página."""
    return bool(re.fullmatch(r"\d{1,3}", token))


def numero_na_pagina(token: str, texto: str) -> bool:
    if padrao_numero(token).search(texto):
        return True
    m = re.fullmatch(r"(\d{1,3})[.,]000", token)   # 128.000 também se escreve 128k
    return bool(m and re.search(rf"(?<!\d){m.group(1)}\s?[kK]\b", texto))


ESCALAS = {"bi": 1e9, "bilh": 1e9, "mi": 1e6, "milh": 1e6, "mil": 1e3}
RE_ESCALA = re.compile(r"\b(bi|bilh(?:ão|ões)|mi|milh(?:ão|ões)|mil)\b", re.I)
RE_VALOR_EXTENSO = re.compile(r"(?<![\d.,])\d{1,3}(?:[.,]\d{3})+(?:[.,]\d+)?(?![\d])|(?<![\d.,])\d{4,}(?![\d])")


def _para_float(bruto: str) -> float:
    """Número escrito em qualquer convenção: o último `.` ou `,` é decimal se vier junto do outro, ou se aparecer uma só vez sem 3 dígitos depois."""
    pontos, virgulas = bruto.count("."), bruto.count(",")
    if pontos and virgulas:
        dec = "." if bruto.rfind(".") > bruto.rfind(",") else ","
    elif pontos + virgulas == 1:
        sep = "." if pontos else ","
        dec = sep if len(bruto.split(sep)[1]) != 3 else None
    else:
        dec = None
    if dec is None:
        return float(re.sub(r"[.,]", "", bruto))
    inteiro, frac = bruto.rsplit(dec, 1)
    return float(re.sub(r"[.,]", "", inteiro) + "." + frac)


def numero_arredondado(token: str, linha: str, texto: str) -> bool:
    """O valor da ficha em bilhões, milhões ou mil ("R$ 1,23 bi", "12,5 mi") é o arredondamento de um valor por extenso do texto
    ("1.231.646.017,64")? Só vale se a linha da ficha diz a escala (bi, milhões, mil)."""
    escalas = {ESCALAS[k] for k in (m.group(1).lower()[:4].rstrip("ãõe") for m in RE_ESCALA.finditer(linha)) if k in ESCALAS} or set()
    if not escalas:
        escalas = {1e9, 1e6, 1e3} if RE_ESCALA.search(linha) else set()
    if not escalas or not re.fullmatch(r"\d+(?:,\d{1,3})", token):
        return False
    casas = len(token.split(",")[1])
    alvo = float(token.replace(",", "."))   # a ficha escreve decimal com vírgula
    for m in RE_VALOR_EXTENSO.finditer(texto):
        v = _para_float(m.group(0))
        for esc in escalas:
            if abs(round(v / esc, casas) - alvo) < 10 ** (-casas) / 2 + 1e-12:
                return True
    return False


# ----------------------------------------------------------------------------------------------------------------------
# linha de comando
# ----------------------------------------------------------------------------------------------------------------------
def resolver_stem(parte: str) -> str:
    nomes = sorted(n[:-3] for n in os.listdir(MDS) if n.endswith(".md") and n != "README.md")
    exatos = [n for n in nomes if n == parte]
    achados = exatos or [n for n in nomes if parte.lower() in n.lower()]
    if len(achados) != 1:
        raise SystemExit(("nenhum estudo casa com '%s'" % parte) if not achados else f"'{parte}' casa com {len(achados)} estudos: " + ", ".join(achados[:12]))
    return achados[0]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("estudo", help="stem do estudo ou parte do nome")
    ap.add_argument("padroes", nargs="*", help="regex (ou, com --numero, números)")
    ap.add_argument("--pdf", action="store_true", help="procura no PDF local (pdftotext -layout) em vez do texto extraído")
    ap.add_argument("--numero", action="store_true", help="os padrões são números, achados em qualquer convenção de separador")
    ap.add_argument("--paginas", action="store_true", help="mostra quantas páginas o texto extraído tem")
    ap.add_argument("--contexto", type=int, default=170, help="caracteres de contexto de cada lado (padrão 170)")
    ap.add_argument("--max", type=int, default=3, help="ocorrências mostradas por padrão (padrão 3)")
    a = ap.parse_args()
    stem = resolver_stem(a.estudo)
    md = os.path.join(MDS, stem + ".md")
    paginas = texto_do_pdf_por_pagina(os.path.join(PDFS, stem + ".pdf")) if a.pdf else texto_por_pagina(md)
    origem = "PDF local" if a.pdf else "texto extraído"
    if not paginas:
        raise SystemExit(f"{stem}: sem {origem} (PDF fora do git não está nesta máquina, ou o texto extraído não tem marcas de página)")
    print(f"{stem}: {len(paginas)} páginas no {origem}")
    for pad in a.padroes:
        rx = padrao_numero(pad) if a.numero else re.compile(pad, re.I)
        achados = [(n, m) for n, t in paginas.items() for m in rx.finditer(t)]
        print(f"[{pad}] {len(achados)} ocorrência(s) em {len({n for n, _ in achados})} página(s): " + ", ".join(f"p. {n}" for n in sorted({n for n, _ in achados})[:20]))
        for n, m in achados[:a.max]:
            t = paginas[n]
            print(f"   p. {n}: …{t[max(0, m.start() - a.contexto):m.end() + a.contexto]}…")
    return 0


if __name__ == "__main__":
    sys.exit(main())
