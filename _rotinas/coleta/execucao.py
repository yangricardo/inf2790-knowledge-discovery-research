"""Cada coleta é uma pasta nova: as respostas como chegaram, os registros normalizados e um manifesto. Nada é
sobrescrito. A linha do registro de buscas é escrita na hora."""
import datetime
import hashlib
import json
import os
import re
import tempfile
from pathlib import Path


class Recusado(Exception):
    pass


def agora() -> datetime.datetime:
    return datetime.datetime.now().astimezone()


def gravar_atomico(caminho: Path, texto: str) -> None:
    descritor, temporario = tempfile.mkstemp(dir=caminho.parent, prefix=".coleta-", suffix=".tmp")
    try:
        with os.fdopen(descritor, "w", encoding="utf-8") as saida:
            saida.write(texto)
        os.replace(temporario, caminho)
    finally:
        if os.path.exists(temporario):
            os.unlink(temporario)


class Execucao:
    def __init__(self, pasta: Path):
        self.pasta = pasta
        manifesto = pasta / "manifesto.json"
        if not manifesto.is_file():
            raise Recusado(f"não há manifesto em {pasta}")
        self.manifesto = json.loads(manifesto.read_text(encoding="utf-8"))

    @classmethod
    def nova(cls, base: Path, fonte: str, formula: str, versao: int, consulta: str, opcoes: dict, quando=None) -> "Execucao":
        quando = quando or agora()
        raiz = f"{quando:%Y%m%d-%H%M%S}-{fonte}-{formula}-v{versao}"
        base.mkdir(parents=True, exist_ok=True)
        pasta, n = base / raiz, 1
        while pasta.exists():
            n += 1
            pasta = base / f"{raiz}-{n}"
        pasta.mkdir()
        manifesto = {"execucao": pasta.name, "fonte": fonte, "formula": formula, "versao": versao, "consulta": consulta,
                     "opcoes": opcoes, "iniciada_em": quando.isoformat(timespec="seconds"), "paginas": [], "total": None,
                     "coletados": 0, "proximo": None, "completa": False}
        gravar_atomico(pasta / "manifesto.json", json.dumps(manifesto, ensure_ascii=False, indent=1) + "\n")
        return cls(pasta)

    def salvar(self) -> None:
        gravar_atomico(self.pasta / "manifesto.json", json.dumps(self.manifesto, ensure_ascii=False, indent=1) + "\n")

    def guardar_pagina(self, dados: bytes, extensao: str, pedido: str) -> str:
        nome = f"pagina-{len(self.manifesto['paginas']) + 1:04d}.{extensao}"
        with (self.pasta / nome).open("xb") as saida:  # nunca sobrescreve uma resposta guardada
            saida.write(dados)
        self.manifesto["paginas"].append({"arquivo": nome, "sha256": hashlib.sha256(dados).hexdigest(), "bytes": len(dados),
                                          "pedido": pedido, "recebida_em": agora().isoformat(timespec="seconds")})
        return nome

    def acrescentar(self, registros: list) -> None:
        with (self.pasta / "registros.jsonl").open("a", encoding="utf-8") as saida:
            for r in registros:
                saida.write(json.dumps(r, ensure_ascii=False) + "\n")
        self.manifesto["coletados"] += len(registros)

    def registros(self) -> list:
        caminho = self.pasta / "registros.jsonl"
        if not caminho.is_file():
            return []
        return [json.loads(ln) for ln in caminho.read_text(encoding="utf-8").splitlines() if ln.strip()]


def celula(texto: str) -> str:
    return " ".join(str(texto).split()).replace("|", "\\|")


def registrar_busca(registro: Path, executadas: Path, execucao: Execucao, filtros: str, quem: str, pasta_bruta: str) -> int:
    """Acrescenta uma linha à tabela "Buscas" e guarda a consulta exata em um arquivo. Devolve o número da linha."""
    texto = registro.read_text(encoding="utf-8")
    secao = re.search(r"(?ms)^## Buscas\n.*?(?=^## |\Z)", texto)
    if not secao:
        raise Recusado(f"{registro.name} não tem a seção Buscas")
    linhas = list(re.finditer(r"(?m)^\|.*\|[ \t]*$", secao.group(0)))
    if len(linhas) < 2:
        raise Recusado(f"{registro.name} não tem a tabela de buscas")
    numeros = [int(m.group(1)) for m in re.finditer(r"(?m)^\|\s*(\d+)\s*\|", secao.group(0))]
    n = max(numeros, default=0) + 1
    m = execucao.manifesto
    executadas.mkdir(parents=True, exist_ok=True)
    arquivo = executadas / f"{m['execucao']}.txt"
    arquivo.write_text(m["consulta"] + "\n", encoding="utf-8")
    if m["total"] is None:  # um arquivo importado sem o total do site vale pelo que foi lido
        devolvidos = str(m["coletados"]) if m["completa"] else f"não reportado (coletados {m['coletados']})"
    else:
        devolvidos = str(m["total"]) if m["completa"] else f"{m['total']} (coletados {m['coletados']})"
    nova = "| " + " | ".join(celula(x) for x in (
        n, m["iniciada_em"][:10], m["fonte"], f"fórmula `{m['formula']}` v{m['versao']}: [consulta]({executadas.name}/{arquivo.name})",
        filtros or "os da fórmula", devolvidos, f"`{pasta_bruta}`", quem, "coletar.py", "exploratória")) + " |"
    fim = secao.start() + linhas[-1].end()
    gravar_atomico(registro, texto[:fim] + "\n" + nova + texto[fim:])
    return n
