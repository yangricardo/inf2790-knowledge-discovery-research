---
titulo: Ficha de leitura: Li et al. (2023), BIRD: benchmark de texto-para-SQL com bancos grandes e sujos
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Li et al. (2023), BIRD: benchmark de texto-para-SQL com bancos grandes e sujos"
description: "Artigo do NeurIPS 2023 (trilha de conjuntos de dados e benchmarks) que apresenta o BIRD, um conjunto de 12.751 pares pergunta-SQL sobre 95 bancos grandes, com valores sujos, conhecimento externo…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2305.03111"
  - resource: "https://doi.org/10.52202/075280-1835"
  - resource: ../referencias-md/Li-2023-bird-text2sql.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Li et al. (2023), BIRD: benchmark de texto-para-SQL com bancos grandes e sujos

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2305.03111](https://arxiv.org/pdf/2305.03111) (endereço deduzido do número arXiv; o PDF de lá pode ser outra versão) · **DOI:** [https://doi.org/10.52202/075280-1835](https://doi.org/10.52202/075280-1835) · **Página do artigo:** [https://arxiv.org/abs/2305.03111](https://arxiv.org/abs/2305.03111)
>
> **Texto extraído:** [`referencias-md/Li-2023-bird-text2sql.md`](../referencias-md/Li-2023-bird-text2sql.md) (marker-fast; 28 páginas, 24 tabelas, 1 imagem) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Li-2023-bird-text2sql.pdf`, SHA-256 `5cdc69d8a7fb…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.CL
<!-- estudo:fim -->

Artigo do NeurIPS 2023 (trilha de conjuntos de dados e *benchmarks*) que apresenta o BIRD, um conjunto de 12.751 pares pergunta-SQL sobre 95 bancos grandes, com valores sujos, conhecimento externo escrito por humanos e medida de eficiência. Está na proposta pelo contraste **GPT-4 com 54,89% contra 92,96% humano**; esta ficha confirma esses dois números no texto e diz sob quais condições valem.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Can LLM Already Serve as A Database Interface? A BIg Bench for Large-Scale Database Grounded Text-to-SQLs*. Jinyang Li, Binyuan Hui, Ge Qu e outros 14 autores (17 no total) (HKU, Alibaba DAMO, Tsinghua, MIT CSAIL e outros). NeurIPS 2023, *Datasets and Benchmarks Track*; PDF local = arXiv v3, 15/11/2023, 28 páginas | `[V]` PDF p. 1; Crossref e API do arXiv (consulta de 2026-11-13) |
| Link (DOI, arXiv ou página oficial) | [arXiv 2305.03111](https://arxiv.org/abs/2305.03111); DOI dos anais do NeurIPS 36: [10.52202/075280-1835](https://doi.org/10.52202/075280-1835) (Crossref: pp. 42330-42357; `doi.org` redireciona para a `proceedings.com`); *leaderboard* em `bird-bench.github.io` (citado na p. 1; não aberto) | `[V]` |
| PDF local | `../referencias-pdf/Li-2023-bird-text2sql.pdf` (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | Revisado por pares (NeurIPS, trilha de *datasets*); resultados dos autores do *benchmark*. O PDF é a v3 do arXiv (posterior à v1 de maio de 2023); a igualdade entre os números da v3 e os dos anais não foi conferida `[NV]` | `[V]` / `[NV]` |

## 2. O que foi avaliado

- **Tarefa.** Texto-para-SQL: converter uma pergunta em linguagem natural numa consulta executável sobre um banco, **dado o esquema, os valores do banco e, em algumas condições, uma frase de conhecimento externo escrita por humano** (*evidence*). `[V]` pp. 2-4.
- **Base.** 12.751 pares pergunta-SQL, 95 bancos, 33,4 GB, 37 domínios profissionais (resumo, p. 1); média de 7,3 tabelas e 549 mil linhas por banco (Tabela 1, p. 5). Bancos de três origens: 32% do Kaggle, 48% do repositório CTU Prague e 20% construídos a partir de tabelas abertas com esquema padronizado. Divisão por bancos: 69 de treino, 11 de desenvolvimento e 15 de teste (p. 3); instâncias: 9.428, 1.534 e 1.789 (apêndice, p. 17). **O conjunto de teste é oculto**; os resultados de teste vêm da submissão ao *leaderboard*. `[V]`.
- **Quem escreveu.** Perguntas e SQL por anotadores contratados após prova de seleção (crowdsourcing): perguntas com um arquivo de descrição do banco e uma frase de conhecimento externo (quatro tipos: raciocínio numérico, conhecimento de domínio, sinônimos e ilustração de valores); SQL por **anotação cega dupla** (dois anotadores independentes, resultados executados e comparados; divergentes passam por especialistas até consenso), mais exame por especialistas. `[V]` pp. 3-4.
- **Modelos.** Ajustados (T5-Base, T5-Large, T5-3B) e *in-context* (PaLM-2, Codex, ChatGPT, Claude-2, GPT-4 `gpt-4-32k`), todos *zero-shot* com prompt do tipo programação; temperatura 0 nos modelos de linguagem; mais DIN-SQL com GPT-4. O conhecimento externo é concatenado à pergunta e ao esquema. `[V]` pp. 7 e 22.
- **Métricas.** *Execution Accuracy* (EX): proporção de exemplos em que o resultado da SQL prevista é idêntico ao da SQL de referência; *Valid Efficiency Score* (VES): eficiência relativa (tempo de execução) das SQL válidas. `[V]` p. 6.
- **Execuções.** Uma passagem por configuração, sem intervalo de confiança descrito `[NV]`.

## 3. Os números e o que cada um mede

Tabela 2 (p. 7), EX em %, linhas selecionadas. Colunas: desenvolvimento sem conhecimento, desenvolvimento com conhecimento, teste sem conhecimento, teste com conhecimento. `[V]`

| Modelo | Dev sem | Dev com | Teste sem | **Teste com** |
|---|---|---|---|---|
| T5-3B (ajustado) | 10,37 | 23,34 | 11,17 | 24,05 |
| ChatGPT | 24,05 | 37,22 | 26,77 | 39,30 |
| Claude-2 | 28,29 | 42,70 | 34,60 | 49,02 |
| **GPT-4** | 30,90 | 46,35 | 34,88 | **54,89** |
| GPT-4 + DIN-SQL | n/d | 50,72 | n/d | 55,90 |
| **Desempenho humano** | n/d | n/d | 72,37 | **92,96** |

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| **54,89%** (GPT-4) | EX do GPT-4 (`gpt-4-32k`), *zero-shot*, no conjunto de **teste oculto**, **com** a frase de conhecimento externo por pergunta | teste, com conhecimento | resumo p. 1; introdução p. 2; p. 7, Tabela 2 `[V]` |
| **92,96%** (humano) | EX dos anotadores humanos, no teste, com conhecimento externo (72,37% sem conhecimento) | teste | resumo p. 1; introdução p. 2; p. 7, Tabela 2 `[V]` |
| 34,88% e +20,01 | O mesmo GPT-4 **sem** o conhecimento externo, e o ganho que o conhecimento dá (em pontos) | teste | p. 7, Tabela 2 `[V]` |
| 46,35% e 30,90% | O GPT-4 no conjunto de desenvolvimento, com e sem conhecimento | dev | p. 7, Tabela 2 `[V]` |
| 55,90% | GPT-4 com DIN-SQL (valor de teste, com conhecimento), o melhor da tabela | teste | p. 7, Tabela 2 `[V]` |
| Spider contra BIRD (figura) | A mesma EX dos mesmos modelos, com conhecimento, no desenvolvimento: ChatGPT 72,1 (Spider) contra 37,2 (BIRD); DIN-SQL 82,8 contra 50,7. Valores lidos do texto do gráfico | dev | p. 8, Figura 6 `[V]` (leitura do gráfico) |
| 41,6%; 40,8%; 17,6% | Causas dos erros do ChatGPT em 500 casos de erro sorteados: ligação errada de esquema; má compreensão do conteúdo do banco; má compreensão do conhecimento externo | | pp. 9-10 `[V]` |

**Como foi medido o humano.** Todos os dados foram divididos em 10 lotes; os 8 primeiros viram treino e desenvolvimento e serviram de aprendizado para os anotadores; os 2 últimos formaram o teste. O primeiro desempenho de cada anotador nesse teste, sem interrupção nem ajuda e com todos os erros mantidos, é o desempenho humano. Só depois a dupla anotação cega corrige as SQL e define a referência. `[V]` apêndice B.9, p. 26. O número de exemplos resolvidos pelos humanos e o de anotadores não constam `[NV]`.

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Uma imagem lida em tamanho cheio. `[V]` é o que está impresso na imagem; `[I]` é leitura nossa. O número da figura vem da legenda do texto extraído.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Fig. 6, c649747a](../referencias-md/imagens/c649747ae1ae486d.png)](../referencias-md/imagens/c649747ae1ae486d.png) | 8 | Fig. 6, `c649747a` | Gráfico de barras horizontais pareadas: a EX (execution accuracy, acurácia de execução) dos mesmos modelos no desenvolvimento do SPIDER e do BIRD | `[V]` Legenda de cores "SPIDER" (azul claro) e "BIRD" (azul escuro). Categorias, de cima para baixo: "GPT-4 + DIN-SQL", "ChatGPT", "Codex", "T5-3B", "T5-Large", "T5-Base". Sem rótulo de valor e sem eixo numérico no arquivo de imagem (o fundo transparente aparece preto). `[I]` Em todos os seis pares a barra do SPIDER é mais longa que a do BIRD. Os valores estão na camada de texto do PDF (p. 8), fora do arquivo de imagem, na ordem SPIDER e BIRD: primeira linha ("DIN-SQL" no PDF) 82,8 e 50,7; ChatGPT 72,1 e 37,2; Codex 74,1 e 34,4; T5-3B 71,5 e 23,3; T5-Large 69,3 e 19,8; T5-Base 57,9 e 11,5. `[I]` O comprimento das barras é proporcional a esses valores numa escala única (conferido nos seis pares) | Legenda "The EX results of the same baseline models on the SPIDER and BIRD dev set" e valores soltos e truncados misturados à prosa da seção 6.3 (por exemplo 82.8, 74.1, 71.5, 69.3); a seção 3 desta ficha já traz os pares do ChatGPT e do DIN-SQL |

## 4. O que é comparado

- **Com contra sem conhecimento externo** (colunas da Tabela 2): muda a presença da frase de conhecimento por pergunta (fórmulas, sinônimos, mapeamento de valores); não muda modelo, esquema, valores e métrica. `[V]` p. 7.
- **GPT-4 contra humano:** muda **quem** responde; os humanos são os próprios anotadores treinados do *benchmark*, com a mesma frase de conhecimento. `[V]` p. 26.
- **Desenvolvimento contra teste:** bancos diferentes (11 contra 15), o teste oculto. `[V]` p. 3.
- **Spider contra BIRD:** os mesmos modelos, com conhecimento e o mesmo prompt; muda a base (valores grandes e sujos, conhecimento externo). `[V]` p. 8.

## 5. Limites declarados pelos autores

Seção 8 (p. 10):

- o processo de anotação é caro em trabalho humano; sugerem anotação assistida por IA, como o GPT-4, para reduzir o esforço `[V]`;
- o SQLite, escolhido por ser amigável, dificulta obter planos de execução para medir eficiência com precisão e adaptar dialetos; versões em PostgreSQL e MySQL são trabalho futuro `[V]`.

Os autores **não** discutem erros residuais de anotação do *benchmark* nem o risco de os humanos serem a mesma população que o construiu `[V]` (ausência).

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
