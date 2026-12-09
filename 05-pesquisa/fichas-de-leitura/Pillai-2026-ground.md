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
> **Palavras-chave** declaradas pelo artigo: text-to-SQL; enterprise analytics; semantic layer; hallucination reduction; business intelligence; retrieval-augmented generation; data governance; LLMs; arXiv cs.AI · inferidas da leitura: row-level security; schema grounding; join paths; metric definitions; gold-SQL; Validation layer; abstention; Synthetic Enterprise Benchmark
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

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: método ou sistema. Abordagem: com LLM.

O texto apresenta o GROUND, um framework que obriga um LLM a gerar consultas SQL apenas sobre definições semânticas governadas e valida cada consulta contra regras de esquema, métrica, junção, grão, filtro, segurança e custo antes da execução. A avaliação usa um benchmark sintético de 100 perguntas de varejo automotivo, replica com dados reais da NHTSA (40 perguntas) e compara o método com três sistemas sem governança sob o mesmo modelo.

### Conclusões do estudo

- A lição central: o fundamento semântico melhora a correção da métrica, mas só a imposição de regras entrega governança. (p. 18: «The central lesson is that grounding improves metric correctness but only enforcement delivers governance»)
- A governança deve ser desenhada para que as garantias críticas (segurança, filtros, grão) sejam validadas, e não apenas pedidas ao modelo. (p. 18: «Governance should therefore be architected so that the safety-critical guarantees (security, filters, grain) are validated, not merely prompted»)
- A confiabilidade custa cerca de 5 vezes os tokens do modelo direto; o texto espera, sem testar, que o cache do prompt reduza essa diferença. (p. 18: «This reliability comes at roughly 5× the token cost of a direct baseline, a gap that prompt caching of the static semantic layer should largely close»)

### Subpergunta 1: tarefas e automação

- A geração é restrita a uma resposta JSON estruturada: ou uma consulta SQL, ou uma abstenção tipada. (p. 7: «Generation is constrained to a structured JSON response that is either a SQL query or a typed abstention»)
- A verificação de esquema confere se toda tabela e coluna referenciada existe no esquema físico. (p. 7: «Schema check — every referenced table/column must exist in the physical schema»)
- Em cada violação, o sistema devolve ao modelo a lista de falhas e pede correção ou abstenção, por até três revisões. (p. 7: «On any violation, GROUND appends the concrete list of failures to the conversation and asks the model to fix the query or abstain, for up to three revisions»)

### Subpergunta 2: arquiteturas

- Segundo o texto, a recuperação é necessária mas não suficiente: o contexto recuperado precisa ser combinado com validação e aplicação de política. (p. 4: «GROUND treats retrieval as necessary but not sufficient: retrieved context must be paired with validation and policy enforcement»)
- Um esquema recuperado ajuda a escolher a tabela ou coluna certa, mas não impõe a fórmula de métrica aprovada. (p. 4: «A retrieved table or column description may help the model choose the correct physical object, yet still fail to enforce the approved metric formula»)
- O GROUND restringe a geração de análises pelo LLM a uma camada semântica governada. (p. 1: «which constrains LLM-generated analytics to a governed semantic layer»)
- Na implementação, o pacote de fundamentação é a camada semântica inteira mais o predicado de RLS do usuário que pergunta. (p. 7: «In our implementation, the grounding packet for a question is the full semantic layer (metrics, dimensions, join paths, business glossary) plus the specific RLS predicate for the requesting user»)

### Subpergunta 3: papel das pessoas

- O texto aponta, como implicação e sem medir, menos revisão por analistas e governança reutilizável de métricas. (p. 17: «Enterprise implications include safer self-service analytics, reduced analyst review burden, auditable SQL generation (GROUND returns the query, the definitions used, and the filters applied), reusable metric governance»)

### Subpergunta 4: qualidade e proveniência

- A verificação de métrica exige que a consulta reproduza a expressão aprovada e não cite métrica indefinida. (p. 7: «the query must reproduce the approved metric's expression signature and must not name an undefined metric»)
- Segundo o texto, a segurança em nível de linha (RLS) precisa ser uma política injetada e validada, não algo esperado apenas das definições. (p. 18: «row-level security must be an injected, validated policy, not a property hoped for from definitions»)
- A saída traz a consulta, as definições usadas e os filtros aplicados, o que torna a resposta auditável. (p. 17: «auditable SQL generation (GROUND returns the query, the definitions used, and the filters applied)»)
- As mesmas verificações são usadas pelo avaliador, de modo que o sistema é medido pelo padrão que ele próprio aplica. (p. 7: «The same checks are reused by the evaluation harness (Sec. 7)»)

### Subpergunta 5: avaliação

- Os três sistemas sem governança violam a segurança em nível de linha (RLS) em parte grande das perguntas; o GROUND não viola nenhuma vez. (p. 11: «Every ungoverned system violates RLS on a large fraction of questions (Direct LLM 0.78, Schema-RAG 0.53, Semantic-only 0.35); GROUND never does»)
- O texto diz que uma condição só-semântica, com definições exatas de métrica mas sem política de acesso, ainda vaza dados entre fronteiras de locatários. (p. 1: «critically, a semantic-only condition with exact metric definitions but no access policy still leaks data across tenant boundaries»)
- Na replicação com dados reais da NHTSA, o GROUND teve zero alucinações em todas as categorias e zero violações de RLS. (p. 13: «The synthetic findings replicate on real data. GROUND again has zero hallucinations in every category, zero row-level-security violations, 100% execution»)
- O resultado central entre provedores é que as garantias impostas do GROUND são independentes do modelo e determinísticas. (p. 14: «The central cross-provider result: GROUND's enforced governance guarantees are model-independent and deterministic»)

### Subpergunta 6: lacunas

- A execução em data warehouse na nuvem ficou para trabalhos futuros, segundo o texto. (p. 10: «Cloud-warehouse (e.g. Snowflake-compatible) execution is left to future work»)
- O texto prevê, sem testar, que o cache do prompt reduziria muito o custo marginal por pergunta em produção. (p. 12: «prompt caching of the (static) semantic layer would substantially reduce the marginal cost per question in production»)
- O texto deixa para o futuro repetir o estudo com mais modelos e execuções e ampliar os conjuntos reais e adversariais. (p. 18: «Immediate future work is to replicate across models and runs, expand the real-data and adversarial sets»)
- Essas propriedades dependem de o modelo reconhecer uma métrica indefinida fora da lista de recusa e escolher pedir esclarecimento; o texto as trata como não impostas. (p. 14: «These properties rest on the model recognizing an undefined metric absent from the refuse-list and choosing to clarify»)

### O que foi medido

- acurácia de resultado estrita do GROUND no benchmark sintético: 0.793 (100 perguntas sintéticas (82 com SQL, 18 de abstenção)) (p. 11: «Its strict result accuracy (0.793) is lower than its value-based accuracy»)
- custo em tokens do GROUND frente ao modelo direto: cerca de 5× os tokens do direto e 1,75× os do semantic-only (benchmark sintético; média por pergunta, incluindo o laço de revisão) (p. 12: «roughly 5× the direct baseline and 1.75× the semantic-only baseline»)
- latência média do GROUND frente ao modelo direto: cerca de 1,3× (média por pergunta, incluindo o laço de revisão) (p. 12: «Its latency is ~1.3× the direct baseline»)
- revisões do laço de validação do GROUND: 9 de 82 consultas com revisão; média de 0,15 revisão por pergunta (consultas SQL do benchmark sintético (82 com SQL)) (p. 12: «only 9 of 82 SQL questions triggered a revision, averaging 0.15 retries per question (maximum 2)»)

### Limites

- O texto diz que só propriedades validadas são garantias impostas; o tratamento de recusa e ambiguidade deve ser tratado como melhor esforço, não como prova. (p. 17: «Only the validated properties (schema, metric formula, join, grain, filter, RLS) are enforced guarantees. A deployment should treat the refuse-list and ambiguity handling as best-effort, not proof»)
- Os conjuntos reais e adversariais da NHTSA têm só 40 perguntas cada, contra as 100 sintéticas. (p. 17: «The remaining gap is scale: the real-data and adversarial NHTSA sets are 40 questions each, alongside the 100 synthetic»)
- O laço de revisão usa os mesmos classificadores do avaliador, o que o texto chama de alinhamento favorável. (p. 17: «GROUND's retry loop reuses the same classifiers as the evaluator, a fair but favorable alignment; a fully independent evaluator should probe it»)
- Os classificadores podem deixar passar violações em SQL adversarial, apesar do teste de falsos positivos. (p. 17: «The hallucination classifiers are regex-plus-semantic heuristics; the oracle self-test bounds their false-positive rate to zero on correct queries, but they may still miss violations on adversarial»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
