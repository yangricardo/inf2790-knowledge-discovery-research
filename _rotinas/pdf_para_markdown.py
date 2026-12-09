#!/usr/bin/env python3
"""Converte os PDFs de referência (`05-pesquisa/referencias-pdf/`) em Markdown, com imagens deduplicadas, para cruzar o texto dos artigos
com os demais documentos.

Origem: avaliação de três formas de converter (só o poppler, só o Marker e híbrida):
  * poppler: só texto (`pdftotext`, com `--layout` opcional); não extrai imagens nem tabelas;
  * marker: o único dos três que extrai tabelas (HTML dentro do Markdown, `--html_tables_in_markdown`) e imagens (pasta `images/`),
    mas não deduplica, leva 30 a 60 s por PDF, usa 3 a 4 GB de memória e baixa modelos;
  * híbrido: poppler primeiro e Marker só nos PDFs sem texto (escaneados); em PDF com texto ele se comporta como o poppler.
Esta rotina junta o melhor dos três com o que roda sem baixar nada:
  * backend `pdftotext` (padrão): texto na ordem de leitura (o `-layout` mistura as colunas de artigos em duas colunas);
    **imagens** pelo `pdfimages` do Poppler (só imagens raster embutidas; gráficos vetoriais ficam de fora), **deduplicadas** por
    SHA-256 entre todos os PDFs (arquivos `imagens/<sha>.png|jpg`, índice em `imagens/INDEX.json`), ignorando as menores que
    `--limite-px` (ícones, logos) e as máscaras; **tabelas aproximadas**: nas páginas que têm legenda `Table N`/`Tabela N`, o texto da
    página em modo `-layout` vai num bloco de código (as colunas da tabela ficam alinhadas; colunas de texto vizinhas podem se misturar);
  * backend `marker` (recomendado, mais lento): chama o `marker_single` do Marker 2.x num venv fora dos repositórios
    (`~/.venvs/marker`), com `--html_tables_in_markdown`; o padrão é `--mode fast` (texto, títulos, equações e tabelas em HTML) mais as
    imagens raster do `pdfimages`, deduplicadas. Medido em Yu-2025 (18 páginas, Apple Silicon): `fast` leva 6 s e acerta as 6 tabelas, mas
    não extrai figuras e confunde diagramas com tabelas; `balanced` (`--marker-modo balanced`) leva 182 s, extrai figuras e diagramas, mas
    acertou 2 de 5 tabelas, então fica para os PDFs em que as figuras importam;
  * backend `pymupdf4llm` (opcional, não testado aqui): Markdown com títulos e tabelas simples; exige `pip install pymupdf4llm`.

**Posse dos PDFs sem versioná-los.** Os PDFs de terceiros ficam na máquina do autor e fora do git; o repositório guarda o manifesto
`referencias-pdf/fontes.json` (link original, SHA-256, tamanho; ver `fontes_pdf.py`), este Markdown e as imagens. Os links do Markdown
apontam para o **endereço original** (`url#page=N` em cada marca de página); só os PDFs sem endereço para baixar de novo (documentos
internos e cópias sem URL) continuam versionados e são linkados por caminho relativo. Quando `referencias-pdf/drive.json` tem o
identificador da cópia no Drive do mesmo arquivo, o Markdown ganha o campo `pdf-drive` e o link, de acesso restrito.
A rotina que grava esse arquivo não vem neste repositório.

O que sai, por PDF `NOME.pdf`: `05-pesquisa/referencias-md/NOME.md`, com cabeçalho (OKF + campos do projeto), um bloco com links para o
PDF original (endereço da fonte) e para a ficha, e o texto com cada marca de página ligada ao PDF (`url#page=N`). E-mails viram
`[e-mail omitido]`, salvo com `--manter-emails`, usado nas publicações (CONVENCOES.md, seção 7). Idempotente: o `.md` é refeito só se o SHA-256 do PDF, o método, o formato ou o endereço
do manifesto mudarem (`--forcar` refaz). Imagens que nenhum PDF usa mais (por exemplo, o conjunto antigo do `pdfimages`) são apagadas.

Uso (de dentro de inf2790-knowledge-discovery-research/, sempre com `python3 -I`):
  python3 -I _rotinas/pdf_para_markdown.py --listar                  # o que há e o que falta converter
  python3 -I _rotinas/pdf_para_markdown.py                           # converte o que falta (Marker se existir em ~/.venvs/marker; senão pdftotext)
  python3 -I _rotinas/pdf_para_markdown.py --so Yu-2025 --forcar     # só os PDFs cujo nome contém "Yu-2025", refazendo
  python3 -I _rotinas/pdf_para_markdown.py --sem-imagens             # só texto
  python3 -I _rotinas/pdf_para_markdown.py --so-enderecos            # leva aos textos os endereços novos do manifesto, sem converter
  python3 -I _rotinas/pdf_para_markdown.py --backend pdftotext --so Yu-2025   # só o Poppler (sem baixar nada)

Só lê os PDFs; escreve apenas em `referencias-md/`. Nada é commitado.
"""
from __future__ import annotations

import argparse
import functools
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from datetime import date
from typing import Dict, List, Optional, Tuple

sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _comum as c  # noqa: E402

ORIGEM = os.path.join(c.DOCS, "05-pesquisa", "referencias-pdf")
DESTINO = os.path.join(c.DOCS, "05-pesquisa", "referencias-md")
IMAGENS = os.path.join(DESTINO, "imagens")
FICHAS = os.path.join(c.DOCS, "05-pesquisa", "fichas-de-leitura")
FORMATO = "4"  # 4: links para o endereço original (fontes.json) e PDF fora do git; 3: imagens deduplicadas e campos OKF
PRODUTOR = "pdf_para_markdown.py"

EMAIL_RX = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
CPF_RX = re.compile(r"(?<!\d)\d{3}\.\d{3}\.\d{3}-\d{2}(?!\d)")
OCULTAR_EMAILS = True  # --manter-emails desliga
# omissões por estudo (páginas e linhas com dado pessoal): valem em toda conversão; depois de mudar o arquivo, rode com --forcar
OMISSOES = os.path.join(DESTINO, "omissoes.json")
# identificadores das cópias no Google Drive, se o arquivo existir
DRIVE = os.path.join(ORIGEM, "drive.json")
TITULO_SECAO_RX = re.compile(r"^(?:Abstract|Resumo|Introduction|Introdução|Conclusions?|Conclusão|Conclusões|References|Referências|Acknowledg(?:e)?ments|Agradecimentos|Related Work|Background|Discussion|Limitations)$", re.I)
TITULO_NUM_RX = re.compile(r"^(\d{1,2}(?:\.\d{1,2}){0,2})\.?\s+([A-ZÀ-Ú][^.!?;:]{2,80})$")
LEGENDA_TABELA_RX = re.compile(r"^\s*(?:Table|TABLE|Tabela|TABELA)\s+\d+[.:]", re.M)


# ----------------------------------------------------------------------------------------------------------------------
# utilidades
# ----------------------------------------------------------------------------------------------------------------------
def ocultar_emails(texto: str) -> str:
    return EMAIL_RX.sub("[e-mail omitido]", texto) if OCULTAR_EMAILS else texto


def sha256(caminho: str) -> str:
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def _rodar(*cmd: str) -> Optional[str]:
    try:
        r = subprocess.run(cmd, capture_output=True, check=False)
    except OSError:
        return None
    return r.stdout.decode("utf-8", errors="replace") if r.returncode == 0 else None


def info_pdf(pdf: str) -> dict:
    """Título, autores e páginas de `pdfinfo` (vazio se o Poppler não estiver instalado)."""
    out = _rodar(shutil.which("pdfinfo") or "pdfinfo", pdf) or ""
    d = {}
    for linha in out.splitlines():
        if ":" in linha:
            k, v = linha.split(":", 1)
            d[k.strip()] = v.strip()
    return d


def ler_omissoes(caminho: str = OMISSOES) -> Dict[str, dict]:
    """`referencias-md/omissoes.json`: {nome do PDF: {"motivo": "...", "paginas": [12], "linhas_regex": ["..."]}}."""
    if not os.path.exists(caminho):
        return {}
    with open(caminho, encoding="utf-8") as f:
        return json.load(f).get("estudos", {})


def aplicar_omissoes(texto: str, regra: Optional[dict]) -> str:
    """Mascara CPF em qualquer texto e, se houver regra para o estudo, retira as páginas e as linhas listadas.
    A marca da página omitida fica, seguida de um aviso com o motivo."""
    texto = CPF_RX.sub("[CPF omitido]", texto)
    if not regra:
        return texto
    paginas = {int(n) for n in regra.get("paginas", [])}
    linhas_rx = [re.compile(p) for p in regra.get("linhas_regex", [])]
    motivo = regra.get("motivo", "conteúdo omitido").rstrip(".")
    saida, omitindo = [], False
    for linha in texto.split("\n"):
        m = re.match(r"\*\[página (\d+) do PDF\]", linha)
        if m:
            omitindo = int(m.group(1)) in paginas
            saida.append(linha)
            if omitindo:
                saida += ["", f"Página {m.group(1)} omitida: {motivo}.", ""]
            continue
        if omitindo or any(r.search(linha) for r in linhas_rx):
            continue
        if linha == "" and saida and saida[-1] == "":
            continue
        saida.append(linha)
    return "\n".join(saida).rstrip("\n") + "\n"


def marca_pagina(n: int, rel_pdf: str) -> str:
    """Marca de página: um link que abre o PDF original naquela página (parâmetro `#page=N`, aceito pelos leitores de PDF dos navegadores).
    `rel_pdf` é o endereço original quando há (o PDF não é versionado) ou o caminho relativo do PDF versionado."""
    return f"*[página {n} do PDF]({rel_pdf}#page={n})*" if rel_pdf else f"*[página {n} do PDF]*"


def ler_fontes() -> Dict[str, dict]:
    """Manifesto `referencias-pdf/fontes.json` (gerado por `fontes_pdf.py`): link original, SHA-256 e se o PDF fica no git."""
    p = os.path.join(ORIGEM, "fontes.json")
    return json.load(open(p, encoding="utf-8")).get("arquivos", {}) if os.path.exists(p) else {}


@functools.lru_cache(maxsize=1)
def pdfs_no_git() -> frozenset:
    """Stems dos PDFs que o git acompanha: só para esses um link relativo funciona fora desta máquina."""
    r = subprocess.run(["git", "-C", ORIGEM, "ls-files", "--", "*.pdf"], capture_output=True, text=True)
    return frozenset(os.path.splitext(os.path.basename(l))[0] for l in r.stdout.splitlines()) if r.returncode == 0 else frozenset()


def alvos_do_pdf(stem: str, fontes: Dict[str, dict]) -> dict:
    """Para onde os links do Markdown apontam: o endereço original quando há; senão, o PDF versionado ao lado (caminho relativo).
    `local` é a cópia na máquina do autor, que pode estar fora do git (nesse caso só é citada em crase, não como link)."""
    f = fontes.get(stem, {})
    local = f"../referencias-pdf/{stem}.pdf"
    url = f.get("url_pdf") or None
    versionado = stem in pdfs_no_git()
    return {"alvo": url or local, "url": url, "local": local, "versionado": versionado, "marca": url or (local if versionado else ""),
            "doi": f.get("doi") or None, "pagina": f.get("url_pagina") or None, "origem": f.get("url_origem") or None,
            "inferida": bool(f.get("url_inferida"))}


def enderecos_extras(alvos: dict) -> List[Tuple[str, str]]:
    """Endereços além do de baixar de novo: o DOI, onde o arquivo foi obtido (`url_origem`, correção manual no manifesto) e a página."""
    saida, vistos = [], {alvos["url"]}
    doi = f"https://doi.org/{alvos['doi']}" if alvos.get("doi") else None
    for rotulo, u in (("DOI", doi), ("Endereço de origem", alvos["origem"]), ("Página do artigo", alvos["pagina"])):
        if u and u not in vistos:
            saida.append((rotulo, u))
            vistos.add(u)
    return saida


def itens_do_pdf(stem: str, alvos: dict) -> List[str]:
    """Começo do bloco de links: o PDF e os endereços de onde ele veio."""
    extras = [f"**{rotulo}:** [{u}]({u})" for rotulo, u in enderecos_extras(alvos)]
    if alvos["url"]:
        copia = (f"**Cópia no repositório:** [{stem}.pdf]({alvos['local']})" if alvos["versionado"]
                 else f"**Cópia local (fora do git):** `{alvos['local'].replace('../', '05-pesquisa/')}`")
        return [f"**PDF original:** [{alvos['url']}]({alvos['url']})"] + extras + [copia]
    if not alvos["versionado"]:
        return [f"**PDF (sem endereço público; fora do git):** `{alvos['local'].replace('../', '05-pesquisa/')}`"] + extras
    rotulo = "PDF no repositório" if extras else "PDF (sem endereço original; fica no repositório)"
    return [f"**{rotulo}:** [{stem}.pdf]({alvos['local']})"] + extras


def aplicar_enderecos(md: str, stem: str, alvos: dict) -> str:
    """Atualiza, em um texto já gerado, os endereços do manifesto no cabeçalho (`resource`, `sources`, `fonte-pdf`,
    `pdf-versionado`), no começo do bloco de links e nas marcas de página, sem converter de novo. Pode ser repetida.
    Levanta ValueError se o texto estiver fora do formato."""
    partes = md.split("\n---\n", 1)
    if len(partes) != 2:
        raise ValueError("sem cabeçalho")
    cab, corpo = partes[0] + "\n", partes[1]
    local = f"\n  - resource: {alvos['local']}\n"
    bloco = re.search(r"^> \*\*PDF[^\n]*", corpo, re.M)
    if local not in cab or not bloco:
        raise ValueError("sem a cópia local em sources ou sem o bloco de links do PDF")
    novas = "".join(f'\n  - resource: "{u}"' for _, u in enderecos_extras(alvos) if f'\n  - resource: "{u}"\n' not in cab)
    cab = cab.replace(local, novas + local, 1)
    if alvos["url"] and f'\n  - resource: "{alvos["url"]}"\n' not in cab:
        cab = cab.replace("\nsources:\n", f'\nsources:\n  - resource: "{alvos["url"]}"\n', 1)
    cab = re.sub(r"^resource: .*$", lambda m: f'resource: "{alvos["alvo"]}"', cab, count=1, flags=re.M)
    cab = re.sub(r"^fonte-pdf: .*$", lambda m: f'fonte-pdf: "{alvos["alvo"]}"', cab, count=1, flags=re.M)
    cab = re.sub(r"^pdf-versionado: .*$", f"pdf-versionado: {'sim' if alvos['versionado'] else 'nao'}", cab, count=1, flags=re.M)
    linha = bloco.group(0)
    cortes = [linha.index(x) for x in (" · **Cópia no Drive", " · **Ficha de leitura:**", " · **Índice desta pasta:**") if x in linha]
    if not cortes:
        raise ValueError("bloco de links fora do formato esperado")
    nova = "> " + " · ".join(itens_do_pdf(stem, alvos)) + linha[min(cortes):]
    corpo = corpo[:bloco.start()] + nova + corpo[bloco.end():]
    corpo = re.sub(r"^\*\[página (\d+) do PDF\](?:\([^\n]*\))?\*[ \t]*$", lambda m: marca_pagina(int(m.group(1)), alvos["marca"]), corpo, flags=re.M)
    return cab[:-1] + "\n---\n" + corpo


def link_drive(stem: str, sha: str) -> Optional[str]:
    """Endereço da cópia do PDF no Drive, só quando o registro é do mesmo arquivo (mesmo SHA-256)."""
    if not os.path.exists(DRIVE):
        return None
    with open(DRIVE, encoding="utf-8") as f:
        reg = json.load(f).get("arquivos", {}).get(stem)
    return f"https://drive.google.com/file/d/{reg['id']}/view" if reg and reg.get("sha256") == sha else None


def aplicar_link_drive(md: str, url: Optional[str]) -> str:
    """Põe (ou tira, com `url` vazio) o link da cópia no Drive em um texto já gerado: o campo `pdf-drive` do cabeçalho e um item
    no bloco de links. Não mexe no resto e pode ser repetida. Levanta ValueError se não achar onde pôr."""
    partes = md.split("\n---\n", 1)
    if len(partes) != 2:
        raise ValueError("sem cabeçalho")
    cab = re.sub(r"\npdf-drive:[^\n]*", "", partes[0])
    corpo = re.sub(r" · \*\*Cópia no Drive \(acesso restrito\):\*\* \[abrir\]\([^)\n]*\)", "", partes[1], count=1)
    if url:
        cab, n = re.subn(r"(\npdf-versionado:[^\n]*)", lambda m: m.group(1) + f'\npdf-drive: "{url}"', cab, count=1)
        bloco = re.search(r"^> \*\*PDF[^\n]*", corpo, re.M)
        if not n or not bloco:
            raise ValueError("sem o campo pdf-versionado ou sem o bloco de links do PDF")
        linha = bloco.group(0)
        marca = next((x for x in (" · **Ficha de leitura:**", " · **Índice desta pasta:**") if x in linha), None)
        if not marca:
            raise ValueError("bloco de links fora do formato esperado")
        nova = linha.replace(marca, f" · **Cópia no Drive (acesso restrito):** [abrir]({url})" + marca, 1)
        corpo = corpo[:bloco.start()] + nova + corpo[bloco.end():]
    return cab + "\n---\n" + corpo


def _nivel(numeracao: str) -> int:
    return min(2 + numeracao.rstrip(".").count("."), 4)


# ----------------------------------------------------------------------------------------------------------------------
# imagens: extração, filtro e deduplicação (repositório único `referencias-md/imagens/`)
# ----------------------------------------------------------------------------------------------------------------------
def dimensoes(caminho: str) -> Tuple[int, int]:
    """Largura e altura de um PNG ou JPEG lendo só o cabeçalho (sem biblioteca de imagem)."""
    import struct

    with open(caminho, "rb") as f:
        d = f.read(131072)
    if d[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", d[16:24])
    if d[:2] == b"\xff\xd8":
        i = 2
        while i < len(d) - 9:
            if d[i] != 0xFF:
                i += 1
                continue
            if d[i + 1] in (0xC0, 0xC1, 0xC2):
                h, w = struct.unpack(">HH", d[i + 5:i + 9])
                return w, h
            i += 2 + struct.unpack(">H", d[i + 2:i + 4])[0]
    return 0, 0


def imagens_descartadas() -> set:
    """SHA-256 curtos (16 hex) das imagens que a avaliação de valor (`imagens/avaliacao.json`) mandou descartar: não voltam numa reconversão."""
    try:
        av = json.load(open(os.path.join(IMAGENS, "avaliacao.json"), encoding="utf-8")).get("imagens", {})
    except (OSError, ValueError):
        return set()
    return {h for h, v in av.items() if v.get("valor") == "descartar"}


def sha16(caminho: str) -> str:
    return hashlib.sha256(open(caminho, "rb").read()).hexdigest()[:16]


def guardar_imagem(origem: str, indice: dict, uso: dict) -> Tuple[str, str, int, int]:
    """Copia a imagem para `imagens/<sha16>.<ext>` se ainda não existe (deduplicação por SHA-256) e registra o uso. Devolve (sha16, ext, w, h)."""
    ext = os.path.splitext(origem)[1].lower().lstrip(".") or "png"
    h = hashlib.sha256(open(origem, "rb").read()).hexdigest()[:16]
    destino = os.path.join(IMAGENS, f"{h}.{ext}")
    w, alt = dimensoes(origem)
    if not os.path.exists(destino):
        os.makedirs(IMAGENS, exist_ok=True)
        shutil.copyfile(origem, destino)
    reg = indice.setdefault(h, {"arquivo": f"{h}.{ext}", "largura": w, "altura": alt, "bytes": os.path.getsize(destino), "usos": []})
    if uso not in reg["usos"]:
        reg["usos"].append(uso)
    return h, ext, w, alt


def extrair_imagens(pdf: str, stem: str, limite_px: int, indice: dict) -> Dict[int, List[Tuple[str, str, int, int]]]:
    """Imagens raster do PDF por página (`pdfimages`), sem máscaras e sem as menores que `limite_px`, deduplicadas; cada imagem aparece só
    na primeira página em que ocorre naquele PDF (logos repetidos no cabeçalho não poluem todas as páginas)."""
    exe = shutil.which("pdfimages")
    if not exe:
        return {}
    lista = _rodar(exe, "-list", pdf) or ""
    tipos: Dict[Tuple[int, int], str] = {}
    for linha in lista.splitlines()[2:]:
        p = linha.split()
        if len(p) >= 5 and p[0].isdigit() and p[1].isdigit():
            tipos[(int(p[0]), int(p[1]))] = p[2]
    por_pagina: Dict[int, List[Tuple[str, str, int, int]]] = {}
    vistas = set()
    descartadas = imagens_descartadas()
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([exe, "-j", "-png", "-p", pdf, os.path.join(tmp, "i")], capture_output=True, check=False)
        for nome in sorted(os.listdir(tmp)):
            m = re.match(r"i-(\d+)-(\d+)\.(png|jpg)$", nome)
            if not m:
                continue
            pagina, num = int(m.group(1)), int(m.group(2))
            if tipos.get((pagina, num), "image") != "image":
                continue  # máscaras (smask, mask, stencil)
            caminho = os.path.join(tmp, nome)
            w, h = dimensoes(caminho)
            if w < limite_px or h < limite_px:
                continue
            if sha16(caminho) in descartadas:
                continue
            sha, ext, w, h = guardar_imagem(caminho, indice, {"pdf": stem, "pagina": pagina})
            if sha in vistas:
                continue
            vistas.add(sha)
            por_pagina.setdefault(pagina, []).append((sha, ext, w, h))
    return por_pagina


# ----------------------------------------------------------------------------------------------------------------------
# texto
# ----------------------------------------------------------------------------------------------------------------------
def limpar_texto(bruto: str, rel_pdf: str = "", imagens: Optional[dict] = None, tabelas: Optional[dict] = None) -> Tuple[str, int, List[int]]:
    """(texto em Markdown, páginas com texto, páginas com tabela em colunas). Junta linhas do mesmo parágrafo, promove títulos óbvios,
    marca as páginas e, onde há, acrescenta as imagens (`imagens`) e o texto em colunas das páginas com legenda de tabela (`tabelas`)."""
    imagens = imagens or {}
    tabelas = tabelas or {}
    paginas = bruto.split("\f")
    if paginas and not paginas[-1].strip():
        paginas.pop()
    saida: List[str] = []
    com_texto = 0
    com_tabela: List[int] = []
    for n, pag in enumerate(paginas, 1):
        pag = unicodedata.normalize("NFC", pag).replace("­", "")
        pag = ocultar_emails(pag)
        paras: List[str] = []
        atual: List[str] = []

        def fechar() -> None:
            if atual:
                txt = re.sub(r"-\s+(?=[a-zà-ú])", "", " ".join(atual))  # hifenização de fim de linha
                txt = re.sub(r"\s+", " ", txt).strip()
                if txt and not re.fullmatch(r"\d{1,3}", txt):  # número de página sozinho
                    paras.append(txt)
                atual.clear()

        for ln in pag.split("\n"):
            s = ln.strip()
            if not s:
                fechar()
                continue
            m_num = TITULO_NUM_RX.match(s)
            m_abs = re.match(r"^(Abstract|Resumo)[\s.:—-]+(.+)$", s, re.I)
            if TITULO_SECAO_RX.match(s) or m_num:
                fechar()
                paras.append(f"## {s}" if not m_num else f"{'#' * _nivel(m_num.group(1))} {s}")
            elif m_abs:
                fechar()
                paras.append(f"## {m_abs.group(1).capitalize()}")
                atual.append(m_abs.group(2))
            else:
                atual.append(s)
        fechar()
        com_texto += 1 if paras else 0
        saida.append(marca_pagina(n, rel_pdf))
        saida.extend(paras)
        for k, (sha, ext, w, h) in enumerate(imagens.get(n, []), 1):
            saida.append(f"![imagem {k} da página {n} do PDF ({w}x{h} px)](imagens/{sha}.{ext})")
        if n in tabelas and tabelas[n].strip():
            com_tabela.append(n)
            saida.append(f"**Página {n} em colunas (aproximação para conferir tabelas; colunas de texto vizinhas podem se misturar):**\n\n```text\n{tabelas[n]}\n```")
    return "\n\n".join(saida).strip() + "\n", com_texto, com_tabela


def paginas_com_legenda_de_tabela(bruto: str) -> List[int]:
    return [n for n, p in enumerate(bruto.split("\f"), 1) if LEGENDA_TABELA_RX.search(p)]


def texto_em_colunas(pdf: str, pagina: int) -> str:
    """Texto da página no modo `-layout` (alinha as colunas das tabelas), sem espaços no fim das linhas e sem linhas em branco em excesso."""
    out = _rodar(shutil.which("pdftotext") or "pdftotext", "-layout", "-enc", "UTF-8", "-f", str(pagina), "-l", str(pagina), pdf, "-") or ""
    out = ocultar_emails(out.replace("\f", ""))
    linhas = [l.rstrip() for l in out.split("\n")]
    texto = re.sub(r"\n{3,}", "\n\n", "\n".join(linhas)).strip("\n")
    return texto.replace("```", "'''")


def converter_pdftotext(pdf: str, rel_pdf: str, stem: str, com_imagens: bool, com_tabelas: bool, limite_px: int, indice: dict):
    exe = shutil.which("pdftotext")
    if not exe:
        raise SystemExit("pdftotext não encontrado (brew install poppler)")
    bruto = _rodar(exe, "-enc", "UTF-8", pdf, "-")
    if bruto is None:
        raise RuntimeError("pdftotext falhou")
    imagens = extrair_imagens(pdf, stem, limite_px, indice) if com_imagens else {}
    tabelas = {n: texto_em_colunas(pdf, n) for n in paginas_com_legenda_de_tabela(bruto)} if com_tabelas else {}
    texto, com_texto, com_tabela = limpar_texto(bruto, rel_pdf, imagens, tabelas)
    n_img = len({i[0] for lst in imagens.values() for i in lst})
    return texto, com_texto, {"imagens": n_img, "tabelas-em-colunas": com_tabela}


def _religar_imagens(txt: str, pasta: str, stem: str, pagina: int, indice: dict) -> str:
    """Troca `![](caminho)` de imagens geradas por outro backend por links para o repositório deduplicado `imagens/`."""

    def sub(m: "re.Match[str]") -> str:
        alvo = m.group(2)
        origem = alvo if os.path.isabs(alvo) else os.path.join(pasta, alvo)
        if not os.path.exists(origem):
            return m.group(0)
        if sha16(origem) in imagens_descartadas():
            return ""
        sha, ext, w, h = guardar_imagem(origem, indice, {"pdf": stem, "pagina": pagina})
        return f"![imagem da página {pagina} do PDF ({w}x{h} px)](imagens/{sha}.{ext})"

    return re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", sub, txt)


def converter_pymupdf4llm(pdf: str, rel_pdf: str, stem: str, com_imagens: bool, indice: dict):
    import pymupdf4llm  # type: ignore

    with tempfile.TemporaryDirectory() as tmp:
        kw = {"write_images": True, "image_path": tmp, "image_format": "png"} if com_imagens else {}
        partes = pymupdf4llm.to_markdown(pdf, page_chunks=True, **kw)
        saida, com_texto = [], 0
        for n, p in enumerate(partes, 1):
            txt = ocultar_emails(p.get("text", "")).strip()
            txt = _religar_imagens(txt, tmp, stem, n, indice)
            com_texto += 1 if txt else 0
            saida.append(f"{marca_pagina(n, rel_pdf)}\n\n{txt}")
    n_img = len({h for h, reg in indice.items() if any(u["pdf"] == stem for u in reg["usos"])})
    return "\n\n".join(saida) + "\n", com_texto, {"imagens": n_img, "tabelas-em-colunas": []}


def configurar_ambiente_marker() -> None:
    """Apple Silicon usa MPS e reserva 75% da RAM para a inferência."""
    import platform

    dispositivo, ram_inferencia, vram_tarefa = "cpu", 4, 1
    if platform.system() == "Darwin" and platform.machine() == "arm64":
        dispositivo = "mps"
        try:
            total = round(int(subprocess.run(["sysctl", "hw.memsize"], capture_output=True, text=True, check=True).stdout.split(":")[1].strip()) / 1024 ** 3)
        except Exception:
            total = 8
        ram_inferencia = int(total * 0.75)
        vram_tarefa = max(2, ram_inferencia // 4)
    os.environ.update({"TORCH_DEVICE": dispositivo, "INFERENCE_RAM": str(ram_inferencia), "VRAM_PER_TASK": str(vram_tarefa),
                       "OMP_NUM_THREADS": "4", "MKL_NUM_THREADS": "4"})


def converter_marker(pdf: str, rel_pdf: str, stem: str, marker_bin: str, indice: dict, modo: str = "fast", com_imagens: bool = True,
                     limite_px: int = 100):
    """Marker 2.x: tabelas em HTML dentro do Markdown, marcas de página `{N}----` trocadas por links. Medido em Yu-2025 (18 páginas,
    Apple Silicon, modelos já baixados): `--mode fast` leva 6 s e acerta as tabelas, mas não detecta figuras nem extrai imagens (o diagrama
    da arquitetura virou uma "tabela" com células truncadas); `--mode balanced` leva 182 s (cerca de 10 s por página), detecta figuras e
    diagramas e os salva em arquivos (`_page_N_Figure_M.jpeg`), mas reconheceu só 2 das 5 tabelas (baixa ~1,3 GB na primeira vez).
    Por isso o padrão é `fast` mais as imagens raster pelo `pdfimages` (deduplicadas), e `balanced` fica para os PDFs em que as figuras importam."""
    configurar_ambiente_marker()
    os.environ.setdefault("PYTORCH_ENABLE_MPS_FALLBACK", "1")
    with tempfile.TemporaryDirectory() as tmp:
        cmd = [marker_bin, pdf, "--output_dir", tmp, "--output_format", "markdown", "--html_tables_in_markdown", "--paginate_output",
               "--extract_images", "true", "--mode", modo, "--disable_tqdm"]
        r = subprocess.run(cmd, capture_output=True, check=False)
        pasta = os.path.join(tmp, stem)
        if r.returncode != 0 or not os.path.exists(os.path.join(pasta, stem + ".md")):
            raise RuntimeError(f"marker saiu com {r.returncode}: {r.stderr.decode('utf-8', 'replace')[-400:]}")
        texto = open(os.path.join(pasta, stem + ".md"), encoding="utf-8").read()
        texto = re.sub(r'<span id="page-\d+-\d+"></span>', "", texto)  # âncoras internas do Marker
        texto = ocultar_emails(texto)
        paginas = re.split(r"^\{(\d+)\}-{10,}\s*$", texto, flags=re.M)  # ['', '0', corpo0, '1', corpo1, ...]; o Marker numera a partir de 0
        saida, com_texto, n_tabelas = [], 0, 0
        raster = extrair_imagens(pdf, stem, limite_px, indice) if (com_imagens and modo == "fast") else {}  # o `balanced` já traz as figuras
        for i in range(1, len(paginas) - 1, 2):
            n, corpo = int(paginas[i]) + 1, paginas[i + 1]

            def religar(m: "re.Match[str]") -> str:
                pag = re.search(r"_page_(\d+)_", m.group(2))
                return _religar_imagens(m.group(0), pasta, stem, int(pag.group(1)) + 1 if pag else n, indice)

            corpo = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", religar, corpo)
            corpo = re.sub(r"\n{3,}", "\n\n", corpo).strip()
            com_texto += 1 if re.sub(r"<[^>]+>|!\[[^\]]*\]\([^)]*\)|\s", "", corpo) else 0
            n_tabelas += corpo.count("<table")
            for k, (sha, ext, w, h) in enumerate(raster.get(n, []), 1):
                corpo += f"\n\n![imagem {k} da página {n} do PDF ({w}x{h} px)](imagens/{sha}.{ext})"
            saida.append(f"{marca_pagina(n, rel_pdf)}\n\n{corpo}" if corpo else marca_pagina(n, rel_pdf))
    n_img = len({h for h, reg in indice.items() if any(u["pdf"] == stem for u in reg["usos"])})
    return "\n\n".join(saida).strip() + "\n", com_texto, {"imagens": n_img, "tabelas-em-colunas": [], "tabelas-html": n_tabelas}


# ----------------------------------------------------------------------------------------------------------------------
# arquivos de saída
# ----------------------------------------------------------------------------------------------------------------------
def cabecalho(pdf: str, alvos: dict, sha: str, info: dict, paginas_com_texto: int, metodo: str, extra: dict) -> str:
    """Cabeçalho com os campos do projeto e os do Open Knowledge Format v0.3 (`type`, `resource`, `sources`, `generated`).
    `resource` e `fonte-pdf` apontam para o endereço original quando há; a cópia local entra em `sources` e em `pdf-local`."""
    stem = os.path.splitext(os.path.basename(pdf))[0]
    ficha = os.path.join(FICHAS, stem + ".md")
    titulo = ((info.get("Title") or "").strip() or stem).replace('"', "'")
    hoje = date.today().isoformat()
    linhas = [
        "---",
        f'titulo: "{titulo}"',
        f'title: "{titulo}"',  # o título do estudo (do índice) é posto por indexar_estudos.py
        f'sidebar_label: "{stem}"',
        "type: Extracted Text",
        f'resource: "{alvos["alvo"]}"',
        "sources:",
    ]
    if alvos["url"]:
        linhas.append(f'  - resource: "{alvos["url"]}"')
    linhas += [f'  - resource: "{u}"' for _, u in enderecos_extras(alvos)]
    linhas.append(f"  - resource: {alvos['local']}")
    if os.path.exists(ficha):
        linhas.append(f"  - resource: ../fichas-de-leitura/{stem}.md")
    linhas += [
        "generated:",
        f"  by: {PRODUTOR}",
        f"  at: {hoje}",
        "tipo: texto-extraido-de-pdf",
        "status: bruto",
        f'fonte-pdf: "{alvos["alvo"]}"',
        f"pdf-local: {alvos['local']}",
        f"pdf-versionado: {'sim' if alvos['versionado'] else 'nao'}",
        f"url-inferida: {'sim' if alvos['inferida'] else 'nao'}",
        f"sha256-pdf: {sha}",
        f"paginas: {info.get('Pages', '?')}",
        f"paginas-com-texto: {paginas_com_texto}",
        f"imagens-unicas: {extra.get('imagens', 0)}",
        f"paginas-com-tabela-em-colunas: [{', '.join(str(n) for n in extra.get('tabelas-em-colunas', []))}]",
        f"tabelas-html: {extra.get('tabelas-html', 0)}",
        f"metodo: {metodo}",
        f"formato-conversao: {FORMATO}",
        f"convertido-em: {hoje}",
    ]
    if os.path.exists(ficha):
        linhas.append(f"ficha: ../fichas-de-leitura/{stem}.md")
    linhas.append("---")
    return "\n".join(linhas) + "\n\n"


def bloco_original(stem: str, alvos: dict, info: dict, extra: dict) -> str:
    """Links que levam ao PDF original (endereço da fonte) e à ficha de leitura; a cópia local fora do git só é citada em crase."""
    itens = itens_do_pdf(stem, alvos)
    if os.path.exists(os.path.join(FICHAS, stem + ".md")):
        itens.append(f"**Ficha de leitura:** [{stem}.md](../fichas-de-leitura/{stem}.md)")
    itens.append("**Índice desta pasta:** [textos extraídos](README.md)")
    partes = [f"Texto extraído automaticamente do PDF ({info.get('Pages', '?')} páginas)"]
    if extra.get("imagens"):
        partes.append(f"{extra['imagens']} imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`")
    if extra.get("tabelas-html"):
        partes.append(f"{extra['tabelas-html']} tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF)")
    if extra.get("tabelas-em-colunas"):
        partes.append("tabelas só aproximadas, em blocos de colunas")
    aviso = ""
    if alvos["inferida"]:
        aviso = " O endereço foi deduzido do identificador arXiv: o PDF de lá pode ser outra versão que a cópia local (confira com `fontes_pdf.py --verificar`)."
    return (
        "> " + " · ".join(itens) + "\n>\n"
        f"> {'; '.join(partes)}. Cada marca de página abaixo abre o PDF naquela página.{aviso}\n\n"
    )


def ler_campo(md: str, campo: str) -> Optional[str]:
    try:
        with open(md, encoding="utf-8") as f:
            for i, linha in enumerate(f):
                if i > 40:
                    break
                if linha.startswith(campo + ":"):
                    return linha.split(":", 1)[1].strip()
    except OSError:
        return None
    return None


def listar_pdfs(so: Optional[List[str]]) -> List[str]:
    arqs = sorted(os.path.join(ORIGEM, a) for a in os.listdir(ORIGEM) if a.lower().endswith(".pdf"))
    if so:
        arqs = [a for a in arqs if any(s.lower() in os.path.basename(a).lower() for s in so)]
    return arqs


def ler_indice_imagens() -> dict:
    p = os.path.join(IMAGENS, "INDEX.json")
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}


def gravar_indice_imagens(indice: dict) -> None:
    os.makedirs(IMAGENS, exist_ok=True)
    # só o que ainda existe em disco e tem uso; usos ordenados para o arquivo ser estável entre execuções
    limpo = {h: {**reg, "usos": sorted(reg["usos"], key=lambda u: (u["pdf"], u["pagina"]))} for h, reg in sorted(indice.items())
             if reg["usos"] and os.path.exists(os.path.join(IMAGENS, reg["arquivo"]))}
    with open(os.path.join(IMAGENS, "INDEX.json"), "w", encoding="utf-8") as f:
        json.dump(limpo, f, ensure_ascii=False, indent=1)
        f.write("\n")


def remover_imagens_orfas(indice: dict) -> int:
    """Apaga de `imagens/` os arquivos que nenhum PDF usa mais (por exemplo, o conjunto antigo do `pdfimages` quando o PDF passa para o Marker)."""
    if not os.path.isdir(IMAGENS):
        return 0
    usados = {reg["arquivo"] for reg in indice.values() if reg["usos"]}
    n = 0
    for nome in os.listdir(IMAGENS):
        if nome != "INDEX.json" and nome not in usados and re.fullmatch(r"[0-9a-f]{16}\.(png|jpg|jpeg)", nome):
            os.remove(os.path.join(IMAGENS, nome))
            n += 1
    return n


def _n_paginas_tabela(md: str) -> int:
    v = (ler_campo(md, "paginas-com-tabela-em-colunas") or "[]").strip("[] ")
    return len([x for x in v.split(",") if x.strip()]) or int(ler_campo(md, "tabelas-html") or 0)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--backend", choices=["auto", "pdftotext", "pymupdf4llm", "marker"], default="auto",
                    help="auto (padrão): marker se ~/.venvs/marker existir, senão pymupdf4llm se instalado, senão pdftotext")
    ap.add_argument("--marker-bin", default=os.environ.get("MARKER_BIN") or os.path.expanduser("~/.venvs/marker/bin/marker_single"),
                    help="caminho do marker_single (padrão: ~/.venvs/marker/bin/marker_single, ou MARKER_BIN)")
    ap.add_argument("--marker-modo", choices=["fast", "balanced", "accurate"], default="fast",
                    help="modo do Marker: fast (padrão; ~6 s por PDF de 18 páginas, tabelas boas, figuras só pelo pdfimages) ou "
                         "balanced (~10 s por página, detecta figuras e diagramas, mas acertou menos tabelas)")
    ap.add_argument("--so", action="append", help="só PDFs cujo nome contém este texto (repetível)")
    ap.add_argument("--forcar", action="store_true", help="refaz mesmo que o .md já esteja em dia")
    ap.add_argument("--sem-imagens", action="store_true", help="não extrai imagens")
    ap.add_argument("--sem-tabelas", action="store_true", help="não acrescenta o texto em colunas das páginas com tabela")
    ap.add_argument("--limite-px", type=int, default=100, help="ignora imagens com largura ou altura menor que isto (padrão 100)")
    ap.add_argument("--listar", action="store_true", help="lista o estado de cada PDF e sai")
    ap.add_argument("--dry-run", action="store_true", help="mostra o que faria, sem gravar")
    ap.add_argument("--so-enderecos", action="store_true", help="só atualiza os endereços do manifesto nos textos já gerados, sem converter")
    ap.add_argument("--manter-emails", action="store_true", help="não troca e-mails: para publicações, que ficam na íntegra")
    args = ap.parse_args()
    global OCULTAR_EMAILS
    OCULTAR_EMAILS = not args.manter_emails

    backend = args.backend
    if backend == "auto":
        if os.path.exists(args.marker_bin):
            backend = "marker"
        else:
            try:
                import pymupdf4llm  # type: ignore  # noqa: F401

                backend = "pymupdf4llm"
            except ImportError:
                backend = "pdftotext"
    if backend == "marker" and not (args.marker_bin and os.path.exists(args.marker_bin)):
        raise SystemExit("marker: informe --marker-bin ou MARKER_BIN apontando para o marker_single que funciona (python3 -m venv ~/.venvs/marker && ~/.venvs/marker/bin/pip install marker-pdf)")
    metodo = f"marker-{args.marker_modo}" if backend == "marker" else backend
    pdfs = listar_pdfs(args.so)
    if not pdfs:
        print("nenhum PDF encontrado")
        return 1
    os.makedirs(DESTINO, exist_ok=True)
    indice_img = ler_indice_imagens()
    fontes = ler_fontes()
    omissoes = ler_omissoes()
    feitos = pulados = vazios = falhas = 0
    for pdf in pdfs:
        stem = os.path.splitext(os.path.basename(pdf))[0]
        md = os.path.join(DESTINO, stem + ".md")
        if args.so_enderecos:
            if not os.path.exists(md):
                continue
            with open(md, encoding="utf-8", newline="") as f:
                antes = f.read()
            try:
                depois = aplicar_enderecos(antes, stem, alvos_do_pdf(stem, fontes))
            except ValueError as erro:
                print(f"FALHA {stem}: {erro}")
                falhas += 1
                continue
            if depois != antes:
                print(("[dry-run] " if args.dry_run else "") + f"endereços: {stem}")
                feitos += 1
                if not args.dry_run:
                    with open(md, "w", encoding="utf-8", newline="") as f:
                        f.write(depois)
            continue
        sha = sha256(pdf)
        em_dia = (os.path.exists(md) and ler_campo(md, "sha256-pdf") == sha and ler_campo(md, "metodo") == metodo
                  and ler_campo(md, "formato-conversao") == FORMATO
                  and (ler_campo(md, "fonte-pdf") or "").strip('"') == alvos_do_pdf(stem, fontes)["alvo"])  # mudou o endereço no manifesto: refaz
        if args.listar:
            print(f"{'ok   ' if em_dia else 'falta'}  {stem}")
            continue
        if em_dia and not args.forcar:
            pulados += 1
        elif args.dry_run:
            print(f"[dry-run] converteria {stem} ({backend})")
            continue
        else:
            info = info_pdf(pdf)
            print(f"convertendo {stem} ({info.get('Pages', '?')} páginas; {feitos + falhas + 1}º desta execução)", flush=True)
            alvos = alvos_do_pdf(stem, fontes)
            rel_pdf = alvos["marca"]  # nas marcas de página: o endereço original, o PDF versionado ou nenhum link
            for reg in indice_img.values():  # recomeça os usos deste PDF; as imagens de outros PDFs ficam
                reg["usos"] = [u for u in reg["usos"] if u["pdf"] != stem]
            try:
                if backend == "pdftotext":
                    texto, com_texto, extra = converter_pdftotext(pdf, rel_pdf, stem, not args.sem_imagens, not args.sem_tabelas, args.limite_px, indice_img)
                elif backend == "pymupdf4llm":
                    texto, com_texto, extra = converter_pymupdf4llm(pdf, rel_pdf, stem, not args.sem_imagens, indice_img)
                else:
                    texto, com_texto, extra = converter_marker(pdf, rel_pdf, stem, args.marker_bin, indice_img, args.marker_modo,
                                                               not args.sem_imagens, args.limite_px)
            except Exception as erro:  # um PDF ruim não derruba o lote
                print(f"FALHA {stem}: {erro}")
                falhas += 1
                continue
            if com_texto == 0:
                vazios += 1
                print(f"SEM TEXTO {stem}: PDF sem camada de texto (precisa de OCR, por exemplo o backend marker)")
            conteudo = (cabecalho(pdf, alvos, sha, info, com_texto, metodo, extra) + f"# {info.get('Title') or stem}\n\n"
                        + bloco_original(stem, alvos, info, extra) + aplicar_omissoes(texto, omissoes.get(stem)))
            with open(md, "w", encoding="utf-8", newline="\n") as f:
                f.write(aplicar_link_drive(conteudo, link_drive(stem, sha)))
            feitos += 1
            gravar_indice_imagens(indice_img)  # a cada PDF: se o lote for interrompido, o índice de imagens acompanha os .md já gravados
    if args.so_enderecos:
        print(f"textos com endereços {'a atualizar' if args.dry_run else 'atualizados'}: {feitos}; falhas: {falhas}")
        return 1 if falhas else 0
    if not args.listar and not args.dry_run:
        orfas = remover_imagens_orfas(indice_img)
        gravar_indice_imagens(indice_img)
        import indexar_estudos  # o índice dos textos (README, indice.json e blocos das fichas) é gerado a partir dos arquivos, não daqui

        indexar_estudos.gerar(quieto=True)
        print(f"PDFs: {len(pdfs)}; convertidos agora: {feitos}; já em dia: {pulados}; sem texto: {vazios}; falhas: {falhas}; método: {metodo}; imagens órfãs removidas: {orfas}")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
