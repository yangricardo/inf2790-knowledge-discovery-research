#!/usr/bin/env python3
"""Prepara a anotação em lote dos estudos por subagentes (primeira passada com o modelo Haiku, skills `anotar-estudo` e
`avaliar-lacuna-e-oportunidade`): escolhe os estudos pendentes, divide em lotes equilibrados pelo tamanho do material e escreve, numa pasta
fora do repositório, o pacote de contexto da pesquisa (`contexto.md`), a lista de lotes (`lotes.json`) e um arquivo de instruções por lote
(`lote-NN.md`) que o subagente lê e segue. O subagente grava `lote-NN-anotar.json` e `lote-NN-avaliar.json` na mesma pasta; a sessão
principal confere (`indexar_estudos.py --conferir`), revisa as relações `contrapoe` e `parcial` e só então aplica (`--anotar` e `--avaliar`).

Uso (de dentro de inf2790-knowledge-discovery-research/, sempre com `python3 -I`):
  python3 -I _rotinas/preparar_lotes.py --saida /pasta/fora/do/repo/haiku                  # todos os estudos sem anotação, lotes de 6
  python3 -I _rotinas/preparar_lotes.py --saida /pasta/haiku --tamanho 5 --so Yu-2025 --so Xu-2025   # só estes estudos
  python3 -I _rotinas/preparar_lotes.py --saida /pasta/haiku --reavaliar                   # inclui estudos que já têm anotação

Cada lote é executado por um subagente com `model: "haiku"` (ver a seção de execução em lote nas skills). Nada é gravado no repositório.
"""
from __future__ import annotations

import argparse
import json
import os
import sys

sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import indexar_estudos as ix  # noqa: E402

MODELO = '''TAREFA DO LOTE {n:02d}: primeira passada de anotação de estudos (subagente). Responda e escreva em português do Brasil.

Você anota estudos de uma pesquisa (Knowledge Discovery Research). Para cada estudo da tabela abaixo, produza (A) palavras-chave inferidas, a contribuição para a pesquisa e os rótulos de contribuição, e (B) a relação com as lacunas já identificadas e as oportunidades de estudo.

LEIA PRIMEIRO
1. {S}/contexto.md : pilares, diferenciais, linha de base, lacunas LAC-nn e oportunidades já registradas (é o contexto da pesquisa; não precisa ler mais nada da proposta).
2. {R}/.claude/skills/anotar-estudo/SKILL.md (passo 5 e "O que NÃO fazer") e {R}/.claude/skills/avaliar-lacuna-e-oportunidade/SKILL.md (passos 3 e 4 e "O que NÃO fazer"). Ignore os passos de gravar, aplicar e verificar das skills: quem aplica é a sessão principal.

ESTUDOS DESTE LOTE (caminhos absolutos; "sem ficha" = leia só o texto extraído)
{tabela}

COMO LER (planejamento de até cerca de 20 KB por estudo; NÃO leia o texto extraído inteiro)
- Ficha, se houver: seções "O que foi avaliado", "Limites declarados", "O que o projeto usa", "O que não podemos afirmar" e "Cálculos e leituras nossas".
- Texto extraído: título e resumo, os primeiros 6 KB da introdução, a conclusão, as limitações e os trabalhos futuros. Ache os títulos com `grep -n '^#'` e leia faixas com Read (offset e limit). As tabelas do Marker vêm em HTML: ignore, salvo a de resultado de que precisar para um número. As marcas `*[página N do PDF](...)*` dão a página.
- Documento longo (tese, relatório, dissertação): leia a "nota" indicada e só o resumo e as conclusões do texto extraído.
- PDF antigo pode ter acentos quebrados: procure palavras sem acento.
- Se só leu o resumo, diga na própria contribuição ("a partir do resumo"). Se não há ficha, diga "a partir do texto extraído, sem ficha".

O QUE PRODUZIR POR ESTUDO
(A) anotação: `palavras_chave_inferidas` (5 a 10 termos curtos que o texto sustenta, sem repetir as declaradas pelo artigo e sem palavra genérica), `contribuicao` (2 a 3 frases, até 520 caracteres: o que o estudo dá à pesquisa e o que NÃO dá, com o escopo do que foi medido: idioma, domínio, tipo de dado, quem avaliou; só números que estão no texto), `contribui_para` (1 a 4 rótulos "CÓDIGO nome curto" com códigos do contexto: P1 a P5, D1 a D5, B1; estudo de fundo recebe o código da linha de base ou do pilar que ele sustenta).
(B) avaliação: `lacunas`: SOMENTE as LAC-nn que o estudo realmente toca, cada uma com `relacao` (reforca, parcial, contrapoe, neutra), `evidencia` (obrigatória exceto em neutra: "p. N" e a afirmação ou o número do estudo) e `nota` curta. "contrapoe" e "parcial" só se o estudo mostra, com resultado seu e no mesmo escopo, que a lacuna deixa de valer; na dúvida, "neutra" ou omita. `oportunidades`: no máximo 3, só se o texto sugere (trabalho futuro, limitação admitida, método aplicável a dado de registros); cada uma com `titulo` curto (se for a mesma de uma OPO-nn do contexto, copie o título exatamente), `descricao`, `escopo` ("dentro" só se liga a pilar, diferencial ou linha de base do contexto e cumpre o critério de escopo; senão "fora" com `gatilho`), `liga_a` (obrigatório se dentro) e `evidencia` (página). Sem oportunidade clara, lista vazia: não invente.

SAÍDA: escreva exatamente dois arquivos JSON (UTF-8), com os dados de TODOS os estudos do lote:
- {S}/lote-{n:02d}-anotar.json : lista de objetos {{"stem": "...", "palavras_chave_inferidas": [...], "contribuicao": "...", "contribui_para": [...], "anotado_por": "claude-haiku (subagente)"}}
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


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--saida", required=True, help="pasta fora do repositório para contexto.md, lotes.json e lote-NN.md")
    ap.add_argument("--tamanho", type=int, default=6, help="estudos por lote (padrão 6)")
    ap.add_argument("--so", action="append", help="só estes estudos (stem ou parte do nome; repetível)")
    ap.add_argument("--reavaliar", action="store_true", help="inclui estudos que já têm anotação")
    a = ap.parse_args()
    est = ix.construir()["estudos"]
    sel = [s for s, e in est.items() if (e["texto_extraido"]["arquivo"] or e["ficha"]) and (a.reavaliar or not e["estado"]["tem_contribuicao"])]
    if a.so:
        sel = [s for s in sel if any(x.lower() in s.lower() for x in a.so)]
    if not sel:
        print("nenhum estudo para anotar")
        return 0
    n = -(-len(sel) // a.tamanho)
    sel.sort(key=lambda s: -tamanho_do_material(est[s]))
    lotes = [[] for _ in range(n)]
    tot = [0] * n
    for s in sel:  # guloso: o estudo maior vai para o lote mais leve que ainda tem vaga
        i = min((k for k in range(n) if len(lotes[k]) < a.tamanho), key=lambda k: tot[k])
        lotes[i].append(s)
        tot[i] += tamanho_do_material(est[s])
    os.makedirs(a.saida, exist_ok=True)
    with open(os.path.join(a.saida, "contexto.md"), "w", encoding="utf-8") as f:
        f.write(ix.pacote_de_contexto() + "\n")
    with open(os.path.join(a.saida, "lotes.json"), "w", encoding="utf-8") as f:
        json.dump(lotes, f, ensure_ascii=False, indent=1)
    for k, lote in enumerate(lotes, 1):
        tabela = "\n".join(linha_da_tabela(s, est[s]) for s in lote)
        with open(os.path.join(a.saida, f"lote-{k:02d}.md"), "w", encoding="utf-8") as f:
            f.write(MODELO.format(n=k, S=a.saida, R=ix.c.DOCS, tabela=tabela))
    print(f"{len(sel)} estudos em {n} lotes (até {a.tamanho} por lote; material por lote: {min(tot) // 1000} a {max(tot) // 1000} KB) em {a.saida}")
    print("Para cada lote, lance um subagente com model \"haiku\": 'Leia o arquivo " + os.path.join(a.saida, "lote-NN.md") + " e execute a tarefa descrita nele, à risca, incluindo a conferência e o relato final.'")
    return 0


if __name__ == "__main__":
    sys.exit(main())
