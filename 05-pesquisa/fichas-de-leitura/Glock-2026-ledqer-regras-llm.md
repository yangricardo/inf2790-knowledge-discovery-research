---
titulo: "Ficha de leitura: Glock et al. (2026), Data quality rule generation with LLMs (LeDQeR)"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-08
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Glock et al. (2026), Data quality rule generation with LLMs (LeDQeR)"
description: "Preprint que propõe gerar regras de qualidade de dados com modelos de linguagem locais a partir de tuplas sujas observadas e filtrá-las em quatro etapas automáticas (executabilidade, correção,…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2609.06053"
  - resource: ../referencias-md/Glock-2026-ledqer-regras-llm.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Glock et al. (2026), Data quality rule generation with LLMs (LeDQeR)

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2609.06053](https://arxiv.org/pdf/2609.06053) · **Página do artigo:** [https://arxiv.org/abs/2609.06053](https://arxiv.org/abs/2609.06053)
>
> **Texto extraído:** [`referencias-md/Glock-2026-ledqer-regras-llm.md`](../referencias-md/Glock-2026-ledqer-regras-llm.md) (marker-fast; 13 páginas, 14 tabelas, 6 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Glock-2026-ledqer-regras-llm.pdf`, SHA-256 `1b136385fa60…`
>
> **Palavras-chave** declaradas pelo artigo: Data quality; rule generation; rule-based tools; large language models; arXiv cs.LG · inferidas da leitura: generate-filter framework; dirty data tuple; error type; Data cleaning; Redundancy Filter; Coverage Filter; executability
<!-- estudo:fim -->

Preprint que propõe gerar regras de qualidade de dados com modelos de linguagem locais a partir de tuplas sujas observadas e filtrá-las em quatro etapas automáticas (executabilidade, correção, generalização, redundância), para a ferramenta Great Expectations; está na proposta como o melhor modelo de protocolo para o braço K3 (regras propostas por LLM), embora sem etapa humana.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Data Quality Rule Generation with LLMs*. Anna-Christina Glock, Thomas Hütter (Software Competence Center Hagenberg), Johannes Fürnkranz, Wolfram Wöß (Johannes Kepler University Linz), Christine Dominka-Kiss (Austrian Post) e Lisa Ehrlinger (Hasso Plattner Institute). Preprint arXiv v1 (cs.LG), 05/09/2026; sem venue declarado | `[V]` PDF p. 1; API do arXiv (data de publicação 2026-09-05; 6 autores) |
| Link (DOI, arXiv ou página oficial) | [arXiv:2609.06053](https://arxiv.org/abs/2609.06053); código dos experimentos: [github.com/Anna-Christina-Glock/dq_rule_generation](https://github.com/Anna-Christina-Glock/dq_rule_generation) | `[V]` HTTP 200 em 2026-11-13; endereço do código citado nas pp. 6 e 12 |
| PDF local | `../referencias-pdf/Glock-2026-ledqer-regras-llm.pdf` (13 páginas; sha256 conferido contra o INDEX) | `[V]` |
| Estado da evidência | **preprint, sem revisão por pares**, sem replicação independente; dois autores (Ehrlinger e Wöß) são também autores da [pesquisa de ferramentas de 2022](Ehrlinger-2022-data-quality-tools.md), que o artigo cita. Os autores declaram uso de IA (Gemma-4 e Claude Pro) para gerar código e documentação e revisar partes do texto (p. 12) | `[V]` |

## 2. O que foi avaliado

- **Tarefa.** Dado um conjunto de tuplas sujas (cada uma com ao menos um erro), gerar com um LLM regras candidatas na sintaxe de uma ferramenta de regras e depois filtrá-las para obter um conjunto pequeno e preciso (p. 3-6). O cenário de partida é um erro que passou despercebido pela validação e causou falha adiante (p. 2).
- **O que valida.** Erros em valores ou tuplas de **uma tabela**, em nove tipos: valor ausente explícito (emv), valor ausente disfarçado (dmv), contradição (con), valor no campo errado (mfv), valor embutido (ebv), erro de grafia (spm), violação de domínio (dov), formato incorreto (ifo) e conjunto de caracteres incorreto (ics) (p. 2-3).
- **Como declara regras.** Em Great Expectations 1.9.1, como *expectations* em Python (por exemplo, `ExpectColumnValuesToMatchRegex(column, regex)`), em geral expressões regulares por coluna; o prompt inclui a lista de funções da ferramenta, com ou sem parâmetros, e pode pedir funções personalizadas (p. 3-5).
- **Níveis de severidade.** Não há. O parâmetro ajustável é o **limiar mínimo de precisão** do filtro de redundância (precisão 1 como padrão), uma troca entre cobertura e falsos positivos que o curador de dados poderia regular (p. 6, p. 9-10). `[V]`
- **Pipeline gerar-e-filtrar (p. 4-6).** Gerar: para cada tupla suja, um prompt com papel, tarefa, descrição do conjunto, tupla e sintaxe da ferramenta. Quatro filtros em cadeia: **sintático** (a regra é executável?), **correção** (a regra reaplicada à tupla que a originou pega o erro, sem falso positivo? Mede F1), **cobertura** (a regra generaliza para outras tuplas com o mesmo tipo de erro? Mede revocação; sem limiar mínimo) e **redundância** (cobertura gulosa sobre um conjunto de teste separado, usando só regras de precisão 1 por padrão).
- **Três variantes de informação dada ao LLM (p. 5).** *Dirty & Clean* (tupla suja e limpa; limite superior, que os autores dizem ser incomum na prática), *Dirty & Type* (tupla suja e o tipo de erro por coluna) e *Just Dirty* (só a tupla suja; o cenário mais realista).
- **Dados (Tab. 2, p. 6).** Beers (10 colunas, 2.410 tuplas sujas, 1 tipo de erro), Flights (7; 1.904; 3), Hospital (19; 407; 1), Tax (15; 6.000; 2), adaptados de Mahdavi et al. (benchmarks do Raha); e **PCI** (14; 6.000; 9 tipos), um conjunto **sintético** de contatos pessoais gerado a partir de endereços austríacos reais e poluído pelos autores com tipos de erro adicionais (p. 6).
- **Modelos (p. 6).** Três LLMs **locais**, em quatro GPUs A100: GLM-4.7-Flash (AWQ 4 bits), Qwen3-Coder-30B-A3B-Instruct (AWQ 4 bits) e Gemma-4-31B-it (FP8). Não há temperatura, semente nem prompt integral no texto (`[V]`, ausência); o código está no GitHub.
- **Humano.** Nenhuma etapa de geração ou filtragem usa julgamento humano: o gerador é o LLM e os quatro filtros são automáticos. O curador de dados (*data steward*) aparece só como premissa do cenário (ele identificou a tupla suja, p. 11) e como pessoa que poderia ajustar o limiar de precisão (p. 10). Não há estudo com usuários, taxa de aceite nem tempo por decisão. `[V]` (ausência no texto) Leitura nossa (`[I]`): TP, FP e FN do filtro de correção, a cobertura e o conjunto de teste exigem **rótulos de erro** (quais células estão sujas) nos conjuntos de referência.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| Executabilidade média de 91% (Qwen3-Coder), 93% (Gemma-4) e 61% (GLM-4.7-Flash) | Fração de regras candidatas sintaticamente corretas na ferramenta | Média sobre 30 células por modelo (5 conjuntos × 3 variantes de entrada × 2 variantes de sintaxe) | p. 7, Tab. 3 e §4.2 `[V]` (reproduzido, ver seção 8) |
| Executabilidade de 87,13% a 100% com parâmetros | Faixa que o texto cita para a sintaxe com parâmetros | idem | p. 7 e p. 9 `[V]` o texto; **não** bate com a Tab. 3 (seção 8) |
| **F1 médio de 0,66** | **F1 da etapa de correção**: para cada tupla suja, as regras executáveis geradas dela são reaplicadas **sobre essa mesma tupla**; acerto de célula suja = TP, célula limpa marcada = FP, célula suja não marcada = FN (Exemplo 3.3, p. 5, dá F1 = 0,5 com TP = 1, FP = 1, FN = 1) | Média por tipo de erro e por tipo de informação de erro, agrupando os 3 LLMs, as 3 variantes de entrada, os 5 conjuntos e as duas variantes de sintaxe (desvio máximo entre elas de 0,087); detalhe na seção abaixo | p. 8, §4.3 e Fig. 4; repetido em p. 9, §4.6 `[V]` o valor; o denominador exato é `[NV]` |
| F1 de 0,4 para contradições (con) e de 0,87 para valores embutidos (ebv) | Extremos do mesmo F1 por tipo de erro | idem; os dois tipos só existem no conjunto sintético PCI (Fig. 4 e Tab. 2) | p. 8, §4.3 `[V]` (leitura de que são só do PCI é `[I]`) |
| +0,33 de F1 ao dar o tipo e a coluna do erro, contra só a tupla suja | Ganho de *Dirty & Type* sobre *Just Dirty* | idem | p. 8 e p. 9 `[V]` |
| Revocação média de 0,88 (desvio 0,16) na etapa de cobertura; 0,58 (dov), 0,67 (con) e 0,84 (spm) nos tipos com muitas variantes | Fração das tuplas com o mesmo tipo de erro que a regra pega, depois de eliminados os falsos positivos | idem | p. 8, §4.4 `[V]`; §4.6 diz 0,87 e "dmv" em vez de "dov" (p. 10) |
| Conjunto final de 2 a 136 regras; com precisão 1, cobertura de ao menos 50% em 4 dos 5 conjuntos (exceto Tax); em Tax, 6 falsos positivos (0,007%) levam a 99,58% de cobertura; em Flights, relaxar a precisão dá +9% de cobertura com mais falsos positivos | Etapa de redundância, sobre conjunto de teste separado | PCI: 1.000.000 de tuplas, 25% sujas; demais: 5 dobras | p. 9-10, Fig. 7 `[V]` |
| 480.346 regras candidatas no total (soma das colunas "No. Rules") | Quantas regras os três modelos geraram | 30 células por modelo | p. 7, Tab. 3 `[I]` |

### Como ler o F1 de 0,66

- **Média sobre quê.** É a média do F1 da etapa de **correção**, agregada por tipo de erro e por variante de entrada, e depois resumida para todos os tipos (§4.3). Agrupa três modelos, cinco conjuntos, três variantes de informação e as duas variantes de sintaxe (com e sem parâmetros), cujas médias foram juntadas por serem parecidas (p. 8). A Fig. 4 mostra um ponto por (conjunto, variante, tipo de erro, modelo). O texto não diz se a média é por ponto, por tupla ou por tipo de erro (denominador `[NV]`).
- **Contra o que.** O F1 compara as células marcadas pelas regras de uma tupla com o gabarito **da própria tupla** que gerou as regras (p. 5, p. 8). É um teste de que a regra resolve o caso de origem, **não** de generalização (que é a cobertura, de 0,88) nem do desempenho do conjunto final (que é a Fig. 7).
- **Que dados.** Beers, Flights, Hospital e Tax (benchmarks do Raha, em inglês) e o PCI, **sintético** e poluído pelos próprios autores, com os 9 tipos de erro; os extremos de 0,4 e 0,87 aparecem só no PCI.
- **Que modelo.** Nenhum em particular: é a média dos três (Gemma-4, Qwen3-Coder, GLM-4.7-Flash, todos locais e quantizados). A ordem de correção relatada é Gemma-4 acima de Qwen3-Coder e GLM-4.7-Flash por último (p. 8); o F1 por modelo só aparece nos pontos da Fig. 4.
- **Que cenário.** Mistura *Dirty & Clean* (limite superior, incomum na prática segundo os autores), *Dirty & Type* e *Just Dirty* (o realista). O F1 do cenário realista é **menor que 0,66**: o texto afirma que dar tipo e coluna eleva o F1 em 0,33 sobre só a tupla suja (p. 8). O valor exato do *Just Dirty* só está nos pontos da Fig. 4 (`[NV]`).
- **Sem humano na decisão.** Gerar, filtrar e pontuar são automáticos; os rótulos de erro vêm dos conjuntos de referência. O F1 não mede aceite por um especialista, nem esforço, nem se uma regra é útil na carga seguinte.
- **Como os autores o interpretam.** Dizem que a geração de regras funciona bem em todos os tipos de erro (p. 8); é leitura deles, de um número que mistura cenários.

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Leitura das imagens em tamanho cheio. `[V]` é o que está impresso na imagem; `[I]` é leitura nossa. DQ é qualidade de dados. Nenhuma das duas imagens traz resultado numérico.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Fig. 1, o LeDQeR estende o conjunto de regras de uma ferrame](../referencias-md/imagens/f27876f017f562fd.png)](../referencias-md/imagens/f27876f017f562fd.png) | 1 (`f27876f0`) | Fig. 1, o LeDQeR estende o conjunto de regras de uma ferramenta de qualidade | Fluxo entre uma caixa azul do LeDQeR, a ferramenta de regras e o banco de dados, com envelopes que representam tuplas | `[V]` Caixa azul "LeDQeR: LLM-based DQ Rule Generation", com "(1) Generate" seguida de "(2) Filter". Ferramenta: "Rule-based Enterprise DQ Tool", com R = {r1, r2, ..., rm, rm+1, rm+2}, sendo rm+1 e rm+2 em negrito. "Data" é o cilindro. Do filtro sai {rm+1, rm+2}, que entra na ferramenta. Dois envelopes escuros saem da ferramenta e entram em "(1) Generate". Legenda: branco "clean"; rosa "dirty: errors detected by DQ tool"; escuro "dirty: errors not detected by DQ tool". `[I]` As tuplas sujas não detectadas (escuras) são as que alimentam a geração de regras novas | A legenda descreve o mesmo fluxo: tuplas sujas não detectadas vão ao pipeline de gerar e filtrar, que produz {rm+1, rm+2}; as cores dos envelopes e a legenda de cores não estão no texto |
| [![Fig. 3, arquitetura do LeDQeR](../referencias-md/imagens/f0125f640c2e7add.png)](../referencias-md/imagens/f0125f640c2e7add.png) | 5 (`f0125f64`) | Fig. 3, arquitetura do LeDQeR | Arquitetura em dois blocos, "Generate" e "Filter", com quatro filtros em sequência | `[V]` Entradas "DQ Rule Format R", "Prompt Template T", "LLM Model M" e "Train Dataset D"; "Rule Generation with LLM" produz C; "Syntactic Filter" (C′), "Correctness Filter" (C″), "Coverage Filter" (C‴) e "Redundancy Filter", que produz R. "Train Dataset D" alimenta a geração, o filtro de correção ("1 record per DQ rule") e o de cobertura ("all records with the same error type per DQ rule"); "Test Dataset DTEST" alimenta só o filtro de redundância. `[I]` Isso confere com a seção 2 desta ficha (redundância sobre conjunto de teste separado) | Legenda com C ⊇ C′ ⊇ C′′ ⊇ C′′′ até o conjunto final R; os rótulos das setas saíram soltos ("all records with the same error type", "rule") |

## 4. O que é comparado

- **Muda:** o modelo (3), a variante de informação (3), a variante de sintaxe (2), o conjunto de dados (5), o tipo de erro (9) e, no filtro de redundância, o limiar de precisão (p. 9).
- **Não muda:** a ferramenta (Great Expectations 1.9.1), o prompt-base em quatro seções (papel e tarefa, tupla, sintaxe da ferramenta, descrição) e a cadeia de filtros.
- **Não compara:** o método com outros geradores de regras (Xie et al., Schneider), porque as entradas e saídas diferem e, segundo os autores, uma comparação quantitativa direta não é significativa (p. 11); nem com regras escritas por especialista; nem com detectores diretos por LLM (a ressalva sobre dados pessoais está na p. 1). O único contraste interno relatado em números é o ganho de +0,33 de *Dirty & Type* sobre *Just Dirty*.

## 5. Limites declarados pelos autores

- Os filtros podem descartar regras específicas, de baixa revocação, que seriam úteis; por isso não se fixou mínimo de revocação (p. 6).
- Relação inversa ocasional entre correção inicial e generalização (p. 11).
- Tipos com muitas variantes (dov, con, spm, dmv) generalizam pior (p. 8-9).
- Os autores dizem que, na prática, um conjunto de teste curado e pequeno bastaria para a etapa de redundância, mas isso não foi testado (p. 6).
- Trabalho futuro: descrições em linguagem natural das regras e detecção automática do tipo de erro (p. 12).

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

O estudo apresenta o LeDQeR, que usa um LLM para gerar regras de qualidade de dados a partir de tuplas sujas e as filtra em quatro etapas, para a ferramenta baseada em regras Great Expectations. O material são cinco bases, entre elas uma base sintética de contatos pessoais (PCI) e quatro bases adaptadas de Mahdavi et al.

### Conclusões do estudo

- O LeDQeR gera regras corretas e que generalizam a partir apenas de tuplas sujas. (p. 11: «Our evaluation across five datasets demonstrates that LeDQeR generates correct and generalizable rules from dirty tuples alone.»)
- Informar só o tipo e a localização do erro já melhora bastante o desempenho em cenários reais. (p. 11: «Importantly for real-world scenarios, the error type and location alone are sufficient to significantly improve performance.»)
- Modelos de maior capacidade superam os leves e os especializados em código à medida que a complexidade do erro cresce. (p. 11: «Interestingly, higher-capacity general-purpose models outperform lightweight or coding-specialized models as error complexity increases.»)
- A qualidade inicial de uma regra nem sempre acompanha sua capacidade de generalização. (p. 11: «Finally, we observed an occasional inverse relationship between initial rule correctness and generalizability.»)

### Subpergunta 1: tarefas e automação

- Um LLM gera automaticamente regras candidatas a partir de uma tupla suja observada, na sintaxe de uma ferramenta baseada em regras. (p. 1: «First, a large language model (LLM) generates candidates rules from an observed dirty data tuple for a given rulebased DQ tool syntax.»)
- A etapa de redundância remove regras duplicadas e sobrepostas com um algoritmo guloso de cobertura. (p. 6: «The redundancy filter removes duplicated and overlapping rules by using a greedy covering algorithm to reduce the learned rules to a minimal rule set that collectively covers all errors of an error type \[12\].»)
- Como trabalho futuro, pretende-se detectar automaticamente o tipo de erro de uma tupla suja. (p. 12: «Furthermore, we aim to explore methods for automatically detecting the error type of a given dirty tuple.»)

### Subpergunta 2: arquiteturas

- Quatro filtros refinam as regras candidatas: executabilidade, correção, generalização e redundância. (p. 2: «In the filter step, the candidate rules are progressively refined with respect to (i) executability, (ii) correctness, (iii) generalizability, and (iv) redundancy»)
- Segundo o texto, outros métodos de aprendizado de regras têm dificuldade com contexto semântico e costumam exigir dados rotulados. (p. 2: «In contrast to traditional rule-learning methods \[5, 44\], which struggle to capture semantic context and frequently require labeled data»)
- Segundo o texto, outros trabalhos que aplicam LLMs direto aos dados são eficazes em erros semânticos, mas custam caro em escala. (p. 1: «While effective especially for semantic and context-dependent error types, these approaches require passing the data through the LLM, which is computationally expensive at the scale of enterprise data»)
- Os experimentos usam três LLMs locais, acessados pelo cliente Python da OpenAI. (p. 6: «To interface with the three selected local LLMs, we utilized the OpenAI Python client»)

### Subpergunta 3: papel das pessoas

- Nas empresas, especialistas do domínio especificam as regras das ferramentas de qualidade de dados baseadas em regras. (p. 1: «Companies often employ rule-based enterprise data quality (DQ) tools, which allow domain experts to specify rules to validate the data over time.»)
- Segundo o texto, outras ferramentas usam LLMs para traduzir descrições em regras, mas a criação das regras segue manual. (p. 2: «While some enterprise DQ tools recently integrate LLMs to translate natural-language descriptions into rules \[36\], the rule creation itself remains a manual process»)
- Filtrar e ordenar regras por precisão permite ao data steward ajustar o conjunto de regras à tolerância a falsos positivos. (p. 9: «This supports our design choice to filter and rank rules by precision, allowing data stewards to adapt the rule set to different error characteristics and tolerance levels.»)

### Subpergunta 4: qualidade e proveniência

- Quatro filtros garantem executabilidade, correção e generalização das regras, e evitam redundância. (p. 1: «Second, we apply four filter techniques that ensure the (i) executability, (ii) correctness, and (iii) generalizability, and avoid (iv) redundancy of the generated rules.»)
- Como falsos positivos são caros, a precisão é a métrica principal do filtro de redundância. (p. 6: «Since false positives are costly in practice, precision is the primary filter metric.»)
- Sem limiar mínimo de recall, prioriza-se a cobertura máxima e evita-se descartar regras muito específicas. (p. 6: «In the current implementation of LeDQeR, we do not set a minimum recall threshold to prioritize maximum coverage and avoid the risk of filtering highly specific rules.»)
- Segundo o texto, o regulamento europeu de IA exige que dados de treino, validação e teste sejam relevantes, representativos, sem erros e completos. (p. 1: «Beyond these technical considerations, DQ has also become a regulatory obligation: the EU AI Act mandates that training, validation, and test data of high-risk AI systems must be relevant, representative, free of …»)

### Subpergunta 5: avaliação

- A avaliação experimental sugere que o LeDQeR produz conjuntos de regras eficazes e compactos. (p. 1: «An extensive experimental evaluation suggests that LeDQeR is able to produce effective and compact rule sets for various datasets and error types.»)
- Na etapa de cobertura, o recall médio das regras foi de 0,88 em outras instâncias do mesmo tipo de erro. (p. 8: «Figure 5 shows that regardless of the specific type of error information provided, the rules demonstrate similar generalizability over other instances of the same type, achieving a mean recall of 0.88»)
- Em média, a geração de regras funcionou bem em todos os tipos de erro, com F1 médio de 0,66. (p. 8: «Overall, the rule generation works well across all error types, with a mean F1 of 0.66,»)
- Com nomes de regra e parâmetros válidos, a executabilidade ficou entre 87,13% e 100%. (p. 9: «Our experiments show that an LLM is able to generate syntactically correct rules with executability rates ranging from 87.13% to 100% when provided with both rule names and valid parameters.») **Nota da conferência:** a Tabela 3 tem valores com parâmetros abaixo dessa faixa; o texto e a tabela do estudo divergem (p. 7).

### Subpergunta 6: lacunas

- Tipos complexos, como contradições, tiveram desempenho menor, apesar de um F1 médio de 0,66. (p. 9: «Generally speaking, the rule generation works well across most error types, yielding a mean F1 score of 0.66, although complex error types such as contradictions showed lower performance»)
- Mesmo com generalização em todos os tipos de erro, o desempenho cai em erros com várias variantes, como dov. (p. 8: «Even though the generalization works for all error types, performance is notably lower for those with multiple variants, such as dov»)
- Definir regras para erros semânticos é mais difícil do que para erros sintáticos. (p. 4: «Second, defining rules for semantic error types (e.g., “empty” refers to a missing value) is more difficult than for syntactic error types»)

### O que foi medido

- Executabilidade das regras geradas (sintaxe correta), faixa entre as configurações: 87.13% a 100% (regras com nomes e parâmetros válidos) (p. 9: «Our experiments show that an LLM is able to generate syntactically correct rules with executability rates ranging from 87.13% to 100% when provided with both rule names and valid parameters.») **Nota da conferência:** a Tabela 3 tem valores com parâmetros abaixo dessa faixa; o texto e a tabela do estudo divergem (p. 7).
- F1 médio da geração de regras, por tipo de erro: 0.66 (todos os tipos de erro) (p. 8: «Overall, the rule generation works well across all error types, with a mean F1 of 0.66,»)
- Recall médio das regras, na etapa de cobertura: 0.88 (outras instâncias do mesmo tipo de erro) (p. 8: «Figure 5 shows that regardless of the specific type of error information provided, the rules demonstrate similar generalizability over other instances of the same type, achieving a mean recall of 0.88»)
- Cobertura de tuplas sujas com precisão 1, conjunto final de regras: 50% ou mais (quatro de cinco bases não vistas) (p. 10: «The evaluation of the redundancy filter demonstrates that at a precision of 1 the reduced rule set achieves at least 50% coverage of the dirty tuples across four of the five unseen datasets.»)

### Antes e depois dos LLMs

- Segundo o texto, métodos tradicionais de aprendizado de regras têm dificuldade com contexto semântico e pedem dados rotulados; os LLMs são apresentados como alternativa que usa conhecimento pré-treinado. (p. 2: «In contrast to traditional rule-learning methods \[5, 44\], which struggle to capture semantic context and frequently require labeled data, LLMs leverage pretrained knowledge and semantic reasoning capabilities»)
- Segundo o texto, algumas ferramentas já usam LLMs para traduzir descrições em regras, mas a criação das regras segue manual. (p. 2: «While some enterprise DQ tools recently integrate LLMs to translate natural-language descriptions into rules \[36\], the rule creation itself remains a manual process»)

### Limites

- Não há limiar mínimo de recall, o que pode manter regras pouco gerais, para não descartar regras específicas. (p. 6: «In the current implementation of LeDQeR, we do not set a minimum recall threshold to prioritize maximum coverage and avoid the risk of filtering highly specific rules.»)
- A regra gerada para cidades é geral demais: não pega cidades com umlaut, hífen ou várias palavras. (p. 9: «However, the rule does not generalize to all Austrian city names: cities containing umlauts (e.g., “ö”, “ü”, “ä”), hyphens, or multiple words (e.g., “Hagenberg im Mühlkreis”) are not detected, making the rule overly …»)
- O desempenho cai em erros com várias variantes, como dov, mesmo com generalização em todos os tipos. (p. 8: «Even though the generalization works for all error types, performance is notably lower for those with multiple variants, such as dov»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
