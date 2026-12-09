---
titulo: "Ficha de leitura: Lippolis et al. (2025), Ontology Generation using Large Language Models (Ontogenia e Memoryless CQbyCQ)"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Lippolis et al. (2025), Ontology Generation using Large Language Models (Ontogenia e Memoryless CQbyCQ)"
description: "Estudo que compara duas técnicas de prompt (Memoryless CQbyCQ e Ontogenia) para gerar rascunhos de ontologia OWL a partir de histórias de usuário e questões de competência (CQs), avaliados por…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2503.05388"
  - resource: "https://doi.org/10.1007/978-3-031-94575-5_18"
  - resource: ../referencias-md/Lippolis-2025-ontology-generation-llm.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Lippolis et al. (2025), Ontology Generation using Large Language Models (Ontogenia e Memoryless CQbyCQ)

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2503.05388](https://arxiv.org/pdf/2503.05388) · **DOI:** [https://doi.org/10.1007/978-3-031-94575-5_18](https://doi.org/10.1007/978-3-031-94575-5_18) · **Página do artigo:** [https://arxiv.org/abs/2503.05388](https://arxiv.org/abs/2503.05388)
>
> **Texto extraído:** [`referencias-md/Lippolis-2025-ontology-generation-llm.md`](../referencias-md/Lippolis-2025-ontology-generation-llm.md) (marker-fast; 20 páginas, 3 tabelas, 4 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Lippolis-2025-ontology-generation-llm.pdf`, SHA-256 `68b551c49e5c…`
>
> **Palavras-chave** declaradas pelo artigo: Ontology; Large Language Models; Ontology Engineering; arXiv cs.AI
<!-- estudo:fim -->

Estudo que compara duas técnicas de prompt (Memoryless CQbyCQ e Ontogenia) para gerar rascunhos de ontologia OWL a partir de histórias de usuário e questões de competência (CQs), avaliados por cobertura de CQs, pitfalls do OOPS!, elementos supérfluos e revisão de especialistas. Está na proposta como a referência direta da condição **G2** (ontologia gerada por LLM guiado por CQs) do experimento 1, e é a fonte dos números "91% e 84%" que chegaram aos slides.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | Lippolis, Saeedizade, Keskisärkkä, Zuppiroli, Ceriani, Gangemi, Blomqvist, Nuzzolese. *Ontology Generation using Large Language Models*. Preprint arXiv v1 (07/03/2025); capítulo de livro em Lecture Notes in Computer Science, Springer, 2025, pp. 321-341 (o repositório do código diz "apresentado no ESWC 2025") | `[V]` PDF p. 1; Crossref (10.1007/978-3-031-94575-5_18); API do GitHub |
| Link (DOI, arXiv ou página oficial) | [DOI](https://doi.org/10.1007/978-3-031-94575-5_18); [arXiv 2503.05388](https://arxiv.org/abs/2503.05388); código e material: [dersuchendee/Onto-Generation](https://github.com/dersuchendee/Onto-Generation) (sem licença declarada na API do GitHub) | `[V]` |
| PDF local | `../referencias-pdf/Lippolis-2025-ontology-generation-llm.pdf` (sha256 no [INDEX](../referencias-pdf/INDEX.md)); é o **arXiv v1** (20 páginas), não a versão de 21 páginas dos anais | `[V]` |
| Estado da evidência | Anais de conferência (LNCS), com revisão por pares presumida `[NV]`; li o preprint v1, que pode diferir do publicado. Sem replicação independente que eu tenha encontrado. Resultados dos próprios autores, em inglês, uma execução por configuração `[I]` | `[V]` / `[NV]` |

## 2. O que foi avaliado

**Ficha técnica (o que entra, o que sai, onde roda o LLM).**

| Aspecto | Conteúdo | Evidência |
|---|---|---|
| Entrada | História de usuário ("ontology story") e CQs. Na Ontogenia entram também padrões de projeto de ontologia (ODPs) injetados no prompt e a saída anterior. **Não há esquema relacional nem dado de instância** | `[V]` p. 7-8 |
| Saída | Ontologia OWL em sintaxe Turtle (módulo mínimo por história); a Ontogenia pede também rótulos, comentários, inversas e indivíduos | `[V]` p. 7-8 |
| LLM | GPT-4 (1106) como principal; também o1-preview e Llama-3.1-405B-Instruct no experimento incremental. Temperatura e penalidades em zero para o GPT-4; padrão dos provedores nos outros | `[V]` p. 6, 9 |
| Onde roda e o que sai da máquina | GPT-4 e o1 por API da OpenAI (créditos do programa de acesso de pesquisadores da OpenAI, p. 15). Onde o Llama rodou não é dito. Saem do ambiente os textos de requisitos (história, CQs, ODPs); o artigo não trata de privacidade | `[V]` p. 9, 15; `[NV]` para o Llama |
| Quem avaliou | (i) cobertura de CQs: dois engenheiros de ontologia que conferiram o julgamento um do outro, com conflitos resolvidos por discussão; (ii) revisão qualitativa: dois engenheiros de conhecimento, independentes e não envolvidos na geração, com kappa de Cohen 0,61 | `[V]` p. 9-10 |

**Tarefa e base.** Gerar o módulo mínimo de ontologia que atende às CQs de cada história. Base construída pelos autores: 10 ontologias, **100 CQs distintas** e 29 histórias de usuário, de quatro projetos reais de web semântica (Polifonia, Onto-DESIDE, WHOW, IKS) e três ontologias educacionais (o conjunto "SemanticWebCourse": três histórias, 15 CQs cada). Composição por tipo de CQ: propriedade de dado 10, propriedade de objeto 25, reificação 62, restrições 3. Cada CQ tem um módulo mínimo de referência, extraído das ontologias originais e conferido por dois autores. Como linha de base humana, soluções de alunos de mestrado em computação sem experiência prévia em ontologias (primeira e última submissões) `[V]` p. 5-7.

**Dois modos de geração.** *Independente*: cada CQ com a sua história, GPT-4-1106, **todo o conjunto** (p. 9). *Incremental*: todas as CQs de uma história geram uma única ontologia; só no conjunto SemanticWebCourse (3 histórias, 45 CQs), com três LLMs; compara com o CQbyCQ original (GPT-4) e com os alunos (p. 9, 11).

**Métricas** `[V]` p. 5, 9-10: proporção de CQs **modeladas** (definição abaixo); pitfalls críticos do OOPS! (só no incremental); taxa de elementos supérfluos (classes, propriedades de objeto e de dado não usadas em nenhuma SPARQL de validação), contada à mão; análise qualitativa dos especialistas (só nas melhores saídas aberta e fechada, Llama e o1-preview). Os autores dizem que, por falta de recursos e tempo, nem toda a avaliação foi feita sobre todo o conjunto (p. 9). Não há repetições com sementes nem teste estatístico nas passagens que li `[I]`.

## 3. Os números e o que cada um mede

**O que é "modelada" (p. 5).** Uma CQ conta como *modelada* quando a ontologia tem todos os elementos (classes e propriedades) necessários para **escrever** a consulta SPARQL que a verifica, **sem avaliar a qualidade** da modelagem nem se a consulta, executada, devolveria a resposta certa. Um *problema menor* é a falta de **uma** única propriedade (de objeto ou de dado) cuja adição tornaria a CQ modelada. Um elemento *supérfluo* é uma classe ou propriedade nomeada que nenhuma SPARQL de validação usa.

| Número | O que mede (definição da métrica) | Condição | Onde |
|---|---|---|---|
| **0,91** (Memoryless CQbyCQ) e **0,84** (Ontogenia) | Proporção de CQs modeladas, contando "problema menor" como **não** modelada | Geração independente, GPT-4-1106, base inteira (100 CQs) | p. 12; definição p. 5 |
| 0,94 e 0,89 | Igual, **ignorando** problemas menores | idem | p. 12 |
| 0 e 0,66 | Proporção nas CQs "complexas" | idem | p. 12 |
| Tabela 1 (OOPS!) | Contagem de pitfalls **críticos** por tipo, somadas as três histórias. Os mais frequentes: P19, vários `domain` ou `range` na mesma propriedade (Memoryless: GPT-4 23, Llama 32, o1 1; Ontogenia: GPT-4 4, Llama 15, o1 0); P05, inversas erradas (Memoryless Llama 25); P06, ciclos na hierarquia (Ontogenia o1 11) | Geração incremental, SemanticWebCourse | p. 11 |
| Tabela 2 | % de elementos supérfluos por história. O CQbyCQ original (GPT-4) tem as menores taxas (0 a 28,5%); o Llama fica perto de 40% | Geração incremental | p. 13 |
| Tabela 3 | Adequação da modelagem por CQ pelos dois especialistas (média). Ontogenia com o1-preview: Música 0,96, Teatro 1,0, Hospital 1,0; Memoryless com o1: 0,9, 0,73, 0,73; Ontogenia com Llama: 0,86, 0,63, 0,66; Memoryless com Llama: 0,6, 0,66, 0,63. O título diz "%", mas os valores estão em escala 0 a 1 | Geração incremental; só Llama e o1 | p. 14 |
| Figura 3 | Proporção de CQs modeladas na geração incremental, por LLM e técnica, contra os alunos; "IG" = ignorando problemas menores. Os valores estão impressos sobre as barras do gráfico e foram transcritos na subseção "Figuras e tabelas em imagem", logo abaixo | Incremental | p. 12 `[V]` |

**Os "91% e 84%" em uma frase** `[V]`: de cada 100 CQs (cada uma gerada isoladamente com GPT-4), a ontologia gerada continha os elementos para montar a consulta de validação em 91 casos com o Memoryless CQbyCQ e 84 com a Ontogenia; "correto" aqui é **cobertura de elementos**, aferida por duas pessoas, e não exatidão da ontologia nem das respostas. As contagens absolutas não são dadas; ver seção 8.

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Todos os rótulos estão em inglês, como impressos. CQ é pergunta de competência; ODP é padrão de projeto de ontologia; IG é "ignorando problemas menores".

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Figura 1 (b4ba64b6)](../referencias-md/imagens/b4ba64b6a2834876.png)](../referencias-md/imagens/b4ba64b6a2834876.png) | 8 | Figura 1 (`b4ba64b6`) | fluxo das duas técnicas de geração, a sem memória em cima e a Ontogenia embaixo | `[V]` entrada comum, caixa "Ontology Story & CQs". Em cima ("Memoryless CQbyCQ"): CQ1, CQ2, ..., CQn, cada uma com um bloco "Prompt-LLM" e um arquivo (OWL1 file, OWL2 file, ..., OWLn file); as saídas se juntam num único "OWL file". Embaixo ("Ontogenia"): a mesma cadeia, com uma entrada "ODP" que alimenta os blocos "Prompt-LLM", os arquivos OWL1 a OWLn indo para uma caixa "Memory" e dela para o "OWL file", com uma linha verde que sai de "Memory" e volta à entrada dos "Prompt-LLM". Sem números | só a legenda ("Illustration of Memoryless CQbyCQ (top part) and Ontogenia (bottom part)") e a descrição em texto de que a Ontogenia usa ODPs e a saída anterior |
| [![Figura 2 (afe7fed9)](../referencias-md/imagens/afe7fed9c2914bae.png)](../referencias-md/imagens/afe7fed9c2914bae.png) | 10 | Figura 2 (`afe7fed9`) | os dois modos de geração (em cima) e os quatro passos de avaliação (embaixo) | `[V]` geração independente: "CQ" e "Story", "Prompting Technique", "LLM", "OWL file". Geração incremental: "CQs" e "Story", "Prompting Technique", "LLM", losango "Finish modelling?", "Yes" para "OWL file" e "No" (seta vermelha) de volta a "Prompting Technique". Avaliação: "OWL file" para "SPARQL Generation", daí "CQ verification" e "Modelling Score"; "Counting superfluous components" para uma tabela com as colunas "Superfluous Named Classes", "Superfluous OPs" e "Superfluous DPs" (células vazias); "Expert Evaluation"; logotipo do OOPS! para "OOPS! Results". Sem números | a legenda explica os dois modos e os quatro passos; o texto extraído já traz a legenda e as definições das métricas; a imagem só organiza as saídas, sem valores |
| [![Figura 3 (70cc9973)](../referencias-md/imagens/70cc99735942bed0.png)](../referencias-md/imagens/70cc99735942bed0.png) | 12 | Figura 3 (`70cc9973`) | gráfico de barras de 18 barras: proporção de CQs modeladas na geração incremental do conjunto SemanticWebCourse, por LLM e técnica, contra as entregas dos alunos | `[V]` título "Proportion of Modeled CQs by considering and ignoring minor issues (IG)". Eixo vertical com tiques de 0.6 a 1.0; **o eixo não parte de zero**. Rótulo impresso sobre cada barra. Sem ignorar problemas menores: GPT-4 CQbyCQ 0.73; GPT-4 memlessCQbyCQ 0.93; GPT-4 Ontogenia 0.86; Llama* memlessCQbyCQ 0.82; Llama* Ontogenia 0.82; o1-preview memlessCQbyCQ 0.93; o1-preview Ontogenia 1.00; Student First Submissions 0.62; Student Last Submissions 0.83. Ignorando (IG): GPT-4 CQbyCQ 0.89; GPT-4 memlessCQbyCQ 1.00; GPT-4 Ontogenia 0.93; Llama* memlessCQbyCQ 0.93; Llama* Ontogenia 0.88; o1-preview memlessCQbyCQ 0.97; o1-preview Ontogenia 1.00; Student First Submissions IG 0.71; Student Last Submissions IG 0.87. "Llama*" é o Llama-3.1-405B-instruct-bf16 (legenda). Sem barras de erro nem número de execuções. `[I]` contra as últimas entregas dos alunos (0.83), as duas técnicas com Llama* ficam em 0.82, abaixo; contra as primeiras entregas (0.62), todas as barras de LLM ficam acima. Com IG, Llama* Ontogenia 0.88 e memlessCQbyCQ 0.93 passam as últimas entregas (0.87) por 0.01 e 0.06 | o texto diz que a Ontogenia com o1-preview é a melhor combinação e que as duas técnicas, com qualquer LLM, superaram as entregas dos alunos por uma margem perceptível; não traz nenhum dos valores. A ficha (seção 3) registra que os valores só estavam no gráfico: estão impressos nele |
| [![Figura 4 (1d5ffe8e)](../referencias-md/imagens/1d5ffe8e76d9a118.png)](../referencias-md/imagens/1d5ffe8e76d9a118.png) | 19 | Figura 4 (`1d5ffe8e`) | exemplo de CQ modelada, com elemento supérfluo (parte A) e com problema menor (parte B) | `[V]` título "Competency Question: Who is the author of a book?". Parte A: nós Person, Author, Book e o literal xsd:string; arestas `name` (Person para xsd:string), `wrote` (Person para Book), `rdfs:subClassOf` (Author para Person) e `authorOf` (Author para Book); uma caixa pontilhada envolve Author, `authorOf` e Book. Consulta ao lado: SELECT ?Author ?Book WHERE { ?Author a :Author ; :authorOf ?Book . }. Parte B: Person, Author, Book e só a aresta `rdfs:subClassOf`; a caixa pontilhada envolve Author e Book, sem aresta entre eles. Sem números | o texto extraído descreve os três casos (modelada, problema menor, supérflua) com os mesmos nomes, mas só a imagem traz a consulta SPARQL escrita e a posição da caixa pontilhada |

## 4. O que é comparado

- **Memoryless CQbyCQ** contra **Ontogenia** (e contra o CQbyCQ original de Saeedizade e Blomqvist, só GPT-4). O Memoryless **retira a memória** do CQbyCQ (a CQ é modelada sem ver a ontologia parcial nem as outras CQs; os autores dizem que isso reduz o contexto em cerca de 60%, p. 7) e acrescenta persona de ontólogo, Turtle e lista de armadilhas comuns. A Ontogenia usa prompt metacognitivo em cinco passos, ODPs injetados e a saída anterior, e pede rótulos, comentários, inversas e indivíduos (p. 7-8).
- Três **LLMs** (GPT-4, o1-preview, Llama-3.1-405B) só no incremental. Dois **modos** (independente e incremental).
- **Contra os alunos** (primeira e última entrega do curso), com e sem retorno do professor (p. 7).
- **Não muda**: a base de CQs, a definição de "modelada" e os avaliadores. **Não há** comparação com ontologias escritas por especialistas experientes nem com geração a partir de esquema relacional.

## 5. Limites declarados pelos autores

- Risco de **vazamento de dados**: parte do material está online; as soluções OWL dos cursos (2008-2009) não foram publicadas, e o conjunto foi liberado em arquivo com senha (p. 20).
- Ontologias em geral de **módulo único**, o que limita a reutilização; os métodos **não evitam** elementos supérfluos; o Memoryless não serve a tarefas que dependem do histórico de conversa; faltam critérios para medir utilidade e generalização (p. 20).
- Falhas recorrentes em todos os experimentos: `domain` e `range` errados, inversas erradas, classes e propriedades supérfluas ou sobrepostas (p. 15).
- **Custo e caixa-preta** dos modelos proprietários; modelo aberto (Llama) foi pior em supérfluos, pitfalls e avaliação dos especialistas, então talvez "não seja possível" um copiloto só com modelos abertos (p. 19-20).
- A avaliação completa não foi feita em todo o conjunto por falta de tempo e recursos (p. 9).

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
