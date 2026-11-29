"""Rotina 1: links relativos, âncoras e referências ao código (arquivo, faixa de linhas e símbolo).

Confere, em todos os .md de conteúdo (e nos de `_rotinas/` e `.claude/`):
- link relativo para arquivo ou pasta inexistente (e diferença só de maiúsculas, que quebra no Linux/GitHub);
- âncora `#titulo` inexistente no arquivo de destino (títulos e `id=` em HTML);
- link para `../projeto-fonte/...` ou `../projeto-fonte.wiki/...`: o arquivo existe no commit fixado
  (0000000 no código, 0000001 na wiki)? a faixa de linhas citada `(L48-77)` cabe no arquivo? ao menos um símbolo
  entre crases da mesma linha aparece dentro da faixa? (heurística: INFO se o símbolo existe em outro ponto do arquivo;
  AVISO só quando identificadores snake_case/CamelCase da linha não existem no arquivo citado).

Somente leitura. Links externos (http/https) não são verificados (sem rede).
"""
import os
import re
import sys
import urllib.parse

sys.dont_write_bytecode = True  # não deixa __pycache__ na pasta da documentação
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _comum as c  # noqa: E402

NOME = "links"
DESCRICAO = "Links relativos, âncoras e referências ao código (arquivo, faixa de linhas, símbolo) no commit fixado."

EXTENSOES_ARQUIVO = (".py", ".sql", ".md", ".yaml", ".yml", ".sh", ".csv", ".json", ".txt", ".cfg", ".toml", ".puml", ".svg")
# Páginas do wiki do GitHub: os links vão sem `.md` (é assim que o wiki resolve); a página existe se `<alvo>.md` existir.
PAGINAS_DO_WIKI = {"Home.md", "_Sidebar.md", "_Footer.md"}


def _identificador_forte(s: str) -> bool:
    """snake_case, CamelCase ou chamada `f()`: o tipo de símbolo que, se sumiu do arquivo, indica citação errada."""
    if re.fullmatch(r"[0-9a-f]{7,40}", s):
        return False  # hash de commit
    return bool(re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)*", s) and (("_" in s) or re.search(r"[a-z][A-Z]", s)))


def _simbolos_da_linha(linha: str):
    """Símbolos entre crases candidatos à conferência: lista de (texto, variantes).

    Ignora trechos com espaço, caminho ou extensão de arquivo. `tabela.coluna` também é conferido
    pelas partes (`tabela` e `coluna`); `*_temp` vira `_temp`.
    """
    res = []
    for s in re.findall(r"`([^`\s]{3,})`", linha):
        s2 = s.strip("()[]{},;:.")
        if len(s2) < 3 or "/" in s2 or s2.lower().endswith(EXTENSOES_ARQUIVO):
            continue
        if re.fullmatch(r"[\d.,%-]+", s2) or s2 in ("True", "False", "None", "NULL", "null"):
            continue
        if s2.startswith(("http", "--", "$", "<")):
            continue
        base = s2.rstrip("()")
        variantes = {base, base.replace("*", "")}
        for parte in re.split(r"[.=:,(\[\]]", base):
            parte = parte.strip("*'\"")
            if len(parte) >= 3:
                variantes.add(parte)
        res.append((base, sorted(v for v in variantes if len(v) >= 3)))
    return res


def _passa_por_link_simbolico(destino: str) -> bool:
    """O GitHub mostra um link simbólico como arquivo e não entra nele: o link do documento precisa do caminho real."""
    r = c.rel(destino)
    if r == destino or r == ".":  # fora da documentação, ou a própria raiz
        return False
    atual = c.DOCS
    for parte in r.split("/"):
        atual = os.path.join(atual, parte)
        if os.path.islink(atual):
            return True
    return False


def checar(ctx):
    col = c.Coletor(NOME)
    n_links = n_codigo = n_externos = 0
    arquivos = c.listar_md("todos")
    for md in arquivos:
        r = c.rel(md)
        # linhas que têm referência ao código, para a conferência de símbolos por linha
        por_linha_codigo = {}
        for lk in c.extrair_links(md):
            alvo = lk.alvo
            if re.match(r"^(https?:|mailto:|tel:|javascript:)", alvo, re.I):
                n_externos += 1
                continue
            n_links += 1
            caminho, _, ancora = alvo.partition("#")
            caminho = urllib.parse.unquote(caminho)
            ancora = urllib.parse.unquote(ancora)
            if not caminho:  # âncora no próprio arquivo
                if ancora and not re.fullmatch(r"L\d+(-L?\d+)?", ancora) and c.slug(ancora) not in c.ancoras(md):
                    col.erro("ANCORA-INEXISTENTE", r, lk.n, f"âncora #{ancora} não existe neste arquivo")
                continue
            if r in PAGINAS_DO_WIKI and not os.path.splitext(caminho)[1]:
                if os.path.isfile(os.path.normpath(os.path.join(os.path.dirname(md), caminho + ".md"))):
                    continue
            tipo, destino = c.classificar_alvo(md, caminho)
            if tipo in ("docs", "externo"):
                existe, caso_ok = c.existe_exato(destino)
                if not existe:
                    col.erro("LINK-QUEBRADO", r, lk.n, f"destino inexistente: {alvo}")
                    continue
                if not caso_ok:
                    col.aviso("LINK-CASO", r, lk.n, f"o link difere do nome real só nas maiúsculas (quebra no Linux): {alvo}")
                if _passa_por_link_simbolico(destino):
                    col.erro("LINK-SIMBOLICO", r, lk.n, f"o destino passa por um link simbólico, que o GitHub não segue: {alvo}")
                if ancora and destino.endswith(".md") and os.path.isfile(destino):
                    if not re.fullmatch(r"L\d+(-L?\d+)?", ancora) and c.slug(ancora) not in c.ancoras(destino):
                        col.erro("ANCORA-INEXISTENTE", r, lk.n, f"âncora #{ancora} não existe em {c.rel(destino)}")
                continue
            # código ou wiki
            n_codigo += 1
            repo, commit = (c.CODIGO, c.COMMIT_CODIGO) if tipo == "codigo" else (c.WIKI, c.COMMIT_WIKI)
            nome_repo = "projeto-fonte" if tipo == "codigo" else "projeto-fonte.wiki"
            if not os.path.isdir(repo):
                col.aviso("REPO-AUSENTE", r, lk.n, f"repositório {nome_repo} não encontrado em {repo}; link não conferido")
                continue
            arvore = c.arvore_no_commit(repo, commit)
            if arvore is None:
                col.aviso("GIT-INDISPONIVEL", r, lk.n, f"não consegui ler o commit {commit} de {nome_repo}")
                continue
            relpath = c.nfc(destino)
            if relpath in ("", "."):
                continue  # link para a raiz do repositório
            no_commit = relpath in arvore
            na_arvore = os.path.exists(os.path.join(repo, relpath))
            if not no_commit:
                if na_arvore:
                    col.info("CODIGO-POSTERIOR", r, lk.n, f"{nome_repo}/{relpath} não existe em {commit}; existe só na árvore de trabalho (arquivo novo)")
                else:
                    col.erro("LINK-QUEBRADO", r, lk.n, f"{nome_repo}/{relpath} não existe em {commit} nem na árvore de trabalho")
                    continue
            if lk.img:
                continue
            faixas = c.faixas_depois_do_link(lk.resto, alvo)
            if not faixas:
                continue
            texto = c.arquivo_no_commit(repo, commit, relpath)
            if texto is None:
                if na_arvore and os.path.isfile(os.path.join(repo, relpath)):
                    texto = c.ler(os.path.join(repo, relpath))
                else:
                    continue  # diretório: faixa não se aplica
            linhas = texto.split("\n")
            total = c.contar_linhas(texto)
            trechos = []
            ok = True
            for a, b in faixas:
                if a < 1 or a > b or b > total:
                    col.erro("FAIXA-FORA", r, lk.n, f"faixa L{a}-{b} fora de {os.path.basename(relpath)} ({total} linhas em {commit}): {alvo}")
                    ok = False
                else:
                    trechos.append("\n".join(linhas[a - 1:b]))
            if ok and trechos:
                por_linha_codigo.setdefault(lk.n, []).append((lk, relpath, "\n".join(trechos), faixas, texto, tipo))
        # símbolos: um achado por linha quando NENHUM símbolo da linha aparece em NENHUMA faixa citada na linha.
        # AVISO se o símbolo nem existe nos arquivos citados (provável erro); INFO se existe no arquivo, só fora da faixa
        # (a linha de tabela pode estar citando outro trecho, ou a faixa estar deslocada).
        for n, itens in por_linha_codigo.items():
            simbolos = _simbolos_da_linha(itens[0][0].linha)
            if not simbolos:
                continue
            uniao = "\n".join(it[2] for it in itens)
            uniao_baixa = uniao.lower()
            variantes = [v for _, vs in simbolos for v in vs]
            if any((v in uniao) or (v.lower() in uniao_baixa) for v in variantes):
                continue
            arquivos_txt = "\n".join(dict.fromkeys(it[4] for it in itens))
            arquivos_baixa = arquivos_txt.lower()
            lk, relpath, _, faixas, _, _ = itens[0]
            fx = ", ".join(f"L{a}-{b}" if a != b else f"L{a}" for a, b in faixas)
            nomes = ", ".join(s for s, _ in simbolos[:3])
            if any((v in arquivos_txt) or (v.lower() in arquivos_baixa) for v in variantes):
                col.info("SIMBOLO-FORA-DA-FAIXA", r, n, f"nenhum símbolo da linha ({nomes}) aparece em {fx} de {os.path.basename(relpath)}, mas existe em outro ponto do arquivo")
            elif itens[0][5] == "wiki" or not all(_identificador_forte(s) for s, _ in simbolos):
                # palavra comum, hash de commit, serviço ou página da wiki: não dá para exigir que esteja no arquivo
                col.info("SIMBOLO-NAO-ENCONTRADO", r, n, f"nenhum símbolo da linha ({nomes}) aparece em {os.path.basename(relpath)} (faixa {fx}); símbolos genéricos, conferir se for o caso")
            else:
                col.aviso("SIMBOLO-AUSENTE", r, n, f"os identificadores da linha ({nomes}) não existem em {os.path.basename(relpath)} no commit fixado (faixa {fx})")
    col.info("RESUMO", "", 0, f"{len(arquivos)} documentos; {n_links} links relativos; {n_codigo} para código/wiki; {n_externos} links externos não verificados (sem rede)")
    return col.achados


if __name__ == "__main__":
    c.executar_cli(NOME, DESCRICAO, checar)
