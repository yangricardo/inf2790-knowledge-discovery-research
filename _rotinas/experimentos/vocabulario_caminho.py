#!/usr/bin/env python3
"""Hipótese 1, teste do caminho inteiro: TOML, leitor em Python (3.12 e 3.13), JSON e esquema em zod.

Gera os casos em `_rotinas/experimentos/vocabulario/casos/` (se faltarem), roda os dois Pythons e o esquema e grava
`05-pesquisa/experimentos/resultados/01-caminho.json`. Os critérios estão na página da hipótese 1.
Precisa das dependências do site instaladas e de um Python 3.12 (opção --python312).

Uso, de dentro de inf2790-knowledge-discovery-research/:  python3 -I _rotinas/experimentos/vocabulario_caminho.py
"""
import argparse
import datetime
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
CASOS = RAIZ / "_rotinas/experimentos/vocabulario/casos"
SAIDA = RAIZ / "05-pesquisa/experimentos/resultados/01-caminho.json"
LEITOR = RAIZ / "_rotinas/vocabulario.py"

CABECA = 'versao = 1\ncriado_em = "2026-11-28"\n\n'


def termo(**troca) -> str:
    campos = {"id": '"rag"', "pt": '"geração aumentada por recuperação"', "en": '"retrieval-augmented generation"',
              "sinonimos": '["RAG"]', "glossario": '"RAG"', "grupo": '"arquiteturas"', "origem": '["ensaio"]',
              "estado": '"candidato"', "peso": "1", "ambiguo": "false"}
    campos.update(troca)
    return "[[termo]]\n" + "".join(f"{k} = {v}\n" for k, v in campos.items() if v is not None) + "\n"


def casos() -> dict:
    """{grupo: {nome: (conteúdo em bytes, campo que a mensagem deve citar)}}"""
    ok = lambda s: (s.encode("utf-8"), "")
    return {
        "aceitos": {
            "completo": ok(CABECA + termo() + termo(id='"curadoria-de-dados"', pt='"curadoria de dados"', en='"data curation"',
                                                      sinonimos="[]", grupo='"projeto"', proposto_por='"ensaio"', nota='"com ação e ç"')),
            "comentarios-e-quebras": ok(CABECA + "# comentário\n" + termo(sinonimos='[\n  "RAG",  # sigla\n  "recuperação",\n]')),
            "tabela-embutida": ok('versao = 1\ncriado_em = "2026-11-28"\ntermo = [{ id = "a", pt = "a", en = "a", sinonimos = [], '
                                  'glossario = "", grupo = "projeto", origem = ["x"], estado = "aprovado", peso = 0, ambiguo = true }]\n'),
        },
        "recusa-leitor": {
            "infinito": ((CABECA + termo(peso="inf")).encode(), "$.termo[0].peso"),
            "menos-infinito": ((CABECA + termo(peso="-inf")).encode(), "$.termo[0].peso"),
            "nan": ((CABECA + termo(peso="nan")).encode(), "$.termo[0].peso"),
            "nan-em-lista": ((CABECA + termo(origem="[[nan]]")).encode(), "$.termo[0].origem[0][0]"),
            "data": ((CABECA.replace('"2026-11-28"', "2026-11-28") + termo()).encode(), "$.criado_em"),
            "hora": ((CABECA + termo(nota="07:30:00")).encode(), "$.termo[0].nota"),
            "data-hora": ((CABECA + termo(nota="2026-11-28T07:30:00Z")).encode(), "$.termo[0].nota"),
            "utf8-invalido": ((CABECA + termo()).encode() + b'x = "\xff"\n', ""),
            "chave-repetida": ((CABECA + "versao = 2\n" + termo()).encode(), ""),
        },
        "recusa-esquema": {
            "id-repetido": ok(CABECA + termo() + termo()),
            "estado-desconhecido": ok(CABECA + termo(estado='"talvez"')),
            "grupo-desconhecido": ok(CABECA + termo(grupo='"outro"')),
            "campo-desconhecido": ok(CABECA + termo(cor='"azul"')),
            "texto-vazio": ok(CABECA + termo(pt='""')),
            "peso-decimal": ok(CABECA + termo(peso="1.5")),
            "origem-vazia": ok(CABECA + termo(origem="[]")),
        },
    }


def gravar_casos() -> None:
    for grupo, itens in casos().items():
        for nome, (conteudo, _) in itens.items():
            p = CASOS / grupo / f"{nome}.toml"
            p.parent.mkdir(parents=True, exist_ok=True)
            if not p.is_file() or p.read_bytes() != conteudo:
                p.write_bytes(conteudo)


def rodar(*cmd, cwd=RAIZ):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)


def zod(arquivo: Path):
    return rodar("node", "scripts/experimentos/caminho-esquema.mts", str(arquivo), cwd=RAIZ / "site")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--python312", default=shutil.which("python3.12") or "/opt/local/bin/python3.12")
    a = ap.parse_args()
    pythons = {"3.13": sys.executable, "3.12": a.python312}
    versoes = {k: rodar(v, "-I", "--version").stdout.strip() for k, v in pythons.items()}
    if not versoes["3.12"].startswith("Python 3.12") or not versoes["3.13"].startswith("Python 3.13"):
        raise SystemExit(f"versões inesperadas: {versoes}")
    gravar_casos()
    esperado = casos()
    linhas = []
    with tempfile.TemporaryDirectory() as tmp:
        for grupo, itens in esperado.items():
            for nome, (_, campo) in itens.items():
                origem = CASOS / grupo / f"{nome}.toml"
                item = {"grupo": grupo, "caso": nome}
                saidas = {}
                for v, py in pythons.items():
                    alvo = Path(tmp) / f"{grupo}-{nome}-{v}.json"
                    r = rodar(py, "-I", str(LEITOR), str(origem), "--json", str(alvo))
                    saidas[v] = alvo.read_bytes() if alvo.is_file() else None
                    item[f"leitor_{v}"] = "aceita" if r.returncode == 0 else "recusa"
                    if campo:
                        item[f"cita_o_campo_{v}"] = campo in r.stderr
                    if r.returncode:
                        item["mensagem"] = r.stderr.strip().split(": ", 2)[-1][:200]
                if saidas["3.12"] is not None and saidas["3.13"] is not None:
                    item["json_igual"] = saidas["3.12"] == saidas["3.13"]
                    z = zod(Path(tmp) / f"{grupo}-{nome}-3.13.json")
                    item["zod"] = "aceita" if z.returncode == 0 else "recusa"
                linhas.append(item)
        cortado = Path(tmp) / "cortado.json"
        cortado.write_text('{"versao": 1, "termo": [', encoding="utf-8")
        z = zod(cortado)
        linhas.append({"grupo": "recusa-esquema", "caso": "json-cortado", "zod": "aceita" if z.returncode == 0 else "recusa"})
    do = lambda g: [x for x in linhas if x["grupo"] == g]
    criterios = {
        "1_aceitos": all(x["leitor_3.12"] == x["leitor_3.13"] == "aceita" and x.get("json_igual") and x["zod"] == "aceita" for x in do("aceitos")),
        "2_recusados_pelo_leitor": all(x["leitor_3.12"] == x["leitor_3.13"] == "recusa" and x.get("cita_o_campo_3.12", True)
                                        and x.get("cita_o_campo_3.13", True) for x in do("recusa-leitor")),
        "3_recusados_pelo_esquema": all(x["zod"] == "recusa" and x.get("leitor_3.12", "aceita") == x.get("leitor_3.13", "aceita") == "aceita"
                                         for x in do("recusa-esquema")),
    }
    resultado = {"hipotese": 1, "teste": "caminho inteiro", "data": datetime.date.today().isoformat(), "versoes": versoes,
                 "criterios": criterios, "casos": linhas}
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    SAIDA.write_text(json.dumps(resultado, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for x in linhas:
        print(f"{x['grupo']:15} {x['caso']:24} 3.12 {x.get('leitor_3.12', '-'):7} 3.13 {x.get('leitor_3.13', '-'):7} zod {x.get('zod', '-')}")
    print(json.dumps({"versoes": versoes, "criterios": criterios}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
