"""Nomes de veículo e de evento. O autor confirma as equivalências em 05-pesquisa/buscas/veiculos.toml; aqui só se
aplicam as confirmadas e se propõem as outras, num arquivo à parte. Nada é juntado sem confirmação."""
import json
import re
import tomllib
from collections import Counter
from pathlib import Path

from coleta.corpus import plano

EVENTO = re.compile(r"proceedings|conference|symposium|workshop", re.I)
SIGLA = re.compile(r"\(\s*([A-Z][A-Za-z&\-]*[A-Z][A-Za-z&\-]{0,10})(?:\s*['’]?\d{2,4})?\s*\)")
RUIDO = re.compile(r"\b(?:19|20)\d\d\b|\b\d+(?:st|nd|rd|th)\b|\b(?:proceedings|proc|of|the|annual|in)\b|"
                   r"\b(?:first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth)\b|"
                   r"\b(?=[xvi]{2,}\b)x{0,3}(?:ix|iv|v?i{0,3})\b")


def confirmados(caminho: Path) -> dict:
    """{variante comparável: (nome canônico, sigla)}."""
    if not caminho.is_file():
        return {}
    saida = {}
    for v in tomllib.loads(caminho.read_text(encoding="utf-8")).get("veiculo", []):
        for nome in [v["nome"], *v.get("variantes", [])]:
            saida[plano(nome)] = (v["nome"], v.get("sigla", ""))
    return saida


def sigla_de(nome: str) -> str:
    m = SIGLA.search(nome or "")
    return m.group(1) if m else ""


def chave_de(nome: str) -> str:
    """Pelo que dois nomes são candidatos a ser o mesmo evento: a sigla ou, sem ela, o nome sem ano, ordinal e enchimento."""
    sigla = sigla_de(nome)
    if sigla:
        return "sigla:" + sigla.upper()
    limpo = " ".join(RUIDO.sub(" ", plano(nome)).split())
    return "nome:" + limpo if len(limpo) >= 8 else ""


def propostas(nomes: Counter, ja: dict) -> list:
    """nomes = {nome do veículo: obras}. Grupos de duas ou mais grafias ainda não confirmadas."""
    grupos: dict = {}
    for nome, obras in nomes.items():
        if nome and EVENTO.search(nome) and plano(nome) not in ja and chave_de(nome):
            grupos.setdefault(chave_de(nome), []).append((nome, obras))
    saida = []
    for chave, itens in grupos.items():
        if len(itens) < 2:
            continue
        itens.sort(key=lambda x: (-x[1], x[0]))
        sigla = chave.removeprefix("sigla:") if chave.startswith("sigla:") else ""
        saida.append({"nome": sigla or itens[0][0], "sigla": sigla, "variantes": [n for n, _ in itens],
                      "obras": sum(o for _, o in itens)})
    return sorted(saida, key=lambda x: (-x["obras"], x["nome"]))


def em_toml(lista: list) -> str:
    texto = lambda s: json.dumps(s, ensure_ascii=False).replace("\x7f", "\\u007f")
    blocos = ["# Propostas da rotina, ainda não confirmadas. Para confirmar, copie o bloco para",
              "# 05-pesquisa/buscas/veiculos.toml (apague as variantes que não forem o mesmo evento).", ""]
    for v in lista:
        blocos += ["[[veiculo]]", f"nome = {texto(v['nome'])}", f"sigla = {texto(v['sigla'])}", f"# obras: {v['obras']}",
                   "variantes = [", *[f"  {texto(n)}," for n in v["variantes"]], "]", ""]
    return "\n".join(blocos)
