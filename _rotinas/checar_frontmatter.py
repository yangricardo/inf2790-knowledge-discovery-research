"""Rotina 4: front-matter obrigatório, data coerente com a última edição e presença em algum índice.

Para cada documento de conteúdo (fora de `_progresso/`, `_modelos/`, `atas/`, `CONVENCOES.md` e dos READMEs de pasta
quando o README é o próprio índice):
- front-matter presente e fechado; campos obrigatórios `titulo`, `trilha`, `onda`, `status`, `commit-codigo`,
  `commit-wiki`, `atualizado` (ERRO se faltar) e `responsavel` (AVISO, é da convenção, mas não do plano);
- `status` em {stub, rascunho, em-revisao, completo}; `completo` exige a seção "Veja também";
- `atualizado` em AAAA-MM-DD, não futuro, e não anterior à data da última modificação do arquivo (AVISO);
- `commit-codigo` e `commit-wiki` iguais aos fixados (0000000 e 0000001) ou descendentes conhecidos (INFO);
- o documento aparece em algum índice: um `README.md` (de qualquer pasta) que o linka (AVISO);
- contagem de documentos por pasta do README raiz confere com a real (AVISO).
"""
import datetime
import os
import re
import sys
import urllib.parse

sys.dont_write_bytecode = True  # não deixa __pycache__ na pasta da documentação
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _comum as c  # noqa: E402

NOME = "frontmatter"
DESCRICAO = "Front-matter obrigatório, data coerente com a edição e presença do documento em algum índice."

OBRIGATORIOS = ["titulo", "trilha", "onda", "status", "commit-codigo", "commit-wiki", "atualizado"]
RECOMENDADOS = ["responsavel"]
STATUS_OK = {"stub", "rascunho", "em-revisao", "completo"}

# Fora do escopo do front-matter obrigatório (não são documentos de conteúdo no sentido da convenção)
SEM_FRONTMATTER = ("_progresso/", "_modelos/", "atas/", "assets/", "_rotinas/") + tuple(p + "/" for p in c.PASTAS_DE_AGENTE)
# Home.md, _Sidebar.md e _Footer.md são páginas do wiki; Knowledge-Discovery-Research.md é a saudação padrão que o wiki criou, sem conteúdo.
SEM_FRONTMATTER_ARQUIVOS = {"CONVENCOES.md", "Home.md", "_Sidebar.md", "_Footer.md", "Knowledge-Discovery-Research.md", "AGENTS.md", "CLAUDE.md"}
# Não precisam estar num índice
SEM_INDICE = SEM_FRONTMATTER


def _commits_descendentes():
    """Hashes curtos conhecidos entre o commit fixado e o HEAD do repositório de código."""
    out = c.git(c.CODIGO, "log", "--format=%h", f"{c.COMMIT_CODIGO}..HEAD")
    return set(out.split()) if out else set()


def _links_de_readmes():
    """Conjunto de caminhos (absolutos, normalizados) apontados por qualquer README.md do projeto."""
    alvos = set()
    for base, dirs, arquivos in os.walk(c.DOCS):
        dirs[:] = [d for d in dirs if d not in (".git", "atas", "node_modules", "site", "referencias-skills")]
        for nome in arquivos:
            if nome == "README.md":
                md = os.path.join(base, nome)
                for lk in c.extrair_links(md):
                    if re.match(r"^(https?:|mailto:|#)", lk.alvo):
                        continue
                    caminho = lk.alvo.split("#", 1)[0]
                    if not caminho:
                        continue
                    caminho = urllib.parse.unquote(caminho)
                    destino = os.path.normpath(os.path.join(os.path.dirname(md), caminho))
                    alvos.add(c.nfc(destino))
    return alvos


def checar(ctx):
    col = c.Coletor(NOME)
    hoje = datetime.date.today()
    descendentes = _commits_descendentes()
    indexados = _links_de_readmes()
    docs = c.listar_md("conteudo")
    sem_fm = 0
    for md in docs:
        r = c.rel(md)
        if r in SEM_FRONTMATTER_ARQUIVOS or r.startswith(SEM_FRONTMATTER):
            continue
        texto = c.ler(md)
        fm, fim = c.frontmatter(texto)
        if fm is None:
            col.erro("FM-AUSENTE", r, 1, "sem front-matter (ou bloco `---` não fechado)")
            sem_fm += 1
            continue
        for k in OBRIGATORIOS:
            if k not in fm or fm[k] == "":
                col.erro("FM-CAMPO-AUSENTE", r, 1, f"front-matter sem o campo obrigatório '{k}'")
        for k in RECOMENDADOS:
            if k not in fm:
                col.aviso("FM-CAMPO-RECOMENDADO", r, 1, f"front-matter sem o campo '{k}' (CONVENCOES.md, seção 5)")
        st = fm.get("status", "")
        if st and st not in STATUS_OK:
            col.erro("FM-STATUS", r, 1, f"status inválido '{st}' (use stub, rascunho, em-revisao ou completo)")
        if st == "completo" and not re.search(r"^##\s+Veja também\s*$", texto, re.M):
            col.erro("FM-VEJA-TAMBEM", r, fim or 1, "status completo sem a seção '## Veja também' (CONVENCOES.md, seção 4)")
        elif st != "completo" and not re.search(r"^##\s+Veja também\s*$", texto, re.M) and st:
            col.info("FM-VEJA-TAMBEM", r, fim or 1, f"documento {st} ainda sem a seção 'Veja também'")
        # onda numérica
        if fm.get("onda") and not re.fullmatch(r"\d+", fm["onda"]):
            col.aviso("FM-ONDA", r, 1, f"onda '{fm['onda']}' não é um número")
        # data
        at = fm.get("atualizado", "")
        if at:
            try:
                d = datetime.date.fromisoformat(at)
            except ValueError:
                col.erro("FM-DATA-FORMATO", r, 1, f"'atualizado: {at}' não está no formato AAAA-MM-DD")
                d = None
            if d is not None:
                if d > hoje:
                    col.erro("FM-DATA-FUTURA", r, 1, f"'atualizado: {at}' é posterior a hoje ({hoje.isoformat()})")
                mt = datetime.date.fromtimestamp(os.path.getmtime(md))
                if mt > d:
                    col.aviso(
                        "FM-DATA-DEFASADA",
                        r,
                        1,
                        f"arquivo modificado em {mt.isoformat()}, depois de 'atualizado: {at}'",
                    )
        # commits
        cc = fm.get("commit-codigo", "")
        if cc and cc != c.COMMIT_CODIGO:
            if cc in descendentes:
                col.info("FM-COMMIT-CODIGO", r, 1, f"commit-codigo {cc} é posterior ao fixado ({c.COMMIT_CODIGO}) e está na branch atual")
            else:
                col.aviso("FM-COMMIT-CODIGO", r, 1, f"commit-codigo {cc} difere do fixado ({c.COMMIT_CODIGO}) e não é um commit conhecido do repositório")
        cw = fm.get("commit-wiki", "")
        if cw and cw != c.COMMIT_WIKI:
            col.aviso("FM-COMMIT-WIKI", r, 1, f"commit-wiki {cw} difere do fixado ({c.COMMIT_WIKI})")
        # título H1
        if not re.search(r"^#\s+\S", texto, re.M):
            col.aviso("FM-SEM-H1", r, fim or 1, "documento sem título de primeiro nível ('# ...')")
    # índices
    for md in docs:
        r = c.rel(md)
        if os.path.basename(md) == "README.md" or r.startswith(SEM_INDICE) or r in SEM_FRONTMATTER_ARQUIVOS:
            continue
        if c.nfc(os.path.normpath(md)) not in indexados:
            col.aviso("INDICE-AUSENTE", r, 1, "nenhum README.md do projeto linka este documento (não está em nenhum índice)")
    # contagem do README raiz
    _conferir_contagem_readme(col)
    col.info("RESUMO", "", 0, f"{len(docs)} documentos de conteúdo; {sem_fm} sem front-matter")
    return col.achados


def _conferir_contagem_readme(col):
    """Compara o número de documentos por pasta declarado na tabela "Mapa das pastas" do README raiz com o real."""
    readme = os.path.join(c.DOCS, "README.md")
    if not os.path.isfile(readme):
        return
    for ln in c.linhas_md(c.ler(readme)):
        m = re.match(r"^\|\s*`([^`/]+)/`\s*\|.*?\|\s*(\d+)\s*\|", ln.texto)
        if not m or ln.codigo:
            continue
        pasta, declarado = m.group(1), int(m.group(2))
        if pasta in ("diagramas", "assets", "atas", "_progresso"):
            continue
        base = os.path.join(c.DOCS, pasta)
        if not os.path.isdir(base):
            col.aviso("README-PASTA", "README.md", ln.n, f"pasta {pasta}/ citada no mapa não existe")
            continue
        real = 0
        for b, dirs, arqs in os.walk(base):
            dirs[:] = [d for d in dirs if d not in ("referencias-pdf", "referencias-md", "_depreciados")]
            real += sum(1 for a in arqs if a.endswith(".md"))
        if real != declarado:
            col.aviso(
                "README-CONTAGEM",
                "README.md",
                ln.n,
                f"o mapa das pastas diz {declarado} documentos em {pasta}/, mas há {real} arquivos .md",
            )


if __name__ == "__main__":
    c.executar_cli(NOME, DESCRICAO, checar)
