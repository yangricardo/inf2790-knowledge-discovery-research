#!/usr/bin/env python3
"""Pede a um modelo local (Ollama) rótulos em português e inglês e sinônimos para os termos do glossário e dos grupos
de busca. **Só propõe:** nada entra no vocabulário como aprovado. O modelo recebe o termo e a definição (ou o nome do
grupo), nunca as palavras-chave dos estudos. Só biblioteca padrão; roda só na máquina (endereço local, nunca `:cloud`).

Uso, de dentro de inf2790-knowledge-discovery-research/:
  python3 -I _rotinas/propor_sinonimos.py --saida ARQ.jsonl [--rev db5e94e] [--limite N]   # retoma o que falta
"""
import argparse
import json
import re
import subprocess
import sys
import time
import tomllib
import unicodedata
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
GLOSSARIO = "01-visao-geral/glossario.md"
GRUPOS = RAIZ / "05-pesquisa/vocabulario/grupos-de-busca.toml"
OLLAMA = "http://127.0.0.1:11434"
FORMATO = {"type": "object", "properties": {"pt": {"type": "string"}, "en": {"type": "string"},
                                           "sinonimos": {"type": "array", "items": {"type": "string"}, "maxItems": 4}},
           "required": ["pt", "en", "sinonimos"]}
PEDIDO = """Você ajuda a montar um vocabulário bilíngue de pesquisa. Para o termo abaixo, responda só com JSON no formato {{"pt": "...", "en": "...", "sinonimos": ["..."]}}.
- "pt": rótulo do conceito em português do Brasil. "en": rótulo em inglês.
- "sinonimos": até 4 outras formas, em português ou inglês, do MESMO conceito (sinônimos, siglas, grafias). Não inclua termos mais amplos, mais específicos ou apenas relacionados. Se não houver, lista vazia.
- Se o termo for um nome próprio ou um código, repita-o em "pt" e "en".

Termo: {termo}
{contexto}"""


def normal(s: str) -> str:
    """A normalização fixada na hipótese 3 (sem acentos, minúsculas, plural simples cortado)."""
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[`*_\[\]]", "", s)
    s = re.sub(r"[^a-z0-9]+", " ", s).strip()
    return " ".join(t[:-1] if len(t) > 3 and t.endswith("s") else t for t in s.split())


def sem_links(s: str) -> str:
    return re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)


def ler_revisao(caminho: str, rev: str) -> str:
    if not rev:
        return (RAIZ / caminho).read_text(encoding="utf-8")
    r = subprocess.run(["git", "-C", str(RAIZ), "show", f"{rev}:{caminho}"], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr.strip())
    return r.stdout


def do_glossario(texto: str) -> list:
    """[(termo, [variantes], definição)] das tabelas cujo cabeçalho começa por "Termo"."""
    saida, cabecalho = [], None
    for ln in texto.splitlines():
        if not ln.startswith("|"):
            cabecalho = None
            continue
        colunas = [c.strip() for c in ln.strip().strip("|").split("|")]
        if cabecalho is None:
            cabecalho = colunas
            continue
        if set("".join(colunas)) <= set("-: ") or cabecalho[0] != "Termo":
            continue
        bruto = sem_links(colunas[0])
        variantes = [p.strip(" `*") for p in re.split(r"[()/;,]", bruto) if p.strip(" `*")]
        definicao = sem_links(colunas[2]) if len(colunas) > 2 else ""
        saida.append((bruto, variantes, definicao))
    return saida


def termos(rev: str) -> list:
    """Lista única de termos a propor: glossário primeiro; grupo de busca só quando o termo ainda não apareceu."""
    saida, vistos = [], {}
    for bruto, variantes, definicao in do_glossario(ler_revisao(GLOSSARIO, rev)):
        chave = normal(bruto)
        if not chave or chave in vistos:
            continue
        vistos[chave] = {"chave": chave, "termo": bruto.strip(" `*"), "variantes": variantes, "grupo": "projeto",
                         "origem": ["glossário"], "contexto": f"Definição no projeto: {definicao[:600]}"}
        saida.append(vistos[chave])
        for v in variantes:
            vistos.setdefault(normal(v), vistos[chave])
    grupos = tomllib.loads(GRUPOS.read_text(encoding="utf-8"))["grupo"]
    for g in grupos:
        for t in g["termos"]:
            chave = normal(t)
            if chave in vistos:
                item = vistos[chave]
                if "grupos de busca" not in item["origem"]:
                    item["origem"].append("grupos de busca")
                    if item["grupo"] == "projeto":
                        item["grupo"] = g["id"]
                if t not in item["variantes"]:
                    item["variantes"].append(t)
                continue
            vistos[chave] = {"chave": chave, "termo": t, "variantes": [t], "grupo": g["id"], "origem": ["grupos de busca"],
                             "contexto": f"Área: {g['titulo']}"}
            saida.append(vistos[chave])
    return saida


def perguntar(modelo: str, item: dict) -> dict:
    corpo = {"model": modelo, "stream": False, "format": FORMATO,
             "messages": [{"role": "user", "content": PEDIDO.format(termo=item["termo"], contexto=item["contexto"])}],
             "options": {"temperature": 0, "seed": 7, "num_ctx": 4096, "num_predict": 300}}
    req = urllib.request.Request(OLLAMA + "/api/chat", data=json.dumps(corpo).encode("utf-8"), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read())


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--saida", required=True, type=Path)
    ap.add_argument("--modelo", default="gemma3:12b")
    ap.add_argument("--rev", default="", help="revisão do git de onde ler o glossário (vazio: cópia de trabalho)")
    ap.add_argument("--limite", type=int, default=0)
    a = ap.parse_args()
    if a.modelo.endswith(":cloud") or "-cloud" in a.modelo:
        raise SystemExit("só modelo local")
    feitos = set()
    if a.saida.is_file():
        feitos = {json.loads(ln)["chave"] for ln in a.saida.read_text(encoding="utf-8").splitlines() if ln}
    fila = [x for x in termos(a.rev) if x["chave"] not in feitos]
    if a.limite:
        fila = fila[:a.limite]
    print(f"{len(feitos)} já feitos; {len(fila)} a fazer; modelo {a.modelo}", flush=True)
    a.saida.parent.mkdir(parents=True, exist_ok=True)
    inicio = time.time()
    for i, item in enumerate(fila, 1):
        r = perguntar(a.modelo, item)
        conteudo = r.get("message", {}).get("content", "")
        try:
            resposta, erro = json.loads(conteudo), None
        except json.JSONDecodeError:
            resposta, erro = None, conteudo[:300]
        linha = {"chave": item["chave"], "termo": item["termo"], "variantes": item["variantes"], "grupo": item["grupo"],
                 "origem": item["origem"], "modelo": a.modelo, "resposta": resposta, "erro": erro}
        with a.saida.open("a", encoding="utf-8") as f:
            f.write(json.dumps(linha, ensure_ascii=False) + "\n")
        if i % 20 == 0 or i == len(fila):
            print(f"{i}/{len(fila)} em {time.time() - inicio:.0f} s", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
