"""Módulo comum das rotinas de coerência da documentação.

Somente biblioteca padrão do Python 3; as rotinas SÓ LEEM (nunca editam documento, código ou wiki).
Rode sempre com `python3 -I` (modo isolado). Este módulo concentra:

- caminhos do projeto (raiz da documentação, repositório de código, wiki);
- a classe Achado e o Coletor, com severidades ERRO, AVISO e INFO;
- leitura de arquivos com cache, laço de linhas Markdown que ignora blocos de código;
- front-matter, âncoras, extração de links e leitura de arquivos no commit fixado (git);
- impressão dos achados (console e Markdown) e a função `executar_cli` usada por cada rotina.

Para criar uma rotina nova, veja `_rotinas/README.md`, seção "Como adicionar uma regra nova".
"""
from __future__ import annotations

import argparse
import dataclasses
import datetime
import os
import re
import subprocess
import sys
import time
import unicodedata
import urllib.parse
from typing import Callable, Dict, Iterator, List, Optional, Set, Tuple

# --------------------------------------------------------------------------------------
# Caminhos e constantes
# --------------------------------------------------------------------------------------

AQUI = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.dirname(AQUI)  # .../inf2790-knowledge-discovery-research
PROJETO_DOCS = os.path.dirname(DOCS)  # pai da documentação: base para classificar "../projeto-fonte"
# Raiz real do projeto (onde estão os repositórios irmãos). Pode ser trocada por KDR_PROJETO
# (útil para rodar as rotinas numa cópia da documentação, como nos testes com erro injetado).
PROJETO = os.environ.get("KDR_PROJETO") or PROJETO_DOCS
CODIGO = os.path.join(PROJETO, "projeto-fonte")
WIKI = os.path.join(PROJETO, "projeto-fonte.wiki")

COMMIT_CODIGO = "0000000"  # commit fixado do código (CONVENCOES.md, seção 1)
COMMIT_WIKI = "0000001"  # commit fixado da wiki
RELATORIO = os.path.join(DOCS, "_progresso", "coerencia-relatorio.md")

ERRO, AVISO, INFO = "ERRO", "AVISO", "INFO"
ORDEM_SEV = {ERRO: 0, AVISO: 1, INFO: 2}

# Pastas que não entram nas varreduras de conteúdo. `atas/` é fonte e nunca é editada;
# `_modelos/` tem marcadores de preenchimento; `_rotinas/` e as pastas de agente são o próprio mecanismo.
# Skills e arquivos próprios de cada ferramenta de agente.
PASTAS_DE_AGENTE = (".agents", ".claude", ".cline", ".clinerules", ".github")
EXCLUIR_RAIZES = ("atas", "assets", "_modelos", "_rotinas", ".git") + PASTAS_DE_AGENTE
# Instruções para agentes na raiz: não são documentos de conteúdo (sem front matter, sumário nem página no site).
INSTRUCOES_DE_AGENTE = ("AGENTS.md", "CLAUDE.md")
EXCLUIR_ARQUIVOS = {"_progresso/coerencia-relatorio.md"}

# `site/` é o projeto Docusaurus que renderiza estes documentos: ferramenta, não conteúdo, e tem `node_modules/`.
# `referencias-skills/` guarda cópias de skills de terceiros (skills_candidatas.py): não são documentos do projeto.
PODAR = {".git", "node_modules", "_depreciados", "referencias-skills", "graphify-out", "brutos"}  # `_depreciados/` guarda o que foi substituído (artigos e apresentações anteriores): fora das checagens; `brutos/` guarda dados de terceiros fora do git (como o corpus-voyant.md de voyant.py)


def _podar(base: str, dirs: List[str]) -> List[str]:
    """Pastas que as varreduras percorrem: nunca `.git`, `node_modules`, `_depreciados` nem o `site/` da raiz."""
    return sorted(d for d in dirs if d not in PODAR and not (base == DOCS and d == "site"))


# --------------------------------------------------------------------------------------
# Achados
# --------------------------------------------------------------------------------------


@dataclasses.dataclass(frozen=True)
class Achado:
    """Um problema (ou observação) encontrado por uma rotina."""

    rotina: str
    severidade: str  # ERRO | AVISO | INFO
    codigo: str  # identificador curto da regra, por exemplo LINK-QUEBRADO
    arquivo: str  # caminho relativo à raiz da documentação ('' quando não se aplica)
    linha: int  # 0 quando não se aplica
    mensagem: str

    def local(self) -> str:
        if not self.arquivo:
            return "-"
        return f"{self.arquivo}:{self.linha}" if self.linha else self.arquivo

    def chave_ordem(self) -> Tuple[int, str, int, str]:
        return (ORDEM_SEV[self.severidade], self.arquivo, self.linha, self.codigo)


class Coletor:
    """Acumula achados de uma rotina."""

    def __init__(self, rotina: str):
        self.rotina = rotina
        self.achados: List[Achado] = []

    def _novo(self, sev: str, codigo: str, arquivo: str, linha: int, mensagem: str) -> None:
        self.achados.append(Achado(self.rotina, sev, codigo, arquivo or "", int(linha or 0), mensagem))

    def erro(self, codigo: str, arquivo: str, linha: int, mensagem: str) -> None:
        self._novo(ERRO, codigo, arquivo, linha, mensagem)

    def aviso(self, codigo: str, arquivo: str, linha: int, mensagem: str) -> None:
        self._novo(AVISO, codigo, arquivo, linha, mensagem)

    def info(self, codigo: str, arquivo: str, linha: int, mensagem: str) -> None:
        self._novo(INFO, codigo, arquivo, linha, mensagem)


@dataclasses.dataclass
class Contexto:
    """Opções de execução repassadas a cada rotina."""

    completo: bool = False
    dc: Optional[str] = None  # atalho do docker compose (somente --completo)


# --------------------------------------------------------------------------------------
# Texto e arquivos
# --------------------------------------------------------------------------------------


def nfc(s: str) -> str:
    return unicodedata.normalize("NFC", s)


def rel(caminho: str) -> str:
    """Caminho relativo (POSIX) à raiz da documentação; fora dela, devolve o caminho original."""
    try:
        r = os.path.relpath(caminho, DOCS)
    except ValueError:
        return caminho
    if r.startswith(".."):
        return caminho
    return r.replace(os.sep, "/")


_cache_texto: Dict[str, str] = {}


def ler(caminho: str) -> str:
    """Lê um arquivo de texto (UTF-8) com cache; erros de decodificação são substituídos."""
    if caminho not in _cache_texto:
        try:
            with open(caminho, "r", encoding="utf-8", errors="replace") as f:
                _cache_texto[caminho] = f.read()
        except OSError:
            _cache_texto[caminho] = ""
    return _cache_texto[caminho]


def _excluido(r: str, escopo: str) -> bool:
    if r in EXCLUIR_ARQUIVOS:
        return True
    partes = r.split("/")
    primeira = partes[0]
    if primeira in (".git", "atas", "assets", "_modelos"):
        return True
    if "referencias-md" in partes:  # texto bruto extraído dos PDFs de referência (pdf_para_markdown.py): não é documento do projeto
        return True
    if "fontes-abertas" in partes:  # cópias pinadas de repositórios de terceiros, com os próprios links
        return True
    if escopo == "conteudo" and (primeira in ("_rotinas",) + PASTAS_DE_AGENTE or r in INSTRUCOES_DE_AGENTE):
        return True
    return False


_cache_md: Dict[str, List[str]] = {}


def listar_md(escopo: str = "conteudo") -> List[str]:
    """Lista os .md (caminhos absolutos, ordenados).

    escopo='conteudo': documentos do projeto (sem atas, assets, modelos, rotinas, skills e o relatório gerado);
    escopo='todos': o mesmo mais `_rotinas/`, as pastas de agente e as instruções da raiz (usado para conferir links).
    """
    if escopo not in _cache_md:
        res: List[str] = []
        for base, dirs, arquivos in os.walk(DOCS):
            dirs[:] = _podar(base, dirs)
            for nome in sorted(arquivos):
                if not nome.endswith(".md"):
                    continue
                p = os.path.join(base, nome)
                if not _excluido(rel(p), escopo):
                    res.append(p)
        _cache_md[escopo] = res
    return _cache_md[escopo]


def listar_arquivos(sufixos: Tuple[str, ...], escopo: str = "conteudo") -> List[str]:
    res: List[str] = []
    for base, dirs, arquivos in os.walk(DOCS):
        dirs[:] = _podar(base, dirs)
        for nome in sorted(arquivos):
            if nome.endswith(sufixos):
                p = os.path.join(base, nome)
                r = rel(p)
                if r.split("/", 1)[0] in (".git", "atas"):
                    continue
                if escopo == "conteudo" and (r.split("/", 1)[0] in ("_rotinas",) + PASTAS_DE_AGENTE or r in INSTRUCOES_DE_AGENTE):
                    continue
                res.append(p)
    return res


@dataclasses.dataclass(frozen=True)
class Linha:
    n: int  # número da linha (1 = primeira)
    texto: str
    codigo: bool  # dentro de bloco de código delimitado (inclui a própria cerca)
    fm: bool  # dentro do front-matter YAML


_FENCE = re.compile(r"^\s{0,3}(`{3,}|~{3,})")


def linhas_md(texto: str) -> List[Linha]:
    """Divide em linhas marcando front-matter e blocos de código delimitados por cercas."""
    brutas = texto.split("\n")
    saida: List[Linha] = []
    em_fm = False
    fim_fm = False
    cerca: Optional[str] = None
    for i, ln in enumerate(brutas, 1):
        ln_sem_cr = ln.rstrip("\r")
        if i == 1 and ln_sem_cr.strip() == "---":
            em_fm = True
            saida.append(Linha(i, ln_sem_cr, False, True))
            continue
        if em_fm and not fim_fm:
            saida.append(Linha(i, ln_sem_cr, False, True))
            if ln_sem_cr.strip() == "---":
                fim_fm = True
                em_fm = False
            continue
        m = _FENCE.match(ln_sem_cr)
        if cerca is None:
            if m:
                cerca = m.group(1)[0]
                saida.append(Linha(i, ln_sem_cr, True, False))
                continue
            saida.append(Linha(i, ln_sem_cr, False, False))
        else:
            saida.append(Linha(i, ln_sem_cr, True, False))
            if m and m.group(1)[0] == cerca:
                cerca = None
    return saida


def frontmatter(texto: str) -> Tuple[Optional[Dict[str, str]], int]:
    """Lê o front-matter simples (chave: valor). Devolve (dict ou None, número da última linha do bloco)."""
    linhas = texto.split("\n")
    if not linhas or linhas[0].strip() != "---":
        return None, 0
    dados: Dict[str, str] = {}
    for i in range(1, len(linhas)):
        ln = linhas[i].rstrip("\r")
        if ln.strip() == "---":
            return dados, i + 1
        m = re.match(r"^([A-Za-z0-9_-]+)\s*:\s*(.*?)\s*$", ln)
        if m:
            v = m.group(2)
            if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
                v = v[1:-1]
            v = re.sub(r"\s+#.*$", "", v)  # comentário no fim da linha
            dados[m.group(1)] = v
    return None, 0  # bloco nunca fechado


def remover_codigo_inline(linha: str) -> str:
    """Troca os trechos entre crases por espaços (mesmo comprimento) para procurar links e IDs fora do código."""
    return re.sub(r"`[^`\n]*`", lambda m: " " * len(m.group(0)), linha)


# --------------------------------------------------------------------------------------
# Âncoras de títulos
# --------------------------------------------------------------------------------------


def slug(titulo: str) -> str:
    t = nfc(titulo.strip().lower())
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"<[^>]+>", "", t)
    t = re.sub(r"[`*_~]", "", t)
    t = re.sub(r"[^\w\- ]", "", t, flags=re.UNICODE)
    return t.replace(" ", "-")


_cache_ancoras: Dict[str, Set[str]] = {}


def ancoras(caminho: str) -> Set[str]:
    """Âncoras de um .md: títulos (estilo GitHub) e atributos id/name em HTML."""
    if caminho not in _cache_ancoras:
        res: Set[str] = set()
        cont: Dict[str, int] = {}
        for ln in linhas_md(ler(caminho)):
            if ln.codigo or ln.fm:
                continue
            for a in re.findall(r"""\b(?:id|name)\s*=\s*["']([^"']+)["']""", ln.texto):
                res.add(nfc(a))
            m = re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", ln.texto)
            if m:
                s = slug(m.group(2))
                n = cont.get(s, 0)
                cont[s] = n + 1
                res.add(s if n == 0 else f"{s}-{n}")
        _cache_ancoras[caminho] = res
    return _cache_ancoras[caminho]


# --------------------------------------------------------------------------------------
# Sistema de arquivos tolerante a Unicode e sensível a maiúsculas
# --------------------------------------------------------------------------------------

_cache_dir: Dict[str, Set[str]] = {}


def _nomes_no_dir(d: str) -> Set[str]:
    if d not in _cache_dir:
        try:
            _cache_dir[d] = {nfc(n) for n in os.listdir(d)}
        except OSError:
            _cache_dir[d] = set()
    return _cache_dir[d]


def existe_exato(caminho: str) -> Tuple[bool, bool]:
    """(existe, caso_exato). Compara nomes em NFC e, por isso, tolera acentos decompostos do macOS.

    O sistema de arquivos do macOS não distingue maiúsculas de minúsculas; `caso_exato` False
    indica um link que funciona aqui e quebra no Linux ou no GitHub.
    """
    caminho = os.path.normpath(caminho)
    if not os.path.exists(caminho):
        # tenta de novo comparando em NFC (nomes decompostos)
        pai, nome = os.path.split(caminho)
        if not os.path.isdir(pai):
            return False, True
        alvo = nfc(nome)
        if alvo in _nomes_no_dir(pai):
            return True, True
        baixa = {n.lower() for n in _nomes_no_dir(pai)}
        return (alvo.lower() in baixa), False
    pai, nome = os.path.split(caminho)
    if not nome:
        return True, True
    nomes = _nomes_no_dir(pai)
    if nfc(nome) in nomes:
        return True, True
    return True, False


# --------------------------------------------------------------------------------------
# Git (somente leitura)
# --------------------------------------------------------------------------------------


def git(repo: str, *args: str, timeout: int = 120) -> Optional[str]:
    """Executa `git -C repo ...` e devolve a saída; None se o git falhar ou não existir."""
    try:
        r = subprocess.run(
            ["git", "-C", repo, "-c", "core.quotepath=off", *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    if r.returncode != 0:
        return None
    return r.stdout


_cache_arvore: Dict[Tuple[str, str], Optional[Set[str]]] = {}
_cache_blob: Dict[Tuple[str, str, str], Optional[str]] = {}


def arvore_no_commit(repo: str, commit: str) -> Optional[Set[str]]:
    """Conjunto de caminhos (NFC) de arquivos E diretórios existentes no commit; None sem git/repositório."""
    k = (repo, commit)
    if k not in _cache_arvore:
        out = git(repo, "ls-tree", "-r", "--name-only", commit)
        if out is None:
            _cache_arvore[k] = None
        else:
            arquivos = {nfc(x) for x in out.split("\n") if x}
            todos = set(arquivos)
            for a in arquivos:
                partes = a.split("/")
                for i in range(1, len(partes)):
                    todos.add("/".join(partes[:i]))
            _cache_arvore[k] = todos
    return _cache_arvore[k]


def arquivo_no_commit(repo: str, commit: str, relpath: str) -> Optional[str]:
    """Conteúdo de um arquivo no commit fixado (texto); None se não existir lá."""
    k = (repo, commit, relpath)
    if k not in _cache_blob:
        out = git(repo, "show", f"{commit}:{relpath}")
        _cache_blob[k] = out
    return _cache_blob[k]


def contar_linhas(texto: str) -> int:
    """Número da última linha REAL (numeração do editor), como pede CONVENCOES.md seção 3."""
    return len(texto.split("\n")) - (1 if texto.endswith("\n") else 0)


# --------------------------------------------------------------------------------------
# Links
# --------------------------------------------------------------------------------------

LINK_RX = re.compile(r"(!?)\[([^\]]*)\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
PAR_GITHUB_RX = re.compile(r"^\s*\(\[github\]\([^)\s]*\)\)")
_FAIXA_ITEM = r"L\d+(?:\s*[-–]\s*L?\d+)?"
FAIXAS_RX = re.compile(r"^\s*[:,;]?\s*\(?\s*(" + _FAIXA_ITEM + r"(?:\s*(?:,|;|\be\b)\s*" + _FAIXA_ITEM + r")*)")
FAIXA_UNICA_RX = re.compile(r"L(\d+)(?:\s*[-–]\s*L?(\d+))?")


@dataclasses.dataclass
class LinkMD:
    arquivo: str  # caminho absoluto do .md
    n: int  # linha
    img: bool
    texto: str
    alvo: str
    resto: str  # texto da linha depois do link
    linha: str  # linha inteira (original)


def extrair_links(caminho: str) -> List[LinkMD]:
    """Todos os links Markdown de um arquivo, fora de blocos de código e de trechos entre crases."""
    res: List[LinkMD] = []
    for ln in linhas_md(ler(caminho)):
        if ln.codigo or ln.fm or "](" not in ln.texto:
            continue
        limpa = remover_codigo_inline(ln.texto)
        for m in LINK_RX.finditer(limpa):
            # O par ` ([github](URL))` que o passe de links de código põe ao lado do link local não faz parte do
            # texto que vem depois do link: a faixa `(L48-77)` segue o par.
            resto = PAR_GITHUB_RX.sub("", ln.texto[m.end():], count=1)
            res.append(LinkMD(caminho, ln.n, m.group(1) == "!", m.group(2), m.group(3), resto, ln.texto))
    return res


def faixas_depois_do_link(resto: str, alvo: str) -> List[Tuple[int, int]]:
    """Faixas de linhas citadas logo depois do link, por exemplo ` (L48-77)`, ou na âncora `#L48-L77`."""
    res: List[Tuple[int, int]] = []
    m_anc = re.search(r"#L(\d+)(?:-L?(\d+))?$", alvo)
    if m_anc:
        a = int(m_anc.group(1))
        res.append((a, int(m_anc.group(2) or a)))
    m = FAIXAS_RX.match(resto)
    if m:
        for it in FAIXA_UNICA_RX.finditer(m.group(1)):
            a = int(it.group(1))
            b = int(it.group(2) or a)
            res.append((a, b))
    return res


def classificar_alvo(md: str, caminho: str) -> Tuple[str, str]:
    """Classifica o caminho de um link relativo: ('docs'|'codigo'|'wiki'|'externo', caminho).

    Para 'codigo' e 'wiki', devolve o caminho DENTRO do repositório (POSIX); para 'docs', o caminho absoluto;
    'externo' é um arquivo do projeto fora dos repositórios (por exemplo o `CLAUDE.md` e o `.graphifyignore` da raiz).
    A classificação usa o texto do caminho (não o sistema de arquivos), então vale também para cópias da documentação.
    """
    destino = os.path.normpath(os.path.join(os.path.dirname(md), caminho))
    if destino == DOCS or destino.startswith(DOCS + os.sep):
        return "docs", destino
    try:
        r = os.path.relpath(destino, PROJETO_DOCS)
    except ValueError:
        return "externo", destino
    partes = r.replace(os.sep, "/").split("/")
    if partes[0] == "projeto-fonte.wiki":
        return "wiki", "/".join(partes[1:])
    if partes[0] == "projeto-fonte":
        return "codigo", "/".join(partes[1:])
    if partes[0] == "..":
        return "externo", destino
    return "externo", os.path.join(PROJETO, *partes)


# --------------------------------------------------------------------------------------
# Impressão
# --------------------------------------------------------------------------------------


def contar(achados: List[Achado]) -> Dict[str, int]:
    c = {ERRO: 0, AVISO: 0, INFO: 0}
    for a in achados:
        c[a.severidade] += 1
    return c


def ordenar(achados: List[Achado]) -> List[Achado]:
    return sorted(achados, key=lambda a: a.chave_ordem())


def formatar_achado(a: Achado) -> str:
    return f"{a.severidade:<5} {a.local()}  [{a.codigo}] {a.mensagem}"


def imprimir(achados: List[Achado], limite: Optional[int] = 30, saida=None) -> None:
    saida = saida or sys.stdout
    ordenados = ordenar(achados)
    corte = ordenados if not limite else ordenados[:limite]
    for a in corte:
        print(formatar_achado(a), file=saida)
    if limite and len(ordenados) > limite:
        print(f"... mais {len(ordenados) - limite} achados (use --tudo para ver todos)", file=saida)


def celula_md(s: str) -> str:
    """Escapa o texto para uso dentro de célula de tabela Markdown."""
    return s.replace("|", "\\|").replace("\n", " ")


def tabela_achados_md(achados: List[Achado], limite: int = 30) -> str:
    ordenados = ordenar(achados)
    linhas = ["| Sev. | Local | Regra | Achado |", "|---|---|---|---|"]
    for a in ordenados[:limite]:
        linhas.append(f"| {a.severidade} | `{celula_md(a.local())}` | {a.codigo} | {celula_md(a.mensagem)} |")
    if len(ordenados) > limite:
        linhas.append(f"| ... | | | mais {len(ordenados) - limite} achados; rode a rotina com `--tudo` |")
    return "\n".join(linhas)


def agora() -> str:
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M")


# --------------------------------------------------------------------------------------
# Execução avulsa de uma rotina
# --------------------------------------------------------------------------------------


def executar_cli(nome: str, descricao: str, checar: Callable[[Contexto], List[Achado]], extra_args=None) -> None:
    """Ponto de entrada de cada rotina quando chamada sozinha (`python3 -I _rotinas/checar_x.py`)."""
    ap = argparse.ArgumentParser(prog=f"checar_{nome}.py", description=descricao)
    ap.add_argument("--completo", action="store_true", help="inclui checagens que dependem de banco ou de LaTeX")
    ap.add_argument("--tudo", action="store_true", help="imprime todos os achados (padrão: 30)")
    ap.add_argument("--limite", type=int, default=30, help="quantos achados imprimir (padrão 30)")
    ap.add_argument("--dc", default=None, help="atalho do docker compose (somente com --completo)")
    if extra_args:
        extra_args(ap)
    args = ap.parse_args()
    ctx = Contexto(completo=args.completo, dc=args.dc)
    ctx.args = args  # type: ignore[attr-defined]
    t0 = time.time()
    achados = checar(ctx)
    c = contar(achados)
    imprimir(achados, None if args.tudo else args.limite)
    print(f"\n{nome}: {c[ERRO]} erros, {c[AVISO]} avisos, {c[INFO]} informações ({time.time() - t0:.1f} s)")
    sys.exit(1 if c[ERRO] else 0)
