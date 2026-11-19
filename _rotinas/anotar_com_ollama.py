#!/usr/bin/env python3
"""Primeira passada local (Ollama) da skill `anotar-estudo`: palavras-chave inferidas, contribuição para a pesquisa e rótulos `contribui_para`,
para um ou mais estudos, sem gastar token de API e sem tirar o texto da máquina. Opcionalmente (`--fase completa` ou `lacunas`) também a relação
com as lacunas `LAC-nn` e oportunidades de `avaliar-lacuna-e-oportunidade`, **mas a calibração mostrou que o modelo local não acerta a
evidência das lacunas** (nenhuma das 22 relações propostas passou limpa), então essa parte fica com o Haiku e a revisão. Calibração, protocolo e
limites: seção 8 de `05-pesquisa/fluxo-de-estudos.md`.

Padrões medidos em um Apple M4 de 24 GB (5 estudos do piloto): `gemma3:12b`, fase `anotar`, material curto: cerca de 73 s por estudo (1 h 48 min
para 90); `qwen3:14b` nas mesmas condições: 81 s. A leitura da entrada pesa mais que a geração, então o que acelera é ler menos.

O modelo local escreve **rascunhos**. Nada entra no índice sozinho: o script grava arquivos fora do repositório e, depois da revisão, as
anotações entram pelos comandos já existentes (`indexar_estudos.py --anotar` e `--avaliar`, sempre primeiro com `--simular`).

Por que o rascunho serve para revisar (e não para aceitar às cegas): modelo pequeno inventa número, página e citação. Por isso **o modelo não
escreve a evidência: ele copia um trecho do estudo, e o script localiza o trecho no texto extraído** (tolera palavra trocada e PDF antigo com
sílaba quebrada), calcula a página e monta `p. N: «trecho»`; relação sem trecho localizável é descartada (`REJEITADO`). Os rótulos `contribui_para`
saem de uma lista fechada de códigos (P1 a P5, D1 a D5, B1), expandida com o nome do documento 09, e o código citado no papel do estudo no
`INDEX.md` sempre entra. Cada número da contribuição precisa existir no estudo ou na ficha; cada palavra-chave precisa ter apoio no texto, não
pode repetir as declaradas pelo artigo nem ser uma medida; a contribuição é cortada em frase inteira abaixo de 600 caracteres.

Grupos (protocolo híbrido, modelo local na primeira passada e revisão depois): `revisar` (algum alerta REVISAR: número sem apoio, `contrapoe`,
`parcial`, oportunidade `dentro` do escopo, rascunho pobre ou falha), `auditoria` (alerta CONFERIR ou REJEITADO, mais `--auditoria` % dos demais,
sorteados de forma fixa pelo nome do estudo, para medir a taxa de erro do modelo) e `direto`. Entram com `anotado_por: ollama:MODELO` e
`revisao_humana: false`. `--separar` divide os rascunhos por grupo.

Saídas (prefixo `--saida`, fora do repositório; regravadas a cada estudo, então um lote interrompido não perde nada e `--retomar` continua):
`PREFIXO-anotar.json`, `PREFIXO-avaliar.json`, `PREFIXO-relatorio.json` (resposta crua, rascunho, alertas, grupo, tempos), `PREFIXO-tabela.md`
(uma linha por estudo) e `PREFIXO-revisao.md` (o que conferir, com o trecho de cada evidência e a página). `--reprocessar` refaz rascunhos,
alertas e grupos da resposta crua já gravada, sem chamar o modelo (para ajustar as checagens).

Entrada do modelo: sistema, contexto fixo (pilares, diferenciais, linha de base; com as lacunas só fora da fase `anotar`), material do estudo
(cabeçalho, trechos da ficha e do texto extraído: início, conclusão, limitações, trabalhos futuros) e a tarefa. O `qwen3` guarda o prefixo fixo
em cache entre estudos; o `gemma3` (atenção de janela deslizante) não, mas reaproveita o cache quando a segunda chamada é sobre o mesmo estudo
(`--duas-chamadas`: não melhorou a qualidade nem o tempo total na calibração).

Uso (de dentro de inf2790-knowledge-discovery-research/, sempre com `python3 -I`):
  python3 -I _rotinas/anotar_com_ollama.py --estimar --so STEM                      # entrada e tempo estimados, sem chamar o modelo
  python3 -I _rotinas/anotar_com_ollama.py --so STEM --saida /pasta/fora/do/repo/teste
  python3 -I _rotinas/anotar_com_ollama.py --pendentes --limite 10 --saida /pasta/fora/do/repo/lote1 [--retomar]
  python3 -I _rotinas/anotar_com_ollama.py --todos --limite 6 --saida /pasta/fora/do/repo/conferencia   # conferir o que já está gravado
  python3 -I _rotinas/anotar_com_ollama.py --comparar A-relatorio.json B-relatorio.json --referencia ANOTACOES.json --gabarito LACUNAS.json
  python3 -I _rotinas/anotar_com_ollama.py --separar lote1-relatorio.json --saida /pasta/fora/do/repo/lote1

`--referencia` é uma lista `[{stem, palavras_chave_inferidas, contribuicao, contribui_para}]` (por exemplo, o piloto feito pelo Claude);
`--gabarito` é `{stem: {"LAC-05": "reforca"}}` (relações esperadas; estudo com `{}` não deve ter nenhuma).

Requer o Ollama em http://localhost:11434 e o modelo baixado (`ollama pull NOME`; baixar modelo é decisão do autor). Só stdlib.
"""
from __future__ import annotations

import argparse
import bisect
import hashlib
import json
import os
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.request
from typing import Dict, List, Optional, Tuple

sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import indexar_estudos as ix  # noqa: E402

OLLAMA = os.environ.get("OLLAMA_HOST_URL", "http://localhost:11434")
DOC09 = os.path.join(ix.PESQ, "publicacoes", "09-contribuicoes.md")
STOP = set("de da do das dos a o as os e em um uma para por com sem que na no nas nos ao à the of and in on for to with an by is are from".split())
GENERICAS = {"metodo", "metodos", "sistema", "sistemas", "dados", "dado", "modelo", "modelos", "artigo", "estudo", "abordagem", "resultados",
             "analise", "avaliacao", "pesquisa", "tecnica", "tecnicas", "experimentos", "framework", "ferramenta", "trabalho"}
CODIGOS = ["P1", "P2", "P3", "P4", "P5", "D1", "D2", "D3", "D4", "D5", "B1"]
RELACOES_MODELO = ["reforca", "parcial", "contrapoe"]  # a relação "neutra" não é pedida ao modelo: lista vazia já quer dizer "não toca"
LIMITE_CONTRIBUICAO = 600  # o indexar_estudos.py recusa acima disso
# tokens por segundo medidos nesta máquina (Apple M4, 24 GB): (leitura da entrada, geração). Só servem para a estimativa inicial.
VELOCIDADES = {"qwen3:14b": (65.0, 6.4), "gemma3:12b": (85.0, 8.0)}
VELOCIDADE_PADRAO = (60.0, 6.0)
CARACTERES_POR_TOKEN = 3.0
SEM_THINK: set = set()  # modelos que recusaram o parâmetro `think` (a recusa é lembrada para não repetir a requisição)

SISTEMA = """Você anota estudos para uma pesquisa em português do Brasil. Responda SOMENTE com o JSON do esquema.
Regras de fundo:
- Use apenas o que está no material do estudo. Não invente número, página, resultado, comparação nem citação. Se não achou, escreva menos.
- Escreva em português; deixe em inglês só nomes técnicos (knowledge graph, benchmark, P@5).
- O material tem a FICHA (leitura já feita pelo autor) e o TEXTO EXTRAÍDO do estudo. Números só valem se aparecem num dos dois, copiados como estão."""

TAREFA_ANOTAR = """TAREFA: anotação do estudo
- palavras_chave_inferidas: 5 a 10 termos específicos (até 4 palavras) que o texto sustenta e que o autor usaria para achar o estudo de novo: nome da técnica, do benchmark, da métrica, do conjunto de dados ou da propriedade avaliada (por exemplo: "validação de esquema", "taxonomia de erros", "juiz LLM calibrado", "F1 de triplas"). Evite termos amplos ("SQL", "RAG", "registros", "consultas", "transparência", "método", "sistema", "dados", "modelo"). Não repita as palavras-chave que o artigo já declara.
- contribuicao: 2 a 3 frases, no máximo 450 caracteres, começando direto pelo conteúdo (sem "O estudo"). Primeiro o que o estudo dá à pesquisa, em uso concreto (linha de base, fundamento, método de avaliação, contexto, contraexemplo). Depois, com "Não dá", o que ele NÃO dá, dizendo o escopo do que foi medido (idioma, domínio, tipo de dado, quem avaliou, quantas consultas). Só números do material.
- contribui_para: 1 a 3 códigos do CONTEXTO a que o estudo serve de verdade (P1 a P5, D1 a D5, B1), pelo que ele dá e não pelo que o tema lembra; prefira um ou dois."""

TAREFA_LACUNAS = """TAREFA: lacunas e oportunidades
- lacunas: liste SOMENTE as lacunas LAC-nn do CONTEXTO que o estudo toca com resultado próprio. A lista vazia é a resposta comum: a maioria dos estudos não toca nenhuma. Se o cabeçalho diz que o estudo é âncora de uma lacuna, comece por ela: ela descreve uma fraqueza dele, então a relação costuma ser "reforca", e o trecho é onde o estudo mostra essa fraqueza. relacao: "reforca" (o estudo repete a fraqueza descrita na lacuna), "parcial" (o estudo mostra que a fraqueza vale só em parte) ou "contrapoe" (o estudo mostra, com resultado seu, que a fraqueza deixa de valer). Compare o ESCOPO: resultado em outro idioma, domínio ou tipo de dado não desfaz a lacuna. Na dúvida, omita.
  Para cada lacuna listada, "trecho" é uma frase do TEXTO EXTRAÍDO do estudo (não da ficha), copiada palavra por palavra, de até 30 palavras, que mostra a relação; "nota" explica em uma frase, com palavras suas, o que o estudo mostra (não repita o texto da lacuna).
- oportunidades: de 0 a 2 oportunidades de estudo que o texto sugere (trabalho futuro, limitação admitida pelos autores, método aplicável ao dado de registros). "trecho" copiado palavra por palavra do TEXTO EXTRAÍDO (até 30 palavras). escopo "dentro" só se liga a um pilar, diferencial ou linha de base (liga_a = código); caso contrário "fora", com "gatilho" (o que a traria para dentro). Se a oportunidade já está registrada no CONTEXTO, use exatamente o mesmo título. Se o texto não sugere nenhuma, lista vazia."""

# ----------------------------------------------------------------------------------------------------------------------
# contexto da pesquisa
# ----------------------------------------------------------------------------------------------------------------------
def _corta(s: str, n: int) -> str:
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0].rstrip(",;( ") + "…"

def _limpa(s: str) -> str:
    return " ".join(re.sub(r"[*_`]+", "", s).split())

def contexto_da_pesquisa(registro: bool = True, max_oportunidades: int = 60, com_lacunas: bool = True) -> Tuple[str, Dict[str, str], Dict[str, dict]]:
    """(pacote de contexto em texto, rótulo de cada código P/D/B, lacunas). Gerado do documento 09 e de `lacunas.json`. `registro` inclui os títulos das
    oportunidades já registradas (para o modelo não duplicar); a lista cresce a cada lote aplicado, então entram só as `max_oportunidades` mais recentes.
    Sem `com_lacunas` (fase `anotar`) o pacote fica com pilares, diferenciais e linha de base: cerca de metade dos tokens, que o gemma3 lê de novo a cada estudo."""
    t = open(DOC09, encoding="utf-8").read() if os.path.exists(DOC09) else ""
    pilares = dict(re.findall(r"\*\*(P\d)\. ([^*]+)\*\*", t))
    difs = {c: _limpa(d) for c, d in re.findall(r"\|\s*\*\*(D\d)\*\*\s*\|\s*([^|]+?)\s*\|", t)}
    lac_json = ix._json(ix.LACUNAS, {})
    lac = lac_json.get("lacunas", {})
    rotulos = {c: f"{c}. {_limpa(n)}" for c, n in pilares.items()}
    for c, d in difs.items():
        rotulos[c] = f"{c} {re.split(r'[,(;]', d)[0].strip()}"
    rotulos["B1"] = "B1 linha de base"
    L = ["CONTEXTO DA PESQUISA (Knowledge Discovery Research).", "Pilares:"]
    L += [f"- {c}. {_limpa(n)}" for c, n in pilares.items()]
    L += ["Diferenciais:"] + [f"- {c}: {_corta(d, 230 if com_lacunas else 150)}" for c, d in difs.items()]
    L += ["Linha de base opcional fora do semestre: B1 = linha de base."]
    if com_lacunas:
        L += ["Lacunas já identificadas (fraquezas das referências-âncora):"] + [f"- {i} ({v.get('diferencial', '')}/{v.get('pilar', '')}): {v['fraqueza']}" for i, v in lac.items()]
    ops = list(lac_json.get("oportunidades", {}).items())[-max_oportunidades:]
    if registro and ops and com_lacunas:
        L += ["Oportunidades já registradas (não duplicar):"] + [f"- {i}: {o['titulo'][:90]} ({o['escopo']})" for i, o in ops]
    return "\n".join(L), rotulos, lac

# ----------------------------------------------------------------------------------------------------------------------
# material do estudo
# ----------------------------------------------------------------------------------------------------------------------
def _sem_cabecalho_yaml(texto: str) -> str:
    return re.sub(r"\A---\n.*?\n---\n", "", texto, count=1, flags=re.S)

def tabela_em_texto(m: "re.Match[str]") -> str:
    linhas = []
    for tr in re.findall(r"<tr>(.*?)</tr>", m.group(0), flags=re.S):
        linhas.append(" | ".join(" ".join(re.sub(r"<[^>]+>", " ", td).split()) for td in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", tr, flags=re.S)))
    return "\n".join(linhas)

def limpar_md(texto: str, com_tabelas: bool = False) -> str:
    """Texto do estudo sem cabeçalho, imagens e (salvo `com_tabelas`) tabelas; a marca de página fica como `[p. N]` (início da página N)."""
    texto = _sem_cabecalho_yaml(texto)
    texto = re.sub(r"<table>.*?</table>", tabela_em_texto if com_tabelas else "[tabela omitida]", texto, flags=re.S)
    texto = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", texto)
    texto = re.sub(r"\*\[página (\d+) do PDF\]\([^)]*\)\*", r"[p. \1]", texto)
    texto = re.sub(r"(?m)^(?:\[tabela omitida\]|## \[e-mail omitido\]|>.*Texto extraído automaticamente.*)\s*$", "", texto)
    return re.sub(r"\n{3,}", "\n\n", texto).strip()

def secoes_da_ficha(stem: str, limite: int) -> str:
    caminho = os.path.join(ix.FICHAS, stem + ".md")
    if not os.path.exists(caminho):
        alt = ix.NOTAS_ALTERNATIVAS.get(stem)
        caminho = os.path.join(ix.c.DOCS, alt) if alt else ""
    if not caminho or not os.path.exists(caminho):
        return ""
    texto = open(caminho, encoding="utf-8").read()
    texto = re.sub(r"<!-- estudo:inicio.*?<!-- estudo:fim -->", "", texto, flags=re.S)
    partes = re.split(r"(?m)^## ", texto)
    uteis = [p for p in partes[1:] if re.match(r"\d+\.\s*(O que o projeto usa|O que não podemos afirmar|Limites declarados|O que foi avaliado)", p)]
    return ("## " + "\n## ".join(uteis))[:limite] if uteis else texto[:limite * 2 // 3]

TITULOS_FINAIS = [  # prioridade de cada tipo de seção e quanto dela entra
    (r"limita\w*|threats? to validity|amea\w+ [àa] validade", 2200),
    (r"future work|trabalhos? futuros?|pesquisas? futuras?", 1500),
    (r"conclus\w*|considera\w+ finais", 3000),
    (r"discuss\w*", 2200),
]

def trechos_do_texto(stem: str, ini: int, fim: int) -> str:
    """Início do estudo (título, resumo, introdução) e as seções finais (conclusão, limitações, trabalhos futuros), até `fim` caracteres."""
    caminho = os.path.join(ix.MDS, stem + ".md")
    if not os.path.exists(caminho):
        return ""
    texto = limpar_md(open(caminho, encoding="utf-8").read())
    inicio = texto[:ini]
    cabecas = [(m.start(), m.group(0)) for m in re.finditer(r"(?im)^#{1,4}\s*(?:\d+(?:\.\d+)*\.?\s*|[A-Z]\.\s*)?[^\n]*$", texto)]
    achados: List[str] = []
    usado = 0
    for rx, tam in TITULOS_FINAIS:
        for pos, linha in cabecas:
            if pos > len(inicio) and re.search(rf"(?i)^#+\s*(?:\d+(?:\.\d+)*\.?\s*|[A-Z]\.\s*)?(?:{rx})\b", linha):
                pedaco = texto[pos:pos + min(tam, max(fim - usado, 0))]
                if pedaco and not any(pedaco[:80] in a for a in achados):
                    achados.append(pedaco)
                    usado += len(pedaco)
                break
    if not achados and len(texto) > len(inicio):
        achados.append(texto[-min(fim, 3000):])
    return inicio + ("\n\n[...]\n\n" + "\n\n[...]\n\n".join(achados) if achados else "")

def material(stem: str, e: dict, args) -> Tuple[str, bool]:
    pk = e["palavras_chave"]
    cab = (f"ESTUDO: {stem}\nTítulo: {e['titulo']}\nAutores: {e['autores']}\nAno: {e['ano']}\nPalavras-chave declaradas pelo artigo: {'; '.join(pk['oficiais']) or '(nenhuma)'}\n"
           f"Papel no projeto: {e['papel'][:300]}\nÂncora das lacunas: {', '.join(e['ancora_de']) or '(nenhuma)'}")
    ficha = secoes_da_ficha(stem, args.ficha_max)
    corpo = cab + ("\n\nFICHA DE LEITURA (trechos):\n" + ficha if ficha else "\n\n(sem ficha de leitura)")
    corpo += "\n\nTEXTO EXTRAÍDO DO ESTUDO (trechos; [p. N] marca o início da página N):\n" + trechos_do_texto(stem, args.texto_ini, args.texto_fim)
    return corpo, bool(ficha)

# ----------------------------------------------------------------------------------------------------------------------
# esquemas e chamada ao Ollama
# ----------------------------------------------------------------------------------------------------------------------
def montar_esquema(fase: str, lac_ids: List[str]) -> dict:
    props: Dict[str, dict] = {}
    obrig: List[str] = []
    if fase in ("completa", "anotar"):
        props["palavras_chave_inferidas"] = {"type": "array", "items": {"type": "string"}, "minItems": 5, "maxItems": 10}
        props["contribuicao"] = {"type": "string"}
        props["contribui_para"] = {"type": "array", "items": {"type": "string", "enum": CODIGOS}, "minItems": 1, "maxItems": 4}
        obrig += ["palavras_chave_inferidas", "contribuicao", "contribui_para"]
    if fase in ("completa", "lacunas"):
        props["lacunas"] = {"type": "array", "maxItems": 4, "items": {"type": "object", "properties": {
            "id": {"type": "string", "enum": lac_ids}, "relacao": {"type": "string", "enum": RELACOES_MODELO},
            "trecho": {"type": "string"}, "nota": {"type": "string"}}, "required": ["id", "relacao", "trecho", "nota"]}}
        props["oportunidades"] = {"type": "array", "maxItems": 2, "items": {"type": "object", "properties": {
            "titulo": {"type": "string"}, "descricao": {"type": "string"}, "escopo": {"type": "string", "enum": ["dentro", "fora"]},
            "liga_a": {"type": "string", "enum": [""] + CODIGOS}, "gatilho": {"type": "string"}, "trecho": {"type": "string"}},
            "required": ["titulo", "descricao", "escopo", "liga_a", "gatilho", "trecho"]}}
        obrig += ["lacunas", "oportunidades"]
    return {"type": "object", "properties": props, "required": obrig}

def _post(corpo: dict, timeout: int) -> dict:
    req = urllib.request.Request(OLLAMA + "/api/chat", data=json.dumps(corpo).encode("utf-8"), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))

def chamar(modelo: str, usuario: str, esquema: dict, args, tentativa: int = 0) -> Tuple[dict, dict]:
    """Uma chamada com saída estruturada. Tenta de novo (até `--tentativas`) se o JSON vier inválido ou cortado, com mais espaço e um pouco mais de
    temperatura; modelo sem modo de raciocínio recusa `think` (a recusa é lembrada)."""
    corpo = {"model": modelo, "stream": False, "format": esquema, "keep_alive": "30m",
             "options": {"temperature": args.temperatura + 0.2 * tentativa, "num_ctx": args.num_ctx, "num_predict": args.num_predict * (1 + tentativa), "seed": 7 + tentativa},
             "messages": [{"role": "system", "content": SISTEMA}, {"role": "user", "content": usuario}]}
    if modelo not in SEM_THINK:
        corpo["think"] = False
    try:
        resp = _post(corpo, args.timeout)
    except urllib.error.HTTPError as erro:
        if erro.code != 400 or modelo in SEM_THINK:
            raise
        SEM_THINK.add(modelo)
        corpo.pop("think", None)
        resp = _post(corpo, args.timeout)
    conteudo = re.sub(r"<think>.*?</think>", "", resp.get("message", {}).get("content", ""), flags=re.S).strip()
    meta = {"prompt_tokens": resp.get("prompt_eval_count"), "gerados": resp.get("eval_count"), "tentativas": tentativa + 1, "fim": resp.get("done_reason"),
            "seg_total": round(resp.get("total_duration", 0) / 1e9, 1), "seg_prompt": round(resp.get("prompt_eval_duration", 0) / 1e9, 1),
            "seg_geracao": round(resp.get("eval_duration", 0) / 1e9, 1), "seg_carga": round(resp.get("load_duration", 0) / 1e9, 1)}
    meta["tok_por_s"] = round(meta["gerados"] / meta["seg_geracao"], 1) if meta["gerados"] and meta["seg_geracao"] else None
    try:
        obj = json.loads(conteudo)
        if meta["fim"] == "length":
            raise ValueError("resposta cortada pelo limite de tokens")
    except ValueError as erro:
        if tentativa + 1 >= args.tentativas:
            raise RuntimeError(f"JSON inválido depois de {tentativa + 1} tentativa(s): {erro}") from erro
        obj, meta2 = chamar(modelo, usuario, esquema, args, tentativa + 1)
        for k in ("seg_total", "seg_prompt", "seg_geracao"):
            meta2[k] = round(meta2[k] + meta[k], 1)
        meta2["gerados"] = (meta2.get("gerados") or 0) + (meta.get("gerados") or 0)
        return obj, meta2
    return obj, meta

def somar_meta(a: dict, b: dict) -> dict:
    m = dict(a)
    for k in ("seg_total", "seg_prompt", "seg_geracao", "seg_carga"):
        m[k] = round(a.get(k, 0) + b.get(k, 0), 1)
    m["gerados"] = (a.get("gerados") or 0) + (b.get("gerados") or 0)
    m["prompt_tokens"] = (a.get("prompt_tokens") or 0) + (b.get("prompt_tokens") or 0)
    m["tok_por_s"] = round(m["gerados"] / m["seg_geracao"], 1) if m["gerados"] and m["seg_geracao"] else None
    m["tentativas"] = a.get("tentativas", 1) + b.get("tentativas", 1) - 1
    m["chamadas"] = a.get("chamadas", 1) + b.get("chamadas", 1)
    return m

# ----------------------------------------------------------------------------------------------------------------------
# ancoragem: localizar o trecho e conferir números e palavras-chave no texto do estudo
# ----------------------------------------------------------------------------------------------------------------------
def norm(s: str) -> str:
    return re.sub(r"[̀-ͯ]", "", unicodedata.normalize("NFD", s.lower()))

def comprimir(s: str) -> str:
    """Só letras e dígitos, sem acento nem espaço: casa o trecho do modelo com texto extraído de PDF antigo (sílaba quebrada, acento solto, hifenização)."""
    return re.sub(r"[^0-9a-z]", "", norm(s))

class Estudo:
    """Texto completo do estudo (com tabelas em linhas) e da ficha, normalizado para conferir o que o modelo escreveu."""

    def __init__(self, stem: str, ficha: str):
        caminho = os.path.join(ix.MDS, stem + ".md")
        texto = limpar_md(open(caminho, encoding="utf-8").read(), com_tabelas=True) if os.path.exists(caminho) else ""
        self.n_paginas = max([int(p) for p in re.findall(r"\[p\. (\d+)\]", texto)] or [0])
        self.comprimido = ""
        self.inicios: List[int] = [0]  # posição, no texto comprimido, onde começa cada página
        self.numeros_das_paginas: List[int] = [1]
        for pedaco in re.split(r"(\[p\. \d+\])", texto):
            m = re.fullmatch(r"\[p\. (\d+)\]", pedaco)
            if m:
                self.inicios.append(len(self.comprimido))
                self.numeros_das_paginas.append(int(m.group(1)))
            else:
                self.comprimido += comprimir(pedaco)
        base = norm(texto + "\n" + ficha)
        self.base = re.sub(r"(?<=\d),(?=\d)", ".", base)
        self.base_sem_sep = re.sub(r"(?<=\d)[.,](?=\d)", "", base)
        self.vocabulario = set(re.findall(r"\w+", base))
        self.base_comprimida = self.comprimido + comprimir(ficha)

    def pagina_em(self, pos: int) -> int:
        return self.numeros_das_paginas[max(bisect.bisect_right(self.inicios, pos) - 1, 0)]

    def localizar(self, trecho: str) -> Tuple[Optional[int], float]:
        """(página do início do trecho, fração do trecho achada no estudo). Página None se o trecho não está lá. O trecho é cortado em pedaços de 24
        caracteres (letras e dígitos) e cada pedaço é procurado perto dos outros, o que tolera uma palavra trocada ou omitida pelo modelo."""
        q = comprimir(re.sub(r"\[p\. \d+\]", " ", trecho))
        if len(q) < 24:
            return None, 0.0
        pedacos = [q[i:i + 24] for i in range(0, len(q) - 23, 24)]
        melhor, pos_melhor = 0.0, None
        candidatos: List[int] = []
        for k, ped in enumerate(pedacos):  # candidatos: onde o primeiro pedaço achado começa (limitado, para não varrer o texto todo)
            pos = self.comprimido.find(ped)
            while pos != -1 and len(candidatos) < 30:
                candidatos.append(max(pos - 24 * k, 0))
                pos = self.comprimido.find(ped, pos + 1)
            if candidatos:
                break
        for ini in candidatos:
            janela = self.comprimido[max(ini - 40, 0):ini + len(q) + 80]
            achados = sum(1 for ped in pedacos if ped in janela)
            if achados / len(pedacos) > melhor:
                melhor, pos_melhor = achados / len(pedacos), ini
        return (self.pagina_em(pos_melhor), melhor) if melhor >= 0.75 and pos_melhor is not None else (None, melhor)

    def numeros_sem_apoio(self, texto: str) -> List[str]:
        limpo = re.sub(r"\b(?:LAC-\d+|[PDB]\d\b)", " ", texto)
        limpo = re.sub(r"\bp(?:ág(?:ina)?s?)?\.?\s*\d+", " ", limpo, flags=re.I)  # número de página não é dado do estudo
        achados = [n for n in re.findall(r"\d+(?:[.,]\d+)?", limpo) if len(re.sub(r"\D", "", n)) >= 2 or re.search(r"[.,]", n)]
        return [n for n in achados if n.replace(",", ".") not in self.base and re.sub(r"[.,]", "", n) not in self.base_sem_sep]

    def tem_apoio(self, termo: str) -> bool:
        sig = [w for w in re.findall(r"\w+", norm(termo)) if len(w) >= 4 and w not in STOP]
        return not sig or any(w in self.vocabulario or comprimir(w) in self.base_comprimida for w in sig)

def cortar_em_frase(s: str, limite: int) -> Tuple[str, bool]:
    s = " ".join(s.split())
    if len(s) <= limite:
        return s, False
    frases = re.split(r"(?<=[.!?])\s+", s)
    out = ""
    for f in frases:
        if len(out) + len(f) + (1 if out else 0) > limite:
            break
        out = (out + " " + f).strip()
    return (out or s[:limite].rstrip()), True

def abrir_minuscula(s: str) -> str:
    m = re.match(r"([A-Za-zÀ-ú]+)", s)
    if m and (m.group(1)[1:].islower() or m.group(1) in ("O", "A")) and norm(m.group(1)) in {"o", "a", "os", "as", "um", "uma", "traz", "define", "apresenta", "propoe", "mostra", "fornece", "oferece", "serve", "sustenta", "referencia", "precedente", "contexto", "estudo", "sistema", "metodo", "trabalho", "artigo", "ferramenta", "benchmark", "avaliacao", "base", "fundamento", "exemplo", "contraexemplo", "protocolo", "taxonomia", "catalogo", "relato", "revisao", "levantamento"}:
        return s[0].lower() + s[1:]
    return s

def processar(stem: str, e: dict, resp: dict, est: Estudo, tem_ficha: bool, rotulos: Dict[str, str], lac_ids: set, modelo: str, fase: str = "completa") -> dict:
    """Resposta crua do modelo -> rascunho (entradas de `--anotar` e `--avaliar`) + alertas. Nível do alerta: REVISAR (um humano confere antes de
    aplicar), REJEITADO (item descartado do rascunho) e AVISO (qualidade)."""
    al: List[str] = []
    anota = fase in ("completa", "anotar")
    oficiais = {norm(k) for k in e["palavras_chave"]["oficiais"]}
    kws, removidas = [], []
    for k in resp.get("palavras_chave_inferidas", []) if anota else []:
        k = " ".join(str(k).split()).strip(" .;,")
        n = norm(k)
        if not k or len(k) > 60 or n in {norm(x) for x in kws} or n in oficiais or n in GENERICAS:
            removidas.append(k)
        elif re.search(r"%|\d{1,3}(?:[.,]\d{3})+|\d+[.,]\d+\s*pp|\b\d{4,}\b", k):  # medida ou contagem do estudo, não termo para achá-lo de novo
            removidas.append(k)
            al.append(f"AVISO: palavra-chave é uma medida, removida: {k}")
        elif not est.tem_apoio(k):
            removidas.append(k)
            al.append(f"AVISO: palavra-chave sem apoio no texto, removida: {k}")
        else:
            kws.append(k)
    if anota and len(kws) < 3:
        al.append(f"REVISAR: só {len(kws)} palavras-chave aproveitáveis")
    contrib = " ".join(str(resp.get("contribuicao", "")).split())
    if not tem_ficha and contrib:
        contrib = "A partir de trechos do texto extraído (sem ficha): " + abrir_minuscula(contrib)
    contrib, cortada = cortar_em_frase(contrib, LIMITE_CONTRIBUICAO)
    if cortada:
        al.append(f"AVISO: contribuição cortada em frase inteira para caber em {LIMITE_CONTRIBUICAO} caracteres")
    if anota and not contrib:
        al.append("REVISAR: contribuição vazia")
    sem_apoio = est.numeros_sem_apoio(contrib)
    if sem_apoio:
        al.append(f"REVISAR: número sem apoio no estudo nem na ficha em contribuicao: {', '.join(dict.fromkeys(sem_apoio))}")
    if contrib and not re.search(r"\bn[ãa]o (d[áa]|dão|traz|cobre|mede|avalia|aborda|testa|usa|trata|oferece|fornece|inclui|prova|mostra|há|tem|é)\b", contrib, flags=re.I):
        al.append("AVISO: a contribuição não diz o que o estudo não dá (escopo medido)")
    paginas_citadas = {int(p) for p in re.findall(r"\bp(?:ág(?:ina)?s?)?\.?\s*(\d+)", contrib, flags=re.I)}
    if est.n_paginas and any(p > est.n_paginas for p in paginas_citadas):
        al.append(f"REVISAR: página fora do documento na contribuição: {sorted(p for p in paginas_citadas if p > est.n_paginas)}")
    do_papel = re.findall(r"\b(?:B1|P[1-5]|D[1-5])\b", e.get("papel") or "")  # o papel do estudo no INDEX.md é curado pelo autor: o código que ele cita sempre entra
    rotulos_contrib = [rotulos.get(c, c) for c in dict.fromkeys(do_papel + list(resp.get("contribui_para", []))) if c in rotulos or c in CODIGOS][:4]
    if anota and not rotulos_contrib:
        al.append("REVISAR: sem rótulo de contribuição")
    rel_ok, rel_rej = [], []
    for x in resp.get("lacunas", []):
        pag, cob = est.localizar(str(x.get("trecho", "")))
        if x.get("id") not in lac_ids:
            al.append(f"REJEITADO: lacuna desconhecida {x.get('id')}")
            continue
        if pag is None:
            al.append(f"REJEITADO: {x['id']} {x['relacao']} sem trecho localizável no estudo (cobertura {cob:.2f}): «{str(x.get('trecho', ''))[:90]}»")
            rel_rej.append(x)
            continue
        trecho = " ".join(str(x["trecho"]).split())
        trecho = trecho if len(trecho) <= 190 else trecho[:190].rsplit(" ", 1)[0] + "…"
        rel_ok.append({"id": x["id"], "relacao": x["relacao"], "evidencia": f"p. {pag}: «{trecho}»", "nota": " ".join(str(x.get("nota", "")).split())[:380]})
        if x["relacao"] in ("contrapoe", "parcial"):
            al.append(f"REVISAR: {x['id']} {x['relacao']} (p. {pag}) muda o que a proposta afirma; conferir o escopo do que o estudo mediu")
        else:  # o trecho existe, mas isso não prova que toca a lacuna: o modelo já trouxe reforça sobre assunto alheio
            al.append(f"CONFERIR: {x['id']} reforca (p. {pag}): o trecho existe no estudo; falta ver se ele mostra a fraqueza da lacuna")
        sem = est.numeros_sem_apoio(str(x.get("nota", "")))
        if sem:
            al.append(f"REVISAR: número sem apoio na nota de {x['id']}: {', '.join(sem)}")
    opos = []
    for o in resp.get("oportunidades", []):
        pag, cob = est.localizar(str(o.get("trecho", "")))
        if pag is None:
            al.append(f"REJEITADO: oportunidade «{str(o.get('titulo', ''))[:60]}» sem trecho localizável no estudo")
            continue
        trecho = " ".join(str(o["trecho"]).split())
        trecho = trecho if len(trecho) <= 190 else trecho[:190].rsplit(" ", 1)[0] + "…"
        escopo, liga = o.get("escopo"), str(o.get("liga_a", "")).strip()
        if escopo == "dentro" and not liga:
            escopo = "fora"
            al.append(f"AVISO: oportunidade «{o.get('titulo')}» marcada fora do escopo (dentro exige liga_a)")
        elif escopo == "dentro":
            al.append(f"REVISAR: oportunidade «{o.get('titulo')}» dentro do escopo ({liga}): confira os critérios de 13.2 (M2 a M6, mensurável, publicável, 6 páginas)")
        opos.append({"titulo": " ".join(str(o["titulo"]).split()), "descricao": " ".join(str(o["descricao"]).split())[:580], "escopo": escopo,
                     "liga_a": liga if escopo == "dentro" else (liga or ""), "gatilho": " ".join(str(o.get("gatilho", "")).split()), "evidencia": f"p. {pag}: «{trecho}»"})
    return {"anotar": {"stem": stem, "palavras_chave_inferidas": kws, "contribuicao": contrib, "contribui_para": rotulos_contrib, "revisao_humana": False, "anotado_por": f"ollama:{modelo}"},
            "avaliar": {"stem": stem, "lacunas": rel_ok, "oportunidades": opos}, "alertas": al, "removidas": removidas, "rejeitadas": len(rel_rej)}

def grupo_de(alertas: List[str], stem: str, percentual: int) -> str:
    """`revisar`: algum alerta REVISAR. `auditoria`: alerta CONFERIR ou REJEITADO (o modelo já errou neste estudo) ou sorteio determinístico de
    `percentual` % dos demais. `direto`: o resto."""
    if any(a.startswith("REVISAR") for a in alertas):
        return "revisar"
    if any(a.startswith(("CONFERIR", "REJEITADO")) for a in alertas):
        return "auditoria"
    h = int(hashlib.sha256(stem.encode("utf-8")).hexdigest(), 16) % 100
    return "auditoria" if h < percentual else "direto"

# ----------------------------------------------------------------------------------------------------------------------
# execução
# ----------------------------------------------------------------------------------------------------------------------
def selecionar(args, indice: dict) -> List[str]:
    if args.pendentes:
        stems = [s for s, e in indice.items() if e["texto_extraido"]["arquivo"] and not e["estado"]["tem_contribuicao"]]
    elif args.todos:  # por exemplo, para conferir o modelo local contra anotações já feitas
        stems = [s for s, e in indice.items() if e["texto_extraido"]["arquivo"]]
    else:
        stems = args.so or []
    return stems[:args.limite] if args.limite else stems

def formatar_segundos(s: float) -> str:
    s = int(round(s))
    return f"{s // 3600} h {s % 3600 // 60:02d} min" if s >= 3600 else f"{s // 60} min {s % 60:02d} s"

def estimar(args, indice: dict, stems: List[str], contexto: str, velocidade: Tuple[float, float]) -> float:
    pp, tg = velocidade
    total = 0.0
    saida_media = {"completa": 450, "anotar": 230, "lacunas": 250}[args.fase]
    for s in stems:
        mat, _ = material(s, indice[s], args)
        toks = (len(SISTEMA) + len(contexto) + len(mat) + 900) / CARACTERES_POR_TOKEN
        total += toks / pp + saida_media / tg
    return total

def montar_usuario(contexto: str, mat: str, tarefa: str, tarefa_antes: bool = False) -> str:
    """Com `tarefa_antes` a instrução entra no prefixo fixo (contexto + tarefa), que o Ollama guarda em cache entre estudos; no modo de duas chamadas
    o que se repete é o material, então a tarefa vem depois dele."""
    if tarefa_antes:
        return contexto + "\n\n" + tarefa + "\n\n" + mat + "\n\nProduza o JSON conforme a TAREFA. Trechos copiados palavra por palavra do TEXTO EXTRAÍDO; lista de lacunas vazia é comum."
    return contexto + "\n\n" + mat + "\n\n" + tarefa + "\n\nProduza o JSON."

def anotar_um(stem: str, e: dict, contexto: str, lac_ids: List[str], args) -> Tuple[dict, dict, bool, str]:
    mat, tem_ficha = material(stem, e, args)
    if args.fase == "completa" and not args.duas_chamadas:
        resp, meta = chamar(args.modelo, montar_usuario(contexto, mat, TAREFA_ANOTAR + "\n\n" + TAREFA_LACUNAS, tarefa_antes=not args.tarefa_depois), montar_esquema("completa", lac_ids), args)
        meta["chamadas"] = 1
        return resp, meta, tem_ficha, mat
    partes = [("anotar", TAREFA_ANOTAR)] if args.fase in ("completa", "anotar") else []
    if args.fase in ("completa", "lacunas"):
        partes.append(("lacunas", TAREFA_LACUNAS))
    resp: dict = {}
    meta: dict = {}
    for fase, tarefa in partes:
        r, m = chamar(args.modelo, montar_usuario(contexto, mat, tarefa), montar_esquema(fase, lac_ids), args)
        m["chamadas"] = 1
        resp.update(r)
        meta = somar_meta(meta, m) if meta else m
    return resp, meta, tem_ficha, mat

def gravar_json(caminho: str, obj) -> None:
    tmp = caminho + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    os.replace(tmp, caminho)

def gravar_saidas(prefixo: str, rel: List[dict], args) -> None:
    os.makedirs(os.path.dirname(os.path.abspath(prefixo)) or ".", exist_ok=True)
    ok = [r for r in rel if "rascunho" in r]
    gravar_json(f"{prefixo}-anotar.json", [dict(r["rascunho"]["anotar"], grupo=r["grupo"]) for r in ok if r.get("fase", "completa") != "lacunas"])
    gravar_json(f"{prefixo}-avaliar.json", [dict(r["rascunho"]["avaliar"], grupo=r["grupo"]) for r in ok if r.get("fase", "completa") != "anotar"])
    gravar_json(f"{prefixo}-relatorio.json", rel)
    with open(f"{prefixo}-tabela.md", "w", encoding="utf-8") as f:
        f.write(tabela_do_lote(rel))
    with open(f"{prefixo}-revisao.md", "w", encoding="utf-8") as f:
        f.write(folha_de_revisao(rel))

def tabela_do_lote(rel: List[dict]) -> str:
    L = ["| Estudo | Grupo | s | tok/s | entrada | saída | alertas | lacunas (relação) | oportunidades |", "|---|---|---:|---:|---:|---:|---:|---|---:|"]
    for r in rel:
        if "falha" in r:
            L.append(f"| {r['stem']} | FALHA | | | | | | {r['falha'][:60]} | |")
            continue
        m, d = r["meta"], r["rascunho"]
        lac = "-" if r.get("fase") == "anotar" else (", ".join(f"{x['id']} {x['relacao']}" for x in d["avaliar"]["lacunas"]) or "nenhuma")
        L.append(f"| {r['stem']} | {r['grupo']} | {m['seg_parede']} | {m['tok_por_s']} | {m['prompt_tokens']} | {m['gerados']} | {len(r['alertas'])} | {lac} | {'-' if r.get('fase') == 'anotar' else len(d['avaliar']['oportunidades'])} |")
    return "\n".join(L) + "\n"

def folha_de_revisao(rel: List[dict]) -> str:
    L = ["# Folha de revisão do lote (rascunhos do modelo local; nada foi aplicado)", ""]
    for g, titulo in (("revisar", "Revisar antes de aplicar"), ("auditoria", "Amostra de auditoria (conferir mesmo sem alerta grave)"), ("direto", "Sem alerta grave")):
        itens = [r for r in rel if r.get("grupo") == g]
        L += [f"## {titulo} ({len(itens)})", ""]
        for r in itens:
            d = r["rascunho"]
            L += [f"### {r['stem']}", ""]
            if r.get("fase", "completa") != "lacunas":
                L += [f"- palavras-chave: {'; '.join(d['anotar']['palavras_chave_inferidas'])}", f"- contribuição: {d['anotar']['contribuicao']}", f"- contribui para: {'; '.join(d['anotar']['contribui_para'])}"]
            for x in d["avaliar"]["lacunas"]:
                L.append(f"- {x['id']} **{x['relacao']}**: {x['evidencia']} ({x['nota']})")
            for o in d["avaliar"]["oportunidades"]:
                L.append(f"- oportunidade ({o['escopo']}{', ' + o['liga_a'] if o['liga_a'] else ''}): {o['titulo']} — {o['evidencia']}")
            for a in r["alertas"]:
                L.append(f"  - {a}")
            L.append("")
    falhas = [r for r in rel if "falha" in r]
    if falhas:
        L += [f"## Falhas ({len(falhas)})", ""] + [f"- {r['stem']}: {r['falha']}" for r in falhas] + [""]
    return "\n".join(L)

def reprocessar(rel_path: str, args) -> int:
    """Refaz rascunhos, alertas e grupos a partir da resposta crua já gravada (sem chamar o modelo): serve para ajustar as checagens e os limiares."""
    indice = ix.construir()["estudos"]
    _, rotulos, lacunas = contexto_da_pesquisa(registro=False)
    rel = json.load(open(rel_path, encoding="utf-8"))
    for r in rel:
        if "falha" in r or r["stem"] not in indice:
            continue
        s = r["stem"]
        ficha = secoes_da_ficha(s, 10 ** 6)
        rasc = processar(s, indice[s], r["resposta"], Estudo(s, ficha), bool(ficha), rotulos, set(lacunas), r["modelo"], r.get("fase", "completa"))
        r.update(grupo=grupo_de(rasc["alertas"], s, args.auditoria), alertas=rasc["alertas"], removidas=rasc["removidas"], rascunho={"anotar": rasc["anotar"], "avaliar": rasc["avaliar"]})
    if args.saida:
        gravar_saidas(args.saida, rel, args)
        print(f"regravados {args.saida}-*.json e -tabela.md, -revisao.md")
    else:
        print(tabela_do_lote(rel))
    return 0

def rodar(args) -> int:
    indice = ix.construir()["estudos"]
    stems = selecionar(args, indice)
    for s in [x for x in stems if x not in indice]:
        print(f"ignorado (estudo desconhecido): {s}")
    stems = [s for s in stems if s in indice]
    if not stems:
        print("nenhum estudo selecionado (use --so STEM ou --pendentes)")
        return 1
    contexto, rotulos, lacunas = contexto_da_pesquisa(registro=not args.sem_registro, com_lacunas=args.fase != "anotar")
    lac_ids = list(lacunas)
    pp, tg = VELOCIDADES.get(args.modelo, VELOCIDADE_PADRAO)
    if args.estimar:
        seg = estimar(args, indice, stems, contexto, (pp, tg))
        print(f"{len(stems)} estudos; estimativa com {pp:.0f} tok/s de entrada e {tg:.1f} tok/s de geração ({args.modelo}): {formatar_segundos(seg)} no total, {formatar_segundos(seg / len(stems))} por estudo")
        return 0
    rel: List[dict] = []
    prefixo = args.saida
    if args.retomar and prefixo and os.path.exists(f"{prefixo}-relatorio.json"):
        rel = [r for r in json.load(open(f"{prefixo}-relatorio.json", encoding="utf-8")) if "falha" not in r and r.get("modelo") == args.modelo and r.get("fase", "completa") == args.fase]
        feitos = {r["stem"] for r in rel}
        print(f"retomando: {len(feitos)} estudos já feitos com {args.modelo} (fase {args.fase})")
        stems = [s for s in stems if s not in feitos]
    total_inicial = len(stems)
    seg_parede: List[float] = []
    print(f"{total_inicial} estudos; modelo {args.modelo}; fase {args.fase}{' (duas chamadas)' if args.duas_chamadas else ''}; num_ctx {args.num_ctx}", flush=True)
    for n, s in enumerate(stems, 1):
        t0 = time.time()
        try:
            resp, meta, tem_ficha, _ = anotar_um(s, indice[s], contexto, lac_ids, args)
            est = Estudo(s, secoes_da_ficha(s, 10 ** 6))
            rasc = processar(s, indice[s], resp, est, tem_ficha, rotulos, set(lac_ids), args.modelo, args.fase)
        except Exception as erro:  # um estudo ruim não derruba o lote
            print(f"[{n}/{total_inicial}] {s}: FALHA ({erro})", flush=True)
            rel.append({"stem": s, "modelo": args.modelo, "fase": args.fase, "falha": str(erro)})
            if prefixo:
                gravar_saidas(prefixo, rel, args)
            continue
        meta["seg_parede"] = round(time.time() - t0, 1)
        seg_parede.append(meta["seg_parede"])
        grupo = grupo_de(rasc["alertas"], s, args.auditoria)
        rel.append({"stem": s, "modelo": args.modelo, "fase": args.fase, "grupo": grupo, "meta": meta, "alertas": rasc["alertas"], "removidas": rasc["removidas"], "resposta": resp,
                    "rascunho": {"anotar": rasc["anotar"], "avaliar": rasc["avaliar"]}})
        resta = (total_inicial - n) * sum(seg_parede) / len(seg_parede)
        print(f"[{n}/{total_inicial}] {s}: {meta['seg_parede']} s, entrada {meta['prompt_tokens']} tok, {meta['gerados']} gerados ({meta['tok_por_s']} tok/s), "
              f"{len(rasc['alertas'])} alertas, grupo {grupo}; faltam ~{formatar_segundos(resta)}", flush=True)
        if prefixo:
            gravar_saidas(prefixo, rel, args)
    if prefixo:
        print(f"gravados {prefixo}-anotar.json, -avaliar.json, -relatorio.json, -tabela.md e -revisao.md (rascunhos: `indexar_estudos.py --anotar ARQ --simular` antes de aplicar)")
    else:
        print(tabela_do_lote(rel))
    return 0

# ----------------------------------------------------------------------------------------------------------------------
# comparação com a referência e com o gabarito de lacunas; separação por grupo
# ----------------------------------------------------------------------------------------------------------------------
def _tokens(ks: List[str]) -> set:
    return {w for k in ks for w in re.findall(r"\w+", norm(k)) if len(w) >= 4 and w not in STOP}

def comparar(caminhos: List[str], ref_path: Optional[str], gab_path: Optional[str]) -> int:
    ref = {x["stem"]: x for x in json.load(open(ref_path, encoding="utf-8"))} if ref_path else {}
    gab = json.load(open(gab_path, encoding="utf-8")) if gab_path else {}
    cab = "| Modelo | Estudo | s | tok/s | entrada | saída | kw∩ref | rót∩ref | nº ancorados | alertas | REVISAR | lacunas certas | faltas | extras | falso contrapoe |"
    print(cab + "\n" + "|---|---|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|")
    medias: Dict[str, List[list]] = {}
    for caminho in caminhos:
        for r in json.load(open(caminho, encoding="utf-8")):
            s = r["stem"]
            if "falha" in r:
                print(f"| {r['modelo']} | {s} | FALHA | | | | | | | | | | | |")
                continue
            m = r["meta"]
            a = dict(r["resposta"])  # o que se compara é o rascunho já filtrado (palavras-chave sem medida, rótulos com o código do papel), quando existe
            if r.get("rascunho"):
                a.update(palavras_chave_inferidas=r["rascunho"]["anotar"]["palavras_chave_inferidas"], contribui_para=r["rascunho"]["anotar"]["contribui_para"], contribuicao=r["rascunho"]["anotar"]["contribuicao"])
            est = Estudo(s, secoes_da_ficha(s, 10 ** 6))
            nums = est.numeros_sem_apoio(a.get("contribuicao", ""))
            total_nums = len(re.findall(r"\d+(?:[.,]\d+)?", re.sub(r"\b(?:LAC-\d+|[PDB]\d\b)", " ", a.get("contribuicao", ""))))
            ta, tb = _tokens(a.get("palavras_chave_inferidas", [])), _tokens(ref[s]["palavras_chave_inferidas"]) if s in ref else set()
            jac = len(ta & tb) / len(ta | tb) if ta | tb else 0.0
            ca = {mm.group(0) for x in a.get("contribui_para", []) if (mm := re.match(r"[PD][1-5]|B1", x.strip()))}
            cb = {mm.group(0) for x in ref[s]["contribui_para"] if (mm := re.match(r"[PD][1-5]|B1", x.strip()))} if s in ref else set()
            jrot = len(ca & cb) / len(ca | cb) if ca | cb else 0.0
            rels = {x["id"]: x["relacao"] for x in a.get("lacunas", []) if x.get("relacao") != "neutra"}
            esperado = gab.get(s) if r.get("fase", "completa") != "anotar" else None
            certas = faltas = extras = falso = None
            if esperado is not None:
                certas = sum(1 for k, v in esperado.items() if rels.get(k) == v)
                faltas = sum(1 for k in esperado if rels.get(k) != esperado[k])
                extras = sum(1 for k in rels if k not in esperado)
                falso = sum(1 for k, v in rels.items() if v == "contrapoe" and esperado.get(k) != "contrapoe")
            al = r["alertas"]
            n_rev = sum(1 for x in al if "REVISAR" in x)
            linha = [r["modelo"], s, m["seg_parede"], m["tok_por_s"], m["prompt_tokens"], m["gerados"], f"{jac:.2f}" if ref else "-", f"{jrot:.2f}" if ref else "-", f"{total_nums - len(nums)}/{total_nums}", len(al), n_rev,
                     "-" if certas is None else certas, "-" if faltas is None else faltas, "-" if extras is None else extras, "-" if falso is None else falso]
            print("| " + " | ".join(str(x) for x in linha) + " |")
            medias.setdefault(r["modelo"], []).append([m["seg_parede"], m["tok_por_s"] or 0, m["prompt_tokens"] or 0, m["gerados"] or 0, jac, len(al), n_rev, certas or 0, faltas or 0, extras or 0, falso or 0, jrot])
    for modelo, v in medias.items():
        k = len(v)
        med = [sum(x[i] for x in v) / k for i in range(12)]
        print(f"\n{modelo} ({k} estudos): tempo médio {med[0]:.0f} s ({formatar_segundos(med[0] * 90)} para 90 estudos); {med[1]:.1f} tok/s; entrada {med[2]:.0f}; saída {med[3]:.0f}; kw∩ref {med[4]:.2f}; "
              f"rót∩ref {med[11]:.2f}; alertas {med[5]:.1f}; REVISAR {med[6]:.1f}; lacunas certas {sum(x[7] for x in v)}, faltas {sum(x[8] for x in v)}, extras {sum(x[9] for x in v)}, falso contrapoe {sum(x[10] for x in v)}")
    return 0

def separar(rel_path: str, prefixo: Optional[str]) -> int:
    rel = json.load(open(rel_path, encoding="utf-8"))
    prefixo = prefixo or rel_path.rsplit("-relatorio.json", 1)[0]
    for g in ("direto", "auditoria", "revisar"):
        itens = [r for r in rel if r.get("grupo") == g]
        gravar_json(f"{prefixo}-{g}-anotar.json", [r["rascunho"]["anotar"] for r in itens])
        gravar_json(f"{prefixo}-{g}-avaliar.json", [r["rascunho"]["avaliar"] for r in itens])
        print(f"{g}: {len(itens)} estudos -> {prefixo}-{g}-anotar.json e -avaliar.json")
    return 0

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--modelo", default="gemma3:12b")
    ap.add_argument("--so", action="append", help="estudo (stem) a anotar; repetível")
    ap.add_argument("--pendentes", action="store_true", help="estudos com texto extraído e sem contribuição")
    ap.add_argument("--todos", action="store_true", help="todos os estudos com texto extraído (para conferir o modelo contra anotações existentes; combine com --limite)")
    ap.add_argument("--limite", type=int, default=0, help="só os N primeiros da seleção (lotes de cerca de 10)")
    ap.add_argument("--saida", help="prefixo dos arquivos de saída (fora do repositório)")
    ap.add_argument("--retomar", action="store_true", help="com --saida: pula os estudos já feitos com o mesmo modelo no relatório existente")
    ap.add_argument("--estimar", action="store_true", help="só estima entrada e tempo da seleção, sem chamar o modelo")
    ap.add_argument("--fase", choices=["anotar", "completa", "lacunas"], default="anotar", help="o que pedir ao modelo: só a anotação (padrão), ou também as lacunas e oportunidades (`completa`), ou só elas (`lacunas`)")
    ap.add_argument("--tarefa-depois", action="store_true", help="uma chamada com a tarefa depois do material (padrão: antes, no prefixo em cache)")
    ap.add_argument("--duas-chamadas", action="store_true", help="anotação e lacunas em chamadas separadas sobre o mesmo prefixo (a segunda reaproveita o cache)")
    ap.add_argument("--sem-registro", action="store_true", help="não lista no contexto as oportunidades já registradas (para calibrar com contexto fixo)")
    ap.add_argument("--auditoria", type=int, default=20, help="percentual (0 a 100) de estudos sem alerta grave que entram na amostra de auditoria")
    ap.add_argument("--num-ctx", type=int, default=12288, help="janela de contexto; o padrão do Ollama é menor e trunca a entrada em silêncio")
    ap.add_argument("--num-predict", type=int, default=1400, help="limite de tokens gerados por chamada (dobra a cada nova tentativa)")
    ap.add_argument("--temperatura", type=float, default=0.1)
    ap.add_argument("--tentativas", type=int, default=2, help="chamadas por estudo se o JSON vier inválido ou cortado")
    ap.add_argument("--ficha-max", type=int, default=3000, help="caracteres da ficha enviados ao modelo")
    ap.add_argument("--texto-ini", type=int, default=3500, help="caracteres do início do estudo (título, resumo, introdução)")
    ap.add_argument("--texto-fim", type=int, default=4000, help="caracteres das seções finais (limitações, trabalhos futuros, conclusão)")
    ap.add_argument("--timeout", type=int, default=1200)
    ap.add_argument("--comparar", nargs="+", metavar="RELATORIO.json", help="tabela de calibração de um ou mais relatórios")
    ap.add_argument("--referencia", metavar="ANOTACOES.json", help="com --comparar: anotações de referência (por exemplo, o piloto feito pelo Claude)")
    ap.add_argument("--gabarito", metavar="LACUNAS.json", help="com --comparar: relações esperadas por estudo")
    ap.add_argument("--reprocessar", metavar="RELATORIO.json", help="refaz rascunhos, alertas e grupos da resposta crua já gravada, sem chamar o modelo (com --saida grava)")
    ap.add_argument("--separar", metavar="RELATORIO.json", help="divide os rascunhos em direto, auditoria e revisar (arquivos para --anotar e --avaliar)")
    a = ap.parse_args()
    if a.comparar:
        return comparar(a.comparar, a.referencia, a.gabarito)
    if a.separar:
        return separar(a.separar, a.saida)
    if a.reprocessar:
        return reprocessar(a.reprocessar, a)
    return rodar(a)

if __name__ == "__main__":
    sys.exit(main())
