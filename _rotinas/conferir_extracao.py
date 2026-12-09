#!/usr/bin/env python3
"""Confere a extração feita por subagentes (`preparar_lotes.py --modo extracao`): cada trecho copiado tem de estar na página dita.

A comparação ignora maiúsculas, pontuação, espaços, marcas de formatação e hifenização, e nada além disso: trecho resumido,
traduzido ou emendado com reticências não passa. Trecho achado só em outra página é corrigido (e contado); trecho não achado sai.

Uso (de dentro de inf2790-knowledge-discovery-research/, sempre com `python3 -I`):
  python3 -I _rotinas/conferir_extracao.py --blocos PASTA/blocos PASTA/saidas/Estudo.json [...]      # lista o que corrigir
  python3 -I _rotinas/conferir_extracao.py --blocos PASTA/blocos --juntar PASTA/extracao.json PASTA/saidas/*.json
      # junta as partes de cada estudo, corrige páginas, retira o que não tem trecho e grava um só arquivo, com a contagem
Nada é gravado no repositório, a não ser que `--juntar` aponte para dentro dele.
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import sys

LISTAS = {"conclusoes": "conclusao", "achados": "achado", "medido": "o_que", "antes_depois": "mudanca", "limites": "limite"}
TIPOS = ("levantamento", "avaliação empírica", "método ou sistema", "guia ou norma", "posição ou ensaio", "tese ou relatório")
ABORDAGENS = ("sem LLM", "com LLM", "compara os dois", "não se aplica")
MARCA = re.compile(r"^\[página (\d+)\]\s*$", re.M)


def achatar(s: str) -> str:
    """Só letras e algarismos, em minúsculas: tolera quebra de linha, hifenização, aspas e marcas do Markdown."""
    s = html.unescape(s)
    s = re.sub(r"</?(sup|sub|br|i|b|em|strong)\b[^>]*>", " ", s)
    s = s.replace("ﬁ", "fi").replace("ﬂ", "fl").replace("ﬀ", "ff")
    return "".join(re.findall(r"[^\W_]+", s.lower()))


def paginas_do_estudo(pasta: str) -> dict:
    """{número da página: texto achatado} a partir dos blocos do estudo."""
    paginas: dict = {}
    for nome in sorted(os.listdir(pasta)):
        if not nome.endswith(".txt"):
            continue
        partes = MARCA.split(open(os.path.join(pasta, nome), encoding="utf-8").read())
        # partes = [antes, n1, texto1, n2, texto2, ...]
        for i in range(1, len(partes) - 1, 2):
            n = int(partes[i])
            paginas[n] = paginas.get(n, "") + achatar(partes[i + 1])
    return paginas


def procurar(trecho: str, pagina, paginas: dict):
    """(situação, página) em que o trecho está: 'ok', 'outra' ou 'nao'."""
    alvo = achatar(trecho)
    if len(alvo) < 20:
        return "curto", pagina
    ordem = sorted(paginas)

    def dupla(n):
        i = ordem.index(n)
        return paginas[n] + (paginas[ordem[i + 1]] if i + 1 < len(ordem) else "")

    if isinstance(pagina, int) and pagina in paginas:
        junto = dupla(pagina)
        pos = junto.find(alvo)
        if 0 <= pos < len(paginas[pagina]):
            return "ok", pagina
    for n in ordem:
        pos = dupla(n).find(alvo)
        if 0 <= pos < len(paginas[n]):
            return "outra", n
    return "nao", pagina


def conferir(dados: dict, paginas: dict):
    """Devolve (dados limpos, lista de problemas, contagem)."""
    problemas, conta = [], {"itens": 0, "ok": 0, "outra": 0, "nao": 0, "curto": 0, "numero": 0}
    if dados.get("tipo") not in TIPOS:
        problemas.append(f"tipo fora da lista: {dados.get('tipo')!r}")
    if dados.get("abordagem") not in ABORDAGENS:
        problemas.append(f"abordagem fora da lista: {dados.get('abordagem')!r}")
    limpo = {k: v for k, v in dados.items() if k not in LISTAS}
    for lista, campo in LISTAS.items():
        limpo[lista] = []
        for k, item in enumerate(dados.get(lista) or [], 1):
            conta["itens"] += 1
            rotulo = f"{lista}[{k}]"
            if not isinstance(item, dict) or not item.get("trecho") or not item.get(campo):
                problemas.append(f"{rotulo}: falta `{campo}` ou `trecho`")
                conta["nao"] += 1
                continue
            if lista == "achados" and item.get("sq") not in (1, 2, 3, 4, 5, 6):
                problemas.append(f"{rotulo}: `sq` tem de ser de 1 a 6")
                conta["nao"] += 1
                continue
            situacao, pagina = procurar(item["trecho"], item.get("pagina"), paginas)
            conta[situacao] += 1
            if situacao in ("nao", "curto"):
                problemas.append(f"{rotulo}: trecho {'curto demais' if situacao == 'curto' else 'não achado'}: {item['trecho'][:90]!r}")
                continue
            if situacao == "outra":
                problemas.append(f"{rotulo}: página errada: está na {pagina}, não na {item.get('pagina')}")
            item = dict(item, pagina=pagina)
            frase = item[campo] if lista != "medido" else f"{item.get('valor', '')}"
            fora = [n for n in re.findall(r"\d+(?:[.,]\d+)?", str(frase))
                    if re.sub(r"\D", "", n) not in re.sub(r"\D", " ", item["trecho"].replace(".", "").replace(",", "")).split()]
            if fora:
                conta["numero"] += 1
                item["numero_fora_do_trecho"] = fora
                problemas.append(f"{rotulo}: número fora do trecho: {', '.join(fora)} (ponha no trecho ou tire da frase)")
            limpo[lista].append(item)
    tratadas = {i["sq"] for i in limpo["achados"]}
    limpo["nao_trata"] = sorted(set(range(1, 7)) - tratadas)
    return limpo, problemas, conta


def stem_do_arquivo(caminho: str) -> str:
    return re.sub(r"(\.parte-\d+)?\.json$", "", os.path.basename(caminho))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("arquivos", nargs="+")
    ap.add_argument("--blocos", required=True, help="pasta com um subdiretório de blocos por estudo")
    ap.add_argument("--juntar", metavar="SAIDA.json", help="grava um arquivo único, limpo, com a contagem")
    a = ap.parse_args()
    juntos: dict = {}
    total: dict = {}
    ruins = 0
    cache: dict = {}
    for caminho in a.arquivos:
        stem = stem_do_arquivo(caminho)
        pasta = os.path.join(a.blocos, stem)
        if not os.path.isdir(pasta):
            print(f"{caminho}: não há blocos para {stem}")
            ruins += 1
            continue
        try:
            dados = json.load(open(caminho, encoding="utf-8"))
        except (OSError, ValueError) as erro:
            print(f"{caminho}: JSON inválido: {erro}")
            ruins += 1
            continue
        if stem not in cache:
            cache[stem] = paginas_do_estudo(pasta)
        limpo, problemas, conta = conferir(dados, cache[stem])
        for k, v in conta.items():
            total[k] = total.get(k, 0) + v
        if not a.juntar:
            print(f"{os.path.basename(caminho)}: {conta['itens']} itens, {conta['ok']} certos, {conta['outra']} em outra página, "
                  f"{conta['nao'] + conta['curto']} sem trecho, {conta['numero']} com número fora")
            for p in problemas:
                print("   " + p)
        if stem not in juntos:
            juntos[stem] = limpo
            juntos[stem]["stem"] = stem
        else:
            for lista in LISTAS:
                juntos[stem][lista] += limpo[lista]
            juntos[stem]["nao_trata"] = sorted(set(range(1, 7)) - {i["sq"] for i in juntos[stem]["achados"]})
    if a.juntar:
        with open(a.juntar, "w", encoding="utf-8") as f:
            json.dump({"estudos": juntos, "contagem": total}, f, ensure_ascii=False, indent=1)
        print(f"{len(juntos)} estudos em {a.juntar}")
    itens = total.get("itens", 0)
    if itens:
        achados = total.get("ok", 0) + total.get("outra", 0)
        print(f"total: {itens} itens, {achados} com trecho achado ({100 * achados / itens:.1f}%), {total.get('outra', 0)} com página corrigida, "
              f"{total.get('numero', 0)} com número fora do trecho; arquivos com falha: {ruins}")
    return 1 if ruins else 0


if __name__ == "__main__":
    sys.exit(main())
