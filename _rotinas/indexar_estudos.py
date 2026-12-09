#!/usr/bin/env python3
"""Índice dos estudos de referência: junta, por estudo, o que o projeto sabe dele em um JSON só, e mostra isso nas fichas de leitura.

Cada estudo é um PDF de `05-pesquisa/referencias-pdf/` (que não é versionado, salvo 10 sem link), o texto extraído dele em
`05-pesquisa/referencias-md/NOME.md` e, em geral, uma **ficha de leitura** em `05-pesquisa/fichas-de-leitura/NOME.md`. Os documentos do
projeto devem citar a **ficha** (não o PDF nem o texto extraído): a ficha é a nota curada; o resto é fonte.

Fontes do índice (nada é inventado aqui; tudo vem de um arquivo do projeto):
  * `referencias-pdf/fontes.json` (`fontes_pdf.py`): link original, SHA-256, tamanho, se o PDF fica no git;
  * `referencias-pdf/INDEX.md`: obra, identificador, licença e papel de cada PDF no projeto;
  * `referencias-md/NOME.md` (`pdf_para_markdown.py`): páginas, método de extração, tabelas, imagens, e as **palavras-chave oficiais**
    (as que o próprio artigo declara: "Keywords", "Index Terms", "Palavras-chave"; e a categoria arXiv do carimbo da página 1);
  * `referencias-md/anotacoes.json` (**curado**, não gerado): palavras-chave **inferidas** da leitura, a contribuição do estudo para a
    pesquisa e o que ele ajuda a sustentar; escrito por `--anotar` a partir do que a skill `anotar-estudo` produz;
  * os `refs.bib` de `publicacoes/latex/` (e dos projetos dentro dela) e os `.tex`: a chave BibTeX do estudo e onde o relatório e os artigos o citam;
  * os links dos documentos para a ficha (e os que ainda apontam para o PDF).

Saídas (todas reproduzíveis; as duas primeiras são geradas, a terceira é o único arquivo curado):
  * `referencias-md/indice.json`: o índice (um objeto por estudo, mais um índice invertido por palavra-chave);
  * `referencias-md/README.md`: a tabela dos textos extraídos, entre marcadores (uma visão do JSON);
  * em cada ficha, logo depois do título, o bloco entre `<!-- estudo:inicio -->` e `<!-- estudo:fim -->` com a fonte original, o texto
    extraído, as palavras-chave e a contribuição.

Uso (de dentro de inf2790-knowledge-discovery-research/, sempre com `python3 -I`):
  python3 -I _rotinas/indexar_estudos.py                     # regenera indice.json, o README e os blocos das fichas
  python3 -I _rotinas/indexar_estudos.py --verificar         # sai com 1 se algo estiver desatualizado (não grava)
  python3 -I _rotinas/indexar_estudos.py --anotar ARQ.json [--simular]   # incorpora anotações (palavras-chave inferidas e contribuição) a anotacoes.json
  python3 -I _rotinas/indexar_estudos.py --avaliar ARQ.json [--simular]   # relação do estudo com as lacunas e oportunidades (lacunas.json)
  python3 -I _rotinas/indexar_estudos.py --contexto          # pacote compacto de contexto da pesquisa, para modelo ou subagente
  python3 -I _rotinas/indexar_estudos.py --conferir A.json [B.json]   # ancoragem dos rascunhos: números, páginas, palavras-chave, lacunas, REVISAR
  python3 -I _rotinas/indexar_estudos.py --citacoes STEM     # onde o estudo é citado (LaTeX e documentos), para o contraste com o relatório
  python3 -I _rotinas/indexar_estudos.py --pendentes         # estudos sem ficha, sem palavras-chave inferidas, sem contribuição ou sem revisão humana
  python3 -I _rotinas/indexar_estudos.py --revisar STEM [STEM ...] [--desfazer]   # o AUTOR marca (ou desmarca) que releu a ficha e a anotação; regenera tudo
  python3 -I _rotinas/indexar_estudos.py --religar-pdfs [--executar]   # links Markdown para PDFs fora do git passam para o link original

Só escreve em `referencias-md/` e nos blocos delimitados das fichas. Nada é commitado.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import unicodedata
from datetime import date
from typing import Dict, List, Optional, Tuple

sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _comum as c  # noqa: E402

PESQ = os.path.join(c.DOCS, "05-pesquisa")
PDFS = os.path.join(PESQ, "referencias-pdf")
MDS = os.path.join(PESQ, "referencias-md")
FICHAS = os.path.join(PESQ, "fichas-de-leitura")
LATEX = os.path.join(PESQ, "publicacoes", "latex")
INDICE = os.path.join(MDS, "indice.json")
ANOTACOES = os.path.join(MDS, "anotacoes.json")
README_MD = os.path.join(MDS, "README.md")
LACUNAS = os.path.join(MDS, "lacunas.json")
MAPA_MD = os.path.join(PESQ, "mapa-de-estudos.md")
FORA_MD = os.path.join(PESQ, "lacunas-fora-do-escopo.md")
INI_MAPA = "<!-- mapa:inicio (gerado por _rotinas/indexar_estudos.py a partir de indice.json; não edite entre os marcadores) -->"
FIM_MAPA = "<!-- mapa:fim -->"
INI_FORA = "<!-- fora:inicio (gerado por _rotinas/indexar_estudos.py a partir de lacunas.json; não edite entre os marcadores) -->"
FIM_FORA = "<!-- fora:fim -->"
RELACOES = ("contrapoe", "parcial", "reforca", "neutra")
# pontuação de contribuição: componente -> (peso por ocorrência, teto de ocorrências contadas); os pesos são escolha nossa [I], não medida
PESOS = {
    "citacoes_latex": (0.5, 6),
    "documentos_via_ficha": (0.2, 10),
    "ancora_de_lacuna": (2.0, 3),
    "contrapoe": (3.0, 3),
    "parcial": (1.5, 3),
    "reforca": (1.0, 3),
    "oportunidade_dentro": (2.0, 3),
    "oportunidade_fora": (0.5, 3),
    "contribui_para": (1.0, 4),
    "revisao_humana": (1.0, 1),
}
PRODUTOR = "indexar_estudos.py"
INI_FICHA = "<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->"
FIM_FICHA = "<!-- estudo:fim -->"
INI_README = "<!-- indice:inicio (gerado por _rotinas/indexar_estudos.py a partir de indice.json; não edite entre os marcadores) -->"
INI_README_ANTIGO = "<!-- indice:inicio (gerado por _rotinas/pdf_para_markdown.py; não edite entre os marcadores) -->"
FIM_README = "<!-- indice:fim -->"

# estudos cuja nota curada não é uma ficha em `fichas-de-leitura/` (um estudo longo tem uma pasta de leitura própria)
# Estudos sem DOI nem arXiv, cujo nome de arquivo não se parece com o título do .bib: chave BibTeX confirmada à mão.
CHAVES_BIB_MANUAIS = {
    # os três documentos do RAISE dividem o mesmo DOI (um projeto no OSF); sem isto, os três recebem o título do primeiro
    "Thomas-2025-raise-recomendacoes": "thomas2026raise",
    "Thomas-2025-raise-construir-avaliar": "thomas2026raiseconstruir",
    "Thomas-2025-raise-escolher-usar": "thomas2026raiseescolher",
}

NOTAS_ALTERNATIVAS = {
}
PAGINAS_DE_INDICE = {"README.md", "Home.md", "INDEX.md", "PROVENIENCIA.md", "mapa-de-estudos.md", "lacunas-fora-do-escopo.md", "fluxo-de-estudos.md"}
CHAVES_ANOTACAO = ("palavras_chave_inferidas", "contribuicao", "contribui_para", "revisao_humana")

KW_RX = re.compile(r"(?im)^(?:[\W_]*|.*\b(?:General Terms|CCS Concepts):.*?)(?:(?:additional\s+)?key\s*-?\s*words?(?:\s+and\s+phrases)?|index\s+terms|palavras[\s-]*chave|mots[\s-]*cl[ée]s)[\W_]{0,4}[:—–-]?\s*(.*)$")
ARXIV_CAT_RX = re.compile(r"arXiv:\d{4}\.\d{4,5}v\d+\s*\[([a-z-]+(?:\.[A-Za-z-]+)?)\]")
CITE_RX = re.compile(r"\\[A-Za-z]*cite[A-Za-z]*\*?(?:\[[^\]]*\])*\{([^}]*)\}")


# ----------------------------------------------------------------------------------------------------------------------
# leitura das fontes
# ----------------------------------------------------------------------------------------------------------------------
def _json(caminho: str, padrao):
    try:
        return json.load(open(caminho, encoding="utf-8"))
    except (OSError, ValueError):
        return padrao


def norm_kw(s: str) -> str:
    s = unicodedata.normalize("NFC", re.sub(r"[*_`]+", "", s)).strip(" .;,:·•|-–—\t")
    return re.sub(r"\s+", " ", s)


def campo_md(texto: str, campo: str) -> Optional[str]:
    m = re.search(rf"^{re.escape(campo)}:\s*(.*)$", texto[:4000], re.M)
    return m.group(1).strip().strip('"') if m else None


def palavras_oficiais(texto_md: str) -> Tuple[List[str], List[str]]:
    """(palavras-chave declaradas pelo artigo, categorias arXiv). Só nas primeiras páginas, onde ficam."""
    corpo = texto_md.split("\n---\n", 1)[-1][:24000]
    termos: List[str] = []
    for m in KW_RX.finditer(corpo):
        resto = m.group(1).strip()
        if not resto:  # a lista pode vir na linha seguinte
            seguinte = corpo[m.end():].lstrip("\n").split("\n", 1)[0]
            resto = seguinte.strip()
        if not resto or len(resto) > 400:
            continue
        for t in re.split(r"[;,·•|]| {2,}|\s[—–-]\s", resto):
            t = norm_kw(t)
            if 2 <= len(t) <= 60 and t.lower() not in {x.lower() for x in termos}:
                termos.append(t)
        if termos:
            break
    cats = list(dict.fromkeys(ARXIV_CAT_RX.findall(corpo)))
    return termos[:15], cats


def linhas_do_index_md() -> Dict[str, dict]:
    """Linhas da tabela de PDFs de `referencias-pdf/INDEX.md`, por nome sem extensão."""
    saida: Dict[str, dict] = {}
    cab: Optional[List[str]] = None
    try:
        linhas = open(os.path.join(PDFS, "INDEX.md"), encoding="utf-8").read().splitlines()
    except OSError:
        return saida
    for ln in linhas:
        if not ln.startswith("|"):
            cab = None if cab and not ln.strip() else cab
            continue
        cel = [x.strip() for x in ln.strip().strip("|").split("|")]
        baixa = [x.lower() for x in cel]
        if baixa and baixa[0] == "arquivo" and any(x.startswith("obra") for x in baixa):
            cab = baixa
            continue
        if cab is None or re.match(r"^[-:\s]+$", cel[0] or "-"):
            continue
        m = re.match(r"^`([^`]+)\.pdf`", cel[0])
        if not m:
            continue

        def col(prefixo: str) -> str:
            i = next((k for k, x in enumerate(cab) if x.startswith(prefixo)), None)
            return cel[i] if i is not None and i < len(cel) else ""

        saida[m.group(1)] = {"obra": col("obra"), "identificador": col("identificador"), "licenca": col("licen"), "papel": col("papel")}
    return saida


_ACENTOS_LATEX = {"'": "\u0301", "`": "\u0300", "^": "\u0302", '"': "\u0308", "~": "\u0303", "=": "\u0304", ".": "\u0307",
                  "c": "\u0327", "v": "\u030c", "u": "\u0306", "H": "\u030b", "k": "\u0328"}
_ESPECIAIS_LATEX = {r"\ss": "ß", r"\o": "ø", r"\O": "Ø", r"\aa": "å", r"\AA": "Å", r"\ae": "æ", r"\AE": "Æ", r"\l": "ł", r"\L": "Ł",
                    r"\&": "&", r"\%": "%", r"\_": "_", r"\$": "$"}


def latex_para_unicode(valor: str) -> str:
    """Troca os acentos do LaTeX (`{\\'i}`, `\\c{c}`, `{\\~a}`, `\\^e`...) pelas letras acentuadas, que é como o texto aparece no índice e nos títulos."""
    def _acento(m: "re.Match") -> str:
        marca = _ACENTOS_LATEX[m.group(1)]
        letra = next(g for g in m.groups()[1:] if g)
        return unicodedata.normalize("NFC", letra + marca)
    valor = re.sub(r"\\(['`^\"~=.])\s*(?:\{\s*\\?([A-Za-z])\s*\}|\\?([A-Za-z]))", _acento, valor)
    valor = re.sub(r"\\([cvuHk])\s*(?:\{\s*([A-Za-z])\s*\}|\s([A-Za-z]))", _acento, valor)
    for macro, letra in _ESPECIAIS_LATEX.items():
        valor = re.sub(re.escape(macro) + r"(?![A-Za-z])(\{\})?", letra, valor)
    return valor


def _substituidas(pastas: List[str]) -> set:
    """Versões antigas de um mesmo texto: havendo `X` e `X-vN`, só a de maior número conta, para não dobrar as citações."""
    versoes: Dict[str, list] = {}
    for nome in pastas:
        m = re.fullmatch(r"(.+?)(?:-v(\d+))?", nome)
        versoes.setdefault(m.group(1), []).append((int(m.group(2) or 1), nome))
    return {nome for grupo in versoes.values() for _, nome in sorted(grupo)[:-1]}


def _andar_latex():
    """`os.walk` de `latex/` sem a compilação, os depreciados e as versões substituídas; ordem igual em qualquer sistema."""
    for base, dirs, arqs in os.walk(LATEX):
        fora = _substituidas(dirs) if base == LATEX else set()
        dirs[:] = sorted(d for d in dirs if d not in ("build", "node_modules", "_depreciados") and d not in fora)
        yield base, dirs, arqs


def ler_bib() -> Dict[str, dict]:
    """Entradas dos `refs.bib` de `latex/` e dos projetos dentro dela (os que o LaTeX usa) e de `referencias.bib` (a verificada):
    chave, autores, título, ano, veículo, DOI e texto bruto."""
    texto = ""
    projetos = []
    for base, _, arqs in _andar_latex():
        if "refs.bib" in arqs:
            projetos.append(os.path.join(base, "refs.bib"))
    do_projeto = os.path.join(PESQ, "referencias.bib")
    inicio_projeto = None
    for caminho in (*projetos, do_projeto):
        if os.path.exists(caminho):
            if caminho == do_projeto:
                inicio_projeto = len(texto)
            texto += "\n" + open(caminho, encoding="utf-8").read()
    no_projeto = set(re.findall(r"(?m)^@\w+\{([^,\s]+),", texto[inicio_projeto:])) if inicio_projeto is not None else set()
    no_latex = set(re.findall(r"(?m)^@\w+\{([^,\s]+),", texto[:inicio_projeto])) if inicio_projeto is not None else set()
    entradas: Dict[str, dict] = {}
    for bloco in re.split(r"(?m)^(?=@\w+\{)", texto):
        m = re.match(r"@\w+\{([^,\s]+),", bloco)
        if not m:
            continue

        def campo(nome: str) -> str:
            mm = re.search(rf"(?i)\b{nome}\s*=\s*", bloco)
            if not mm:
                return ""
            i = mm.end()
            if i < len(bloco) and bloco[i] == "{":  # valor entre chaves: leitura com chaves balanceadas
                prof, j = 0, i
                while j < len(bloco):
                    prof += (bloco[j] == "{") - (bloco[j] == "}")
                    j += 1
                    if prof == 0:
                        break
                valor = bloco[i + 1:j - 1]
            elif i < len(bloco) and bloco[i] == '"':
                j = bloco.find('"', i + 1)
                valor = bloco[i + 1:j if j > 0 else len(bloco)]
            else:
                valor = re.split(r"[,\n]", bloco[i:], 1)[0]
            valor = re.sub(r"\\url\{([^}]*)\}", r"\1", valor)  # \url{x} vira x (antes saía "urlx" no veículo)
            return re.sub(r"[{}\\]", "", latex_para_unicode(valor)).strip()

        if m.group(1) in entradas:
            continue
        link = re.search(r"doi\.org/([^}\s]+)", bloco.replace("\\_", "_"))  # bibliografia que guarda o DOI como link em `note`
        entradas[m.group(1)] = {"chave": m.group(1), "autores": campo("author"), "titulo": campo("title"), "ano": campo("year"),
                                "veiculo": campo("journal") or campo("booktitle") or campo("howpublished"), "doi": (campo("doi") or (link.group(1) if link else "")).lower(),
                                "bruto": bloco, "so_projeto": m.group(1) in no_projeto - no_latex}
    return entradas


def achar_chave_bib(stem: str, fonte: dict, bib: Dict[str, dict], tomadas: Optional[set] = None, so_exato: bool = False) -> Optional[str]:
    arxiv = (fonte.get("arxiv") or "").split("v")[0]
    doi = (fonte.get("doi") or "").lower().rstrip(".")
    tomadas = tomadas if tomadas is not None else set()
    for chave, e in bib.items():
        if arxiv and re.search(rf"\b{re.escape(arxiv)}\b", e["bruto"]):
            return chave
        if doi and e["doi"] and e["doi"].rstrip(".") == doi:
            return chave
    if so_exato:
        return None
    m = re.match(r"^([A-Za-z]+)-(\d{4})-(.+)$", stem)  # último recurso: sobrenome, ano (±1) e palavras do título; só se o melhor for único
    if not m:
        return None
    sobrenome, ano, resto = m.group(1).lower(), int(m.group(2)), set(w for w in re.split(r"[-_]", m.group(3).lower()) if len(w) >= 3)
    pontos: Dict[str, int] = {}
    for chave, e in bib.items():
        if chave in tomadas or not chave.startswith(sobrenome[:4]) or not e["ano"].isdigit() or abs(int(e["ano"]) - ano) > 1:
            continue
        alvo = (e["titulo"] + " " + chave).lower()
        comum = sum(1 for w in resto if w in alvo)
        if comum:
            pontos[chave] = comum * 2 + (1 if int(e["ano"]) == ano else 0)
    if not pontos:
        return None
    melhor = max(pontos.values())
    topo = [k for k, v in pontos.items() if v == melhor]
    return topo[0] if len(topo) == 1 else None


def citacoes_latex(bib_chaves: Dict[str, str]) -> Dict[str, List[dict]]:
    """Onde cada chave BibTeX é citada nos `.tex` do relatório e dos artigos (arquivo, linha, projeto, texto da linha)."""
    achados: Dict[str, List[dict]] = {}
    for base, _, arqs in _andar_latex():
        for a in sorted(arqs):
            if not a.endswith(".tex"):
                continue
            caminho = os.path.join(base, a)
            projeto = os.path.relpath(base, LATEX).split(os.sep)[0]
            for n, ln in enumerate(open(caminho, encoding="utf-8", errors="replace"), 1):
                if ln.lstrip().startswith("%"):
                    continue
                for m in CITE_RX.finditer(ln):
                    for ch in (x.strip() for x in m.group(1).split(",")):
                        if ch in bib_chaves:
                            achados.setdefault(ch, []).append({"projeto": projeto, "arquivo": c.rel(caminho), "linha": n, "texto": ln.strip()[:400]})
    return achados


def links_dos_documentos(stems: List[str]) -> Tuple[Dict[str, List[str]], Dict[str, List[str]]]:
    """Documentos que linkam a ficha do estudo e os que linkam o PDF (sem contar o texto extraído, `_progresso/` e a nota do próprio estudo)."""
    p_ficha: Dict[str, List[str]] = {s: [] for s in stems}
    p_pdf: Dict[str, List[str]] = {s: [] for s in stems}
    for md in c.listar_md("conteudo"):
        r = c.rel(md)
        if "/referencias-md/" in r or r.startswith("_progresso/") or os.path.basename(r) in PAGINAS_DE_INDICE:
            continue  # índices e páginas geradas linkam todas as fichas: não são citação do estudo (e tornariam o índice circular)
        texto = c.ler(md)
        for m in re.finditer(r"\]\(\s*<?[^)\s>]*?(fichas-de-leitura/|referencias-pdf/)([A-Za-z0-9._-]+?)(\.md|\.pdf)", texto):
            stem = m.group(2)
            if stem in p_ficha:
                destino = p_ficha if m.group(1) == "fichas-de-leitura/" else p_pdf
                propria = r.endswith(f"fichas-de-leitura/{stem}.md") or any(r.startswith(os.path.dirname(n) + "/") for n in [NOTAS_ALTERNATIVAS.get(stem, "|")])
                if r not in destino[stem] and not propria:  # a ficha e a pasta de notas do próprio estudo não contam como citação dele
                    destino[stem].append(r)
    return p_ficha, p_pdf


# ----------------------------------------------------------------------------------------------------------------------
# construção do índice
# ----------------------------------------------------------------------------------------------------------------------
def titulo_da_ficha(stem: str) -> Tuple[str, str, Optional[int]]:
    caminho = os.path.join(FICHAS, stem + ".md")
    if not os.path.exists(caminho):
        return "", "", None
    linhas = open(caminho, encoding="utf-8").read().split("\n")
    ini = (next((n for n in range(1, len(linhas)) if linhas[n].strip() == "---"), 0) + 1) if linhas and linhas[0].strip() == "---" else 0
    h1 = next((ln[2:].strip() for ln in linhas[ini:] if ln.startswith("# ")), "")  # depois do front matter: `# okf:inicio` não é título
    m = re.match(r"Ficha de leitura:\s*(.+?)\s*\((\d{4})\),\s*(.+)$", h1)
    return (m.group(3), m.group(1), int(m.group(2))) if m else (h1, "", None)


def construir() -> dict:
    fontes = _json(os.path.join(PDFS, "fontes.json"), {}).get("arquivos", {})
    anot = _json(ANOTACOES, {}).get("anotacoes", {})
    indice_md = linhas_do_index_md()
    bib = ler_bib()
    stems = sorted(set(fontes) | {f[:-3] for f in os.listdir(FICHAS) if f.endswith(".md") and f != "README.md"})
    p_ficha, p_pdf = links_dos_documentos(stems)
    img_idx = _json(os.path.join(MDS, "imagens", "INDEX.json"), {})
    img_por_estudo: Dict[str, int] = {}
    for reg in img_idx.values():
        for s_ in {u["pdf"] for u in reg.get("usos", [])}:
            img_por_estudo[s_] = img_por_estudo.get(s_, 0) + 1
    aval = _json(os.path.join(MDS, "imagens", "avaliacao.json"), {}).get("imagens", {})
    lac_json = _json(LACUNAS, {})
    lacunas = lac_json.get("lacunas", {})
    oportunidades = lac_json.get("oportunidades", {})
    chave_de: Dict[str, str] = {s: k for s, k in CHAVES_BIB_MANUAIS.items() if s in stems and k in bib}
    aproximado: set = set()
    for s in stems:  # primeiro o que casa por arXiv ou DOI; depois, só para o que sobrou, sobrenome + ano + título (chave nunca repetida)
        k = achar_chave_bib(s, fontes.get(s, {}), bib, so_exato=True)
        if s not in chave_de and k and k not in chave_de.values():
            chave_de[s] = k
    for s in stems:
        if s not in chave_de:
            k = achar_chave_bib(s, fontes.get(s, {}), bib, set(chave_de.values()))
            if k:
                chave_de[s] = k
                aproximado.add(s)
    cit = citacoes_latex({k: s for s, k in chave_de.items()})
    import pdf_para_markdown  # só aqui: aquele módulo também importa este

    no_git = pdf_para_markdown.pdfs_no_git()
    estudos: Dict[str, dict] = {}
    invertido: Dict[str, List[str]] = {}
    for s in stems:
        f = fontes.get(s, {})
        md = os.path.join(MDS, s + ".md")
        texto_md = open(md, encoding="utf-8").read() if os.path.exists(md) else ""
        ofi, cats = palavras_oficiais(texto_md) if texto_md else ([], [])
        t_ficha, aut_ficha, ano_ficha = titulo_da_ficha(s)
        b = bib.get(chave_de.get(s, ""), {})
        if b.get("so_projeto") and s not in CHAVES_BIB_MANUAIS:  # entrada só do referencias.bib, gerada dos registros: título e autores da ficha e o ano do nome continuam
            b = dict(b, titulo="" if t_ficha else b["titulo"], autores="" if aut_ficha else b["autores"], ano="")
        a = anot.get(s, {})
        # lista declarada transcrita do PDF, quando a conversão juntou os termos sem separador ou o estudo não tem texto extraído
        ofi = a.get("palavras_chave_declaradas") or ofi
        ano = int(b["ano"]) if b.get("ano", "").isdigit() else (ano_ficha or (int(re.match(r"^[^-]+-(\d{4})-", s).group(1)) if re.match(r"^[^-]+-(\d{4})-", s) else None))
        tem_ficha = os.path.exists(os.path.join(FICHAS, s + ".md"))
        alt = NOTAS_ALTERNATIVAS.get(s)
        cit_s = cit.get(chave_de.get(s, ""), [])
        inf = [norm_kw(x) for x in a.get("palavras_chave_inferidas", [])]
        estudos[s] = {
            "titulo": b.get("titulo") or t_ficha or campo_md(texto_md, "titulo") or s,
            "autores": b.get("autores") or aut_ficha,
            "ano": ano,
            "veiculo": b.get("veiculo", ""),
            "doi": f.get("doi") or b.get("doi") or None,
            "arxiv": f.get("arxiv"),
            "bib_chave": chave_de.get(s),
            "bib_chave_casamento": ("manual (CHAVES_BIB_MANUAIS)" if s in CHAVES_BIB_MANUAIS else "aproximado (sobrenome, ano e título): conferir" if s in aproximado else "exato (arXiv ou DOI)") if s in chave_de else None,
            "fonte": {"url_pdf": f.get("url_pdf"), "url_inferida": bool(f.get("url_inferida")), "url_pagina": f.get("url_pagina"),
                      "origem": f.get("origem"), "sha256": f.get("sha256"), "bytes": f.get("bytes"),
                      "pdf_versionado": s in no_git if f else None},
            "texto_extraido": {"arquivo": f"05-pesquisa/referencias-md/{s}.md" if texto_md else None,
                               "metodo": campo_md(texto_md, "metodo"), "convertido_em": campo_md(texto_md, "convertido-em"),
                               "paginas": int(campo_md(texto_md, "paginas") or 0) if (campo_md(texto_md, "paginas") or "").isdigit() else None,
                               "tabelas_html": int(campo_md(texto_md, "tabelas-html") or 0) if texto_md else None,
                               "imagens": img_por_estudo.get(s, 0) if texto_md else None,
                               "imagens_por_valor": {v: sum(1 for h, r in img_idx.items() if s in {u["pdf"] for u in r.get("usos", [])} and aval.get(h, {}).get("valor") == v)
                                                     for v in ("alto", "medio", "baixo")} if texto_md else None},
            "ficha": f"05-pesquisa/fichas-de-leitura/{s}.md" if tem_ficha else None,
            "nota_alternativa": alt,
            "papel": indice_md.get(s, {}).get("papel", ""),
            "licenca": indice_md.get(s, {}).get("licenca", ""),
            "palavras_chave": {"oficiais": ofi, "categorias_arxiv": cats, "inferidas": inf},
            "contribuicao": a.get("contribuicao", ""),
            "contribui_para": a.get("contribui_para", []),
            "anotacao": {"revisao_humana": bool(a.get("revisao_humana", False)), "revisado_em": a.get("revisado_em") if a.get("revisao_humana") else None,
                         "anotado_em": a.get("anotado_em"), "anotado_por": a.get("anotado_por"), "avaliado_lacunas_em": a.get("avaliado_lacunas_em")} if a else None,
            "citado_em": {"documentos_via_ficha": sorted(p_ficha[s]), "documentos_via_pdf": sorted(p_pdf[s]),
                          "latex": [{k: v for k, v in x.items() if k != "texto"} for x in cit_s]},
            "estado": {"tem_ficha": tem_ficha or bool(alt), "tem_palavras_inferidas": bool(inf), "tem_contribuicao": bool(a.get("contribuicao"))},
            "lacunas": [x for x in a.get("lacunas", []) if x.get("id") in lacunas],
            "ancora_de": [i for i, l in lacunas.items() if s in l.get("ancoras", [])],
            "oportunidades": [i for i, o in oportunidades.items() if s in o.get("estudos", [])],
        }
        estudos[s]["pontuacao"] = pontuar(estudos[s], oportunidades)
        for kw in ofi + inf:
            invertido.setdefault(kw.lower(), [])
            if s not in invertido[kw.lower()]:
                invertido[kw.lower()].append(s)
    lac_saida = {i: {**l, "estudos_contrapoem": sorted(s for s, e in estudos.items() if any(x["id"] == i and x["relacao"] == "contrapoe" for x in e["lacunas"])),
                     "estudos_parcial": sorted(s for s, e in estudos.items() if any(x["id"] == i and x["relacao"] == "parcial" for x in e["lacunas"])),
                     "estudos_reforcam": sorted(s for s, e in estudos.items() if any(x["id"] == i and x["relacao"] == "reforca" for x in e["lacunas"]))}
                 for i, l in lacunas.items()}
    return {
        "esquema": 1, "gerado_por": PRODUTOR,
        "pontuacao_pesos": {k: {"peso": v[0], "teto": v[1]} for k, v in PESOS.items()},
        "lacunas": lac_saida, "oportunidades": oportunidades,
        "descricao": "Índice dos estudos de referência; gerado de fontes.json, INDEX.md, os textos extraídos, anotacoes.json (curado), refs.bib e os links dos documentos. Não edite: rode _rotinas/indexar_estudos.py.",
        "total": len(estudos), "estudos": estudos,
        "indice_invertido": {k: sorted(v) for k, v in sorted(invertido.items())},
    }


# ----------------------------------------------------------------------------------------------------------------------
# saídas
# ----------------------------------------------------------------------------------------------------------------------
def dump_json(obj: dict) -> str:
    return json.dumps(obj, ensure_ascii=False, indent=1, sort_keys=False) + "\n"


def bloco_da_ficha(s: str, e: dict) -> str:
    f = e["fonte"]
    t = e["texto_extraido"]
    partes: List[str] = []
    doi = f"https://doi.org/{e['doi']}" if e.get("doi") else ""
    extra = f" · **DOI:** [{doi}]({doi})" if doi else ""
    if f["url_pagina"] and f["url_pagina"] not in (f["url_pdf"], doi):
        extra += f" · **Página do artigo:** [{f['url_pagina']}]({f['url_pagina']})"
    if f["url_pdf"]:
        nota = " (endereço deduzido do número arXiv; o PDF de lá pode ser outra versão)" if f["url_inferida"] else ""
        partes.append(f"> **Fonte original:** [{f['url_pdf']}]({f['url_pdf']}){nota}{extra}")
    elif f["pdf_versionado"]:
        partes.append(f"> **Fonte:** PDF sem endereço para baixar de novo, versionado em [`referencias-pdf/{s}.pdf`](../referencias-pdf/{s}.pdf){extra}")
    elif f["sha256"]:
        partes.append(f"> **Fonte:** sem endereço público; o PDF fica fora do git (`05-pesquisa/referencias-pdf/{s}.pdf`){extra}")
    if t["arquivo"]:
        def plural(n, um, varios):
            return f"{n} {um if n == 1 else varios}" if n else ""

        det = ", ".join(x for x in (plural(t["paginas"], "página", "páginas"), plural(t["tabelas_html"], "tabela", "tabelas"), plural(t["imagens"], "imagem", "imagens")) if x)
        copia = "" if f["pdf_versionado"] or not f["url_pdf"] else f" · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/{s}.pdf`, SHA-256 `{(f['sha256'] or '')[:12]}…`"
        partes.append(f"> **Texto extraído:** [`referencias-md/{s}.md`](../referencias-md/{s}.md) ({t['metodo']}; {det}){copia}")
    pk = e["palavras_chave"]
    kw = []
    if pk["oficiais"] or pk["categorias_arxiv"]:
        kw.append("declaradas pelo artigo: " + "; ".join(pk["oficiais"] + [f"arXiv {x}" for x in pk["categorias_arxiv"]]))
    if pk["inferidas"]:
        kw.append("inferidas da leitura: " + "; ".join(pk["inferidas"]))
    if kw:
        partes.append("> **Palavras-chave** " + " · ".join(kw))
    if e["contribuicao"]:
        ca = f" ({', '.join(e['contribui_para'])})" if e["contribui_para"] else ""
        rev = "" if (e["anotacao"] or {}).get("revisao_humana") else " `[I]` (sem revisão humana)"
        partes.append(f"> **Contribuição para a pesquisa:** {e['contribuicao']}{ca}{rev}")
    return INI_FICHA + "\n" + "\n>\n".join(partes) + "\n" + FIM_FICHA + "\n"


def tirar_bloco(texto: str) -> str:
    """Remove o bloco gerado (e a linha em branco que o segue), onde quer que esteja."""
    if INI_FICHA not in texto or FIM_FICHA not in texto:
        return texto
    i, j = texto.index(INI_FICHA), texto.index(FIM_FICHA) + len(FIM_FICHA)
    resto = texto[j:].lstrip("\n")
    antes = texto[:i].rstrip("\n")
    return antes + ("\n\n" if resto else "\n") + resto if antes.strip() else resto


def aplicar_na_ficha(texto: str, bloco: str) -> str:
    """Põe o bloco logo depois do título (primeiro `# ` depois do front matter); se já existe, troca no lugar certo."""
    texto = tirar_bloco(texto)
    linhas = texto.split("\n")
    inicio = 0
    if linhas and linhas[0].strip() == "---":
        inicio = next((n for n in range(1, len(linhas)) if linhas[n].strip() == "---"), 0) + 1
    k = next((n for n in range(inicio, len(linhas)) if linhas[n].startswith("# ")), None)
    if k is None:
        return texto
    return "\n".join(linhas[:k + 1]) + "\n\n" + bloco + "\n" + "\n".join(linhas[k + 1:]).lstrip("\n")


def tabela_readme(estudos: dict) -> str:
    linhas = [INI_README, "", "| Texto | Ficha | Fonte original | Páginas | Tabelas | Imagens | Palavras-chave (oficiais; inferidas) | Método |", "|---|---|---|--:|--:|--:|---|---|"]
    n_img = 0
    for s, e in estudos.items():
        t = e["texto_extraido"]
        if not t["arquivo"]:
            continue
        ficha = f"[ficha](../fichas-de-leitura/{s}.md)" if e["ficha"] else (f"[nota]({os.path.relpath(os.path.join(c.DOCS, e['nota_alternativa']), MDS)})" if e["nota_alternativa"] else "n/a")
        url = e["fonte"]["url_pdf"]
        fonte = f"[link]({url})" if url else (f"[pdf](../referencias-pdf/{s}.pdf)" if e["fonte"]["pdf_versionado"] else "sem endereço público")
        pk = e["palavras_chave"]
        kws = "; ".join(pk["oficiais"][:4]) + (" | " + "; ".join(pk["inferidas"][:4]) if pk["inferidas"] else "")
        linhas.append(f"| [{s}]({s}.md) | {ficha} | {fonte} | {t['paginas'] or '?'} | {t['tabelas_html'] or 0} | {t['imagens'] or 0} | {kws.replace('|', '/') or '—'} | {t['metodo']} |")
        n_img += t["imagens"] or 0
    idx = _json(os.path.join(MDS, "imagens", "INDEX.json"), {})
    mb = round(sum(r.get("bytes", 0) for r in idx.values()) / 1e6, 1)
    imagens = (f"Imagens: {len(idx)} arquivos únicos ({mb} MB) em [`imagens/`](imagens/INDEX.json); o índice diz, para cada arquivo, em que PDF e página ele aparece"
               if idx else "Imagens: nenhuma ainda; quando houver, `imagens/INDEX.json` dirá, para cada arquivo, em que PDF e página ele aparece")
    imagens += (", e [`imagens/avaliacao.json`](imagens/avaliacao.json) guarda a avaliação de valor para a pesquisa."
                if os.path.exists(os.path.join(MDS, "imagens", "avaliacao.json")) else ".")
    linhas += ["", imagens,
               "",f"O índice completo, com as palavras-chave, a contribuição de cada estudo, a chave BibTeX e onde o relatório o cita, está em [`indice.json`](indice.json); o que é curado (palavras-chave inferidas e contribuição) está em [`anotacoes.json`](anotacoes.json).", "", FIM_README, ""]
    return "\n".join(linhas)


def aplicar_readme(estudos: dict, texto: str) -> str:
    bloco = tabela_readme(estudos)
    for ini in (INI_README, INI_README_ANTIGO):
        if ini in texto and FIM_README in texto:
            i, j = texto.index(ini), texto.index(FIM_README) + len(FIM_README) + 1
            return texto[:i] + bloco + texto[j:]
    return texto.rstrip("\n") + "\n\n" + bloco


def pontuar(e: dict, oportunidades: dict) -> dict:
    """Pontuação de contribuição de um estudo: soma ponderada, com teto por componente, de sinais objetivos (citações no LaTeX, links de documentos
    para a ficha) e de sinais curados (âncora ou relação com lacunas, oportunidades, rótulos de contribuição, revisão humana)."""
    rel = [x["relacao"] for x in e["lacunas"]]
    contagens = {
        "citacoes_latex": len(e["citado_em"]["latex"]),
        "documentos_via_ficha": len(e["citado_em"]["documentos_via_ficha"]),
        "ancora_de_lacuna": len(e["ancora_de"]),
        "contrapoe": rel.count("contrapoe"),
        "parcial": rel.count("parcial"),
        "reforca": rel.count("reforca"),
        "oportunidade_dentro": sum(1 for i in e["oportunidades"] if oportunidades.get(i, {}).get("escopo") == "dentro"),
        "oportunidade_fora": sum(1 for i in e["oportunidades"] if oportunidades.get(i, {}).get("escopo") == "fora"),
        "contribui_para": len(e["contribui_para"]),
        "revisao_humana": 1 if (e["anotacao"] or {}).get("revisao_humana") else 0,
    }
    comp = {k: round(min(contagens[k], PESOS[k][1]) * PESOS[k][0], 2) for k in PESOS}
    return {"total": round(sum(comp.values()), 1), "componentes": {k: v for k, v in comp.items() if v}}


def _rotulo(s: str, e: dict) -> str:
    """Nome do estudo no mapa: link para a ficha (ou nota) quando há; sem ficha, só o nome."""
    destino = e["ficha"] or e["nota_alternativa"]
    if destino:
        return f"[{s}]({os.path.relpath(os.path.join(c.DOCS, destino), PESQ)})"
    return f"`{s}` (sem ficha)"


def bloco_mapa(ind: dict) -> str:
    est = ind["estudos"]
    ordem = sorted(est, key=lambda s: (-est[s]["pontuacao"]["total"], s))
    L = [INI_MAPA, "", "### Ranking de contribuição (30 primeiros)", "",
         f"A pontuação é **provisória** `[I]`: soma ponderada de sinais objetivos (citações no LaTeX, links de documentos para a ficha) e de sinais curados (lacunas, oportunidades, rótulos de contribuição). Hoje {sum(1 for e in est.values() if e['estado']['tem_contribuicao'])} de {len(est)} estudos têm anotação e {sum(1 for e in est.values() if e['lacunas'])} foram avaliados contra as lacunas; o ranking muda quando o restante for anotado. A lista completa está em [`indice.json`](referencias-md/indice.json).", "",
         "| # | Estudo | Pontos | Citações no LaTeX | Lacunas (contrapõe, parcial, reforça, âncora) | Oportunidades | Palavras-chave |", "|--:|---|--:|--:|---|---|---|"]
    for n, s in enumerate(ordem[:30], 1):
        e = est[s]
        rel = [x["relacao"] for x in e["lacunas"]]
        pk = (e["palavras_chave"]["oficiais"] + e["palavras_chave"]["inferidas"])[:4]
        L.append(f"| {n} | {_rotulo(s, e)} | {e['pontuacao']['total']} | {len(e['citado_em']['latex'])} | {rel.count('contrapoe')}, {rel.count('parcial')}, {rel.count('reforca')}, {len(e['ancora_de'])} | {', '.join(e['oportunidades']) or '—'} | {'; '.join(pk).replace('|', '/') or '—'} |")
    L += ["", "### Como a pontuação é calculada", "", "| Componente | Peso por ocorrência | Teto de ocorrências |", "|---|--:|--:|"]
    nomes = {"citacoes_latex": "citações do estudo nos `.tex`", "documentos_via_ficha": "documentos que linkam a ficha", "ancora_de_lacuna": "ser âncora de uma lacuna",
             "contrapoe": "contrapor uma lacuna (curado)", "parcial": "contrapor em parte (curado)", "reforca": "reforçar uma lacuna (curado)",
             "oportunidade_dentro": "oportunidade dentro do escopo (curado)", "oportunidade_fora": "oportunidade fora do escopo (curado)",
             "contribui_para": "rótulos de contribuição (curado)", "revisao_humana": "anotação relida pelo autor"}
    for k, (peso, teto) in PESOS.items():
        L.append(f"| {nomes[k]} | {peso} | {teto} |")
    L += ["", "### Lacunas identificadas", "", "Fraquezas documentadas das referências-âncora ([contexto da pesquisa](contexto-da-pesquisa.md)). **Contrapõem** os estudos que, a partir do texto, mostram que a lacuna deixa de valer (a afirmação da proposta precisa ser revista); **reforçam** os que repetem a fraqueza.", "",
          "| ID | Lacuna | Diferencial e pilar | Escopo | Âncoras | Contrapõem | Reforçam |", "|---|---|---|---|---|---|---|"]
    for i, l in ind["lacunas"].items():
        anc = ", ".join(_rotulo(a, est[a]) if a in est else f"`{a}`" for a in l.get("ancoras", []))
        cp = ", ".join(_rotulo(a, est[a]) for a in l["estudos_contrapoem"] + l["estudos_parcial"]) or "—"
        rf = ", ".join(_rotulo(a, est[a]) for a in l["estudos_reforcam"]) or "—"
        L.append(f"| `{i}` | {l['titulo']} | {l.get('diferencial', '')} / {l.get('pilar', '')} | {l.get('escopo', '')} | {anc} | {cp} | {rf} |")
    L += ["", "### Oportunidades de estudo", "", "| ID | Oportunidade | Escopo | Liga a | Estudos |", "|---|---|---|---|---|"]
    for i, o in ind["oportunidades"].items():
        L.append(f"| `{i}` | {o['titulo']} | {o['escopo']} | {o.get('liga_a', '')} | {', '.join(_rotulo(s, est[s]) for s in o.get('estudos', []) if s in est) or '—'} |")
    freq: Dict[str, List[str]] = {}
    for s, e in est.items():
        for k in e["palavras_chave"]["oficiais"] + e["palavras_chave"]["inferidas"]:
            freq.setdefault(k.lower(), []).append(s)
    top = sorted(freq.items(), key=lambda kv: (-len(kv[1]), kv[0]))[:25]
    L += ["", "### Palavras-chave mais frequentes", "", "| Palavra-chave | Estudos | Quais |", "|---|--:|---|"]
    for k, ss in top:
        L.append(f"| {k} | {len(ss)} | {', '.join(f'`{x}`' for x in sorted(ss)[:4])}{' ...' if len(ss) > 4 else ''} |")
    L += ["", FIM_MAPA]
    return "\n".join(L)


def bloco_fora(ind: dict) -> str:
    est = ind["estudos"]
    L = [INI_FORA, "", "| ID | Item | Tipo | Escopo | Estudos relacionados | Gatilho para entrar | Origem |", "|---|---|---|---|---|---|---|"]
    for i, o in ind["oportunidades"].items():
        if o.get("escopo") == "fora":
            L.append(f"| `{i}` | {o['titulo']} | oportunidade | fora | {', '.join(_rotulo(s, est[s]) for s in o.get('estudos', []) if s in est) or '—'} | {o.get('gatilho') or 'a definir'} | {o.get('origem', '')} |")
    for i, l in ind["lacunas"].items():
        if l.get("escopo") in ("fora", "extensao"):
            L.append(f"| `{i}` | {l['titulo']} | lacuna | {l['escopo']} | {', '.join(_rotulo(a, est[a]) for a in l.get('ancoras', []) if a in est) or '—'} | {l.get('gatilho') or 'a definir'} | {l.get('origem', '')} |")
    L += ["", FIM_FORA]
    return "\n".join(L)


def pacote_de_contexto() -> str:
    """Pacote compacto de contexto da pesquisa (pilares, diferenciais, linha de base, critérios de escopo e lacunas LAC-nn) para dar a um modelo
    ou subagente sem que ele leia o contexto inteiro. Gerado de `contexto-da-pesquisa.md` e de `lacunas.json`."""
    pagina = os.path.join(PESQ, "contexto-da-pesquisa.md")
    t = open(pagina, encoding="utf-8").read() if os.path.exists(pagina) else ""
    pilares = re.findall(r"\*\*(P\d)\. ([^*]+)\*\*", t)
    difs = re.findall(r"\|\s*\*\*(D\d)\*\*\s*\|\s*([^|]+?)\s*\|", t)
    lac = _json(LACUNAS, {}).get("lacunas", {})
    L = ["CONTEXTO DA PESQUISA (Knowledge Discovery Research).", "", "PILARES:"]
    L += [f"- {c}. {n.strip()}" for c, n in dict(pilares).items()]
    L += ["", "DIFERENCIAIS:"] + [f"- {c}: {' '.join(d.split())[:260]}" for c, d in dict(difs).items()]
    L += ["", "LINHA DE BASE: B1 = linha de base.",
          "", "CRITÉRIO DE ESCOPO: entra o item que corrige uma fraqueza documentada, é mensurável com os recursos do projeto e rende resultado publicável mesmo se negativo.",
          "", "LACUNAS JÁ IDENTIFICADAS (fraquezas das referências-âncora; relação do estudo com cada uma: contrapoe, parcial, reforca ou neutra):"]
    L += [f"- {i} ({l.get('diferencial', '')}/{l.get('pilar', '')}): {l['fraqueza']} Âncoras: {', '.join(l.get('ancoras', []))}." for i, l in lac.items()]
    ops = _json(LACUNAS, {}).get("oportunidades", {})
    L += ["", "OPORTUNIDADES JÁ REGISTRADAS (não duplicar; se for a mesma, use exatamente o mesmo título):"] + [f"- {i}: {o['titulo']} ({o['escopo']})" for i, o in ops.items()]
    return "\n".join(L)


def _numeros(s: str) -> List[str]:
    return [n for n in re.findall(r"\d+(?:[.,]\d+)?", s) if len(re.sub(r"\D", "", n)) >= 2]


def _sem_acento(s: str) -> str:
    return re.sub(r"[\u0300-\u036f]", "", unicodedata.normalize("NFD", s.lower()))


def conferir(arquivos: List[str]) -> int:
    """Checagens de ancoragem dos rascunhos de anotação e avaliação (feitos por modelo local ou subagente): cada número da contribuição e das
    evidências precisa aparecer na ficha ou no texto extraído do estudo; cada página citada precisa existir; cada palavra-chave precisa ter uma
    palavra significativa no texto; lacunas e rótulos precisam existir; `contrapoe` e `parcial` saem como REVISAR."""
    indice = construir()
    est = indice["estudos"]
    lac = set(indice["lacunas"])
    itens: Dict[str, dict] = {}
    for a in arquivos:
        for x in json.load(open(a, encoding="utf-8")):
            itens.setdefault(x["stem"], {}).update(x)
    stop = set("de da do das dos a o as os e em um uma para por com sem que na no nas nos ao the of and in on for to with an by is are".split())
    n_ok = n_al = n_rev = 0
    for s, x in sorted(itens.items()):
        e = est.get(s)
        if not e:
            print(f"{s}: ESTUDO DESCONHECIDO")
            n_al += 1
            continue
        texto = ""
        for caminho in (os.path.join(FICHAS, s + ".md"), os.path.join(MDS, s + ".md"), os.path.join(c.DOCS, e["nota_alternativa"]) if e["nota_alternativa"] else ""):
            if caminho and os.path.exists(caminho):
                texto += "\n" + open(caminho, encoding="utf-8").read()
        base = _sem_acento(texto)
        b1 = re.sub(r"(?<=\d),(?=\d)", ".", base)
        b2 = re.sub(r"(?<=\d)[.,](?=\d)", "", base)
        total_pag = e["texto_extraido"]["paginas"] or 0
        al: List[str] = []
        campos = [("contribuicao", x.get("contribuicao", ""))] + [(f"evidência {y.get('id')}", y.get("evidencia", "")) for y in x.get("lacunas", [])] + \
                 [("evidência de oportunidade", y.get("evidencia", "")) for y in x.get("oportunidades", [])]
        for nome, txt in campos:
            paginas = {int(p) for p in re.findall(r"\bp(?:ág(?:ina)?s?)?\.?\s*(\d+)", txt, flags=re.I)}
            faltam = [n for n in _numeros(txt) if n.replace(",", ".") not in b1 and re.sub(r"[.,]", "", n) not in b2 and int(re.sub(r"\D", "", n) or 0) not in paginas]
            if faltam:
                al.append(f"número sem apoio no texto em {nome}: {', '.join(faltam[:5])}")
            if total_pag and any(p > total_pag + 2 for p in paginas):
                al.append(f"página fora do documento em {nome}: {sorted(p for p in paginas if p > total_pag + 2)} (o texto tem {total_pag})")
        if len(x.get("contribuicao", "")) > 600:
            al.append("contribuição com mais de 600 caracteres")
        for k in x.get("palavras_chave_inferidas", []):
            sig = [w for w in re.split(r"\W+", _sem_acento(k)) if len(w) >= 4 and w not in stop]
            if sig and not any(w in base for w in sig):
                al.append(f"palavra-chave sem apoio no texto: {k}")
        for r in x.get("contribui_para", []):
            if not re.match(r"^(P[1-5]|D[1-5]|B\d|RQ|E\d|M\d|BL-\d+|G[12])\b", r.strip()):
                al.append(f"rótulo de contribuição sem código conhecido: {r}")
        for y in x.get("lacunas", []):
            if y.get("id") not in lac:
                al.append(f"lacuna desconhecida: {y.get('id')}")
            if y.get("relacao") in ("contrapoe", "parcial"):
                n_rev += 1
                al.append(f"REVISAR {y.get('id')} {y['relacao']}: {str(y.get('evidencia', ''))[:140]}")
        for y in x.get("oportunidades", []):
            if y.get("escopo") == "dentro" and not str(y.get("liga_a", "")).strip():
                al.append(f"oportunidade dentro do escopo sem liga_a: {y.get('titulo')}")
        if al:
            n_al += 1
            print(f"{s}:")
            for a_ in al:
                print("   -", a_)
        else:
            n_ok += 1
    print(f"\nestudos conferidos: {len(itens)}; sem alerta: {n_ok}; com alerta: {n_al}; relações a revisar: {n_rev}")
    return 0


def aplicar_bloco(texto: str, ini: str, fim: str, bloco: str) -> str:
    if ini in texto and fim in texto:
        i, j = texto.index(ini), texto.index(fim) + len(fim)
        return texto[:i] + bloco + texto[j:]
    return texto


def aplicar_titulo_do_site(texto: str, stem: str, titulo: str) -> str:
    """Prepara o texto extraído para o site (Docusaurus): `title` (título do estudo, do índice) e `sidebar_label` (o nome do arquivo, que ordena por
    autor) no front matter; o primeiro título `# ` vira o título do índice (o do PDF é metadado, às vezes lixo, e uma barra invertida nele
    quebra o build); e todo `<` fora das tabelas HTML do Marker vira `&lt;`, porque trechos de código e de XML do artigo (`<http://x”>`,
    `<owl:Ontology ...>`) viram autolink ou HTML no Markdown e derrubam a compilação. Idempotente."""
    linhas = texto.split("\n")
    if not linhas or linhas[0].strip() != "---":
        return texto
    fim = next((n for n in range(1, len(linhas)) if linhas[n].strip() == "---"), None)
    if fim is None:
        return texto
    fm = [ln for ln in linhas[1:fim] if not ln.startswith(("title:", "sidebar_label:"))]
    pos = next((n + 1 for n, ln in enumerate(fm) if ln.startswith("titulo:")), 0)
    fm[pos:pos] = [f"title: {json.dumps(titulo, ensure_ascii=False)}", f"sidebar_label: {json.dumps(stem, ensure_ascii=False)}"]
    corpo = linhas[fim + 1:]
    for n, ln in enumerate(corpo):
        if ln.startswith("# "):
            corpo[n] = "# " + titulo.replace("\\", "/")
            break
    visto = False
    for n, ln in enumerate(corpo):  # só um H1 (o título); `# ...` de comentário de código do artigo vira H2
        if ln.startswith("# "):
            if visto:
                corpo[n] = "#" + ln
            visto = True
    pedacos = re.split(r"(<table>.*?</table>)", "\n".join(corpo), flags=re.S)
    corpo_txt = "".join(p_ if i % 2 else p_.replace("<", "&lt;") for i, p_ in enumerate(pedacos))
    # endereço solto com aspas tipográficas ou `>` (trecho de código) vira autolink inválido: `://` vira entidade
    corpo_txt = re.sub(r"(https?)://(?=[^\s]*[”“>])", r"\1&#58;//", corpo_txt)
    return "\n".join([linhas[0]] + fm + [linhas[fim]]) + "\n" + corpo_txt


def plano() -> Tuple[Dict[str, str], dict]:
    """O que seria gravado: {caminho: novo conteúdo}."""
    indice = construir()
    saidas: Dict[str, str] = {INDICE: dump_json(indice)}
    if os.path.exists(README_MD):
        saidas[README_MD] = aplicar_readme(indice["estudos"], open(README_MD, encoding="utf-8").read())
    for caminho_pag, ini, fim, gerar_bloco in ((MAPA_MD, INI_MAPA, FIM_MAPA, bloco_mapa), (FORA_MD, INI_FORA, FIM_FORA, bloco_fora)):
        if os.path.exists(caminho_pag):
            atual_pag = open(caminho_pag, encoding="utf-8").read()
            saidas[caminho_pag] = aplicar_bloco(atual_pag, ini, fim, gerar_bloco(indice))
    for s, e in indice["estudos"].items():
        if e["texto_extraido"]["arquivo"]:
            cam_md = os.path.join(c.DOCS, e["texto_extraido"]["arquivo"])
            if os.path.exists(cam_md):
                atual_md = open(cam_md, encoding="utf-8").read()
                novo_md = aplicar_titulo_do_site(atual_md, s, e["titulo"])
                if novo_md != atual_md:
                    saidas[cam_md] = novo_md
    for s, e in indice["estudos"].items():
        caminho = os.path.join(FICHAS, s + ".md")
        if os.path.exists(caminho):
            atual = open(caminho, encoding="utf-8").read()
            novo = aplicar_na_ficha(atual, bloco_da_ficha(s, e))
            if novo != atual:
                saidas[caminho] = novo
    return saidas, indice


def gerar(verificar: bool = False, quieto: bool = False) -> int:
    saidas, indice = plano()
    mudam = []
    for caminho, novo in saidas.items():
        atual = open(caminho, encoding="utf-8").read() if os.path.exists(caminho) else None
        if atual != novo:
            mudam.append(caminho)
            if not verificar:
                with open(caminho, "w", encoding="utf-8", newline="\n") as f:
                    f.write(novo)
    if not quieto:
        e = indice["estudos"]
        print(f"estudos: {len(e)}; com ficha ou nota: {sum(1 for x in e.values() if x['estado']['tem_ficha'])}; "
              f"com palavras-chave oficiais: {sum(1 for x in e.values() if x['palavras_chave']['oficiais'])}; "
              f"com palavras-chave inferidas: {sum(1 for x in e.values() if x['estado']['tem_palavras_inferidas'])}; "
              f"com contribuição: {sum(1 for x in e.values() if x['estado']['tem_contribuicao'])}; com chave BibTeX: {sum(1 for x in e.values() if x['bib_chave'])}")
        print(("desatualizados: " if verificar else "gravados: ") + str(len(mudam)) + (" — " + ", ".join(c.rel(m) for m in mudam[:6]) if mudam and verificar else ""))
    return 1 if (verificar and mudam) else 0


def anotar(arquivo: str, simular: bool = False, so_palavras: bool = False) -> int:
    """Incorpora a `anotacoes.json` uma lista [{stem, palavras_chave_inferidas, contribuicao, contribui_para, revisao_humana?}].
    Com `so_palavras`, a contribuição é opcional, e o que vier vazio não apaga o que já estava; `palavras_chave_declaradas` também é aceito."""
    novas = json.load(open(arquivo, encoding="utf-8"))
    if isinstance(novas, dict):
        novas = novas.get("anotacoes", novas.get("estudos", []))
    atual = _json(ANOTACOES, {"esquema": 1, "descricao": "Anotações curadas por estudo (palavras-chave inferidas da leitura, contribuição para a pesquisa). Lido por indexar_estudos.py; escrito por --anotar.", "anotacoes": {}})
    fontes = _json(os.path.join(PDFS, "fontes.json"), {}).get("arquivos", {})
    n = 0
    for a in novas:
        s = a.get("stem")
        if not s or (s not in fontes and not os.path.exists(os.path.join(FICHAS, s + ".md"))):
            print(f"ignorado (estudo desconhecido): {s}")
            continue
        kws = [norm_kw(x) for x in a.get("palavras_chave_inferidas", []) if norm_kw(x)]
        if len(kws) > 12 or any(len(k) > 60 for k in kws):
            print(f"ignorado ({s}): até 12 palavras-chave de até 60 caracteres")
            continue
        reg = {"palavras_chave_inferidas": list(dict.fromkeys(kws)), "contribuicao": " ".join(str(a.get("contribuicao", "")).split()),
               "contribui_para": [" ".join(x.split()) for x in a.get("contribui_para", [])],
               "revisao_humana": bool(a.get("revisao_humana", False)),
               "anotado_em": date.today().isoformat(), "anotado_por": a.get("anotado_por", "agente de IA, a partir da ficha e do texto extraído")}
        if reg["contribuicao"] and len(reg["contribuicao"]) > 600:
            print(f"ignorado ({s}): contribuição com mais de 600 caracteres")
            continue
        if len(reg["contribui_para"]) > 4:
            print(f"ignorado ({s}): contribui_para aceita até 4 rótulos")
            continue
        if so_palavras:
            declaradas = [norm_kw(x) for x in a.get("palavras_chave_declaradas", []) if norm_kw(x)]
            if declaradas:
                reg["palavras_chave_declaradas"] = declaradas
            reg = {k: v for k, v in reg.items() if v or k == "revisao_humana"}
            if not reg.get("palavras_chave_inferidas") and not declaradas:
                print(f"ignorado ({s}): sem palavras-chave")
                continue
        elif not reg["contribuicao"] or not reg["palavras_chave_inferidas"]:
            print(f"ignorado ({s}): faltam palavras-chave inferidas ou contribuição")
            continue
        atual["anotacoes"][s] = {**atual["anotacoes"].get(s, {}), **reg}
        if not reg["revisao_humana"]:
            atual["anotacoes"][s].pop("revisado_em", None)   # anotação nova volta a exigir a releitura do autor
        n += 1
    atual["anotacoes"] = dict(sorted(atual["anotacoes"].items()))
    if simular:
        print(f"[simulação] {n} anotações válidas; nada foi gravado")
        return 0
    with open(ANOTACOES, "w", encoding="utf-8", newline="\n") as f:
        f.write(dump_json(atual))
    print(f"anotações incorporadas: {n}; total em anotacoes.json: {len(atual['anotacoes'])}")
    return 0


def revisar(stems: List[str], desfazer: bool = False) -> int:
    """O AUTOR marca que releu a ficha e a anotação (palavras-chave, contribuição, relações com lacunas e oportunidades) de cada estudo:
    `revisao_humana: true` e `revisado_em` em `anotacoes.json`. `--desfazer` volta para `false`. Em seguida regenera o índice, o README e
    os blocos das fichas (o `[I]` (sem revisão humana) sai da contribuição) e o filtro "Revisão humana" da página /estudos do site passa
    a refletir. Uma anotação nova (`--anotar`) volta a `false`: o que o autor releu foi a versão anterior. Quem roda este comando é o
    autor; subagentes e a sessão principal nunca marcam (skill `anotar-estudo`)."""
    atual = _json(ANOTACOES, {"esquema": 1, "anotacoes": {}})
    desconhecidos = [s for s in stems if s not in atual["anotacoes"]]
    if desconhecidos:
        print("sem anotação em anotacoes.json (rode a skill anotar-estudo antes): " + ", ".join(desconhecidos))
        return 1
    hoje = date.today().isoformat()
    for s in stems:
        reg = atual["anotacoes"][s]
        reg["revisao_humana"] = not desfazer
        if desfazer:
            reg.pop("revisado_em", None)
        else:
            reg["revisado_em"] = hoje
    with open(ANOTACOES, "w", encoding="utf-8", newline="\n") as f:
        f.write(dump_json(atual))
    todos = atual["anotacoes"]
    print(f"{'desmarcados' if desfazer else 'marcados como relidos pelo autor'}: {len(stems)}; revisados no total: {sum(1 for a in todos.values() if a.get('revisao_humana'))} de {len(todos)}")
    return gerar()


def religar_pdfs(executar: bool) -> int:
    """Troca, nos documentos, os links Markdown para um PDF que não é versionado pelo link do endereço original (`fontes.json`), e diz na
    mesma frase onde fica a cópia local. Links para PDFs versionados e crases com caminho não são tocados."""
    import pdf_para_markdown

    no_git = pdf_para_markdown.pdfs_no_git()
    fontes = _json(os.path.join(PDFS, "fontes.json"), {}).get("arquivos", {})
    rx = re.compile(r"\[([^\]]*)\]\(\s*<?(?:\.\./)*(?:05-pesquisa/)?referencias-pdf/([A-Za-z0-9._-]+)\.pdf(#[^)\s>]*)?>?\s*\)")
    total = 0
    for md in c.listar_md("conteudo"):
        r = c.rel(md)
        if "/referencias-md/" in r or r.startswith("_progresso/") or os.path.basename(r) in PAGINAS_DE_INDICE:
            continue  # índices e páginas geradas linkam todas as fichas: não são citação do estudo (e tornariam o índice circular)
        texto = c.ler(md)
        feitos = 0

        def sub(m: "re.Match[str]") -> str:
            nonlocal feitos
            f = fontes.get(m.group(2))
            if not f or not f.get("url_pdf") or m.group(2) in no_git:
                return m.group(0)
            feitos += 1
            rotulo = m.group(1).strip().strip("`")
            if not rotulo or rotulo.lower() in ("pdf local", "pdf") or rotulo.endswith(".pdf") or "referencias-pdf" in rotulo:
                return f"[PDF original]({f['url_pdf']}{m.group(3) or ''}) (cópia local, fora do git: `05-pesquisa/referencias-pdf/{m.group(2)}.pdf`)"
            return f"[{m.group(1)}]({f['url_pdf']}{m.group(3) or ''})"

        novo = "".join(p if i % 2 else rx.sub(sub, p) for i, p in enumerate(re.split(r"(```.*?```)", texto, flags=re.S)))
        if feitos:
            total += feitos
            print(f"{'trocados' if executar else 'trocaria'} {feitos} em {r}")
            if executar:
                with open(md, "w", encoding="utf-8", newline="\n") as f:
                    f.write(novo)
    print(f"links para PDFs não versionados: {total}")
    return 0


def avaliar(arquivo: str, simular: bool = False) -> int:
    """Incorpora a avaliação de lacunas e oportunidades: [{stem, lacunas: [{id, relacao, evidencia, nota}], oportunidades: [{titulo, descricao, escopo, liga_a, gatilho, evidencia}]}].
    As relações com lacunas vão para `anotacoes.json`; as oportunidades novas, para `lacunas.json` (com ID `OPO-nn`); as repetidas só ganham o estudo."""
    novas = json.load(open(arquivo, encoding="utf-8"))
    if isinstance(novas, dict):
        novas = novas.get("avaliacoes", [])
    lac = _json(LACUNAS, {"esquema": 1, "lacunas": {}, "oportunidades": {}})
    anot = _json(ANOTACOES, {"esquema": 1, "anotacoes": {}})
    fontes = _json(os.path.join(PDFS, "fontes.json"), {}).get("arquivos", {})
    hoje = date.today().isoformat()
    n_rel = n_opo = 0
    avisos: List[str] = []
    for item in novas:
        s = item.get("stem")
        if not s or (s not in fontes and not os.path.exists(os.path.join(FICHAS, s + ".md"))):
            print(f"ignorado (estudo desconhecido): {s}")
            continue
        relacoes = []
        for x in item.get("lacunas", []):
            if x.get("id") not in lac["lacunas"]:
                print(f"ignorado ({s}): lacuna desconhecida {x.get('id')}")
                continue
            if x.get("relacao") not in RELACOES:
                print(f"ignorado ({s}, {x['id']}): relação em {RELACOES}")
                continue
            if x["relacao"] != "neutra" and not str(x.get("evidencia", "")).strip():
                print(f"ignorado ({s}, {x['id']}): relação '{x['relacao']}' exige evidência (página ou seção do estudo)")
                continue
            relacoes.append({"id": x["id"], "relacao": x["relacao"], "evidencia": " ".join(str(x.get("evidencia", "")).split())[:300], "nota": " ".join(str(x.get("nota", "")).split())[:400]})
            if x["relacao"] in ("contrapoe", "parcial"):
                avisos.append(f"{s} {x['relacao']} {x['id']}: revisar a afirmação da proposta (skill contrastar-estudo-e-relatorio)")
        for o in item.get("oportunidades", []):
            tit = " ".join(str(o.get("titulo", "")).split())
            if not tit or o.get("escopo") not in ("dentro", "fora") or not str(o.get("descricao", "")).strip():
                print(f"ignorado ({s}): oportunidade exige titulo, descricao e escopo dentro ou fora")
                continue
            if o["escopo"] == "dentro" and not str(o.get("liga_a", "")).strip():
                print(f"ignorado ({s}, {tit}): oportunidade dentro do escopo exige liga_a (pilar, diferencial, requisito ou cenário)")
                continue
            existente = next((i for i, v in lac["oportunidades"].items() if norm_kw(v["titulo"]).lower() == norm_kw(tit).lower()), None)
            if existente:
                if s not in lac["oportunidades"][existente]["estudos"]:
                    lac["oportunidades"][existente]["estudos"].append(s)
                lac["oportunidades"][existente].setdefault("evidencia", {})[s] = " ".join(str(o.get("evidencia", "")).split())[:300]
            else:
                num = 1 + max([int(i.split("-")[1]) for i in lac["oportunidades"]] or [0])
                lac["oportunidades"][f"OPO-{num:02d}"] = {"titulo": tit, "descricao": " ".join(str(o["descricao"]).split())[:600], "escopo": o["escopo"], "estudos": [s],
                                                          "liga_a": str(o.get("liga_a", "")).strip(), "gatilho": str(o.get("gatilho", "")).strip(),
                                                          "evidencia": {s: " ".join(str(o.get("evidencia", "")).split())[:300]}, "origem": f"avaliação de {s} em {hoje}"}
            n_opo += 1
        reg = anot["anotacoes"].setdefault(s, {})
        reg["lacunas"] = relacoes
        reg["avaliado_lacunas_em"] = hoje
        n_rel += len(relacoes)
    print(f"relações com lacunas: {n_rel}; oportunidades registradas ou ampliadas: {n_opo}")
    for a in avisos:
        print("ATENÇÃO:", a)
    if simular:
        print("[simulação] nada foi gravado")
        return 0
    anot["anotacoes"] = dict(sorted(anot["anotacoes"].items()))
    for caminho_j, obj in ((ANOTACOES, anot), (LACUNAS, lac)):
        with open(caminho_j, "w", encoding="utf-8", newline="\n") as f:
            f.write(dump_json(obj))
    return 0


def mostrar_citacoes(stem: str) -> int:
    indice = construir()
    e = indice["estudos"].get(stem)
    if not e:
        print(f"estudo desconhecido: {stem}")
        return 1
    print(f"{stem} | chave BibTeX: {e['bib_chave'] or 'não achada'} | ficha: {e['ficha'] or e['nota_alternativa'] or 'n/a'} | texto: {e['texto_extraido']['arquivo'] or 'n/a'}")
    bib = {k: s for s, k in ((s, x['bib_chave']) for s, x in indice['estudos'].items()) if k}
    cit = citacoes_latex({e["bib_chave"]: stem}) if e["bib_chave"] else {}
    print(f"\nCitado no LaTeX ({len(cit.get(e['bib_chave'] or '', []))} ocorrências):")
    for x in cit.get(e["bib_chave"] or "", []):
        print(f"  {x['arquivo']}:{x['linha']}  [{x['projeto']}]  {x['texto'][:230]}")
    print(f"\nDocumentos que linkam a ficha ({len(e['citado_em']['documentos_via_ficha'])}):")
    for d in e["citado_em"]["documentos_via_ficha"]:
        print("  " + d)
    if e["citado_em"]["documentos_via_pdf"]:
        print("\nDocumentos que ainda linkam o PDF (troque pela ficha):")
        for d in e["citado_em"]["documentos_via_pdf"]:
            print("  " + d)
    return 0


def pendentes() -> int:
    e = construir()["estudos"]
    for rotulo, cond in (("sem ficha nem nota", lambda x: not x["estado"]["tem_ficha"]),
                         ("sem palavras-chave inferidas", lambda x: not x["estado"]["tem_palavras_inferidas"]),
                         ("sem contribuição", lambda x: not x["estado"]["tem_contribuicao"]),
                         ("sem avaliação de lacunas e oportunidades", lambda x: not (x["anotacao"] or {}).get("avaliado_lacunas_em")),
                         ("sem revisão humana (o autor ainda não releu a ficha e a anotação)", lambda x: not (x["anotacao"] or {}).get("revisao_humana")),
                         ("sem palavras-chave oficiais (o artigo não as declara ou não foram achadas)", lambda x: not x["palavras_chave"]["oficiais"])):
        lista = [s for s, x in e.items() if cond(x)]
        print(f"{rotulo}: {len(lista)}")
        if len(lista) <= 30:
            print("  " + ", ".join(lista))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--verificar", action="store_true", help="não grava; sai com 1 se algo estiver desatualizado")
    ap.add_argument("--anotar", metavar="ARQ.json", help="incorpora anotações a referencias-md/anotacoes.json")
    ap.add_argument("--so-palavras", action="store_true", help="com --anotar: grava só palavras-chave, sem exigir contribuição")
    ap.add_argument("--conferir", nargs="+", metavar="ARQ.json", help="checagens de ancoragem dos rascunhos de anotação e avaliação (um ou mais arquivos)")
    ap.add_argument("--contexto", action="store_true", help="imprime o pacote compacto de contexto da pesquisa (pilares, diferenciais, lacunas) para dar a um modelo ou subagente")
    ap.add_argument("--simular", action="store_true", help="com --anotar ou --avaliar: só valida e mostra quantas são válidas, sem gravar")
    ap.add_argument("--avaliar", metavar="ARQ.json", help="incorpora a avaliação de lacunas e oportunidades (lacunas.json e anotacoes.json)")
    ap.add_argument("--citacoes", metavar="STEM", help="mostra onde o estudo é citado")
    ap.add_argument("--pendentes", action="store_true", help="lista o que falta em cada estudo")
    ap.add_argument("--revisar", nargs="+", metavar="STEM", help="o autor marca que releu a ficha e a anotação do estudo (revisao_humana = true) e regenera tudo")
    ap.add_argument("--desfazer", action="store_true", help="com --revisar: volta o estudo para sem revisão humana")
    ap.add_argument("--religar-pdfs", action="store_true", help="troca links Markdown para PDFs não versionados pelo link original (com --executar grava)")
    ap.add_argument("--executar", action="store_true", help="com --religar-pdfs: grava (sem isso só mostra)")
    args = ap.parse_args()
    if args.anotar:
        return anotar(args.anotar, args.simular, args.so_palavras)
    if args.contexto:
        print(pacote_de_contexto())
        return 0
    if args.conferir:
        return conferir(args.conferir)
    if args.avaliar:
        return avaliar(args.avaliar, args.simular)
    if args.citacoes:
        return mostrar_citacoes(args.citacoes)
    if args.pendentes:
        return pendentes()
    if args.revisar:
        return revisar(args.revisar, args.desfazer)
    if args.religar_pdfs:
        return religar_pdfs(args.executar)
    return gerar(verificar=args.verificar)


if __name__ == "__main__":
    sys.exit(main())
