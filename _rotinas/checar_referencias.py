"""Rotina 6: referências (.bib, \\cite, PDFs e INDEX.md).

Sem rede. Confere o que dá para conferir por regras de formato:
- cada `.bib` (referencias.bib e os `refs.bib` do LaTeX da proposta): chaves duplicadas, campos mínimos,
  formato de DOI (`10.xxxx/...`) e de identificador arXiv (`AAMM.NNNNN`, mês 01-12), ano plausível;
- cada `\\cite{chave}` dos `.tex` tem entrada no `.bib` que o projeto LaTeX declara (`\\bibliography`/`\\addbibresource`);
- `05-pesquisa/referencias.md` e `referencias.bib` têm as mesmas chaves;
- `05-pesquisa/referencias-pdf/INDEX.md`: cada PDF e cada arquivo de `fontes-abertas/` tem linha no índice,
  com tamanho e sha256 corretos, e o formato do DOI/arXiv da linha é válido.

Para conferir se a obra existe de fato (título x registro do DOI, retratação), use a skill `auditar-referencias`
(Scholar Sidekick), que precisa de rede.
"""
import datetime
import hashlib
import json
import os
import re
import sys
from typing import Dict, List, Optional, Tuple

sys.dont_write_bytecode = True  # não deixa __pycache__ na pasta da documentação
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _comum as c  # noqa: E402

NOME = "referencias"
DESCRICAO = "Chaves \\cite x .bib, formato de DOI/arXiv, PDFs em referencias-pdf/ com sha256 correto no INDEX.md."

DOI_RX = re.compile(r"^10\.\d{4,9}/\S+$")
ARXIV_NOVO = re.compile(r"^(\d{2})(\d{2})\.\d{4,5}(v\d+)?$")
ARXIV_ANTIGO = re.compile(r"^[a-z-]+(\.[A-Z]{2})?/\d{7}(v\d+)?$")
HEX64 = re.compile(r"\b[0-9a-fA-F]{64}\b")

OBRIGATORIOS_POR_TIPO = {
    "article": [("author", "editor"), ("title",), ("journal", "journaltitle"), ("year", "date")],
    "inproceedings": [("author", "editor"), ("title",), ("booktitle",), ("year", "date")],
    "conference": [("author", "editor"), ("title",), ("booktitle",), ("year", "date")],
    "book": [("author", "editor"), ("title",), ("publisher",), ("year", "date")],
    "incollection": [("author", "editor"), ("title",), ("booktitle",), ("year", "date")],
    "phdthesis": [("author",), ("title",), ("school", "institution"), ("year", "date")],
    "mastersthesis": [("author",), ("title",), ("school", "institution"), ("year", "date")],
    "techreport": [("author", "editor", "institution"), ("title",), ("year", "date")],
    "misc": [("title",), ("year", "date")],
    "online": [("title",), ("url",)],
}


# --------------------------------------------------------------------------------------
# BibTeX
# --------------------------------------------------------------------------------------


def parse_bib(texto: str) -> List[dict]:
    """Analisador mínimo de BibTeX: devolve [{tipo, chave, campos{}, linha, bruto}]."""
    entradas: List[dict] = []
    i, n = 0, len(texto)
    while True:
        m = re.compile(r"^[ \t]*@(\w+)\s*([{(])", re.M).search(texto, i)
        if not m:
            break
        tipo = m.group(1).lower()
        abre = m.group(2)
        fecha = "}" if abre == "{" else ")"
        j = m.end()
        # fim da entrada: chave de fecho no nível 0
        prof = 1
        k = j
        while k < n and prof > 0:
            ch = texto[k]
            if ch == "\\":
                k += 2
                continue
            if ch == abre:
                prof += 1
            elif ch == fecha:
                prof -= 1
            k += 1
        corpo = texto[j:k - 1]
        linha = texto.count("\n", 0, m.start()) + 1
        i = k
        if tipo in ("comment", "string", "preamble"):
            continue
        mk = re.match(r"\s*([^,\s]+)\s*,", corpo)
        if not mk:
            continue
        chave = mk.group(1)
        campos: Dict[str, str] = {}
        p = mk.end()
        while p < len(corpo):
            mf = re.compile(r"\s*,?\s*([A-Za-z_][\w:-]*)\s*=\s*").match(corpo, p)
            if not mf:
                break
            nome = mf.group(1).lower()
            p = mf.end()
            if p >= len(corpo):
                break
            if corpo[p] == "{":
                prof2, q = 1, p + 1
                while q < len(corpo) and prof2 > 0:
                    if corpo[q] == "\\":
                        q += 2
                        continue
                    if corpo[q] == "{":
                        prof2 += 1
                    elif corpo[q] == "}":
                        prof2 -= 1
                    q += 1
                valor = corpo[p + 1:q - 1]
                p = q
            elif corpo[p] == '"':
                q = p + 1
                while q < len(corpo) and corpo[q] != '"':
                    q += 2 if corpo[q] == "\\" else 1
                valor = corpo[p + 1:q]
                p = q + 1
            else:
                mv = re.compile(r"[^,\n]*").match(corpo, p)
                valor = mv.group(0).strip()
                p = mv.end()
            campos[nome] = re.sub(r"\s+", " ", valor).strip()
        entradas.append({"tipo": tipo, "chave": chave, "campos": campos, "linha": linha, "bruto": corpo})
    return entradas


def _validar_doi(valor: str) -> Optional[str]:
    v = valor.strip()
    v = re.sub(r"^(https?://(dx\.)?doi\.org/|doi:\s*)", "", v, flags=re.I)
    if not DOI_RX.match(v):
        return "formato de DOI inválido (esperado 10.NNNN/sufixo)"
    return None


def _validar_arxiv(valor: str) -> Optional[str]:
    v = re.sub(r"^arxiv:\s*", "", valor.strip(), flags=re.I)
    m = ARXIV_NOVO.match(v)
    if m:
        mes = int(m.group(2))
        if not 1 <= mes <= 12:
            return f"identificador arXiv {v} com mês {m.group(2)} impossível"
        return None
    if ARXIV_ANTIGO.match(v):
        return None
    return f"formato de identificador arXiv inválido: {v}"


def checar_bib(col: c.Coletor, caminho: str) -> List[dict]:
    r = c.rel(caminho)
    entradas = parse_bib(c.ler(caminho))
    vistas: Dict[str, int] = {}
    ano_max = datetime.date.today().year + 1
    for e in entradas:
        ch, campos, ln = e["chave"], e["campos"], e["linha"]
        if ch in vistas:
            col.erro("BIB-CHAVE-DUPLICADA", r, ln, f"chave '{ch}' duplicada (primeira na linha {vistas[ch]})")
        vistas.setdefault(ch, ln)
        for grupo in OBRIGATORIOS_POR_TIPO.get(e["tipo"], [("title",), ("year", "date")]):
            if not any(campos.get(g) for g in grupo):
                col.aviso("BIB-CAMPO-AUSENTE", r, ln, f"@{e['tipo']} '{ch}' sem {'/'.join(grupo)}")
        ano = campos.get("year", "")
        if ano and not re.fullmatch(r"\d{4}", ano):
            col.aviso("BIB-ANO", r, ln, f"'{ch}': ano '{ano}' fora do formato AAAA")
        elif ano and not (1900 <= int(ano) <= ano_max):
            col.aviso("BIB-ANO", r, ln, f"'{ch}': ano {ano} implausível")
        if campos.get("doi"):
            msg = _validar_doi(campos["doi"])
            if msg:
                col.erro("BIB-DOI", r, ln, f"'{ch}': {msg}")
        ids_arxiv = []
        if campos.get("eprint") and (campos.get("archiveprefix", "").lower() == "arxiv" or "arxiv" in campos.get("eprinttype", "").lower() or ARXIV_NOVO.match(campos["eprint"])):
            ids_arxiv.append(campos["eprint"])
        for fonte in (campos.get("journal", ""), campos.get("note", ""), campos.get("url", ""), campos.get("howpublished", ""), campos.get("doi", "")):
            ids_arxiv += re.findall(r"arXiv[:.\s]+(?:abs/)?(\d{4}\.\d{4,5}(?:v\d+)?|[a-z-]+/\d{7})", fonte, re.I)
            ids_arxiv += re.findall(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5}(?:v\d+)?|[a-z-]+/\d{7})", fonte, re.I)
        for a in dict.fromkeys(ids_arxiv):
            msg = _validar_arxiv(a)
            if msg:
                col.erro("BIB-ARXIV", r, ln, f"'{ch}': {msg}")
        if campos.get("url") and not re.match(r"^(https?|ftp)://", campos["url"]):
            col.aviso("BIB-URL", r, ln, f"'{ch}': url sem esquema http(s)")
        if re.search(r"\s", ch):
            col.erro("BIB-CHAVE", r, ln, f"chave '{ch}' contém espaço")
    return entradas


# --------------------------------------------------------------------------------------
# LaTeX
# --------------------------------------------------------------------------------------

CITE_RX = re.compile(r"\\(?:[Cc]ite[a-z]*|parencite|textcite|autocite|footcite)\*?(?:\s*\[[^\]]*\]){0,2}\s*\{([^}]*)\}")
BIBCMD_RX = re.compile(r"\\(?:bibliography|addbibresource)\s*(?:\[[^\]]*\])?\s*\{([^}]*)\}")


def _sem_comentarios_tex(t: str) -> str:
    return "\n".join(re.sub(r"(?<!\\)%.*$", "", ln) for ln in t.split("\n"))


def projetos_latex() -> List[Tuple[str, List[str]]]:
    """[(pasta_raiz, [arquivos .tex])]: uma pasta por arquivo com \\documentclass."""
    todos = [p for p in c.listar_arquivos((".tex",), "conteudo") if "fontes-abertas" not in p.split(os.sep)]
    raizes = sorted({os.path.dirname(p) for p in todos if r"\documentclass" in _sem_comentarios_tex(c.ler(p))})
    res = []
    for raiz in raizes:
        # evita aninhamento: se outra raiz é prefixo, mantém ambas, mas cada uma só olha o seu nível e abaixo
        arqs = [p for p in todos if p == raiz or p.startswith(raiz + os.sep)]
        res.append((raiz, arqs))
    return res


def checar_latex_citacoes(col: c.Coletor):
    projetos = projetos_latex()
    if not projetos:
        return 0
    for raiz, arqs in projetos:
        citas: Dict[str, Tuple[str, int]] = {}
        bibs: List[str] = []
        declaradas = 0
        for p in arqs:
            t = _sem_comentarios_tex(c.ler(p))
            for ln, linha in enumerate(t.split("\n"), 1):
                for m in CITE_RX.finditer(linha):
                    for k in m.group(1).split(","):
                        k = k.strip()
                        if k and k != "*":
                            citas.setdefault(k, (c.rel(p), ln))
                for m in BIBCMD_RX.finditer(linha):
                    for b in m.group(1).split(","):
                        b = b.strip()
                        if not b:
                            continue
                        declaradas += 1
                        nome = b if b.endswith(".bib") else b + ".bib"
                        achou = None
                        # .latexmkrc de cada projeto costuma pôr a pasta pai em BIBINPUTS ('..'), então ela também vale
                        for base in (os.path.dirname(p), raiz, os.path.dirname(raiz)):
                            cand = os.path.join(base, nome)
                            if os.path.isfile(cand):
                                achou = cand
                                break
                        if achou:
                            bibs.append(achou)
                        else:
                            col.erro("TEX-BIB-AUSENTE", c.rel(p), ln, f"bibliografia '{nome}' declarada e não encontrada")
        chaves_bib: Dict[str, str] = {}
        for b in dict.fromkeys(bibs):
            for e in parse_bib(c.ler(b)):
                chaves_bib.setdefault(e["chave"], c.rel(b))
        if not bibs and citas and not declaradas:
            col.erro("TEX-SEM-BIB", c.rel(raiz), 0, f"{len(citas)} chaves \\cite, mas nenhum \\bibliography/\\addbibresource encontrado")
        if not bibs:
            continue  # bibliografia declarada e ausente: já reportada acima
        for k, (arq, ln) in sorted(citas.items()):
            if k not in chaves_bib:
                col.erro("CITE-SEM-ENTRADA", arq, ln, f"\\cite{{{k}}} não tem entrada no .bib do projeto")
        nao_citadas = [k for k in chaves_bib if k not in citas]
        if nao_citadas and citas:
            col.info("BIB-NAO-CITADA", c.rel(next(iter(dict.fromkeys(bibs)))), 0, f"{len(nao_citadas)} entradas do .bib não são citadas em {c.rel(raiz)} (ex.: {', '.join(nao_citadas[:4])})")
    return len(projetos)


# --------------------------------------------------------------------------------------
# referencias.md x referencias.bib
# --------------------------------------------------------------------------------------


def checar_md_x_bib(col: c.Coletor):
    md = os.path.join(c.DOCS, "05-pesquisa", "referencias.md")
    bib = os.path.join(c.DOCS, "05-pesquisa", "referencias.bib")
    if not (os.path.isfile(md) and os.path.isfile(bib)):
        return
    chaves_bib = {e["chave"] for e in parse_bib(c.ler(bib))}
    chaves_md = set()
    for ln in c.linhas_md(c.ler(md)):
        if ln.codigo or ln.fm:
            continue
        m = re.match(r"^\|\s*`([A-Za-z][\w:.-]+)`\s*\|", ln.texto)
        if m:
            chaves_md.add(m.group(1))
    for k in sorted(chaves_bib - chaves_md):
        col.aviso("REF-FORA-DO-INDICE", "05-pesquisa/referencias.md", 0, f"chave '{k}' está no referencias.bib e não na lista legível")
    for k in sorted(chaves_md - chaves_bib):
        col.aviso("REF-SEM-BIB", "05-pesquisa/referencias.md", 0, f"chave '{k}' está na lista legível e não no referencias.bib")


# --------------------------------------------------------------------------------------
# referencias-pdf/INDEX.md
# --------------------------------------------------------------------------------------


def _sha256(caminho: str) -> str:
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def checar_pdfs(col: c.Coletor):
    base = os.path.join(c.DOCS, "05-pesquisa", "referencias-pdf")
    if not os.path.isdir(base):
        col.info("PDF-PASTA", "", 0, "05-pesquisa/referencias-pdf/ ainda não existe")
        return
    indice = os.path.join(base, "INDEX.md")
    arquivos_reais = {}
    for b, dirs, arqs in os.walk(base):
        for a in arqs:
            if a == "INDEX.md" or a.startswith("."):
                continue
            p = os.path.join(b, a)
            if a.lower().endswith(".pdf") or "fontes-abertas" in p.split(os.sep):
                arquivos_reais[os.path.relpath(p, base).replace(os.sep, "/")] = p
    if not os.path.isfile(indice):
        if arquivos_reais:
            col.aviso("PDF-INDEX-AUSENTE", "05-pesquisa/referencias-pdf", 0, f"{len(arquivos_reais)} arquivos e nenhum INDEX.md (ainda não existe)")
        return
    ri = c.rel(indice)
    listados = {}
    try:  # PDFs de terceiros ficam fora do git: o manifesto diz de onde vieram e qual SHA-256 têm (ver _rotinas/fontes_pdf.py)
        fontes = json.load(open(os.path.join(base, "fontes.json"), encoding="utf-8")).get("arquivos", {})
    except (OSError, ValueError):
        fontes = {}
    saida = c.git(c.DOCS, "ls-files", "--", "05-pesquisa/referencias-pdf/*.pdf")
    if saida is not None:  # o manifesto manda deixar fora do git os PDFs que têm endereço para baixar de novo
        rastreados = {os.path.basename(x) for x in saida.splitlines()}
        indevidos = sorted(v["arquivo"] for v in fontes.values() if not v.get("rastrear_no_git") and v.get("arquivo") in rastreados)
        if indevidos:
            col.aviso("PDF-RASTREADO-INDEVIDO", "05-pesquisa/referencias-pdf/fontes.json", 0,
                      f"{len(indevidos)} PDFs rastreados no git que o manifesto manda deixar fora (ex.: {indevidos[0]}); "
                      "o comando para tirá-los do índice, sem apagar do disco, sai de _rotinas/fontes_pdf.py --gitignore")
    nao_versionados = 0
    base_atual = ""  # raiz dos caminhos da tabela corrente
    cab_ok = False
    for ln in c.linhas_md(c.ler(indice)):
        if ln.codigo or ln.fm or not ln.texto.startswith("|"):
            cab_ok = False if not ln.texto.startswith("|") else cab_ok
            continue
        celulas = [x.strip() for x in ln.texto.strip().strip("|").split("|")]
        baixa = [x.lower() for x in celulas]
        if baixa and baixa[0].startswith("arquivo") and any("sha256" in x for x in baixa):
            base_atual = "fontes-abertas/" if "fontes-abertas" in baixa[0] else ""
            idx_bytes = next((i for i, x in enumerate(baixa) if x.startswith("bytes")), None)
            idx_sha = next((i for i, x in enumerate(baixa) if "sha256" in x), None)
            idx_id = next((i for i, x in enumerate(baixa) if x.startswith("identificador")), None)
            cab_ok = True
            continue
        if not cab_ok or re.match(r"^[-:\s]+$", celulas[0] or "-"):
            continue
        m = re.match(r"^`([^`]+)`", celulas[0])
        if not m:
            continue
        nome = base_atual + m.group(1)
        listados[nome] = ln.n
        real = arquivos_reais.get(nome)
        if real is None:
            f = fontes.get(nome[:-4]) if nome.lower().endswith(".pdf") else None
            if f and f.get("url_pdf") and not f.get("rastrear_no_git"):  # fora do git de propósito: vale o manifesto
                nao_versionados += 1
                mh = HEX64.search(celulas[idx_sha]) if idx_sha is not None and idx_sha < len(celulas) else None
                if mh and mh.group(0).lower() != str(f.get("sha256", "")).lower():
                    col.erro("PDF-SHA256", ri, ln.n, f"sha256 de '{nome}' no índice difere do de fontes.json")
                continue
            col.erro("PDF-LISTADO-AUSENTE", ri, ln.n, f"o índice lista '{nome}', que não existe em referencias-pdf/")
            continue
        if idx_sha is not None and idx_sha < len(celulas):
            mh = HEX64.search(celulas[idx_sha])
            if mh:
                if _sha256(real) != mh.group(0).lower():
                    col.erro("PDF-SHA256", ri, ln.n, f"sha256 de '{nome}' difere do arquivo atual")
            else:
                col.aviso("PDF-SEM-SHA256", ri, ln.n, f"linha de '{nome}' sem sha256 legível")
        if idx_bytes is not None and idx_bytes < len(celulas):
            mb = re.search(r"\d[\d.]*", celulas[idx_bytes].replace(".", "").replace(" ", ""))
            if mb and int(mb.group(0)) != os.path.getsize(real):
                col.erro("PDF-BYTES", ri, ln.n, f"tamanho de '{nome}': índice {mb.group(0)}, arquivo {os.path.getsize(real)}")
        if idx_id is not None and idx_id < len(celulas):
            cel = celulas[idx_id]
            for a in re.findall(r"arXiv[:\s]+(\d{4}\.\d{4,5}(?:v\d+)?)", cel, re.I):
                msg = _validar_arxiv(a)
                if msg:
                    col.erro("PDF-ARXIV", ri, ln.n, f"'{nome}': {msg}")
            for d in re.findall(r"\bDOI[:\s]+(\S+)", cel, re.I):
                d = d.strip("`.,;)")
                if d.lower() not in ("não", "nao") and _validar_doi(d):
                    col.erro("PDF-DOI", ri, ln.n, f"'{nome}': DOI '{d}' fora do formato 10.NNNN/sufixo")
    for nome in sorted(arquivos_reais):
        if nome not in listados:
            col.erro("PDF-SEM-LINHA", ri, 0, f"'{nome}' existe em referencias-pdf/ e não tem linha no INDEX.md")
    col.info("PDF-RESUMO", ri, 0, f"{len(arquivos_reais)} arquivos na pasta; {len(listados)} linhas de índice"
             + (f"; {nao_versionados} PDFs fora do git (só no fontes.json)" if nao_versionados else ""))


# --------------------------------------------------------------------------------------


def checar(ctx):
    col = c.Coletor(NOME)
    bibs = [p for p in c.listar_arquivos((".bib",), "conteudo") if "fontes-abertas" not in p.split(os.sep)]
    total = 0
    for b in bibs:
        total += len(checar_bib(col, b))
    n_tex = checar_latex_citacoes(col)
    checar_md_x_bib(col)
    checar_pdfs(col)
    col.info("RESUMO", "", 0, f"{len(bibs)} arquivos .bib ({total} entradas); {n_tex} projeto(s) LaTeX com \\documentclass")
    return col.achados


if __name__ == "__main__":
    c.executar_cli(NOME, DESCRICAO, checar)
