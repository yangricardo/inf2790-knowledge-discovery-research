---
titulo: "Termos latentes e termos a excluir"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-12-09
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Termos latentes e termos a excluir"
description: "Gerado por rotinas/termoslatentes.py; não edite. As escolhas estão em termos-latentes.toml e são propostas de um assistente de IA, ainda sem decisão do autor."
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-12-09
x-kdr-primeiro-commit: 3ce98f7
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Termos latentes e termos a excluir

Gerado por `_rotinas/termos_latentes.py`; não edite. As escolhas estão em [termos-latentes.toml](termos-latentes.toml) e são propostas de um assistente de IA, ainda sem decisão do autor.

As contagens no corpus são sobre título e resumo de 7.646 obras já recuperadas (925 até 2022). Não são buscas nas bases.

## Termos das fórmulas a excluir, estreitar ou vigiar

| Termo | Só por ele (fórmula: obras) | Obras com o termo | Indício de outro assunto | Proposta |
|---|---|--:|---|---|
| `decision support` | 2: 2.317; 3: 385; 4: 209 | 2.590 | clínica: 54% | não usar como âncora sozinho: exigir junto uma tarefa de curadoria |
| `benchmark` | 3: 948 | 1.787 | não medido | julgar uma amostra das que entram só por ele antes de mexer |
| `grounding` | 2: 394 | 724 | visão ou robótica: 19% | vigiar, porque o indício é fraco; se estreitar, *knowledge grounding* |
| `multi-agent` | 2: 376 | 742 | controle e simulação: 22% | vigiar, porque o indício é fraco; se estreitar, *LLM agent* |
| `synthetic data` | 3: 329 | 302 | imagem, privacidade, aumento de dados: 55% | excluir, depois de ler uma amostra; manter *model collapse* e *data contamination* |
| `data fusion` | 3: 233 | 218 | sensores e imagens: 32% | vigiar; se estreitar, *knowledge fusion* |
| `scientific discovery` | 2: 317 | 460 | ciências naturais: 34% | vigiar: julgar uma amostra antes de decidir |

## Termos das fórmulas sem nenhuma obra no texto guardado

`AIBOM`, `KGCL`, `ODCS`, `Table-Augmented Generation`, `TableRAG`, `audit-as-code`, `co-versioning`, `illusions of understanding`, `memory engineering`, `personal knowledge base`, `scientific monoculture*`, `scientific pluralism`, `second brain*`.

## Termos latentes propostos

| Termo | Estudos | Até 2022 | De 2023 |
|---|--:|--:|--:|
| `text-to-SQL` | 6 | 0 | 20 |
| `error detection` | 3 | 5 | 20 |
| `deduplication` | 4 | 2 | 56 |
| `label noise` | 3 | 0 | 7 |
| `relation extraction` | 2 | 19 | 216 |
| `taxonomy discovery` | 2 | 0 | 20 |
| `term typing` | 2 | 0 | 17 |
| `human oversight` | 2 | 1 | 193 |
| `contestability` | 2 | 0 | 8 |
| `machine unlearning` | 2 | 0 | 6 |
| `data lake` | 2 | 9 | 38 |
| `agent skills` | 2 | 0 | 2 |

## Palavras-chave que não servem como termo de busca

- **genéricas** (trariam áreas inteiras; só fazem sentido dentro de um bloco combinado): artificial intelligence, AI, machine learning, survey, transparency, accountability, fairness, reproducibility.
- **do nosso método** (descrevem como revisamos, não o tema): systematic review, scoping review, reporting guidelines, PRISMA-ScR, knowledge synthesis, risk of bias.
- **de outra área presente na base** (vieram de estudos de fundo, fora da pergunta): requirements engineering, software engineering, user stories, UML, AI ethics, AI safety.
- **nomes de bases de teste e ferramentas** (identificam um experimento, não um assunto): Spider, BIRD, HotpotQA, Common Crawl, Cleanlab, ReAct, CLIP, GPT-4.1.

## Rodada mais restrita

| Combinação | Obras | Até 2022 | De 2023 |
|---|--:|--:|--:|
| tarefa do ciclo | 3.160 | 461 | 2.699 |
| tarefa e LLM | 1.808 | 5 | 1.803 |
| tarefa e avaliação | 1.354 | 180 | 1.174 |
| tarefa, avaliação e pessoa | 109 | 10 | 99 |
| tarefa, avaliação e proveniência | 177 | 10 | 167 |
| tarefa, avaliação e decisão | 219 | 11 | 208 |

## Todos os candidatos a termo latente

1.233 palavras-chave distintas; 115 em dois ou mais estudos; 84 dessas em nenhuma fórmula. A comparação é de texto: nomes curtos e ambíguos têm contagem inflada no corpus.

| Palavra-chave | Estudos | Obras no corpus | Até 2022 | De 2023 |
|---|--:|--:|--:|--:|
| artificial intelligence | 13 | 1.422 | 41 | 1.381 |
| machine learning | 11 | 714 | 60 | 654 |
| systematic review | 8 | 216 | 9 | 207 |
| text-to-sql | 6 | 20 | 0 | 20 |
| ai ethics | 6 | 9 | 0 | 9 |
| owl | 5 | 164 | 36 | 128 |
| requirements engineering | 5 | 20 | 3 | 17 |
| rag | 4 | 1.025 | 2 | 1.023 |
| hallucinations | 4 | 843 | 2 | 841 |
| information retrieval | 4 | 246 | 26 | 220 |
| sparql | 4 | 183 | 30 | 153 |
| trustworthy ai | 4 | 85 | 0 | 85 |
| software engineering | 4 | 66 | 9 | 57 |
| deduplication | 4 | 58 | 2 | 56 |
| reporting guidelines | 4 | 10 | 1 | 9 |
| ai | 3 | 2.856 | 36 | 2.820 |
| gpt 4.1 | 3 | 527 | 1 | 526 |
| question answering | 3 | 490 | 40 | 450 |
| natural language processing | 3 | 439 | 46 | 393 |
| explainability | 3 | 352 | 9 | 343 |
| accountability | 3 | 305 | 8 | 297 |
| fairness | 3 | 170 | 12 | 158 |
| chunking | 3 | 61 | 0 | 61 |
| error detection | 3 | 25 | 5 | 20 |
| ai safety | 3 | 12 | 0 | 12 |
| user stories | 3 | 10 | 1 | 9 |
| label noise | 3 | 7 | 0 | 7 |
| confident learning | 3 | 0 | 0 | 0 |
| supervisão humana | 3 | 0 | 0 | 0 |
| síntese de evidências | 3 | 0 | 0 | 0 |
| transparency | 2 | 539 | 15 | 524 |
| reproducibility | 2 | 332 | 23 | 309 |
| survey | 2 | 312 | 24 | 288 |
| relation extraction | 2 | 235 | 19 | 216 |
| human oversight | 2 | 194 | 1 | 193 |
| federated learning | 2 | 92 | 0 | 92 |
| scoping review | 2 | 87 | 1 | 86 |
| uml | 2 | 61 | 14 | 47 |
| knowledge engineering | 2 | 60 | 15 | 45 |
| contrastive learning | 2 | 50 | 1 | 49 |
| bm25 | 2 | 48 | 1 | 47 |
| feedback loops | 2 | 48 | 0 | 48 |
| data lakes | 2 | 47 | 9 | 38 |
| react | 2 | 44 | 0 | 44 |
| prisma-scr | 2 | 40 | 0 | 40 |
| knowledge synthesis | 2 | 31 | 0 | 31 |
| risk of bias | 2 | 31 | 0 | 31 |
| outlier | 2 | 24 | 7 | 17 |
| sentence embeddings | 2 | 22 | 0 | 22 |
| taxonomy discovery | 2 | 20 | 0 | 20 |
| clip | 2 | 19 | 0 | 19 |
| term typing | 2 | 17 | 0 | 17 |
| tbox | 2 | 15 | 3 | 12 |
| structured review | 2 | 13 | 0 | 13 |
| execution accuracy | 2 | 12 | 0 | 12 |
| abox | 2 | 11 | 4 | 7 |
| bird | 2 | 11 | 0 | 11 |
| hotpotqa | 2 | 11 | 0 | 11 |
| sociotechnical systems | 2 | 11 | 1 | 10 |
| context relevance | 2 | 10 | 0 | 10 |
| threat model | 2 | 10 | 0 | 10 |
| contestability | 2 | 8 | 0 | 8 |
| sql databases | 2 | 7 | 0 | 7 |
| machine unlearning | 2 | 6 | 0 | 6 |
| non-maleficence | 2 | 6 | 1 | 5 |
| spider | 2 | 6 | 0 | 6 |
| unit tests | 2 | 6 | 1 | 5 |
| ai practitioners | 2 | 5 | 0 | 5 |
| common crawl | 2 | 5 | 0 | 5 |
| agent skills | 2 | 2 | 0 | 2 |
| ai security | 2 | 2 | 0 | 2 |
| data ablation | 2 | 2 | 0 | 2 |
| interview study | 2 | 2 | 0 | 2 |
| cleanlab | 2 | 1 | 0 | 1 |
| regulatory sandbox | 2 | 1 | 0 | 1 |
| busca agêntica | 2 | 0 | 0 | 0 |
| citações fabricadas | 2 | 0 | 0 | 0 |
| consenso delphi | 2 | 0 | 0 | 0 |
| desambiguação de autores | 2 | 0 | 0 | 0 |
| geração aumentada por recuperação | 2 | 0 | 0 | 0 |
| harness de agentes | 2 | 0 | 0 | 0 |
| right to be forgotten | 2 | 0 | 0 | 0 |
| triagem de títulos e resumos | 2 | 0 | 0 | 0 |
| uso responsável de ia | 2 | 0 | 0 | 0 |
