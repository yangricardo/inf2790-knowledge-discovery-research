#!/usr/bin/env python3
"""Cabeçalho misto Open Knowledge Format (OKF v0.3) + front-matter do Docusaurus em todos os documentos Markdown, com dados do git.

Escreve, dentro do front-matter de cada documento, um bloco delimitado por comentários YAML (o resto do front-matter, com os campos do
projeto `titulo`, `trilha`, `onda`, `status`..., não é tocado):

  # okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
  type: ADR                          # OKF: única chave obrigatória; o tipo do documento (ver TIPOS)
  title: "ADR-0001: ..."             # Docusaurus e OKF: igual ao H1, para o site não mudar de título nem de rótulo na barra lateral
  description: "Primeiro parágrafo..."   # Docusaurus e OKF: até 200 caracteres, tirados do texto
  tags: ["pipeline Orquestrador", "Decisão de arquitetura"]   # Docusaurus e OKF: nível e tipo; o site gera /tags/...
  sources:                           # OKF: onde está o original (só nas fichas de leitura: o PDF e o texto extraído)
    - resource: ../referencias-pdf/X.pdf
  x-kdr-criado: 2026-11-10       # chaves próprias (prefixo x-<produtor>-, como o OKF recomenda): primeiro commit do arquivo
  x-kdr-primeiro-commit: 1a2b3c4
  x-kdr-autores: ["Fulano"]      # nomes dos autores dos commits (nunca e-mail)
  # okf:fim

Por que assim: a única chave obrigatória do OKF é `type`; um consumidor não pode rejeitar chaves desconhecidas, então os campos do
projeto continuam como estão. A divergência declarada é `status`: o do projeto (stub, rascunho, completo, bruto) não é o do OKF (draft,
stable, deprecated), e um leitor OKF trata "completo" como "não estável". Autor e data da última alteração NÃO são gravados: mudam a cada
commit e o Docusaurus os lê do git no build (`showLastUpdateTime`), então gravá-los os deixaria velhos.

Escopo: todos os `.md` do projeto, menos `atas/` (fontes originais), `_modelos/` (modelos com marcadores), as pastas de agente (skills e arquivos de ferramenta), `AGENTS.md` e `CLAUDE.md`,
`fontes-abertas/` (cópias de terceiros), `referencias-md/` (texto extraído, já gerado com cabeçalho OKF), `Home.md` e
`Knowledge-Discovery-Research.md` (páginas do wiki, geradas ou sem título) e o relatório de coerência (gerado). Documento sem front-matter ganha um
front-matter só com o bloco (os verificadores seguem isentos de campos do projeto nas pastas `_progresso/`, `_rotinas/` e em CONVENCOES.md).

Idempotente. Escrever o bloco não muda a data de modificação do arquivo (a rotina de front-matter compara essa data com `atualizado`).

  python3 -I _rotinas/gerar_cabecalhos.py                    # ensaio: mostra o que mudaria
  python3 -I _rotinas/gerar_cabecalhos.py --executar         # grava
  python3 -I _rotinas/gerar_cabecalhos.py --verificar        # exit 1 se algum documento estiver desatualizado
  python3 -I _rotinas/gerar_cabecalhos.py --provar [REV]     # prova que, tirando o bloco, o texto é o da revisão (padrão HEAD)
  python3 -I _rotinas/gerar_cabecalhos.py --so 02-projeto-fonte/README.md --executar

Só lê o git (`log`).
"""
from __future__ import annotations

import argparse
import collections
import json
import os
import re
import subprocess
import sys
from typing import Dict, List, Optional, Tuple

sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import _comum as c  # noqa: E402

INI = "# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)"
FIM = "# okf:fim"
BLOCO_RX = re.compile(r"^# okf:inicio[^\n]*\n.*?^# okf:fim[ \t]*\n", re.S | re.M)
SEM_CABECALHO_PREFIXOS = ("atas/", "_modelos/", "assets/", "site/node_modules/", "site/build/", "referencias-skills/") + tuple(
    p + "/" for p in c.PASTAS_DE_AGENTE)
SEM_CABECALHO_ARQUIVOS = {"Home.md", "Knowledge-Discovery-Research.md", "_progresso/coerencia-relatorio.md", "AGENTS.md", "CLAUDE.md"}

NIVEIS = {
    "01-visao-geral": "Visão geral", "02-projeto-fonte": "pipeline Orquestrador", "03-dados": "Dados",
    "04-prototipo": "protótipo", "05-pesquisa": "Pesquisa",
    "_progresso": "Progresso", "_rotinas": "Ferramentas", "site": "Ferramentas", "diagramas": "Diagramas",
}
# (trecho do caminho, type OKF, etiqueta em português); o primeiro que casar vale
TIPOS: List[Tuple[str, str, str]] = [
    ("/decisoes/adr/ADR-", "ADR", "Decisão de arquitetura"),
    ("/decisoes/ddr/DDR-", "DDR", "Decisão de dados"),
    ("/decisoes/rdr/RDR-", "RDR", "Decisão de pesquisa"),
    ("02-projeto-fonte/fluxos/", "fluxo", "fluxo do Orquestrador"),
    ("02-projeto-fonte/modulos/", "Module", "Módulo do pipeline"),
    ("02-projeto-fonte/integracoes/", "Integration", "Integração com fonte externa"),
    ("02-projeto-fonte/configuracao/", "Configuration", "Configuração e operação"),
    ("02-projeto-fonte/melhorias/", "Improvement Analysis", "Melhoria do pipeline"),
    ("02-projeto-fonte/arquitetura/", "Architecture", "Arquitetura"),
    ("02-projeto-fonte/codigo/", "Code Inventory", "Inventário de código"),
    ("03-dados/contrato-do-snapshot", "Data Contract", "Contrato de dados"),
    ("03-dados/dicionario/", "Data Dictionary", "Dicionário de dados"),
    ("03-dados/proveniencia/", "Provenance", "Proveniência"),
    ("03-dados/", "Data Model", "Modelo de dados"),
    ("04-prototipo/interface-atual/", "Interface Analysis", "Interface atual"),
    ("04-prototipo/interface/", "Interface Specification", "interface"),
    ("04-prototipo/prototipo-kdr/", "Proof of Concept", "protótipo"),
    ("05-pesquisa/fichas-de-leitura/", "Reading Note", "Ficha de leitura"),
    ("05-pesquisa/estado-da-arte/", "State of the Art", "Estado da arte"),
    ("05-pesquisa/estudos-semente/", "Seed Study", "Estudo-semente"),
    ("05-pesquisa/publicacoes/", "Publication", "Publicações"),
    ("05-pesquisa/proveniencia/", "Research Method", "Método de pesquisa"),
    ("05-pesquisa/atas/", "Meeting Summary", "Ata"),
    ("01-visao-geral/requisitos/", "Requirements", "Requisitos"),
    ("01-visao-geral/registros/", "Register", "Registro"),
    ("01-visao-geral/glossario", "Glossary", "Glossário"),
    ("01-visao-geral/contexto", "Context", "Contexto"),
    ("01-visao-geral/estrutura-do-projeto", "Project Structure", "Estrutura do projeto"),
    ("_progresso/", "Work Log", "Registro de trabalho"),
    ("_rotinas/", "Tooling Documentation", "Ferramentas"),
    ("site/", "Tooling Documentation", "Ferramentas"),
    ("CONVENCOES", "Conventions", "Convenções"),
    ("05-pesquisa/", "Research Document", "Documento de pesquisa"),
]


def em_escopo(rel: str) -> bool:
    partes = rel.split("/")
    if rel in SEM_CABECALHO_ARQUIVOS or rel.startswith(SEM_CABECALHO_PREFIXOS):
        return False
    if "fontes-abertas" in partes or "referencias-md" in partes or "node_modules" in partes:
        return False
    return True


def tipo_do_documento(rel: str) -> Tuple[str, str]:
    nome = os.path.basename(rel)
    chave = "/" + rel
    if nome == "README.md":
        return "Index", "Índice"
    for trecho, tipo, etiqueta in TIPOS:
        if trecho in chave or rel.startswith(trecho):
            return tipo, etiqueta
    return "Document", "Documento"


def separar_front_matter(texto: str) -> Tuple[Optional[str], str]:
    """(texto do front-matter sem os `---`, resto do arquivo); front-matter None se não houver."""
    m = re.match(r"^---[ \t]*\r?\n(.*?\r?\n)---[ \t]*(?:\r?\n|$)", texto, re.S)
    if not m:
        return None, texto
    return m.group(1), texto[m.end():]


def texto_limpo(s: str) -> str:
    s = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", s)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = re.sub(r"[`*_]+", "", s)
    return re.sub(r"\s+", " ", s).strip()


def h1_e_descricao(corpo: str) -> Tuple[Optional[str], Optional[str]]:
    """Título (primeiro `# ...` fora de bloco de código) e primeiro parágrafo de texto corrido depois dele (até 200 caracteres)."""
    h1 = None
    apos = False
    para: List[str] = []
    cerca = None
    for ln in corpo.split("\n"):
        s = ln.rstrip("\r")
        if re.match(r"^\s{0,3}(`{3,}|~{3,})", s):
            cerca = None if cerca else s.strip()[:3]
            if apos and para:
                break
            continue
        if cerca:
            continue
        if h1 is None:
            m = re.match(r"^#\s+(.+?)\s*#*\s*$", s)
            if m:
                h1 = texto_limpo(m.group(1))
                apos = True
            continue
        if not apos:
            continue
        t = s.strip()
        if not t:
            if para:
                break
            continue
        if t.startswith(("#", ">", "|", "<!--", "-", "*", "+", "![")) or re.match(r"^\d+[.)]\s", t) or t.startswith("<"):
            if para:
                break
            continue
        para.append(t)
    desc = texto_limpo(" ".join(para)) if para else None
    if desc and len(desc) > 200:
        corte = desc[:200]
        i = max(corte.rfind(". "), corte.rfind("; "))
        desc = (corte[:i + 1] if i > 80 else corte.rsplit(" ", 1)[0] + "…")
    return h1, desc or None


def git_do_arquivo(rel: str) -> Optional[dict]:
    r = subprocess.run(["git", "-C", c.DOCS, "log", "--follow", "--format=%h|%aI|%an", "--", rel], capture_output=True, text=True)
    linhas = [l for l in r.stdout.splitlines() if l.count("|") >= 2]
    if r.returncode != 0 or not linhas:
        return None
    primeiro = linhas[-1].split("|", 2)
    autores: List[str] = []
    for l in linhas:
        a = l.split("|", 2)[2].strip()
        if a and a not in autores:
            autores.append(a)
    return {"sha": primeiro[0], "data": primeiro[1][:10], "autores": sorted(autores)}


def yaml_str(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)


def fontes_da_ficha(rel: str) -> List[str]:
    """Na ficha de leitura `X.md`, os arquivos de origem: o endereço original do PDF (`fontes.json`; o PDF de terceiros não é versionado),
    ou o caminho do PDF quando ele fica no git, e o texto extraído, quando existe. Não depende de o PDF estar no disco."""
    if not rel.startswith("05-pesquisa/fichas-de-leitura/") or os.path.basename(rel) == "README.md":
        return []
    stem = os.path.splitext(os.path.basename(rel))[0]
    achados = []
    try:
        f = json.load(open(os.path.join(c.DOCS, "05-pesquisa", "referencias-pdf", "fontes.json"), encoding="utf-8")).get("arquivos", {}).get(stem)
    except (OSError, ValueError):
        f = None
    if f and f.get("url_pdf"):
        achados.append(f["url_pdf"])
    elif f or os.path.exists(os.path.join(c.DOCS, "05-pesquisa", "referencias-pdf", stem + ".pdf")):
        achados.append(f"../referencias-pdf/{stem}.pdf")
    if f and f.get("doi"):
        achados.append(f"https://doi.org/{f['doi']}")
    if os.path.exists(os.path.join(c.DOCS, "05-pesquisa", "referencias-md", stem + ".md")):
        achados.append(f"../referencias-md/{stem}.md")
    return achados


def montar_bloco(rel: str, h1: Optional[str], desc: Optional[str], git: Optional[dict]) -> str:
    tipo, etiqueta = tipo_do_documento(rel)
    topo = rel.split("/")[0]
    nivel = NIVEIS.get(topo, "Documentação")
    tags = [nivel] + ([etiqueta] if etiqueta not in ("Índice", "Documento") else [])
    linhas = [INI, f"type: {tipo}"]
    if h1:
        linhas.append(f"title: {yaml_str(h1)}")
    if desc:
        linhas.append(f"description: {yaml_str(desc)}")
    linhas.append("tags: [" + ", ".join(yaml_str(t) for t in tags) + "]")
    fontes = fontes_da_ficha(rel)
    if fontes:
        linhas.append("sources:")
        linhas += [f'  - resource: "{f}"' if f.startswith("http") else f"  - resource: {f}" for f in fontes]
    if git:
        linhas.append(f"x-kdr-criado: {git['data']}")
        linhas.append(f"x-kdr-primeiro-commit: {git['sha']}")
        linhas.append("x-kdr-autores: [" + ", ".join(yaml_str(a) for a in git["autores"]) + "]")
    linhas.append(FIM)
    return "\n".join(linhas) + "\n"


def aplicar(rel: str, texto: str, git: Optional[dict]) -> str:
    fm, corpo = separar_front_matter(texto)
    h1, desc = h1_e_descricao(corpo)
    nl = "\r\n" if "\r\n" in texto[:2000] else "\n"
    bloco = montar_bloco(rel, h1, desc, git).replace("\n", nl)
    if fm is None:
        return f"---{nl}{bloco}---{nl}{nl}{texto}"
    fm_sem = BLOCO_RX.sub("", fm)
    if fm_sem and not fm_sem.endswith("\n"):
        fm_sem += nl
    return f"---{nl}{fm_sem}{bloco}---{nl}{corpo}"


def sem_bloco(texto: str, tinha_front_matter: bool) -> str:
    """Desfaz `aplicar`: tira o bloco e, se o front-matter só existia por causa dele, o front-matter inteiro."""
    fm, corpo = separar_front_matter(texto)
    if fm is None:
        return texto
    resto = BLOCO_RX.sub("", fm)
    if not resto.strip() and not tinha_front_matter:
        return _tira_linha_vazia(corpo)
    return f"---\n{resto}---\n{corpo}"


def _tira_linha_vazia(corpo: str) -> str:
    return corpo[1:] if corpo.startswith("\n") else corpo[2:] if corpo.startswith("\r\n") else corpo


def listar_docs(so: Optional[List[str]]) -> List[str]:
    docs = []
    for md in c.listar_md("todos"):
        r = c.rel(md)
        if em_escopo(r) and (not so or r in so):
            docs.append(r)
    # arquivos de `site/` e a raiz que `listar_md` não traz (README do site)
    extra = os.path.join(c.DOCS, "site", "README.md")
    if os.path.exists(extra) and "site/README.md" not in docs and (not so or "site/README.md" in so):
        docs.append("site/README.md")
    return sorted(set(docs))


def cmd_principal(args) -> int:
    docs = listar_docs(args.so)
    mudam, tipos, sem_git = [], collections.Counter(), 0
    for rel in docs:
        caminho = os.path.join(c.DOCS, rel)
        texto = open(caminho, encoding="utf-8", newline="").read()
        git = git_do_arquivo(rel)
        if git is None:
            sem_git += 1
        novo = aplicar(rel, texto, git)
        tipos[tipo_do_documento(rel)[0]] += 1
        if novo != texto:
            mudam.append((rel, caminho, novo))
    print(f"documentos no escopo: {len(docs)}; que mudam: {len(mudam)}; sem histórico no git: {sem_git}")
    print("tipos:", ", ".join(f"{k} {v}" for k, v in tipos.most_common()))
    if args.verificar:
        for rel, _, _ in mudam[:15]:
            print("desatualizado:", rel)
        return 1 if mudam else 0
    if not args.executar:
        print("(ensaio: nada foi gravado; use --executar)")
        return 0
    for rel, caminho, novo in mudam:
        st = os.stat(caminho)
        with open(caminho, "w", encoding="utf-8", newline="") as f:
            f.write(novo)
        os.utime(caminho, (st.st_atime, st.st_mtime))  # a data de modificação não muda: o bloco não é edição de conteúdo
    print(f"gravados {len(mudam)} documentos")
    return 0


def cmd_provar(args) -> int:
    rev = args.rev
    erros = conferidos = 0
    for rel in listar_docs(args.so):
        r = subprocess.run(["git", "-C", c.DOCS, "show", f"{rev}:{rel}"], capture_output=True)
        if r.returncode != 0:
            continue
        antes = r.stdout.decode("utf-8")
        atual = open(os.path.join(c.DOCS, rel), encoding="utf-8", newline="").read()
        if antes == atual:
            continue
        conferidos += 1
        tinha_fm = separar_front_matter(antes)[0] is not None
        desfeito = sem_bloco(atual, tinha_fm)
        if desfeito != antes:
            erros += 1
            if erros <= 8:
                print(f"DIVERGE {rel}")
    print(f"documentos conferidos contra {rev}: {conferidos}; divergências: {erros}")
    return 1 if erros else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--executar", action="store_true", help="grava os cabeçalhos")
    ap.add_argument("--verificar", action="store_true", help="exit 1 se algum documento estiver desatualizado, sem gravar")
    ap.add_argument("--provar", dest="rev", nargs="?", const="HEAD", help="prova por reversão contra uma revisão (padrão HEAD)")
    ap.add_argument("--so", action="append", help="restringe a um documento (relativo a inf2790-knowledge-discovery-research); repetível")
    args = ap.parse_args()
    return cmd_provar(args) if args.rev else cmd_principal(args)


if __name__ == "__main__":
    sys.exit(main())
