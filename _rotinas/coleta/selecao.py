"""Notas para escolher o que ler por inteiro. Duas medidas separadas, sem somar uma à outra:
palavras-chave (quais conceitos nossos a obra toca, onde, e quanto cada um pesa pela raridade) e semelhança do texto com
os estudos que já anotamos, por eixo da proposta. Os parâmetros são escolhas, não calibração."""
import math
import re
from collections import Counter

import formulas
from coleta.termos import padrao_de

CAMPOS_DE_TEXTO = (("titulo", 3.0), ("palavras", 2.0), ("resumo", 1.0))  # peso de cada campo na nota
K1, B = 1.2, 0.75  # parâmetros usuais da fórmula BM25
# frases em que o próprio resumo diz o que o trabalho faz ou achou
PISTAS = re.compile(r"\b(we (?:propose|present|introduce|develop|design|show|demonstrate|evaluate|investigate|argue)|"
                    r"(?:this|the) (?:paper|study|article|work|research) (?:proposes?|presents?|introduces?|develops?|investigates?|"
                    r"explores?|examines?|describes?|aims?)|our (?:results|findings|approach|experiments)|"
                    r"results (?:show|indicate|suggest|demonstrate)|findings (?:show|indicate|suggest|reveal))\b", re.I)
EIXOS = {"P1": "primeiro eixo", "P2": "segundo eixo", "P3": "terceiro eixo",
         "P4": "quarto eixo", "P5": "quinto eixo", "D": "diferenciais", "B": "linha de base"}
TODOS = "todos os estudos"
INICIO_DO_ESTUDO = 6000  # caracteres do texto extraído: título, resumo e começo da introdução
PARAR = frozenset("the a an of and or to in for on with is are be this that these those we our it its as by from at can has have "
                  "not which such their they also more than into using used use based paper study approach results data model "
                  "models system systems".split())


def frases_de_contribuicao(resumo: str, maximo: int = 2) -> list:
    return [f.strip() for f in re.split(r"(?<=[.!?])\s+", resumo or "") if PISTAS.search(f)][:maximo]


def conceitos(grupos: list, vocabulario: list) -> list:
    """Um item por conceito: os do vocabulário (sem os recusados) e os termos dos grupos de busca que faltarem nele.
    [{"id", "rotulo", "formas", "grupos", "estado", "peso"}]"""
    saida, dono, recusadas = [], {}, set()
    for t in vocabulario:
        formas = {formulas.forma(x) for x in [t.get("en", ""), *t.get("sinonimos", [])]}
        formas = sorted(f for f in formas if len(f.replace("*", "").strip()) >= 3)
        if t.get("estado") == "recusado":
            recusadas.update(formas)
            continue
        novas = [f for f in formas if f not in dono]
        if not novas:
            continue
        item = {"id": t["id"], "rotulo": t.get("en") or t["id"], "formas": novas, "grupos": set(), "estado": t.get("estado", ""),
                "peso": t.get("peso", 1)}
        saida.append(item)
        dono.update({f: item for f in novas})
    for g in grupos:
        for termo in g["termos"]:
            f = formulas.forma(termo)
            if f in recusadas:
                continue
            if f not in dono:
                dono[f] = {"id": f.replace(" ", "-"), "rotulo": termo, "formas": [f], "grupos": set(), "estado": "grupo de busca",
                           "peso": 1}
                saida.append(dono[f])
            dono[f]["grupos"].add(g["id"])
    return saida


def por_palavras(textos: list, lista: list) -> list:
    """textos = [{"titulo", "palavras", "resumo", "frases"}]; devolve, por obra, [{"conceito", "campos", "n", "pontos",
    "na_frase"}]. Pontos: BM25 com peso por campo, multiplicado pelo `peso` do conceito."""
    formas = [{c: formulas.forma((t[c] or "").replace(" | ", " ; ")) for c, _ in CAMPOS_DE_TEXTO} for t in textos]
    frases = [formulas.forma(t["frases"]) for t in textos]
    media = {c: (sum(len(f[c].split()) for f in formas) / len(formas)) or 1 for c, _ in CAMPOS_DE_TEXTO} if formas else {}
    normas = [{c: 1 - B + B * len(f[c].split()) / media[c] for c, _ in CAMPOS_DE_TEXTO} for f in formas]
    achados: list = [[] for _ in textos]
    for conceito in lista:
        padroes = [(f.split("*")[0], padrao_de(f)) for f in conceito["formas"]]
        presentes = []
        for i, f in enumerate(formas):
            frequencia, vezes, campos = 0.0, 0, []
            for campo, peso in CAMPOS_DE_TEXTO:
                texto = f[campo]
                n = sum(len(p.findall(texto)) for fixo, p in padroes if fixo in texto)
                if n:
                    frequencia += peso * n / normas[i][campo]
                    vezes += n
                    campos.append(campo)
            if vezes:
                na_frase = any(fixo in frases[i] and p.search(frases[i]) for fixo, p in padroes)
                presentes.append((i, frequencia, vezes, campos, na_frase))
        idf = math.log((len(textos) - len(presentes) + 0.5) / (len(presentes) + 0.5) + 1)
        for i, frequencia, vezes, campos, na_frase in presentes:
            achados[i].append({"conceito": conceito, "campos": campos, "n": vezes, "na_frase": bool(na_frase),
                               "pontos": conceito["peso"] * idf * frequencia / (K1 + frequencia)})
    for lista_da_obra in achados:
        lista_da_obra.sort(key=lambda a: (-a["pontos"], a["conceito"]["id"]))
    return achados


def eixos_de(contribui_para: list) -> set:
    """Os eixos de um estudo, pelo começo de cada rótulo de `contribui_para` ("P1 …", "D3 …", "B1 …")."""
    saida = set()
    for rotulo in contribui_para or []:
        m = re.match(r"\s*(P[1-5]|D\d|B\d)", str(rotulo))
        if m:
            saida.add(EIXOS[m.group(1) if m.group(1)[0] == "P" else m.group(1)[0]])
    return saida


def palavras_de(texto: str) -> Counter:
    return Counter(w for w in re.findall(r"[a-z][a-z\-]{2,}", (texto or "").lower()) if w not in PARAR)


def vetores(contagens: list, frequencia: Counter, total: int) -> list:
    """TF-IDF normalizado. `frequencia` é a de documentos nas obras; palavra de uma obra só não aproxima ninguém."""
    saida = []
    for d in contagens:
        v = {w: (1 + math.log(c)) * math.log(total / (1 + frequencia[w])) for w, c in d.items() if frequencia[w] >= 2}
        norma = math.sqrt(sum(x * x for x in v.values())) or 1
        saida.append({w: x / norma for w, x in v.items()})
    return saida


def semelhancas(obras: list, estudos: dict, proprio: list) -> list:
    """obras = [texto]; estudos = {estudo: (texto, eixos)}; proprio[i] = estudos que a própria obra i é (ficam de fora).
    Devolve, por obra, {eixo: (maior semelhança, [(estudo, semelhança) dos três mais próximos])}."""
    contagens = [palavras_de(t) for t in obras]
    frequencia = Counter(w for d in contagens for w in d)
    nomes = sorted(estudos)
    indice: dict = {}
    for nome, v in zip(nomes, vetores([palavras_de(estudos[n][0]) for n in nomes], frequencia, len(obras))):
        for w, x in v.items():
            indice.setdefault(w, []).append((nome, x))
    saida = []
    for i, v in enumerate(vetores(contagens, frequencia, len(obras))):
        soma: dict = {}
        for w, x in v.items():
            for nome, y in indice.get(w, ()):
                soma[nome] = soma.get(nome, 0.0) + x * y
        ordenados = sorted(((n, s) for n, s in soma.items() if n not in proprio[i]), key=lambda x: (-x[1], x[0]))
        por_eixo = {}
        for eixo in (*EIXOS.values(), TODOS):
            do_eixo = [(n, s) for n, s in ordenados if eixo == TODOS or eixo in estudos[n][1]][:3]
            por_eixo[eixo] = (do_eixo[0][1] if do_eixo else 0.0, do_eixo)
        saida.append(por_eixo)
    return saida


def faixa(ano: int | None, ano_da_coleta: int, citacoes: int | None, top10: bool) -> str:
    """Faixa de citação. Obra recente sem citação não é rebaixada."""
    if citacoes is None:
        return "sem dado"
    if ano and ano >= ano_da_coleta - 1:
        anos = max(1, ano_da_coleta - ano + 1)
        return "em ascensão" if top10 or citacoes / anos >= 5 else "recente"
    return "consolidada" if top10 or citacoes >= 50 else "sem destaque"
