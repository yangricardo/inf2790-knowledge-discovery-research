---
titulo: Ficha de leitura: Pillai (2026), GROUND: camada semântica governada e validação para análises corporativas com LLM
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Pillai (2026), GROUND: camada semântica governada e validação para análises corporativas com LLM"
description: "Preprint de autor único que compara quatro sistemas de texto-para-SQL com o mesmo modelo, variando só o contexto: DDL, recuperação de esquema, definições de métricas e uma camada completa com…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2608.26157"
  - resource: "https://doi.org/10.48550/arXiv.2608.26157"
  - resource: ../referencias-md/Pillai-2026-ground.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Pillai (2026), GROUND: camada semântica governada e validação para análises corporativas com LLM

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2608.26157](https://arxiv.org/pdf/2608.26157) · **DOI:** [https://doi.org/10.48550/arXiv.2608.26157](https://doi.org/10.48550/arXiv.2608.26157) · **Página do artigo:** [https://arxiv.org/abs/2608.26157](https://arxiv.org/abs/2608.26157)
>
> **Texto extraído:** [`referencias-md/Pillai-2026-ground.md`](../referencias-md/Pillai-2026-ground.md) (marker-fast; 20 páginas, 17 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Pillai-2026-ground.pdf`, SHA-256 `063b1b3d0dfa…`
>
> **Palavras-chave** declaradas pelo artigo: text-to-SQL; enterprise analytics; semantic layer; hallucination reduction; business intelligence; retrieval-augmented generation; data governance; LLMs; arXiv cs.AI
<!-- estudo:fim -->

Preprint de autor único que compara quatro sistemas de texto-para-SQL com o mesmo modelo, variando só o contexto: DDL, recuperação de esquema, definições de métricas e uma camada completa com política de acesso, validador e abstenção. Está na proposta como o vizinho mais próximo do canal de consulta e como origem de **0,951**, **0,500** e **0,000**; esta ficha diz o que cada um mede e por que o gabarito é circular.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *GROUND: Reducing Hallucinations in LLM-Based Enterprise Analytics Through Governed Semantic Definitions*. Aravind Sasidharan Pillai (Cox Automotive Inc., Foster City, EUA). Preprint, arXiv v1 [cs.AI], carimbo de 6/7/2026, 20 páginas | `[V]` PDF p. 1; API do arXiv (publicado em 2026-07-06) |
| Link (DOI, arXiv ou página oficial) | [arXiv 2608.26157](https://arxiv.org/abs/2608.26157); DOI do preprint [10.48550/arXiv.2608.26157](https://doi.org/10.48550/arXiv.2608.26157) (DataCite confirma título, autor e licença CC BY 4.0). O OpenAlex associa o mesmo título a um registro SSRN ([10.2139/ssrn.7235359](https://doi.org/10.2139/ssrn.7235359)); o conteúdo desse registro não foi comparado `[NV]` | `[V]` |
| PDF local | `../referencias-pdf/Pillai-2026-ground.pdf` (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | **Preprint de autor único, sem revisão por pares.** O PDF **não traz lista de referências** (as citações numeradas, como [2] e [10], não têm entrada). O identificador 2608 sugere agosto, mas o carimbo diz julho (divergência já registrada em 09, §9) | `[V]` PDF pp. 1-20 |
| Código e dados | Repositório `github.com/aravindsp/ground-benchmark` citado nas pp. 3 e 19; **não aberto** nesta rodada | `[V]` citação; `[NV]` conteúdo |

## 2. O que foi avaliado

- **Tarefa.** Perguntas analíticas em linguagem natural sobre um *data warehouse*, respondidas por SQL ou por uma abstenção tipada (`ask_clarification`, `reject_undefined_metric`, `reject_unknown_table_or_metric`, `reject_unsupported_dimension`). `[V]` p. 7.
- **Base principal (sintética).** Varejo automotivo fictício: 6 dimensões e 5 fatos; camada semântica com **10 métricas aprovadas** (fórmula, grão, conjunto de filtros obrigatórios), junções aprovadas, glossário e predicados de segurança por linha (RLS) para 4 usuários. `[V]` p. 8.
- **Perguntas e gabarito.** **100 perguntas, 82 que esperam SQL e 18 que esperam abstenção** (p. 10). O gabarito SQL das 70 perguntas além da semente escrita à mão é **gerado deterministicamente a partir da própria camada semântica** (p. 8), de modo que toda pergunta respondível é consistente com a governança por construção, segundo o artigo `[V]` pp. 8 e 10.
- **Sistemas e modelo.** Quatro sistemas com o mesmo modelo (`claude-opus-4-8`, pensamento adaptativo, esforço médio, saída JSON estruturada), as mesmas perguntas e o mesmo estado do banco; só muda o contexto. Só o GROUND roda o laço de validação e até 3 revisões; os demais respondem em uma passada. `[V]` p. 9.
- **Métricas** (p. 10): *execution accuracy* (a consulta executa sem erro); acurácia de resultado **estrita** (colunas e valores idênticos ao gabarito); acurácia de resultado **por valor** (colunas de métrica coincidem no grão correto, tolerando colunas identificadoras e a ordem das colunas); taxas de alucinação por tipo (esquema, métrica, junção, grão, filtro, segurança); acurácia de clarificação (abstenção correta); latência e tokens. Os classificadores de alucinação são regex mais validação pela camada semântica. `[V]`.
- **Execuções.** Experimento sintético: **uma execução** por sistema. Nos conjuntos NHTSA, o GROUND roda 3 vezes por modelo e os demais, 1 vez. `[V]` pp. 16 e 20.
- **Réplicas.** (a) Dados reais da NHTSA (EUA): 271.718 reclamações, 8 métricas, RLS por fabricante, **40 perguntas com gabarito escrito à mão diretamente contra o banco** (p. 13); (b) 40 perguntas adversariais, 4 modelos de 3 provedores (pp. 13-14); (c) 40 perguntas padrão repetidas nos 4 modelos (p. 15). `[V]`.

## 3. Os números e o que cada um mede

Tabela principal (sintético, 100 perguntas, p. 11, Tabela 8.1): linhas = sistemas; colunas = execução, resultado estrito, resultado por valor, qualquer alucinação, filtro, segurança, clarificação. `[V]`

| Sistema (contexto no prompt) | Exec. | Estrito | **Por valor** | Qualquer alucinação | Filtro | Segurança (RLS) | Clarificação |
|---|---|---|---|---|---|---|---|
| Direto: pergunta + `CREATE TABLE` | 0,951 | 0,000 | **0,000** | 0,79 | 0,78 | 0,78 | 0,889 |
| *Schema-RAG*: descrições de tabelas e colunas recuperadas por palavra-chave | 0,646 | 0,000 | **0,000** | 0,54 | 0,53 | 0,53 | 0,722 |
| Só semântica: definições aprovadas de métricas e dimensões | 0,988 | 0,463 | **0,500** | 0,40 | 0,00 | 0,35 | 0,889 |
| GROUND: camada semântica completa + predicado RLS do usuário + junções + convenções + validação e reexecução | 1,000 | 0,793 | **0,951** | 0,00 | 0,00 | 0,00 | 0,944 |

| Número | O que mede | Condição | Onde (página, tabela) |
|---|---|---|---|
| **0,951** (GROUND) | Fração das 82 perguntas de SQL cujo resultado coincide com o gabarito **por valor**, no grão certo | camada completa, uma execução, dado sintético | p. 11, Tabela 8.1 `[V]` |
| **0,500** | Mesma métrica, condição **só definições** de métricas e dimensões (sem junções aprovadas, sem predicado RLS, sem convenções, sem validação) | idem | p. 11 e p. 9 `[V]` |
| **0,000** | Mesma métrica nos dois sistemas sem camada: nenhuma consulta coincidiu com um gabarito que embute filtros de negócio não revelados a eles | Direto e *Schema-RAG* | p. 11 `[V]` |
| **0,951** (Direto, coluna *Exec.*) | **Outra métrica**: fração de consultas que executam sem erro. Coincide numericamente com o 0,951 do GROUND por valor; não são o mesmo número | Direto | p. 11 `[V]`; coincidência notada por nós |
| 0,35 / 0,53 / 0,78 → 0,00 | Fração das perguntas em que a consulta ignora o predicado de segurança do usuário (só definições, *Schema-RAG*, Direto, GROUND) | idem | p. 11 `[V]` |
| **5,0x** | Tokens médios por pergunta: 10.714 (GROUND) contra 2.140 (Direto); o GROUND inclui as revisões | idem | p. 12, tabela de custo `[V]` |
| 1,3x | Latência média: 7.844 ms contra 6.066 ms | idem | p. 12 `[V]` |
| 9 de 82; 0,15 | Perguntas em que o validador forçou ao menos uma revisão; média de revisões por pergunta (máximo 2) | GROUND | p. 12 `[V]` | <!-- revisar: trecho escrito para a pesquisa sobre emendas -->
| 1,00 contra 0,65 / 0,62 / 0,68 | NHTSA, 40 perguntas, gabarito à mão: acurácia por valor do GROUND contra Direto, *Schema-RAG* e só semântica | dado real | p. 13 `[V]` |
| 0,971 ± 0,000 (Opus) e outros | Réplica das 40 perguntas padrão: GROUND por valor em 4 modelos (0,971; 0,971; 0,834; 0,745) | média de 3 execuções | p. 15 `[V]` |
| 0,86 / 0,91 / 0,60 / 0,25 | Conjunto adversarial (40 perguntas): GROUND por valor em Opus 4.8, Sonnet 5, GPT-5.2 e Llama-3.3-70B | 3 execuções | p. 14 `[V]` |

## 4. O que é comparado

- **Muda do Direto para o Só semântica:** entram as definições aprovadas de métricas e dimensões (inclui filtros obrigatórios e grão por métrica). **Não muda:** modelo, perguntas, banco. `[V]` p. 9.
- **Muda do Só semântica para o GROUND, ao mesmo tempo:** (1) junções aprovadas, (2) predicado de segurança do usuário, (3) convenções de métrica indefinida, termo ambíguo e resolução de tempo, (4) o laço de validação com até 3 revisões. O formato de saída com abstenção tipada é comum a todos os sistemas (p. 9); o que só o GROUND recebe é a lista de métricas indefinidas e termos ambíguos. `[V]` pp. 7 e 9.
- **Consequência.** Não há condição de camada completa sem validador, nem de validador sem a política. Portanto os 0,451 pontos entre 0,500 e 0,951 (e a queda de segurança de 0,35 a 0,00) não podem ser atribuídos à validação, nem às junções, nem à política de acesso isoladamente `[I]`. O próprio artigo diz que o Só semântica não recebe política de acesso (resumo, p. 1), então o 0,35 mede violação de uma política que a condição não recebeu. <!-- revisar: trecho escrito para a pesquisa sobre emendas -->
- **Sem ontologia.** A camada é um arquivo YAML (apêndice A, p. 18) com métricas, dimensões, junções, regras RLS e glossário. Uma busca no texto por ontologia, grafo de conhecimento, OWL, SPARQL, Sequeda ou Allemang não encontra nada `[V]`. O artigo, portanto, **não** mede efeito de ontologia.
- Não está claro se o Só semântica recebe também a DDL: a tabela da p. 9 lista só a pergunta e as definições, mas a p. 4 o equipara à condição de esquema mais semântica de outro estudo `[NV]`.

## 5. Limites declarados pelos autores

Seção 10 (pp. 16-17):

- variância de execução só parcialmente medida: o experimento sintético e todas as linhas de base são de execução única `[V]`;
- dado sintético e gabarito gerado da camada: tratado em parte pela réplica com dados reais, mas o conjunto real e o adversarial têm só 40 perguntas cada `[V]`;
- governado não é infalível: propriedades que dependem de julgamento do modelo (reconhecer métrica indefinida, pedir clarificação) são falíveis; só schema, fórmula, junção, grão, filtro e RLS são garantias impostas por validação `[V]`;
- fidelidade dos classificadores: são heurísticas de regex e semântica; o autoteste com o gabarito limita só os falsos positivos `[V]`;
- alinhamento de avaliação: o laço de reexecução do GROUND reutiliza os mesmos classificadores do avaliador, alinhamento que o autor chama de justo mas favorável `[V]` p. 17;
- custo medido em uma máquina e um modelo, sem *cache* de prompt; o *rows-scanned* é um *proxy* do plano do SQLite, não de faturamento de nuvem `[V]` p. 17;
- escopo: relatórios estruturados; não cobre analítica não estruturada nem diagnóstico causal `[V]`.

## 6. O que o projeto usa

A versão desta seção no emendas-etl-docs tratava da pesquisa sobre emendas parlamentares e não foi copiada. Refazer para esta pesquisa (skill `anotar-estudo`).

## 7. O que não podemos afirmar

A versão desta seção no emendas-etl-docs tratava da pesquisa sobre emendas parlamentares e não foi copiada. Refazer para esta pesquisa (skill `anotar-estudo`).

## 8. Cálculos e leituras nossas (`[I]`)

A versão desta seção no emendas-etl-docs tratava da pesquisa sobre emendas parlamentares e não foi copiada. Refazer para esta pesquisa (skill `anotar-estudo`).

## 9. Referências cruzadas

A versão desta seção no emendas-etl-docs tratava da pesquisa sobre emendas parlamentares e não foi copiada. Refazer para esta pesquisa (skill `anotar-estudo`).

## 10. Para o autor reler

A versão desta seção no emendas-etl-docs tratava da pesquisa sobre emendas parlamentares e não foi copiada. Refazer para esta pesquisa (skill `anotar-estudo`).

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
