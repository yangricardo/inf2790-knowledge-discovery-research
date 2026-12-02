"""O que a rotina conta sobre os termos de busca nos resultados, para apoiar a sugestão de buscas novas. Compara texto
(título, resumo e palavras-chave guardados): não imita a flexão nem os campos de índice de cada base."""
import re
from collections import Counter

import formulas


def padrao_de(termo: str):
    """O mesmo critério de `formulas.cobre`: o termo inteiro, com curinga e plural simples."""
    corpo = re.escape(formulas.forma(termo)).replace(r"\*", r"[a-z0-9]*")
    return re.compile(rf"(?:^| ){corpo}(?:s|es)?(?:$| )")


def _procura(termo: str):
    """Teste rápido (o trecho fixo está no texto?) seguido da expressão regular."""
    fixo, padrao = formulas.forma(termo).split("*")[0], padrao_de(termo)
    return lambda texto: fixo in texto and padrao.search(texto) is not None


def textos_por_obra(registros: list) -> dict:
    """{obra: texto comparável}. A barra entre os campos impede que um termo comece num campo e termine em outro."""
    partes: dict = {}
    for r in registros:
        vistos = partes.setdefault(r["work_id"], {})
        for campo in ("title", "abstract", "keywords"):
            for pedaco in str(r.get(campo) or "").split(" | "):
                if pedaco.strip():
                    vistos[formulas.forma(pedaco)] = None
    return {obra: " | ".join(vistos) for obra, vistos in partes.items()}


def blocos_de(arvore) -> list:
    """Os blocos de alternativas: cada OR só de termos; um termo solto ligado por AND é um bloco de um."""
    if arvore[0] == "T":
        return [[arvore[1]]]
    operador, filhos = arvore
    if operador == "OR" and all(f[0] == "T" for f in filhos):
        return [[f[1] for f in filhos]]
    return [bloco for filho in filhos for bloco in blocos_de(filho)]


def atende(arvore, achados: set) -> bool:
    """Os termos achados bastam para a fórmula?"""
    if arvore[0] == "T":
        return arvore[1] in achados
    operador, filhos = arvore
    return (all if operador == "AND" else any)(atende(filho, achados) for filho in filhos)


def nos_resultados(textos: dict, obras: list, arvore) -> dict:
    """Para cada termo da fórmula: em quantas das obras que ela trouxe ele aparece e em quantas é o único termo do seu
    bloco que aparece."""
    blocos = blocos_de(arvore)
    procuras = {t: _procura(t) for bloco in blocos for t in bloco}
    com, so, explicadas = Counter(), Counter(), 0
    for obra in obras:
        texto = textos.get(obra, "")
        achados = {t for t, esta_em in procuras.items() if esta_em(texto)}
        explicadas += atende(arvore, achados)
        for i, bloco in enumerate(blocos):
            no_bloco = [t for t in bloco if t in achados]
            com.update((i, t) for t in no_bloco)
            if len(no_bloco) == 1:
                so[(i, no_bloco[0])] += 1
    return {"obras": len(obras), "explicadas": explicadas,
            "linhas": [(t, i + 1, com[(i, t)], so[(i, t)]) for i, bloco in enumerate(blocos) for t in bloco]}


def grupos_no_corpus(textos: dict, formulas_vigentes: list, grupos: list) -> dict:
    """Dos termos dos grupos de busca que nenhuma fórmula tem, quais o corpus já traz assim mesmo."""
    linhas, por_termo = [], []
    for titulo, total, fora in formulas.cobertura(formulas_vigentes, grupos)[0]:
        contagens = []
        for termo in fora:
            esta_em = _procura(termo)
            contagens.append((termo, titulo, sum(esta_em(texto) for texto in textos.values())))
        linhas.append((titulo, total, len(fora), sum(n > 0 for _, _, n in contagens)))
        por_termo += contagens
    return {"linhas": linhas, "termos": sorted(por_termo, key=lambda x: (-x[2], x[0].casefold()))}
