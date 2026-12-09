#!/usr/bin/env python3
"""Prepara a anotação em lote dos estudos por subagentes (primeira passada com o modelo Haiku, skills `anotar-estudo` e
`avaliar-lacuna-e-oportunidade`): escolhe os estudos pendentes, divide em lotes equilibrados pelo tamanho do material e escreve, numa pasta
fora do repositório, o pacote de contexto da pesquisa (`contexto.md`), a lista de lotes (`lotes.json`) e um arquivo de instruções por lote
(`lote-NN.md`) que o subagente lê e segue. O subagente grava `lote-NN-anotar.json` e `lote-NN-avaliar.json` na mesma pasta; a sessão
principal confere (`indexar_estudos.py --conferir`), revisa as relações `contrapoe` e `parcial` e só então aplica (`--anotar` e `--avaliar`).

Quatro modos (`--modo`):
  extracao leitura do texto inteiro, em blocos, e extração por subpergunta da pesquisa com trecho copiado e página, por subagentes
           Haiku (modelo em `modelos/tarefa-extracao.txt`); conferida depois com `conferir_extracao.py`;
  anotar  (padrão) primeira passada por subagentes Haiku: palavras-chave, contribuição, relações com lacunas; lotes de 6;
  ficha    fichas de leitura que faltam (estudos com texto extraído e sem ficha nem nota), por subagentes Sonnet: além do que o `anotar` pede,
           escreve `tarefa-ficha.md` (modelo em `modelos/`, com os commits fixados, a data de hoje e a última OPO) e a ficha de cada estudo;
           lotes de 3; `--perguntas ARQ.md` acrescenta a pergunta orientadora de cada estudo (linhas `- STEM: o que a pesquisa quer saber dele`);
  imagens  leitura das imagens `alto` e `medio` de estudos cuja ficha ainda não tem a subseção "Figuras e tabelas em imagem": escreve
           `tarefa-imagens.md` (modelo em `modelos/`) e um `lote-NN-manifesto.json` por lote; o subagente grava `lote-NN-correcoes.json`, que a
           sessão principal aplica com `avaliar_imagens.py --registrar` e `--aplicar --executar`; lotes de 9.

Uso (de dentro de inf2790-knowledge-discovery-research/, sempre com `python3 -I`):
  python3 -I _rotinas/preparar_lotes.py --saida /pasta/fora/do/repo/haiku                  # todos os estudos sem anotação, lotes de 6
  python3 -I _rotinas/preparar_lotes.py --saida /pasta/haiku --tamanho 5 --so Yu-2025 --so Xu-2025   # só estes estudos
  python3 -I _rotinas/preparar_lotes.py --saida /pasta/haiku --reavaliar                   # inclui estudos que já têm anotação
  python3 -I _rotinas/preparar_lotes.py --modo ficha --saida /pasta/fichas [--perguntas perguntas.md] [--so STEM]
  python3 -I _rotinas/preparar_lotes.py --modo imagens --saida /pasta/imagens [--so STEM]

Cada lote é executado por um subagente (`model: "haiku"` no modo anotar, `"sonnet"` nos outros; ver a seção de execução em lote nas skills).
Nada é gravado no repositório.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import textwrap
from datetime import date

sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import indexar_estudos as ix  # noqa: E402

MODELOS = os.path.join(AQUI, "modelos")
CABECALHO_FIGURAS = "### Figuras e tabelas em imagem"

MODELO = '''TAREFA DO LOTE {n:02d}: primeira passada de anotação de estudos (subagente). Responda e escreva em português do Brasil.

Você anota estudos de uma pesquisa (Knowledge Discovery Research). Para cada estudo da tabela abaixo, produza (A) palavras-chave inferidas, a contribuição para a pesquisa e os rótulos de contribuição, e (B) a relação com as lacunas já identificadas e as oportunidades de estudo.

LEIA PRIMEIRO
1. {S}/contexto.md : pilares, diferenciais, linha de base, lacunas LAC-nn e oportunidades já registradas (é o contexto da pesquisa; não precisa ler mais nada da proposta).
2. {R}/.agents/skills/anotar-estudo/SKILL.md (passo 5 e "O que NÃO fazer") e {R}/.agents/skills/avaliar-lacuna-e-oportunidade/SKILL.md (passos 3 e 4 e "O que NÃO fazer"). Ignore os passos de gravar, aplicar e verificar das skills: quem aplica é a sessão principal.

ESTUDOS DESTE LOTE (caminhos absolutos; "sem ficha" = leia só o texto extraído)
{tabela}

COMO LER (limite de cerca de 20 KB por estudo; NÃO leia o texto extraído inteiro)
- Ficha, se houver: seções "O que foi avaliado", "Limites declarados", "O que o projeto usa", "O que não podemos afirmar" e "Cálculos e leituras nossas".
- Texto extraído: título e resumo, os primeiros 6 KB da introdução, a conclusão, as limitações e os trabalhos futuros. Ache os títulos com `grep -n '^#'` e leia faixas com Read (offset e limit). As tabelas do Marker vêm em HTML: ignore, salvo a de resultado de que precisar para um número. As marcas `*[página N do PDF](...)*` dão a página.
- Documento longo (tese, relatório, dissertação): leia a "nota" indicada e só o resumo e as conclusões do texto extraído.
- PDF antigo pode ter acentos quebrados: procure palavras sem acento.
- Se só leu o resumo, diga na própria contribuição ("a partir do resumo"). Se não há ficha, diga "a partir do texto extraído, sem ficha".

O QUE PRODUZIR POR ESTUDO
(A) anotação: `palavras_chave_inferidas` (5 a 10 termos curtos que o texto sustenta, sem repetir as declaradas pelo artigo e sem palavra genérica), `contribuicao` (2 a 3 frases, até 520 caracteres: o que o estudo dá à pesquisa e o que NÃO dá, com o escopo do que foi medido: idioma, domínio, tipo de dado, quem avaliou; só números que estão no texto), `contribui_para` (1 a 4 rótulos "CÓDIGO nome curto" com códigos do contexto: P1 a P5, D1 a D5, B1; estudo de fundo recebe o código da linha de base ou do pilar que ele sustenta).
(B) avaliação: `lacunas`: SOMENTE as LAC-nn que o estudo realmente toca, cada uma com `relacao` (reforca, parcial, contrapoe, neutra), `evidencia` (obrigatória exceto em neutra: "p. N" e a afirmação ou o número do estudo) e `nota` curta. "contrapoe" e "parcial" só se o estudo mostra, com resultado seu e no mesmo escopo, que a lacuna deixa de valer; na dúvida, "neutra" ou omita. `oportunidades`: no máximo 3, só se o texto sugere (trabalho futuro, limitação admitida, método aplicável a dado de registros); cada uma com `titulo` curto (se for a mesma de uma OPO-nn do contexto, copie o título exatamente), `descricao`, `escopo` ("dentro" só se liga a pilar, diferencial ou linha de base do contexto e cumpre o critério de escopo; senão "fora" com `gatilho`), `liga_a` (obrigatório se dentro) e `evidencia` (página). Sem oportunidade clara, lista vazia: não invente.

SAÍDA: escreva exatamente dois arquivos JSON (UTF-8), com os dados de TODOS os estudos do lote:
- {S}/lote-{n:02d}-anotar.json : lista de objetos {{"stem": "...", "palavras_chave_inferidas": [...], "contribuicao": "...", "contribui_para": [...], "anotado_por": "{anotador}"}}
- {S}/lote-{n:02d}-avaliar.json : lista de objetos {{"stem": "...", "lacunas": [...], "oportunidades": [...]}}

CONFERÊNCIA (obrigatória antes de terminar): rode `cd {R} && python3 -I _rotinas/indexar_estudos.py --conferir {S}/lote-{n:02d}-anotar.json {S}/lote-{n:02d}-avaliar.json` e corrija o que for real (número sem apoio no texto: corrija ou remova o número; página inexistente; rótulo sem código). Rode também `--anotar {S}/lote-{n:02d}-anotar.json --simular` e `--avaliar {S}/lote-{n:02d}-avaliar.json --simular` (não gravam nada). Alertas "REVISAR" são esperados quando você marcou contrapoe ou parcial: confirme que a evidência sustenta; se não, rebaixe para neutra. NUNCA descarte um alerta de número como "falso positivo" sem provar com `grep` no texto extraído: se o número não está lá (tabela que não saiu na extração, por exemplo), remova-o da frase ou diga que o valor não saiu na extração e precisa ser conferido no PDF.

REGRAS DURAS: NÃO edite nenhum arquivo do repositório; NÃO rode `--anotar` nem `--avaliar` sem `--simular`; NÃO faça commit; NÃO use a rede; só escreva os dois JSON acima. Só afirme o que o texto sustenta; confira cada número no texto antes de usá-lo. Não repita `[I]` nas frases.

RELATO FINAL (até 10 linhas): arquivos gravados; estudos em que o texto era pouco (só resumo, sem ficha, ilegível); alertas que restaram e por quê; quantas relações contrapoe ou parcial marcou.
'''


def tamanho_do_material(e: dict) -> int:
    t = 0
    for p in (e["ficha"], e["nota_alternativa"], e["texto_extraido"]["arquivo"]):
        caminho = os.path.join(ix.c.DOCS, p) if p else ""
        if caminho and os.path.exists(caminho):
            t += min(os.path.getsize(caminho), 60000)
    return t


def linha_da_tabela(s: str, e: dict) -> str:
    raiz = ix.c.DOCS
    ficha = os.path.join(raiz, e["ficha"]) if e["ficha"] else "sem ficha"
    nota = (" | nota: " + os.path.join(raiz, e["nota_alternativa"])) if e["nota_alternativa"] else ""
    md = os.path.join(raiz, e["texto_extraido"]["arquivo"]) if e["texto_extraido"]["arquivo"] else "sem texto extraído (use só a ficha)"
    anc = (" | âncora de " + ", ".join(e["ancora_de"])) if e["ancora_de"] else ""
    return f"- {s} | {e['titulo'][:110]} ({e['ano']}) | ficha: {ficha}{nota} | texto: {md} | {e['texto_extraido']['paginas'] or '?'} páginas{anc}"


def ler_modelo(nome: str, trocas: dict) -> str:
    """Lê `modelos/NOME` (texto, não .md: não entra no site) sem a linha de comentário do cabeçalho e troca os `@@CHAVE@@`."""
    texto = open(os.path.join(MODELOS, nome), encoding="utf-8").read()
    texto = "\n".join(l for l in texto.split("\n") if not l.startswith("<!-- Modelo gerado"))
    for chave, valor in trocas.items():
        texto = texto.replace(f"@@{chave}@@", valor)
    return texto


def dividir(sel: list, peso, tamanho: int) -> list:
    """Divide em lotes de até `tamanho` equilibrados pelo peso (guloso: o maior vai para o lote mais leve que ainda tem vaga)."""
    n = -(-len(sel) // tamanho)
    lotes = [[] for _ in range(n)]
    tot = [0] * n
    for s in sorted(sel, key=lambda x: -peso(x)):
        i = min((k for k in range(n) if len(lotes[k]) < tamanho), key=lambda k: tot[k])
        lotes[i].append(s)
        tot[i] += peso(s)
    return lotes


def manifesto_de_imagens(est: dict, so) -> dict:
    """{stem: item do manifesto} dos estudos com imagem `alto` ou `medio` e sem a subseção de figuras na ficha (ou nota-semente)."""
    mds = ix.MDS
    idx = ix._json(os.path.join(mds, "imagens", "INDEX.json"), {})
    av = ix._json(os.path.join(mds, "imagens", "avaliacao.json"), {}).get("imagens", {})
    por_estudo: dict = {}
    for h, reg in idx.items():
        v = av.get(h, {})
        if v.get("valor") not in ("alto", "medio"):
            continue
        for u in reg.get("usos", []):
            por_estudo.setdefault(u["pdf"], []).append({"arquivo": reg["arquivo"], "sha": h, "pagina": u.get("pagina"), "valor_anterior": v["valor"],
                                                       "tipo_anterior": v.get("tipo"), "motivo_anterior": v.get("motivo")})
    saida = {}
    for stem, imgs in por_estudo.items():
        e = est.get(stem)
        alvo = (e["ficha"] or e["nota_alternativa"]) if e else None
        if not alvo or (so and not any(x.lower() in stem.lower() for x in so)):
            continue
        caminho = os.path.join(ix.c.DOCS, alvo)
        if not os.path.exists(caminho) or CABECALHO_FIGURAS in open(caminho, encoding="utf-8").read():
            continue
        imgs.sort(key=lambda i: (i["pagina"] or 0, i["arquivo"]))
        saida[stem] = {"stem": stem, "alvo": caminho, "n_alto": sum(1 for i in imgs if i["valor_anterior"] == "alto"),
                       "n_medio": sum(1 for i in imgs if i["valor_anterior"] == "medio"), "imagens": imgs}
    return saida


def modo_imagens(a, est: dict) -> int:
    itens = manifesto_de_imagens(est, a.so)
    if not itens:
        print("nenhum estudo com imagens `alto` ou `medio` por ler (todas as fichas já têm a subseção de figuras)")
        return 0
    os.makedirs(a.saida, exist_ok=True)
    lotes = dividir(list(itens), lambda s: 2 * itens[s]["n_alto"] + itens[s]["n_medio"], a.tamanho or 9)
    with open(os.path.join(a.saida, "tarefa-imagens.md"), "w", encoding="utf-8") as f:
        f.write(ler_modelo("tarefa-imagens.txt", {"RAIZ": ix.c.DOCS}))
    for k, lote in enumerate(lotes, 1):
        with open(os.path.join(a.saida, f"lote-{k:02d}-manifesto.json"), "w", encoding="utf-8") as f:
            json.dump([itens[s] for s in sorted(lote)], f, ensure_ascii=False, indent=1)
    total = sum(len(i["imagens"]) for i in itens.values())
    print(f"{len(itens)} estudos e {total} imagens em {len(lotes)} lotes em {a.saida}")
    print("Para cada lote, lance um subagente com model \"sonnet\": 'Leia " + os.path.join(a.saida, "tarefa-imagens.md") + " e execute a tarefa para o manifesto " +
          os.path.join(a.saida, "lote-NN-manifesto.json") + "; grave as correções em " + os.path.join(a.saida, "lote-NN-correcoes.json") + ".'")
    print("Depois: junte as correções, `avaliar_imagens.py --registrar` e `--aplicar --executar`, e `coerencia.py --so fichas` (FICHA-IMAGEM-ALTO-SEM-LINHA).")
    return 0


REFERENCIAS = re.compile(r"^#+\s*(?:[\dIVX]+\.?\s+)?(references|bibliography|refer[eê]ncias(?: bibliogr[aá]ficas)?)\s*:?\s*$", re.I)


def texto_para_leitura(md: str) -> list:
    """[(página, texto)] do texto extraído: sem cabeçalho, imagens e lista de referências; tabelas HTML viram linhas."""
    if md.startswith("---"):
        md = md.split("\n---", 1)[1]
    md = re.sub(r"</tr>", "\n", md)
    md = re.sub(r"</t[dh]>", " | ", md)
    md = re.sub(r"</?(table|thead|tbody|tr|td|th|caption|colgroup|col)\b[^>]*>", "", md)
    paginas, atual, pular = [], None, False
    for linha in md.split("\n"):
        marca = re.match(r"^\*\[página (\d+) do PDF\]", linha)
        if marca:
            atual = [int(marca.group(1)), []]
            paginas.append(atual)
            continue
        if linha.startswith("#"):
            pular = bool(REFERENCIAS.match(linha.replace("*", "")))
        if atual is None or pular or linha.startswith("![") or linha.startswith(">") and "Texto extraído" in linha:
            continue
        atual[1].extend(textwrap.wrap(linha, 220, break_long_words=False, break_on_hyphens=False) or [""])
    return [(n, "\n".join(ls).strip()) for n, ls in paginas]


def em_blocos(paginas: list, limite: int) -> list:
    """Blocos de até `limite` palavras, cortados entre páginas: [(palavras, texto com marcas `[página N]`)]."""
    blocos, atual, n = [], [], 0
    for num, texto in paginas:
        p = len(texto.split())
        if atual and n + p > limite:
            blocos.append((n, "\n\n".join(atual)))
            atual, n = [], 0
        atual.append(f"[página {num}]\n{texto}")
        n += p
    if atual:
        blocos.append((n, "\n\n".join(atual)))
    return blocos


def modo_extracao(a) -> int:
    """Blocos de leitura, lotes e instruções para a extração por subpergunta (modelo em `modelos/tarefa-extracao.txt`)."""
    mds = ix.MDS
    nomes = sorted(f[:-3] for f in os.listdir(mds) if f.endswith(".md") and f != "README.md")
    if a.lista:
        pedidos = [l.strip() for l in open(a.lista, encoding="utf-8") if l.strip() and not l.startswith("#")]
        faltam = [p for p in pedidos if p not in nomes]
        if faltam:
            print("sem texto extraído: " + ", ".join(faltam))
            return 1
        sel = pedidos
    elif a.so:
        sel = [s for s in nomes if any(x.lower() in s.lower() for x in a.so)]
    else:
        print("diga quais estudos: --lista ARQ.txt ou --so STEM")
        return 1
    saida = os.path.abspath(a.saida)
    pasta_blocos, pasta_saidas = os.path.join(saida, "blocos"), os.path.join(saida, "saidas")
    os.makedirs(pasta_saidas, exist_ok=True)
    unidades = []  # (nome da saída, stem, arquivos de bloco, palavras, título)
    for stem in sel:
        md = open(os.path.join(mds, stem + ".md"), encoding="utf-8").read()
        t = re.search(r'^title:\s*"?(.*?)"?\s*$', md, re.M)
        blocos = em_blocos(texto_para_leitura(md), a.palavras_bloco)
        os.makedirs(os.path.join(pasta_blocos, stem), exist_ok=True)
        arquivos = []
        for k, (n, texto) in enumerate(blocos, 1):
            caminho = os.path.join(pasta_blocos, stem, f"bloco-{k:02d}.txt")
            with open(caminho, "w", encoding="utf-8") as f:
                f.write(texto + "\n")
            arquivos.append((caminho, n))
        partes, atual, soma = [], [], 0
        for caminho, n in arquivos:
            if atual and soma + n > a.palavras_lote:
                partes.append((atual, soma))
                atual, soma = [], 0
            atual.append(caminho)
            soma += n
        partes.append((atual, soma))
        for k, (blocos_da_parte, n) in enumerate(partes, 1):
            nome = stem + (f".parte-{k}" if len(partes) > 1 else "")
            unidades.append((nome, stem, blocos_da_parte, n, t.group(1) if t else stem))
    lotes: list = []
    for u in sorted(unidades, key=lambda u: -u[3]):
        cabe = [l for l in lotes if sum(x[3] for x in l) + u[3] <= a.palavras_lote and len(l) < (a.tamanho or 4)]
        if cabe:
            min(cabe, key=lambda l: sum(x[3] for x in l)).append(u)
        else:
            lotes.append([u])
    with open(os.path.join(saida, "tarefa-extracao.md"), "w", encoding="utf-8") as f:
        f.write(ler_modelo("tarefa-extracao.txt", {"RAIZ": ix.c.DOCS, "BLOCOS": pasta_blocos}))
    for k, lote in enumerate(lotes, 1):
        linhas = [f"LOTE {k:02d}. Leia primeiro {saida}/tarefa-extracao.md e siga-a à risca para cada estudo abaixo, um de cada vez.", ""]
        for nome, stem, arquivos, n, titulo in lote:
            parte = " (só uma parte do documento: extraia o que está nestes blocos)" if ".parte-" in nome else ""
            linhas += [f"ESTUDO: {stem}{parte}", f"Título: {titulo}", f"Blocos a ler inteiros ({len(arquivos)}, cerca de {n} palavras):"]
            linhas += [f"- {x}" for x in arquivos]
            linhas += [f"Grave em: {os.path.join(pasta_saidas, nome + '.json')}", ""]
        with open(os.path.join(saida, f"lote-{k:02d}.md"), "w", encoding="utf-8") as f:
            f.write("\n".join(linhas))
    with open(os.path.join(saida, "lotes.json"), "w", encoding="utf-8") as f:
        json.dump([[u[0] for u in l] for l in lotes], f, ensure_ascii=False, indent=1)
    palavras = [sum(u[3] for u in l) for l in lotes]
    print(f"{len(sel)} estudos, {sum(palavras)} palavras, {len(lotes)} lotes (de {min(palavras)} a {max(palavras)} palavras) em {saida}")
    print(f"Para cada lote, um subagente com model \"haiku\": 'Leia {saida}/lote-NN.md e execute a tarefa.'")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--saida", required=True, help="pasta fora do repositório para contexto.md, lotes.json e lote-NN.md")
    ap.add_argument("--modo", choices=("anotar", "ficha", "imagens", "extracao"), default="anotar", help="o que o lote faz (padrão: anotar)")
    ap.add_argument("--lista", metavar="ARQ.txt", help="modo extracao: um stem por linha")
    ap.add_argument("--palavras-bloco", type=int, default=5000, help="modo extracao: palavras por arquivo de leitura")
    ap.add_argument("--palavras-lote", type=int, default=24000, help="modo extracao: palavras por lote (um subagente)")
    ap.add_argument("--tamanho", type=int, default=None, help="estudos por lote (padrão: 6 em anotar, 3 em ficha, 9 em imagens)")
    ap.add_argument("--so", action="append", help="só estes estudos (stem ou parte do nome; repetível)")
    ap.add_argument("--reavaliar", action="store_true", help="modo anotar: inclui estudos que já têm anotação")
    ap.add_argument("--perguntas", metavar="ARQ.md", help="modo ficha: linhas `- STEM: o que a pesquisa quer saber dele`, copiadas para a tarefa")
    a = ap.parse_args()
    if a.modo == "extracao":
        return modo_extracao(a)
    est = ix.construir()["estudos"]
    if a.modo == "imagens":
        return modo_imagens(a, est)
    ficha = a.modo == "ficha"
    if ficha:
        sel = [s for s, e in est.items() if e["texto_extraido"]["arquivo"] and not e["estado"]["tem_ficha"]]
    else:
        sel = [s for s, e in est.items() if (e["texto_extraido"]["arquivo"] or e["ficha"]) and (a.reavaliar or not e["estado"]["tem_contribuicao"])]
    if a.so:
        sel = [s for s in sel if any(x.lower() in s.lower() for x in a.so)]
    if not sel:
        print("nenhum estudo sem ficha" if ficha else "nenhum estudo para anotar")
        return 0
    tamanho = a.tamanho or (3 if ficha else 6)
    lotes = dividir(sel, lambda s: tamanho_do_material(est[s]), tamanho)
    tot = [sum(tamanho_do_material(est[s]) for s in lote) for lote in lotes]
    os.makedirs(a.saida, exist_ok=True)
    with open(os.path.join(a.saida, "contexto.md"), "w", encoding="utf-8") as f:
        f.write(ix.pacote_de_contexto() + "\n")
    with open(os.path.join(a.saida, "lotes.json"), "w", encoding="utf-8") as f:
        json.dump(lotes, f, ensure_ascii=False, indent=1)
    perguntas = ""
    if ficha:
        ultima = max((int(i.split("-")[1]) for i in ix._json(ix.LACUNAS, {}).get("oportunidades", {})), default=0)
        perguntas = open(a.perguntas, encoding="utf-8").read().strip() if a.perguntas else "(sem pergunta específica por estudo: use o eixo geral)"
        with open(os.path.join(a.saida, "tarefa-ficha.md"), "w", encoding="utf-8") as f:
            f.write(ler_modelo("tarefa-ficha.txt", {"RAIZ": ix.c.DOCS, "HOJE": date.today().isoformat(), "COMMIT_CODIGO": ix.c.COMMIT_CODIGO,
                                                    "COMMIT_WIKI": ix.c.COMMIT_WIKI, "ULTIMA_OPO": f"OPO-{ultima}", "PERGUNTAS": perguntas}))
    for k, lote in enumerate(lotes, 1):
        tabela = "\n".join(linha_da_tabela(s, est[s]) + (f" | PDF local: {os.path.join(ix.c.DOCS, '05-pesquisa', 'referencias-pdf', s + '.pdf')}" if ficha else "") for s in lote)
        texto = MODELO.format(n=k, S=a.saida, R=ix.c.DOCS, tabela=tabela, anotador="claude-sonnet (subagente)" if ficha else "claude-haiku (subagente)")
        if ficha:
            texto = (f"ESTE LOTE ESCREVE AS FICHAS E A ANOTAÇÃO. Leia primeiro {a.saida}/tarefa-ficha.md (é a tarefa principal); a parte abaixo diz só os nomes dos "
                     f"arquivos de saída (B e C) e o formato dos JSON. A ficha de cada estudo é o arquivo `fichas-de-leitura/<stem>.md` (o PDF local, fora do git, está na tabela).\n\n") + texto
        with open(os.path.join(a.saida, f"lote-{k:02d}.md"), "w", encoding="utf-8") as f:
            f.write(texto)
    print(f"{len(sel)} estudos em {len(lotes)} lotes (até {tamanho} por lote; material por lote: {min(tot) // 1000} a {max(tot) // 1000} KB) em {a.saida}")
    modelo = "sonnet" if ficha else "haiku"
    print(f"Para cada lote, lance um subagente com model \"{modelo}\": 'Leia o arquivo " + os.path.join(a.saida, "lote-NN.md") + " e execute a tarefa descrita nele, à risca, incluindo a conferência e o relato final.'")
    return 0


if __name__ == "__main__":
    sys.exit(main())
