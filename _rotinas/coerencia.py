#!/usr/bin/env python3
"""Orquestrador das rotinas de coerência da documentação (inf2790-knowledge-discovery-research).

Uso (de dentro de inf2790-knowledge-discovery-research/, sempre com `python3 -I`):

    python3 -I _rotinas/coerencia.py                    # --rapido (padrão): sem banco e sem compilar LaTeX
    python3 -I _rotinas/coerencia.py --completo         # inclui consultas ao banco (fatos.yaml) e latexmk
    python3 -I _rotinas/coerencia.py --so links         # só uma rotina (várias: --so links,ids)
    python3 -I _rotinas/coerencia.py --so fatos --completo --tudo

Escreve `_progresso/coerencia-relatorio.md` (marcado como gerado, com data, contagem por rotina e por severidade e os
30 primeiros achados de cada rotina). Código de saída 1 se houver ERRO, 0 caso contrário. As rotinas só leem: nada é
editado nos documentos, no código nem na wiki; o único arquivo escrito é o relatório.
"""
import argparse
import collections
import importlib
import os
import sys
import time
import traceback

sys.dont_write_bytecode = True  # não deixa __pycache__ na pasta da documentação
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _comum as c  # noqa: E402

# (nome curto, módulo, apelidos aceitos em --so)
ROTINAS = [
    ("links", "checar_links", ()),
    ("links_codigo", "checar_links_codigo", ("links-codigo", "pares")),
    ("ids", "checar_ids", ()),
    ("fatos", "checar_fatos", ()),
    ("frontmatter", "checar_frontmatter", ("front", "frontmatter")),
    ("diagramas", "checar_diagramas", ()),
    ("referencias", "checar_referencias", ("refs",)),
    ("estudos", "checar_estudos", ("estudo",)),
    ("fichas", "checar_fichas", ("ficha",)),
    ("rastreabilidade", "checar_rastreabilidade", ("rastro",)),
    ("codigo_vs_docs", "checar_codigo_vs_docs", ("codigo", "codigo-vs-docs")),
    ("latex", "checar_latex", ()),
    ("privacidade", "checar_privacidade", ("segredos",)),
]


def resolver(nomes):
    mapa = {}
    for curto, modulo, apelidos in ROTINAS:
        mapa[curto] = curto
        mapa[modulo] = curto
        mapa[modulo.replace("checar_", "")] = curto
        for a in apelidos:
            mapa[a] = curto
    escolhidas = []
    for n in nomes:
        k = n.strip().lower().replace(".py", "")
        if k not in mapa:
            raise SystemExit(f"rotina desconhecida: '{n}'. Opções: {', '.join(r[0] for r in ROTINAS)}")
        if mapa[k] not in escolhidas:
            escolhidas.append(mapa[k])
    return escolhidas


def rodar(curto, ctx):
    modulo = next(m for (cu, m, _) in ROTINAS if cu == curto)
    t0 = time.time()
    try:
        mod = importlib.import_module(modulo)
        achados = list(mod.checar(ctx))
        descricao = getattr(mod, "DESCRICAO", "")
    except Exception as e:  # noqa: BLE001
        tb = traceback.format_exc().strip().splitlines()
        achados = [c.Achado(curto, c.ERRO, "ROTINA-FALHOU", "_rotinas/" + modulo + ".py", 0, f"a rotina quebrou: {type(e).__name__}: {e} ({tb[-3].strip() if len(tb) >= 3 else ''})")]
        descricao = ""
    return achados, time.time() - t0, descricao


def contar_por_regra(achados):
    cont = collections.Counter((a.codigo, a.severidade) for a in achados if a.codigo != "RESUMO")
    ordem = sorted(cont.items(), key=lambda kv: (c.ORDEM_SEV[kv[0][1]], -kv[1], kv[0][0]))
    return ordem


def montar_relatorio(resultados, modo, parcial, limite, codigo_saida):
    docs_head = (c.git(c.DOCS, "rev-parse", "--short", "HEAD") or "").strip() or "n/d"
    cod_head = (c.git(c.CODIGO, "rev-parse", "--short", "HEAD") or "").strip() or "n/d"
    cod_ramo = (c.git(c.CODIGO, "rev-parse", "--abbrev-ref", "HEAD") or "").strip() or "n/d"
    wiki_head = (c.git(c.WIKI, "rev-parse", "--short", "HEAD") or "").strip() or "n/d"
    total = {c.ERRO: 0, c.AVISO: 0, c.INFO: 0}
    for curto, (achados, seg, desc) in resultados.items():
        for sev, n in c.contar(achados).items():
            total[sev] += n
    L = []
    L.append("<!-- GERADO por _rotinas/coerencia.py. NÃO edite à mão: rode `make coerencia` em _rotinas/ (ou `python3 -I _rotinas/coerencia.py`) para regenerar. -->")
    L.append("")
    L.append("# Relatório de coerência (gerado)")
    L.append("")
    L.append("Arquivo gerado pelas [rotinas de coerência](../_rotinas/README.md). Cada linha é um achado de uma regra; a primeira execução vira o relatório de base: o que já divergia antes fica listado aqui, e só as correções triviais e sem ambiguidade são aplicadas, com revisão de uma pessoa.")
    L.append("")
    L.append("| Item | Valor |")
    L.append("|---|---|")
    L.append(f"| Gerado em | {c.agora()} |")
    L.append(f"| Modo | {modo}{' (execução parcial: ' + ', '.join(resultados) + ')' if parcial else ''} |")
    L.append(f"| Código (`projeto-fonte`) | HEAD `{cod_head}` na branch `{cod_ramo}`; commit fixado `{c.COMMIT_CODIGO}` |")
    L.append(f"| Wiki | HEAD `{wiki_head}`; commit fixado `{c.COMMIT_WIKI}` |")
    L.append(f"| Documentação (git) | HEAD `{docs_head}` |")
    L.append(f"| Resultado | **{total[c.ERRO]} erros**, {total[c.AVISO]} avisos, {total[c.INFO]} informações; código de saída {codigo_saida} |")
    L.append("")
    L.append("## Resumo por rotina")
    L.append("")
    L.append("| Rotina | ERRO | AVISO | INFO | Tempo (s) | O que confere |")
    L.append("|---|--:|--:|--:|--:|---|")
    for curto, (achados, seg, desc) in resultados.items():
        ct = c.contar(achados)
        L.append(f"| `{curto}` | {ct[c.ERRO]} | {ct[c.AVISO]} | {ct[c.INFO]} | {seg:.1f} | {c.celula_md(desc)} |")
    L.append(f"| **Total** | **{total[c.ERRO]}** | **{total[c.AVISO]}** | **{total[c.INFO]}** | {sum(r[1] for r in resultados.values()):.1f} | |")
    L.append("")
    L.append(f"Severidades: **ERRO** quebra a coerência (link quebrado, ID sem definição, número ausente) e faz o código de saída ser 1; **AVISO** merece revisão humana (heurística ou divergência antiga); **INFO** é contexto. A tabela de cada rotina mostra os {limite} primeiros achados, ERRO antes de AVISO; para ver todos: `python3 -I _rotinas/checar_<rotina>.py --tudo`.")
    L.append("")
    L.append("## Achados por rotina")
    for i, (curto, (achados, seg, desc)) in enumerate(resultados.items(), 1):
        ct = c.contar(achados)
        L.append("")
        L.append(f"### {i}. `{curto}`: {ct[c.ERRO]} erros, {ct[c.AVISO]} avisos, {ct[c.INFO]} informações")
        L.append("")
        regras = contar_por_regra(achados)
        if regras:
            L.append("Por regra: " + "; ".join(f"`{cod}` ({sev}) {n}" for (cod, sev), n in regras[:12]) + (" ..." if len(regras) > 12 else "") + ".")
            L.append("")
        resumo = [a for a in achados if a.codigo == "RESUMO"]
        if resumo:
            L.append(f"Resumo da rotina: {resumo[0].mensagem}.")
            L.append("")
        relevantes = [a for a in achados if a.codigo != "RESUMO"]
        if relevantes:
            L.append(c.tabela_achados_md(relevantes, limite))
        else:
            L.append("Nenhum achado.")
    L.append("")
    L.append("## Como reproduzir")
    L.append("")
    L.append("```bash")
    L.append("cd inf2790-knowledge-discovery-research")
    L.append("python3 -I _rotinas/coerencia.py            # rápido (padrão)")
    L.append("python3 -I _rotinas/coerencia.py --completo # inclui banco (fatos.yaml) e latexmk")
    L.append("python3 -I _rotinas/coerencia.py --so ids   # uma rotina")
    L.append("```")
    L.append("")
    L.append("## Veja também")
    L.append("")
    L.append("- [Rotinas de coerência: como usar, o que cada uma cobre e como acrescentar uma regra](../_rotinas/README.md)")
    L.append("- [Verificações reproduzíveis](verificacoes.md)")
    L.append("- [Convenções da documentação](../CONVENCOES.md)")
    L.append("")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(prog="coerencia.py", description="Roda as rotinas de coerência da documentação e escreve o relatório.")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--rapido", action="store_true", help="padrão: sem consultas ao banco e sem compilar LaTeX")
    g.add_argument("--completo", action="store_true", help="inclui as consultas de fatos.yaml (docker compose) e o latexmk")
    ap.add_argument("--so", default=None, metavar="ROTINA[,ROTINA]", help="roda só estas rotinas: " + ", ".join(r[0] for r in ROTINAS))
    ap.add_argument("--limite", type=int, default=30, help="achados por rotina no relatório e no console (padrão 30)")
    ap.add_argument("--tudo", action="store_true", help="imprime todos os achados no console")
    ap.add_argument("--dc", default=None, help="atalho do docker compose para o banco (também: variável KDR_DC)")
    ap.add_argument("--escrever", action="store_true", help="com --so, grava o relatório mesmo assim (por padrão uma execução parcial não sobrescreve o relatório completo)")
    ap.add_argument("--sem-relatorio", action="store_true", help="não grava o relatório")
    ap.add_argument("--saida", default=None, help="grava o relatório neste caminho em vez de _progresso/coerencia-relatorio.md")
    ap.add_argument("--listar", action="store_true", help="lista as rotinas e sai")
    args = ap.parse_args()
    if args.listar:
        for curto, modulo, _ in ROTINAS:
            print(f"{curto:<16} {modulo}.py")
        return 0
    escolhidas = resolver(args.so.split(",")) if args.so else [r[0] for r in ROTINAS]
    parcial = args.so is not None
    ctx = c.Contexto(completo=args.completo, dc=args.dc)
    modo = "completo" if args.completo else "rápido"
    resultados = collections.OrderedDict()
    t0 = time.time()
    for curto in escolhidas:
        print(f"[{curto}] ...", flush=True)
        resultados[curto] = rodar(curto, ctx)
        ct = c.contar(resultados[curto][0])
        print(f"[{curto}] {ct[c.ERRO]} erros, {ct[c.AVISO]} avisos, {ct[c.INFO]} informações ({resultados[curto][1]:.1f} s)", flush=True)
    todos = [a for (achados, _, _) in resultados.values() for a in achados]
    total = c.contar(todos)
    codigo = 1 if total[c.ERRO] else 0
    print()
    for curto, (achados, seg, desc) in resultados.items():
        relevantes = [a for a in achados if a.codigo != "RESUMO"]
        erros = [a for a in relevantes if a.severidade == c.ERRO]
        if args.tudo:
            c.imprimir(relevantes, None)
        elif erros:
            print(f"--- {curto}: primeiros ERROS ---")
            c.imprimir(erros, min(args.limite, 10))
    print()
    print(f"{'rotina':<16} {'ERRO':>6} {'AVISO':>6} {'INFO':>6}")
    for curto, (achados, seg, desc) in resultados.items():
        ct = c.contar(achados)
        print(f"{curto:<16} {ct[c.ERRO]:>6} {ct[c.AVISO]:>6} {ct[c.INFO]:>6}")
    print(f"{'TOTAL':<16} {total[c.ERRO]:>6} {total[c.AVISO]:>6} {total[c.INFO]:>6}   ({time.time() - t0:.1f} s, modo {modo})")
    gravar = not args.sem_relatorio and (not parcial or args.escrever or args.saida)
    if gravar:
        caminho = args.saida or c.RELATORIO
        texto = montar_relatorio(resultados, modo, parcial, args.limite, codigo)
        os.makedirs(os.path.dirname(caminho), exist_ok=True)
        tmp = caminho + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            f.write(texto)
        os.replace(tmp, caminho)
        print(f"relatório: {c.rel(caminho)}")
    elif parcial and not args.sem_relatorio:
        print("execução parcial (--so): o relatório completo não foi sobrescrito (use --escrever para gravar)")
    return codigo


if __name__ == "__main__":
    sys.exit(main())
