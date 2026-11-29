#!/usr/bin/env python3
"""Cruza o vocabulário com as palavras-chave dos estudos e com os títulos das páginas, e grava o índice que o site lê.

Como um termo casa: uma forma dele (rótulo em português, em inglês ou sinônimo, com mais de 2 caracteres) é igual ao
texto, ou aparece inteira dentro dele, depois da normalização fixada na hipótese 3 (sem acentos, minúsculas, plural
simples cortado). Dois usos, com alcance diferente:

- estudos: o texto é cada palavra-chave do estudo (as do artigo e as inferidas). A precisão ainda não foi julgada;
- páginas: o texto é o título e cada subtítulo (níveis 2 a 4) das páginas que não são fichas de estudo. Não testado.

Cada casamento guarda a forma e o trecho, para a pessoa ver por que casou. O estado do termo (candidato ou aprovado)
vem do vocabulário; termo recusado fica fora. Nada aqui aprova termo. As relações entre termos (`mais_amplo` e
`relacionado`, como no SKOS) são copiadas para o índice e não contam como casamento. Só biblioteca padrão.

Uso, de dentro de inf2790-knowledge-discovery-research/:
  python3 -I _rotinas/indexar_termos.py              # grava 05-pesquisa/vocabulario/indice-termos.json
  python3 -I _rotinas/indexar_termos.py --verificar  # sai com 1 se o arquivo estiver atrasado
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import _comum  # noqa: E402
import vocabulario  # noqa: E402
from propor_sinonimos import normal, sem_links  # noqa: E402

RAIZ = Path(__file__).resolve().parents[1]
VOCABULARIO = RAIZ / "05-pesquisa/vocabulario/vocabulario.toml"
ESTUDOS = RAIZ / "05-pesquisa/referencias-md/indice.json"
SAIDA = RAIZ / "05-pesquisa/vocabulario/indice-termos.json"
# As páginas do site em que o termo é procurado (ver site/escopo.mts); ficam fora as instruções para agentes, as
# páginas da wiki e o relatório gerado.
PASTAS = ("01-visao-geral", "02-projeto-fonte", "03-dados", "04-prototipo", "05-pesquisa", "_progresso", "_rotinas")
FORA = {"AGENTS.md", "CLAUDE.md", "Home.md", "Knowledge-Discovery-Research.md", "_progresso/coerencia-relatorio.md"}
CAMPOS = ("id", "pt", "en", "sinonimos", "glossario", "grupo", "estado")
ESTADOS = ("candidato", "aprovado", "recusado")
RELACOES = ("mais_amplo", "relacionado")


def conferir_relacoes(voc: dict) -> None:
    """Relação com termo que não existe, consigo mesmo ou nos dois campos é erro de edição: avisa em vez de sumir."""
    todos = {t["id"] for t in voc["termo"]}
    pares = {r: {(t["id"], outro) for t in voc["termo"] for outro in t.get(r, [])} for r in RELACOES}
    erros = [f"{a}: {r} com termo que não existe ({b})" for r in RELACOES for a, b in sorted(pares[r]) if b not in todos]
    erros += [f"{a}: {r} consigo mesmo" for r in RELACOES for a, b in sorted(pares[r]) if a == b]
    erros += [f"{a}: {b} é mais_amplo e relacionado ao mesmo tempo" for a, b in sorted(pares["mais_amplo"])
              if (a, b) in pares["relacionado"] or (b, a) in pares["relacionado"]]
    if erros:
        raise vocabulario.Recusado("; ".join(erros[:5]))


def termos_ativos(voc: dict) -> list:
    errados = [f"{t['id']}: {t['estado']!r}" for t in voc["termo"] if t["estado"] not in ESTADOS]
    if errados:  # um "recusad" digitado errado não pode passar por candidato
        raise vocabulario.Recusado("estado deve ser candidato, aprovado ou recusado; " + "; ".join(errados[:5]))
    conferir_relacoes(voc)
    ativos = {t["id"] for t in voc["termo"] if t["estado"] != "recusado"}
    return sorted(({**{c: t[c] for c in CAMPOS}, **{r: [x for x in t.get(r, []) if x in ativos] for r in RELACOES}}
                   for t in voc["termo"] if t["id"] in ativos), key=lambda t: t["id"])


def formas(termos: list) -> list:
    """[(id, forma normalizada)], em ordem fixa: o primeiro casamento de cada termo é sempre o mesmo."""
    saida = []
    for t in termos:
        for forma in sorted({normal(x) for x in (t["pt"], t["en"], *t["sinonimos"])}):
            if len(forma) > 2:
                saida.append((t["id"], forma))
    return saida


def casar(lista_de_formas: list, textos: list) -> list:
    """[{id, forma, trecho}] de cada termo que casa algum texto; um registro por termo, ordenado por id."""
    prontos = [(f" {normal(sem_links(x))} ", x) for x in textos]
    achados: dict = {}
    for ident, forma in lista_de_formas:
        if ident in achados:
            continue
        alvo = f" {forma} "
        for normalizado, original in prontos:
            if alvo in normalizado:
                achados[ident] = {"id": ident, "forma": forma, "trecho": original}
                break
    return [achados[i] for i in sorted(achados)]


def limpar(titulo: str) -> str:
    return " ".join(re.sub(r"[`*]", "", sem_links(titulo)).split())


def titulos(texto: str) -> tuple:
    """(título da página, [título e subtítulos de nível 2 a 4]), fora do front matter e dos blocos de código."""
    fm, _ = _comum.frontmatter(texto)
    principal, subtitulos = (fm or {}).get("titulo", ""), []
    for ln in _comum.linhas_md(texto):
        if ln.fm or ln.codigo:
            continue
        m = re.match(r"^(#{1,4})\s+(.*?)\s*#*\s*$", ln.texto)
        if not m:
            continue
        if len(m.group(1)) == 1:
            principal = principal or limpar(m.group(2))
        else:
            subtitulos.append(limpar(m.group(2)))
    return principal, [x for x in [principal, *subtitulos] if x]


def paginas(fora: set) -> list:
    saida = []
    for p in _comum.listar_md("todos"):
        r = _comum.rel(p)
        if r in FORA or r in fora or ("/" in r and r.split("/", 1)[0] not in PASTAS):
            continue
        saida.append((r, _comum.ler(p)))
    return sorted(saida)


def montar(voc: dict, estudos: dict, docs: list) -> dict:
    termos = termos_ativos(voc)
    lista = formas(termos)
    saida_estudos, saida_docs, por_termo = {}, {}, {}

    def anotar(achados: list, chave: str, campo: str) -> None:
        for a in achados:
            por_termo.setdefault(a["id"], {"estudos": [], "documentos": []})[campo].append(chave)

    for stem, e in sorted(estudos.items()):
        oficiais, inferidas = e["palavras_chave"]["oficiais"], e["palavras_chave"]["inferidas"]
        achados = casar(lista, [*oficiais, *inferidas])
        saida_estudos[stem] = {"titulo": e["titulo"], "nota": e["ficha"] or e["nota_alternativa"],
                               "oficiais": oficiais, "inferidas": inferidas, "vocabulario": achados}
        anotar(achados, stem, "estudos")
    for caminho, texto in docs:
        titulo, textos = titulos(texto)
        achados = casar(lista, textos)
        if achados:
            saida_docs[caminho] = {"titulo": titulo or caminho, "vocabulario": achados}
            anotar(achados, caminho, "documentos")
    return {"esquema": 2, "gerado_por": "_rotinas/indexar_termos.py", "termos": termos, "estudos": saida_estudos,
            "documentos": saida_docs, "por_termo": {i: por_termo[i] for i in sorted(por_termo)}}


def gerar() -> dict:
    estudos = json.loads(ESTUDOS.read_text(encoding="utf-8"))["estudos"]
    notas = {e["ficha"] or e["nota_alternativa"] for e in estudos.values()}
    return montar(vocabulario.ler(VOCABULARIO), estudos, paginas(notas))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--verificar", action="store_true", help="só confere se o índice está em dia")
    a = ap.parse_args()
    try:
        dados = gerar()
    except (OSError, KeyError, ValueError, vocabulario.Recusado) as e:
        print(f"índice de termos não gerado: {type(e).__name__}: {e}", file=sys.stderr)
        return 1
    texto = vocabulario.para_json(dados)
    resumo = (f"{len(dados['termos'])} termos; {len(dados['por_termo'])} com casamento; {len(dados['estudos'])} estudos; "
              f"{len(dados['documentos'])} páginas")
    if a.verificar:
        atual = SAIDA.read_text(encoding="utf-8") if SAIDA.is_file() else ""
        if atual != texto:
            print(f"atrasado: {SAIDA.relative_to(RAIZ)} (rode python3 -I _rotinas/indexar_termos.py)", file=sys.stderr)
            return 1
        print(f"em dia: {resumo}")
        return 0
    SAIDA.write_text(texto, encoding="utf-8")
    print(f"gravado {SAIDA.relative_to(RAIZ)}: {resumo}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
