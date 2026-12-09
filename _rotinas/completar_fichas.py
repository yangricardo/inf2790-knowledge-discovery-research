#!/usr/bin/env python3
"""Acrescenta às fichas de leitura a extração por subpergunta, feita sobre o texto extraído de cada estudo.

Os dados vêm de 05-pesquisa/sintese-preliminar-extracao.json. A seção gerada fica entre marcadores, antes de "Veja também",
e é refeita a cada execução; nada do que está fora dos marcadores é tocado.

    python3 -I _rotinas/completar_fichas.py                        # atualiza as fichas
    python3 -I _rotinas/completar_fichas.py --incluir extracao.json  # junta estudos novos ao JSON (à parte) e atualiza
    python3 -I _rotinas/completar_fichas.py --verificar            # sai com 1 se alguma ficha estiver desatualizada
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
PESQ = RAIZ / "05-pesquisa"
DADOS = PESQ / "sintese-preliminar-extracao.json"
FICHAS = PESQ / "fichas-de-leitura"
INICIO = "<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->"
FIM = "<!-- extracao:fim -->"
SUBPERGUNTAS = {1: "Tarefas e automação", 2: "Arquiteturas", 3: "Papel das pessoas", 4: "Qualidade e proveniência", 5: "Avaliação", 6: "Lacunas"}
LIMITE_TRECHO = 220


def estudos(dados: dict) -> dict:
    todos = dict(dados["estudos"])
    for chave in ("acrescimo_nota_interna", "demais_estudos"):
        todos.update(dados.get(chave, {}).get("estudos", {}))
    return todos


def limpo(texto) -> str:
    texto = " ".join(str(texto).split())
    return texto.replace("<", "&lt;").replace("[", "\\[").replace("]", "\\]")


def trecho(item: dict) -> str:
    t = " ".join(str(item.get("trecho", "")).split())
    if len(t) > LIMITE_TRECHO:
        t = t[:LIMITE_TRECHO].rsplit(" ", 1)[0] + " …"
    pagina = f"p. {item['pagina']}" if item.get("pagina") else "página não registrada"
    nota = f" **Nota da conferência:** {limpo(item['nota'])}" if item.get("nota") else ""
    return f" ({pagina}: «{limpo(t)}»){nota}"


def secao(e: dict) -> str:
    linhas = [INICIO, "## Extração por subpergunta", "",
              "Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). "
              "Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.", "",
              f"- Tipo: {e.get('tipo') or 'não informado'}. Abordagem: {e.get('abordagem') or 'não informada'}."]
    if e.get("nao_trata"):
        linhas.append("- Não trata de: " + ", ".join(SUBPERGUNTAS[n].lower() for n in sorted(e["nao_trata"]) if n in SUBPERGUNTAS) + ".")
    if e.get("resumo"):
        linhas += ["", limpo(e["resumo"])]
    if e.get("conclusoes"):
        linhas += ["", "### Conclusões do estudo", ""] + [f"- {limpo(i['conclusao'])}{trecho(i)}" for i in e["conclusoes"]]
    for n, nome in SUBPERGUNTAS.items():
        itens = [i for i in e.get("achados", []) if i.get("sq") == n]
        if itens:
            linhas += ["", f"### Subpergunta {n}: {nome.lower()}", ""] + [f"- {limpo(i['achado'])}{trecho(i)}" for i in itens]
    if e.get("medido"):
        linhas += ["", "### O que foi medido", ""]
        linhas += [f"- {limpo(i['o_que'])}: {limpo(i['valor'])}" + (f" ({limpo(i['escopo'])})" if i.get("escopo") else "") + trecho(i) for i in e["medido"]]
    if e.get("antes_depois"):
        linhas += ["", "### Antes e depois dos LLMs", ""]
        linhas += [f"- {limpo(i.get('afirmacao') or i.get('antes_depois') or i.get('mudanca') or i.get('o_que') or '')}{trecho(i)}" for i in e["antes_depois"]]
    if e.get("limites"):
        linhas += ["", "### Limites", ""] + [f"- {limpo(i['limite'])}{trecho(i)}" for i in e["limites"]]
    linhas += [FIM]
    return "\n".join(linhas)


def com_secao(texto: str, bloco: str) -> str:
    if INICIO in texto:
        return texto[:texto.index(INICIO)] + bloco + texto[texto.index(FIM) + len(FIM):]
    marca = re.search(r"(?m)^## Veja também", texto)
    if marca:
        return texto[:marca.start()] + bloco + "\n\n" + texto[marca.start():]
    return texto.rstrip("\n") + "\n\n" + bloco + "\n"


def incluir(arquivo: Path) -> None:
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(RAIZ / "_rotinas"))
    import gerar_bib

    novos = json.loads(arquivo.read_text(encoding="utf-8"))
    novos = novos.get("estudos", novos)
    dados = json.loads(DADOS.read_text(encoding="utf-8"))
    ja = set(dados["estudos"]) | set(dados.get("acrescimo_nota_interna", {}).get("estudos", {}))
    indice = json.loads((PESQ / "referencias-md/indice.json").read_text(encoding="utf-8"))
    lista = indice["estudos"] if isinstance(indice, dict) else indice
    lista = list(lista.values()) if isinstance(lista, dict) else lista
    anos = {Path(e["ficha"]).stem: e.get("ano") for e in lista if e.get("ficha")}
    anos.update({Path(e["texto_extraido"]).stem: e.get("ano") for e in lista if isinstance(e.get("texto_extraido"), str)})
    bloco = dados.setdefault("demais_estudos", {"aviso": "Demais estudos com texto, extraídos em 08/12/2026 depois da síntese; não entram nela. "
                                                         "Mesmo pedido e mesmo modelo; ainda não lidos pelo grupo.", "gerado": "2026-12-08", "estudos": {}})
    for stem in sorted(novos):
        if stem in ja:
            continue
        bloco["estudos"][stem] = dict(chave=gerar_bib.chave_nova(stem, set()), ano=anos.get(stem), **novos[stem])
    DADOS.write_text(json.dumps(dados, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("estudos à parte no JSON:", len(bloco["estudos"]))


def main() -> int:
    if "--incluir" in sys.argv:
        incluir(Path(sys.argv[sys.argv.index("--incluir") + 1]))
    todos = estudos(json.loads(DADOS.read_text(encoding="utf-8")))
    desatualizadas, sem_dados, feitas = [], [], 0
    for ficha in sorted(FICHAS.glob("*.md")):
        if ficha.stem == "README":
            continue
        e = todos.get(ficha.stem)
        if not e:
            sem_dados.append(ficha.stem)
            continue
        antes = ficha.read_text(encoding="utf-8")
        depois = com_secao(antes, secao(e))
        feitas += 1
        if depois != antes:
            desatualizadas.append(ficha.stem)
            if "--verificar" not in sys.argv:
                ficha.write_text(depois, encoding="utf-8")
    print(f"fichas com extração: {feitas}; {'desatualizadas' if '--verificar' in sys.argv else 'gravadas'}: {len(desatualizadas)}; "
          f"sem texto extraído: {', '.join(sem_dados) or 'nenhuma'}")
    return 1 if "--verificar" in sys.argv and desatualizadas else 0


if __name__ == "__main__":
    sys.exit(main())
