"""Rotina 9: LaTeX da proposta de pesquisa (relatório do protótipo e artigo LNCS).

Procura `.tex` em `05-pesquisa/publicacoes/latex/` (pode não existir ainda: então só informa).

Sem `--completo` (checagem estática):
- cada pasta com `\\documentclass` é um projeto; `\\input`/`\\include`/`\\includegraphics`/`\\bibliography` apontam para
  arquivos que existem; `\\ref` sem `\\label`; `\\label` duplicado; `\\today` na capa (data não reprodutível);
- data da capa (`\\date{...}` ou data em texto) mais antiga que a última edição dos .tex/.bib; versão da capa ausente.

Com `--completo` (precisa de `latexmk`): copia o projeto para um diretório temporário, roda
`latexmk -pdf -interaction=nonstopmode`, e lê o .log: referências/citações indefinidas, `Overfull \\hbox`, páginas.
O artigo LNCS (documentclass llncs ou pasta `artigo-lncs`) deve ter no máximo 6 páginas (ERRO se passar).
O diretório de origem nunca é alterado (todos os arquivos auxiliares ficam na cópia temporária).

Nos dois modos: os arquivos gerados (anexos do relatório e `refs.bib`) têm de ser o que os geradores produziriam hoje
(cada gerador de `GERADORES`, com `--verificar`); divergência é ERRO, porque rodar o gerador desfaria o texto.
"""
import datetime
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True  # não deixa __pycache__ na pasta da documentação
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _comum as c  # noqa: E402
import checar_referencias as refs  # noqa: E402

NOME = "latex"
DESCRICAO = "LaTeX da proposta: arquivos referenciados, labels, data da capa e (com --completo) latexmk e limite de 6 páginas."

LIMITE_PAGINAS_LNCS = 6
MESES = {"janeiro": 1, "fevereiro": 2, "março": 3, "marco": 3, "abril": 4, "maio": 5, "junho": 6, "julho": 7, "agosto": 8,
         "setembro": 9, "outubro": 10, "novembro": 11, "dezembro": 12}


def _sem_coment(t):
    return refs._sem_comentarios_tex(t)


def _data_da_capa(texto):
    """Primeira data reconhecível em \\date{...} ou no começo do documento (datetime.date) ou None."""
    m = re.search(r"\\date\s*\{([^}]*)\}", texto)
    trecho = m.group(1) if m else texto[:3000]
    if r"\today" in trecho:
        return "hoje"
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", trecho)
    if m:
        try:
            return datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        except ValueError:
            return None
    m = re.search(r"(\d{1,2})/(\d{1,2})/(\d{4})", trecho)
    if m:
        try:
            return datetime.date(int(m.group(3)), int(m.group(2)), int(m.group(1)))
        except ValueError:
            return None
    m = re.search(r"(\d{1,2})?\s*(?:de\s+)?(janeiro|fevereiro|março|marco|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro)\s+de\s+(\d{4})", trecho, re.I)
    if m:
        return datetime.date(int(m.group(3)), MESES[m.group(2).lower()], int(m.group(1) or 1))
    return None


def checar_estatico(col, raiz, arquivos):
    rr = c.rel(raiz)
    textos = {p: _sem_coment(c.ler(p)) for p in arquivos}
    labels, refs_usadas = {}, []
    ultima_edicao = max(os.path.getmtime(p) for p in arquivos)
    for p in arquivos:
        r = c.rel(p)
        for ln, linha in enumerate(textos[p].split("\n"), 1):
            for m in re.finditer(r"\\(input|include)\s*\{([^}]*)\}", linha):
                alvo = m.group(2).strip()
                cand = [os.path.join(os.path.dirname(p), alvo), os.path.join(raiz, alvo)]
                cand += [x + ".tex" for x in cand]
                if not any(os.path.isfile(x) for x in cand):
                    col.erro("TEX-INPUT-AUSENTE", r, ln, f"\\{m.group(1)}{{{alvo}}} não encontrado")
            for m in re.finditer(r"\\includegraphics\s*(?:\[[^\]]*\])?\s*\{([^}]*)\}", linha):
                alvo = m.group(1).strip()
                if "#" in alvo or "\\" in alvo:
                    continue  # argumento de macro (figuras/#1) ou comando: não dá para conferir por texto
                bases = [os.path.dirname(p), raiz]
                exts = ["", ".pdf", ".png", ".jpg", ".jpeg", ".svg", ".eps"]
                if not any(os.path.isfile(os.path.join(b, alvo + e)) for b in bases for e in exts):
                    col.erro("TEX-FIGURA-AUSENTE", r, ln, f"\\includegraphics{{{alvo}}} não encontrado")
            for m in re.finditer(r"\\label\s*\{([^}]*)\}", linha):
                if m.group(1) in labels:
                    col.erro("TEX-LABEL-DUPLICADO", r, ln, f"\\label{{{m.group(1)}}} já definido em {labels[m.group(1)]}")
                labels.setdefault(m.group(1), f"{r}:{ln}")
            # macro do relatório: \figpaisagem{arquivo}{legenda}{rótulo}; o rótulo é o último argumento da linha
            mf = re.match(r"\s*\\figpaisagem\{[^}]*\}.*\{([^{}]+)\}\s*$", linha)
            if mf:
                labels.setdefault(mf.group(1), f"{r}:{ln}")
            for m in re.finditer(r"\\(?:ref|eqref|autoref|cref|Cref|pageref)\s*\{([^}]*)\}", linha):
                for k in m.group(1).split(","):
                    refs_usadas.append((k.strip(), r, ln))
    for k, r, ln in refs_usadas:
        if k and k not in labels:
            col.aviso("TEX-REF-SEM-LABEL", r, ln, f"\\ref{{{k}}} sem \\label correspondente")
    # capa: data e versão no arquivo principal
    principal = next((p for p in arquivos if r"\documentclass" in textos[p]), None)
    if principal:
        t = c.ler(principal)
        d = _data_da_capa(textos[principal])
        rp = c.rel(principal)
        if d == "hoje":
            col.info("TEX-DATA-HOJE", rp, 1, "a capa usa \\today: a data muda a cada compilação (use uma data fixa para o PDF entregue)")
        elif isinstance(d, datetime.date):
            edit = datetime.date.fromtimestamp(ultima_edicao)
            if (edit - d).days > 3:
                col.aviso("TEX-DATA-CAPA", rp, 1, f"a data da capa ({d.isoformat()}) é anterior em {(edit - d).days} dias à última edição dos .tex ({edit.isoformat()})")
        else:
            col.info("TEX-SEM-DATA", rp, 1, "não achei uma data legível na capa (\\date{...})")
        if not re.search(r"(?i)vers[ãa]o\s*[:\\]?\s*v?\d", t) and not re.search(r"\\(?:version|versao)\b", t):
            col.info("TEX-SEM-VERSAO", rp, 1, "a capa não traz versão do documento")


def _e_lncs(raiz, arquivos):
    if "artigo-lncs" in raiz.split(os.sep):
        return True
    return any(re.search(r"\\documentclass(\[[^\]]*\])?\{llncs\}", _sem_coment(c.ler(p))) for p in arquivos)


def _achar_log(destino, rel_main):
    """Log mais recente de <principal>.log, inclusive em subpasta de saída (ex.: .latexmkrc com $out_dir = 'build')."""
    nome = os.path.splitext(os.path.basename(rel_main))[0] + ".log"
    achados = []
    for b, _, arqs in os.walk(destino):
        if nome in arqs:
            p = os.path.join(b, nome)
            achados.append((os.path.getmtime(p), p))
    return max(achados)[1] if achados else None


def compilar(col, raiz, arquivos, base):
    rr = c.rel(raiz)
    latexmk = shutil.which("latexmk")
    if not latexmk:
        col.aviso("LATEXMK-AUSENTE", rr, 0, "latexmk não está instalado: compilação pulada")
        return
    principal = next(
        (p for p in sorted(arquivos, key=lambda x: (x != os.path.join(raiz, "main.tex"), x)) if r"\documentclass" in _sem_coment(c.ler(p))),
        None,
    )
    if not principal:
        return
    com_lncs = _e_lncs(raiz, arquivos)
    tmp = tempfile.mkdtemp(prefix="coerencia_latex_")
    try:
        # copia a pasta `latex/` inteira (os projetos compartilham arquivos como ../numeros.tex), sem os auxiliares da compilação
        copia = os.path.join(tmp, "latex")
        shutil.copytree(
            base,
            copia,
            ignore=shutil.ignore_patterns(".git", "build", "*.aux", "*.log", "*.out", "*.bbl", "*.blg", "*.fls", "*.fdb_latexmk", "*.toc", "*.synctex.gz"),
        )
        destino = os.path.join(copia, os.path.relpath(raiz, base))
        rel_main = os.path.relpath(principal, raiz)
        try:
            r = subprocess.run(
                [latexmk, "-pdf", "-interaction=nonstopmode", "-halt-on-error", "-file-line-error", "-cd", rel_main],
                cwd=destino, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=420,
            )
        except subprocess.TimeoutExpired:
            col.erro("LATEX-TEMPO", rr, 0, "latexmk excedeu 420 s")
            return
        log_path = _achar_log(destino, rel_main)
        log = ""
        if log_path and os.path.isfile(log_path):
            with open(log_path, "r", encoding="utf-8", errors="replace") as f:
                log = f.read()
        if r.returncode != 0:
            trecho = [x for x in (r.stdout + r.stderr + log).splitlines() if re.search(r"^!|\.tex:\d+:|Error|not found", x)][:3]
            col.erro("LATEX-FALHA", c.rel(principal), 1, "latexmk falhou: " + " | ".join(t.strip()[:120] for t in trecho))
        m = re.findall(r"Output written on .*? \((\d+) pages?", log)
        paginas = int(m[-1]) if m else None
        if paginas is not None:
            col.info("LATEX-PAGINAS", c.rel(principal), 1, f"{paginas} páginas")
            if com_lncs and paginas > LIMITE_PAGINAS_LNCS:
                col.erro("LATEX-LIMITE-PAGINAS", c.rel(principal), 1, f"o artigo LNCS tem {paginas} páginas; o limite é {LIMITE_PAGINAS_LNCS}")
        indef = sorted(set(re.findall(r"Reference `([^']+)' on page \d+ undefined", log)))
        cit = sorted(set(re.findall(r"Citation `([^']+)' on page \d+ undefined", log)))
        for k in indef:
            col.aviso("LATEX-REF-INDEFINIDA", c.rel(principal), 1, f"referência indefinida: {k}")
        for k in cit:
            col.erro("LATEX-CITACAO-INDEFINIDA", c.rel(principal), 1, f"citação indefinida: {k}")
        overfull = len(re.findall(r"Overfull \\hbox", log))
        if overfull:
            col.info("LATEX-OVERFULL", c.rel(principal), 1, f"{overfull} avisos 'Overfull \\hbox'")
        avisos = len(re.findall(r"^LaTeX Warning:", log, re.M))
        if avisos:
            col.info("LATEX-AVISOS", c.rel(principal), 1, f"{avisos} 'LaTeX Warning' no log")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


GERADORES = (("gerar_formulario.py", "tabelas do artigo v2 geradas do JSON do formulário"),)  # pares (script desta pasta, o que ele gera); o script precisa aceitar --verificar


def checar_gerados(col, base):
    """Roda cada gerador em modo de conferência (não grava nada) e acusa o que diverge do disco."""
    for nome, o_que in GERADORES:
        script = os.path.join(base, nome)
        if not os.path.isfile(script):
            continue
        try:
            r = subprocess.run([sys.executable, "-I", script, "--verificar"], cwd=base, capture_output=True, text=True, timeout=60)
        except subprocess.TimeoutExpired:
            col.erro("GERADO-SEM-CONFERENCIA", c.rel(script), 1, f"a conferência de {o_que} excedeu 60 s")
            continue
        if r.returncode != 0:
            motivo = (r.stderr.strip().splitlines() or r.stdout.strip().splitlines() or ["sem saída"])[-1]
            col.erro("GERADO-DESATUALIZADO", c.rel(script), 1, f"{o_que} em desacordo com a fonte: {motivo[:220]}")


def checar(ctx):
    col = c.Coletor(NOME)
    base = os.path.join(c.DOCS, "05-pesquisa", "publicacoes", "latex")
    if not os.path.isdir(base):
        col.info("LATEX-AINDA-NAO-EXISTE", "05-pesquisa/publicacoes/latex", 0, "a pasta do LaTeX ainda não existe")
        return col.achados
    projetos = refs.projetos_latex()
    projetos = [(r, a) for r, a in projetos if r == base or r.startswith(base + os.sep)]
    if not projetos:
        col.info("LATEX-AINDA-NAO-EXISTE", "05-pesquisa/publicacoes/latex", 0, "não há arquivo .tex com \\documentclass na pasta")
        return col.achados
    checar_gerados(col, base)
    for raiz, arquivos in projetos:
        checar_estatico(col, raiz, arquivos)
        if ctx.completo:
            compilar(col, raiz, arquivos, base)
        else:
            col.info("LATEX-NAO-COMPILADO", c.rel(raiz), 0, "compilação com latexmk só em --completo")
    col.info("RESUMO", "", 0, f"{len(projetos)} projeto(s) LaTeX")
    return col.achados


if __name__ == "__main__":
    c.executar_cli(NOME, DESCRICAO, checar)
