"""Rotina 12: estudos de referência (PDF, texto extraído, ficha de leitura, imagens e índice).

Sem rede. Confere que o fluxo do estudo está inteiro e que o índice gerado acompanha os arquivos:
- `referencias-md/indice.json`, o README da pasta e o bloco das fichas estão em dia com as fontes (`indexar_estudos.py --verificar`);
- cada estudo tem texto extraído; os sem ficha de leitura e os sem palavras-chave inferidas ou contribuição ficam como INFO (fila de trabalho);
- documentos fora das fichas que linkam o PDF em vez da ficha (a ficha é a nota curada do estudo; o PDF é fonte e nem fica no git);
- `anotacoes.json` só tem estudos que existem;
- imagens: nenhuma imagem avaliada como `descartar` continua em `imagens/` nem nos `.md`; quantas ainda não foram avaliadas.

Para criar ou atualizar um estudo, use as skills `novo-estudo` e `anotar-estudo`; para o contraste com o relatório, `contrastar-estudo-e-relatorio`.
"""
import json
import os
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _comum as c  # noqa: E402
import indexar_estudos as ix  # noqa: E402

NOME = "estudos"
DESCRICAO = "Estudos de referência: índice em dia, ficha, anotações, links para ficha (não PDF) e avaliação das imagens."


def _json(caminho, padrao):
    try:
        return json.load(open(caminho, encoding="utf-8"))
    except (OSError, ValueError):
        return padrao


def checar(ctx):
    col = c.Coletor(NOME)
    if not os.path.isdir(ix.MDS):
        col.info("ESTUDO-PASTA", "", 0, "05-pesquisa/referencias-md/ ainda não existe")
        return col.achados
    saidas, indice = ix.plano()
    defasados = [c.rel(p) for p, novo in saidas.items() if (open(p, encoding="utf-8").read() if os.path.exists(p) else None) != novo]
    if defasados:
        col.aviso("ESTUDO-INDICE-DEFASADO", defasados[0], 0, f"{len(defasados)} arquivos gerados fora de dia (rode `python3 -I _rotinas/indexar_estudos.py`): " + ", ".join(defasados[:4]))
    est = indice["estudos"]
    sem_texto = [s for s, e in est.items() if not e["texto_extraido"]["arquivo"] and e["fonte"]["sha256"]]  # sem PDF (só página oficial) não tem o que extrair
    if sem_texto:
        col.aviso("ESTUDO-SEM-TEXTO", "05-pesquisa/referencias-md", 0, f"{len(sem_texto)} estudos sem texto extraído (rode `pdf_para_markdown.py`): " + ", ".join(sem_texto[:6]))
    sem_ficha = [s for s, e in est.items() if not e["estado"]["tem_ficha"]]
    sem_pk = [s for s, e in est.items() if not e["estado"]["tem_palavras_inferidas"]]
    sem_ct = [s for s, e in est.items() if not e["estado"]["tem_contribuicao"]]
    col.info("ESTUDO-SEM-FICHA", "05-pesquisa/fichas-de-leitura", 0, f"{len(sem_ficha)} de {len(est)} estudos sem ficha de leitura: " + ", ".join(sem_ficha[:8]) + (" ..." if len(sem_ficha) > 8 else ""))
    col.info("ESTUDO-SEM-ANOTACAO", "05-pesquisa/referencias-md/anotacoes.json", 0, f"{len(sem_pk)} sem palavras-chave inferidas, {len(sem_ct)} sem contribuição para a pesquisa (skill `anotar-estudo`)")
    for s, e in est.items():
        docs = e["citado_em"]["documentos_via_pdf"]
        if docs:
            col.aviso("DOC-LINKA-PDF", docs[0], 0, f"'{s}': {len(docs)} documento(s) linkam o PDF; prefira a ficha ({e['ficha'] or e['nota_alternativa'] or 'sem ficha'}): " + ", ".join(docs[:3]))
    anot = _json(ix.ANOTACOES, {}).get("anotacoes", {})
    for s in anot:
        if s not in est:
            col.erro("ESTUDO-ANOTACAO-ORFA", "05-pesquisa/referencias-md/anotacoes.json", 0, f"anotação de '{s}', que não é um estudo conhecido")
    # imagens
    idx = _json(os.path.join(ix.MDS, "imagens", "INDEX.json"), {})
    av = _json(os.path.join(ix.MDS, "imagens", "avaliacao.json"), {}).get("imagens", {})
    restantes = [h for h, v in av.items() if v.get("valor") == "descartar" and h in idx]
    if restantes:
        col.aviso("IMAGEM-DESCARTADA-PRESENTE", "05-pesquisa/referencias-md/imagens", 0, f"{len(restantes)} imagens avaliadas como descartar ainda estão em imagens/ (rode `avaliar_imagens.py --aplicar --executar`)")
    nao_av = [h for h in idx if h not in av]
    if nao_av:
        col.info("IMAGEM-SEM-AVALIACAO", "05-pesquisa/referencias-md/imagens", 0, f"{len(nao_av)} de {len(idx)} imagens sem avaliação de valor (`avaliar_imagens.py --folhas`)")
    em_disco = {n for n in os.listdir(os.path.join(ix.MDS, "imagens")) if re.fullmatch(r"[0-9a-f]{16}\.\w+", n)} if os.path.isdir(os.path.join(ix.MDS, "imagens")) else set()
    citadas = set()
    for nome in os.listdir(ix.MDS):
        if nome.endswith(".md") and nome != "README.md":
            texto = open(os.path.join(ix.MDS, nome), encoding="utf-8").read()
            for m in re.finditer(r"\]\(imagens/([0-9a-f]{16}\.\w+)\)", texto):
                citadas.add(m.group(1))
                if m.group(1) not in em_disco:
                    col.erro("IMAGEM-AUSENTE", f"05-pesquisa/referencias-md/{nome}", 0, f"o texto cita imagens/{m.group(1)}, que não existe")
    orfas = em_disco - citadas
    if orfas:
        col.aviso("IMAGEM-ORFA", "05-pesquisa/referencias-md/imagens", 0, f"{len(orfas)} arquivos em imagens/ que nenhum texto usa")
    col.info("RESUMO", "05-pesquisa/referencias-md/indice.json", 0, f"{len(est)} estudos; {len(est) - len(sem_ficha)} com ficha ou nota; {len(est) - len(sem_pk)} com palavras-chave inferidas; {len(idx)} imagens")
    return col.achados


if __name__ == "__main__":
    c.executar_cli(NOME, DESCRICAO, checar)
