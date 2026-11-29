#!/usr/bin/env python3
"""Confere a lista de candidatos (fontes, termos e questões) em 05-pesquisa/candidatos.toml. Não decide nem altera.

Ciclo: candidata -> contrastada (com lacunas e fichas) -> aceita ou recusada, por decisão do autor; se o escopo mudar,
o protocolo ganha nova versão. Lê o TOML pelo leitor único (vocabulario.py). Só biblioteca padrão.

Uso, de dentro de inf2790-knowledge-discovery-research/:  python3 -I _rotinas/candidatos.py [ARQUIVO.toml]   (sai com 1 se houver falha)
"""
import datetime
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(RAIZ / "_rotinas"))
import vocabulario  # noqa: E402

ARQUIVO = RAIZ / "05-pesquisa/candidatos.toml"
TIPOS = {"fonte", "termo", "questao"}
ESTADOS = {"candidata", "contrastada", "aceita", "recusada"}
CAMPOS = {"id", "tipo", "titulo", "origem", "endereco", "estado", "registrado_em", "contraste", "decisao", "decidido_em"}
OBRIGATORIOS = ("id", "tipo", "titulo", "origem", "estado", "registrado_em")


def data_valida(s: str) -> bool:
    try:
        return bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", s)) and bool(datetime.date.fromisoformat(s))
    except ValueError:
        return False


def conferir(dados: dict) -> list:
    falhas, vistos = [], set()
    itens = dados.get("candidato", [])
    if not isinstance(itens, list):
        return ["'candidato' precisa ser uma lista de tabelas"]
    for n, c in enumerate(itens, 1):
        onde = f"candidato {n} ({c.get('id', 'sem id')})"
        falhas += [f"{onde}: campo desconhecido: {k}" for k in sorted(set(c) - CAMPOS)]
        falhas += [f"{onde}: falta {k}" for k in OBRIGATORIOS if not str(c.get(k, "")).strip()]
        falhas += [f"{onde}: {k} precisa ser texto" for k, v in c.items() if not isinstance(v, str)]
        ident = str(c.get("id", ""))
        if ident and not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", ident):
            falhas.append(f"{onde}: id só com minúsculas, números e hífens")
        if ident in vistos:
            falhas.append(f"{onde}: id repetido")
        vistos.add(ident)
        if c.get("tipo") not in TIPOS:
            falhas.append(f"{onde}: tipo deve ser um de {sorted(TIPOS)}")
        estado = c.get("estado")
        if estado not in ESTADOS:
            falhas.append(f"{onde}: estado deve ser um de {sorted(ESTADOS)}")
        if c.get("registrado_em") and not data_valida(str(c["registrado_em"])):
            falhas.append(f"{onde}: registrado_em não é uma data AAAA-MM-DD")
        if estado in ("contrastada", "aceita") and not str(c.get("contraste", "")).strip():
            falhas.append(f"{onde}: estado {estado} exige o contraste")
        if estado in ("aceita", "recusada") and not (str(c.get("decisao", "")).strip() and data_valida(str(c.get("decidido_em", "")))):
            falhas.append(f"{onde}: estado {estado} exige a decisão do autor e a data")
        if estado in ("candidata", "contrastada") and str(c.get("decisao", "")).strip():
            falhas.append(f"{onde}: há decisão, mas o estado ainda é {estado}")
    return falhas


def main() -> int:
    arquivo = Path(sys.argv[1]) if len(sys.argv) > 1 else ARQUIVO
    try:
        dados = vocabulario.ler(arquivo)
    except (OSError, vocabulario.Recusado) as e:
        print(f"FALHA  {arquivo.name}: {e}")
        return 1
    falhas = conferir(dados)
    for f in falhas:
        print("FALHA ", f)
    if not falhas:
        itens = dados.get("candidato", [])
        print(f"em dia: {len(itens)} candidato(s); sem decisão: {sum(c['estado'] in ('candidata', 'contrastada') for c in itens)}")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
