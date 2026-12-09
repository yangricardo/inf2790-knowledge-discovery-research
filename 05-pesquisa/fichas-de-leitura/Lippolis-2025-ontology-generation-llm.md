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
> **Palavras-chave** declaradas pelo artigo: Ontology; Large Language Models; Ontology Engineering; arXiv cs.AI · inferidas da leitura: Memoryless CQbyCQ; Ontogenia; OWL; user stories; competency questions; prompting techniques; ontology assessment; decomposed prompting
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

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: método ou sistema. Abordagem: com LLM.

Propõe e avalia duas técnicas de prompting, Memoryless CQbyCQ e Ontogenia, para gerar ontologias OWL a partir de perguntas de competência e histórias de usuário. O material é um benchmark de dez ontologias, com 100 CQs e 29 histórias, testado com três LLMs e comparado com submissões de estudantes.

### Conclusões do estudo

- Modelos comerciais atuais, como o OpenAI o1, podem ficar no nível de não especialistas, desde que se use um prompt cuidadosamente escolhido. (p. 15: «we conclude that current commercial models, such as OpenAI o1, can certainly perform on par with non-experts, at least when using a carefully selected prompt»)
- Se o custo não for impeditivo e modelos comerciais puderem ser usados, novatos em engenharia de ontologias podem se beneficiar dos rascunhos gerados. (p. 15: «then certainly novice ontology engineers could benefit from such draft ontologies generated by those LLMs»)
- Segundo a conclusão, observam-se fraquezas em todos os experimentos, como restrições de domínio e intervalo erradas e axiomas de propriedade inversa errados. (p. 15: «certain weaknesses are observed across all the experiments, such as erroneous domain and range restrictions, erroneous inverse property axioms»)

### Subpergunta 1: tarefas e automação

- Na geração incremental, todas as CQs de uma história de usuário são enviadas ao LLM de uma vez, e se espera uma única ontologia OWL como saída. (p. 9: «all CQs of a story are fed to an LLM at once, and a single OWL ontology is expected as output»)
- No Memoryless CQbyCQ, cada CQ é modelada de forma independente, e os modelos resultantes são fundidos no fim. (p. 7: «each CQ is independently modelled, and then all the resulting models, representing CQs, are merged at the end»)

### Subpergunta 2: arquiteturas

- Segundo o texto, outro trabalho (Saeedizade e Blomqvist) mostrou que o CQbyCQ, técnica de decomposição em subtarefas, teve desempenho semelhante ao de estudantes. (p. 7: «In the study by Saeedizade and Blomqvist \[30\], the performance of CQbyCQ, a technique based on sub-task decomposition prompting \[21\], was found to be similar to that of students in ontology development»)
- No Memoryless CQbyCQ, o LLM não tem acesso às ontologias geradas antes nem às outras CQs ao modelar uma CQ, o que reduz o contexto de entrada em cerca de 60%. (p. 7: «Unlike the CQbyCQ method, the LLM does not have access to previously generated ontologies and other CQs while modelling a specific CQ, which reduces the input context size of the LLM by ∼60%»)
- Na Ontogenia, a injeção de padrões de projeto de ontologia (ODP) e o Metacognitive Prompting são exigidos pelo método. (p. 8: «Furthermore, Ontogenia requires the injection of Ontology Design Patterns from the ODP repository \[8\] and makes use of the Metacognitive Prompting technique»)

### Subpergunta 3: papel das pessoas

- Os autores dizem que a abordagem visa apoiar, e não substituir, os engenheiros de ontologia. (p. 14: «As our approach aims to assist rather than replace ontology engineers, we believe this is acceptable»)
- Cada solução foi avaliada pela proporção de CQs modeladas, com dois engenheiros de ontologia cruzando os julgamentos. (p. 9: «each of the solutions produced through these methods for the Independent and Incremental Ontology Generation experiments has been evaluated by the proportion of modelled CQs, with two ontology engineers cross-checking …»)
- A técnica se aplica bem quando há uma estratégia eficaz de fusão das soluções parciais, feita por integração humana. (p. 20: «where there is an effective strategy for merging these partial solutions by human-in-the-loop integration»)

### Subpergunta 4: qualidade e proveniência

- Os autores apontam risco de vazamento de dados (data leakage) na escolha das ontologias e na publicação do conjunto de dados. (p. 20: «A critical consideration in our ontology selection criteria and dataset publication is the potential for data leakage»)
- Para reduzir o risco, o conjunto de dados é disponibilizado compactado e protegido por senha, com acesso controlado. (p. 20: «we provide it in a zipped folder that is secured with a password, ensuring controlled access and reducing the risk of data leakage»)
- As ontologias geradas pelo Llama têm falhas estruturais, como nomes inconsistentes e classes redundantes. (p. 13: «The former’s performance was not impressive: the ontologies generated by Llama-3.1-405B-instruct-bf16 show structural flaws, including inconsistent naming, redundant classes, and overlapping domains/ranges»)
- O erro mais comum é ter múltiplos domínios ou intervalos (domain/range) em uma propriedade. (p. 11: «The most common flaw is having multiple domains or ranges, which is in line with our other results discussed further»)

### Subpergunta 5: avaliação

- Com GPT-4, a proporção de CQs bem modeladas foi 0.91 para Memoryless CQbyCQ e 0.84 para Ontogenia. (p. 12: «The evaluation of the Memoryless CQbyCQ and Ontogenia techniques on GPT-4 shows that the proportion of correctly modelled CQs was 0.91 and 0.84, respectively»)
- Nas CQs complexas, os escores ficam muito abaixo, com 0 e 0.66, respectivamente. (p. 12: «with significantly lower scores for complex CQs (0 and 0.66 respectively)»)
- Ontogenia com o1-preview foi a combinação de melhor desempenho nesse critério. (p. 12: «Ontogenia with OpenAI o1-preview is the best-performing combination with respect to this evaluation»)
- Segundo os autores, as avaliações de especialistas se alinham de perto às métricas padrão e estruturais usadas no estudo. (p. 14: «expert assessments align closely with both the standard and structural metrics used in this study»)

### Subpergunta 6: lacunas

- O texto diz que faltam critérios de avaliação para medir a utilidade e a generalização das ontologias geradas. (p. 20: «There is a need for more evaluation criteria to assess the utility and generalizability of generated ontologies»)
- O texto sugere, como caminho futuro, aplicar o método a novos casos de domínios diferentes. (p. 20: «One way to achieve this is by applying the method to new use cases in different domains»)
- O texto prevê, como trabalho futuro, mitigar as limitações por reengenharia manual do rascunho gerado. (p. 20: «Future work will involve mitigating the limitations, for example, through manual re-engineering of the generated ontology draft»)

### O que foi medido

- proporção de CQs bem modeladas, com GPT-4: 0.91 (Memoryless CQbyCQ) e 0.84 (Ontogenia) (avaliação de CQs individuais com GPT-4) (p. 12: «The evaluation of the Memoryless CQbyCQ and Ontogenia techniques on GPT-4 shows that the proportion of correctly modelled CQs was 0.91 and 0.84, respectively»)
- erros críticos do OOPS! em ontologias geradas pela abordagem incremental: o1-preview com Memoryless CQbyCQ teve o menor número; Llama, com os dois métodos, o maior (histórias do SemanticWebCourse) (p. 11: «Lastly, OpenAI o1-preview produced the fewest critical issues when using Memoryless CQbyCQ, whereas Llama-3.1-405-instruct-16b generated, with both methods, files with the most critical pitfalls»)
- taxa de elementos supérfluos, geração incremental: perto de 40% com Llama-3.1-405B-instruct-bf16 (todas as histórias, nas duas técnicas) (p. 13: «Conversely, Llama-3.1-405B-instruct-bf16 generates numerous superfluous elements across both techniques and all stories, with a rate close to 40%»)

### Antes e depois dos LLMs

- Antes dos LLMs, a maior parte dos métodos de engenharia de ontologias era inteiramente manual; alguns tinham apoio de ferramenta. (p. 3: «While some methods have explicit tool support, e.g., NeOn \[33\], most are still entirely manual»)
- Com os LLMs, muitas pesquisas passaram a examinar a geração de ontologias, ou de seus elementos, a partir de linguagem natural. (p. 3: «With the advent of LLMs, much research has been focused on the possibility of generating ontologies, or their specific elements, from natural language»)
- Os novos métodos superaram as últimas submissões de estudantes e o estado da arte anterior em geração de ontologias. (p. 12: «Overall, both Ontogenia and Memoryless CQbyCQ surpass the students’ last submissions and the state of the art in ontology generation»)

### Limites

- As ontologias do conjunto são sobretudo de módulo único, o que limita o reúso entre sistemas. (p. 20: «Our ontologies, drawn from different domains, are primarily single-module, limiting their reusability across different systems»)
- Os métodos não evitam bem os elementos supérfluos, como mostram as repetições nas saídas dos modelos. (p. 20: «Moreover, our methods do not adequately prevent or eliminate superfluous elements, as shown by model output repetitions»)
- A abordagem Memoryless não serve a tarefas de modelagem que dependem do histórico de comunicação com o LLM. (p. 20: «is not suitable for history-dependent modelling tasks that heavily depend on the communication history with LLMs»)
- Ainda são necessários testes para mitigar o efeito de vazamento de dados e o viés dos LLMs. (p. 20: «further tests are needed to mitigate the potential leakage effect and bias in LLMs»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
