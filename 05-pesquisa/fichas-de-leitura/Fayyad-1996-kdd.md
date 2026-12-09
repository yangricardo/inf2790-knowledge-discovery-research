---
titulo: "Ficha de leitura: Fayyad, Piatetsky-Shapiro e Smyth (1996), da mineração de dados à descoberta de conhecimento em bases de dados"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: fichas de leitura
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Fayyad, Piatetsky-Shapiro e Smyth (1996), da mineração de dados à descoberta de conhecimento em bases de dados"
description: "Artigo de visão geral na AI Magazine que define a descoberta de conhecimento em bases de dados (KDD, knowledge discovery in databases) como um processo de várias etapas, no qual a mineração de dados…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://ojs.aaai.org/aimagazine/index.php/aimagazine/article/download/1230/1131"
  - resource: ../referencias-md/Fayyad-1996-kdd.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Fayyad, Piatetsky-Shapiro e Smyth (1996), da mineração de dados à descoberta de conhecimento em bases de dados

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://ojs.aaai.org/aimagazine/index.php/aimagazine/article/download/1230/1131](https://ojs.aaai.org/aimagazine/index.php/aimagazine/article/download/1230/1131)
>
> **Texto extraído:** [`referencias-md/Fayyad-1996-kdd.md`](../referencias-md/Fayyad-1996-kdd.md) (marker-fast; 18 páginas, 1 tabela) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Fayyad-1996-kdd.pdf`, SHA-256 `d1e6f780ee44…`
>
> **Palavras-chave** inferidas da leitura: processo de KDD; mineração de dados como etapa; processo interativo e iterativo; medidas de interesse de padrões; limpeza e preparo de dados; apoio à decisão; desafios de KDD; papel da IA na descoberta
>
> **Contribuição para a pesquisa:** Descrição anterior aos LLMs do ciclo de descoberta: KDD como processo interativo de nove etapas, com a mineração como uma delas, decisões do usuário e lista de desafios; pode servir de grade para comparar os períodos. É panorama conceitual de 1996: não mede nada, não trata de curadoria nem de LLMs, e os números de aplicações são relatos de terceiros. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Artigo de visão geral na *AI Magazine* que define a descoberta de conhecimento em bases de dados (KDD, *knowledge discovery in databases*) como um processo de várias etapas, no qual a mineração de dados é uma delas; está na pesquisa como descrição do ciclo de descoberta anterior aos grandes modelos de linguagem (LLMs).

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *From Data Mining to Knowledge Discovery in Databases*. Usama Fayyad, Gregory Piatetsky-Shapiro e Padhraic Smyth. *AI Magazine*, volume 17, número 3, outono de 1996; paginação da revista: 37 a 54 | `[V]` cabeçalho e rodapés do PDF |
| Link (DOI, arXiv ou página oficial) | [PDF na página da revista](https://ojs.aaai.org/aimagazine/index.php/aimagazine/article/download/1230/1131). O PDF não imprime DOI (identificador de objeto digital); nenhum DOI foi conferido nesta rodada | `[V]` (endereço no índice dos PDFs); `[NV]` (DOI) |
| PDF local | `05-pesquisa/referencias-pdf/Fayyad-1996-kdd.pdf` (fora do git) | `[V]` |
| Licença | © 1996 American Association for Artificial Intelligence, todos os direitos reservados | `[V]` PDF p. 1 |
| Estado da evidência | Panorama conceitual em revista, sem experimento próprio. O texto agradece a avaliadores da conferência KDD-96 (p. 15); não diz se o artigo passou por revisão por pares | `[V]` p. 15; `[NV]` (revisão) |
| Leitura | Texto extraído lido por inteiro até o fim das conclusões e da nota (pp. 1 a 15). A lista de referências e as biografias do final não foram lidas item a item. A Figura 1 foi vista na página renderizada | `[V]` |

## 2. O que foi avaliado

Nada é medido. O trabalho é uma síntese conceitual.

- **Pergunta.** Como a mineração de dados e a KDD se relacionam entre si e com aprendizado de máquina, estatística e bancos de dados. `[V]` p. 1.
- **Método.** Definições, descrição do processo, panorama de métodos e lista de desafios. Não há protocolo de revisão, dados medidos nem avaliação. Os métodos são ilustrados por um conjunto artificial de empréstimos. `[V]` p. 7; `[V]` (ausência no texto).
- **Definição central.** KDD é o processo não trivial de identificar padrões válidos, novos, potencialmente úteis e, por fim, compreensíveis nos dados. `[V]` pp. 4-5.
- **KDD e mineração.** KDD é o processo inteiro; a mineração de dados é a etapa que aplica algoritmos para extrair padrões. Os autores chamam essa distinção de ponto central do artigo. `[V]` p. 3.
- **Etapas.** (1) entender o domínio e o objetivo de quem pede; (2) criar o conjunto-alvo; (3) limpar e preparar; (4) reduzir e projetar os dados; (5) casar o objetivo com um método; (6) análise exploratória e escolha de algoritmo e modelo; (7) minerar; (8) interpretar os padrões, podendo voltar a etapas anteriores; (9) agir sobre o conhecimento, incluindo documentar e resolver conflitos com o que já se acreditava. O processo é interativo, iterativo e tem muitas decisões do usuário. `[V]` p. 6.
- **Conhecimento.** Um padrão conta como conhecimento se passa de um limiar de interesse; a definição é orientada ao usuário e específica do domínio. `[V]` p. 5.
- **Métodos de mineração.** Classificação e regressão (p. 8); agrupamento, sumarização, modelagem de dependências e detecção de mudanças e desvios (p. 9). Todo algoritmo tem representação do modelo, avaliação do modelo e busca. `[V]` p. 9.

## 3. Os números e o que cada um mede

Quase todos são ordens de grandeza ou relatos de terceiros citados pelos autores. Nenhum é resultado deste artigo.

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| 23 casos | Tamanho do conjunto artificial de empréstimos (renda e dívida) | ilustração dos métodos | p. 7 `[V]` |
| N da ordem de 10 elevado a 9 objetos; d da ordem de 100 ou mil campos | Escala de bases que tornaria a análise manual impraticável | exemplos de astronomia e diagnóstico médico | p. 2 `[V]` |
| 3 terabytes | Imagens do segundo levantamento do céu de Palomar processadas pelo sistema SKICAT | relato de outro trabalho | p. 2 `[D]` |
| 10 a 15% | Aumento no uso de cartão de crédito relatado pela American Express com marketing por base de dados | relato de empresa via imprensa | p. 2 `[D]` |
| US$ 600 milhões | Carteiras geridas pelo sistema de uma gestora de investimentos | relato de outro trabalho | p. 2 `[D]` |
| N/1000 | Modelos aceitos por acaso quando se testam N modelos ao nível de significância 0,001 em dados aleatórios | exemplo de comparações múltiplas | p. 13 `[V]` |
| até 20% | Taxa de erro em alguns campos de dados do censo dos EUA | dito pelos autores como relatado (*reportedly*), sem fonte na frase | p. 14 `[D]` |

### Figuras e tabelas em imagem (lidas na imagem)

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| sem arquivo (figura vetorial, não extraída) | PDF p. 5 | Figura 1 | Fluxo das etapas da KDD, com setas tracejadas de retorno | `Data`, `Selection`, `Target Date` (sic), `Preprocessing`, `Preprocessed Data`, `Transformation`, `Transformed Data`, `Data Mining`, `Patterns`, `Interpretation / Evaluation`, `Knowledge` `[V]` | Só a legenda; os rótulos das caixas não saíram na extração `[V]` |

## 4. O que é comparado

Não há linha de base nem condição experimental. As comparações são conceituais.

- **KDD e áreas vizinhas.** Aprendizado de máquina e reconhecimento de padrões fornecem métodos para a etapa de mineração; a KDD olha o processo inteiro (pp. 3-4). A análise multidimensional sobre depósitos de dados (OLAP, *online analytical processing*) apoia a análise interativa; a KDD busca automatizar o máximo do processo (p. 4). `[V]`
- **Objetivos da mineração.** Verificação de hipótese contra descoberta; dentro da descoberta, predição contra descrição. `[V]` p. 7.
- **Famílias de métodos.** Árvores e regras, regressão não linear, métodos por exemplo, modelos gráficos probabilísticos e aprendizado relacional, discutidos por representação, avaliação e busca, sem medição. `[V]` pp. 10-12.

## 5. Limites

**Declarados pelos autores:**

- O panorama de métodos é limitado; muitas técnicas, em especial as de tipos de dado e domínios específicos, ficaram de fora. `[V]` p. 12.
- O foco é em métodos com algum grau de autonomia de busca; outras comunidades usam "mineração de dados" para consultas manuais ou relatórios. `[V]` pp. 12-13.
- Os métodos automáticos estão em estágio inicial; não há critérios estabelecidos para escolher qual usar; o leitor deve desconfiar de promessas exageradas. `[V]` p. 13.
- Não há método universal de mineração; escolher o algoritmo é em parte uma arte. `[V]` p. 12.

**Achados pela leitura:**

- Não há seção de método que diga como os trabalhos citados foram escolhidos. `[V]` (ausência no texto).
- O termo "curadoria" não aparece no texto. `[V]` (busca no PDF).
- A Figura 1 desenha cinco operações; o texto lista nove etapas. `[V]` pp. 5-6.

## 6. O que o projeto usa

Citado uma vez em `sections/fundamentacao.tex` do artigo (`artigo-outlook-v2`) e uma vez na tabela de maturidade, onde é a referência sem link nem identificador. A ligação com a pesquisa é à linha de base `B1` como estudo de fundo; o contexto da pesquisa ainda não descreve eixos nem diferenciais.

- **Pergunta central** (transição do período pré-LLM para o pós-LLM no ciclo de curadoria e descoberta, em sistemas de apoio à decisão): dá uma descrição pré-LLM do lado da descoberta, com nove etapas e as decisões do usuário (p. 6). `[I]`
- **Apoio à decisão:** o texto situa a limpeza e o acesso a dados em depósitos de dados como preparo para análise e apoio à decisão (p. 4). `[V]`
- **Subperguntas** sobre tarefas e automação, papel das pessoas, avaliação e lacunas: as etapas (p. 6), o julgamento humano na interpretação (p. 7), as medidas de certeza, utilidade e interesse (p. 5) e os desafios de 1996 (pp. 13-14) podem servir de grade de comparação. `[I]`
- **Papel previsto da IA em 1996:** linguagem natural para anotar e indexar texto, planejamento, agentes que coletam dados, raciocínio com incerteza e representação do conhecimento, inclusive ontologias (pp. 14-15). `[V]` Isso permite perguntar o que LLMs e agentes mudaram em cada item. `[I]`

## 7. O que não podemos afirmar

- **Nada sobre LLMs, agentes atuais ou IA generativa.** O texto é de 1996. Os "agentes inteligentes" dele são programas que coletam informação e disparam análises (pp. 14-15). `[V]`
- **Nada medido.** Não há avaliação de método, de processo nem de ganho; os números de aplicações são relatos de terceiros (p. 2). `[V]`
- **Não separa curadoria de descoberta.** Preparo, seleção e limpeza são etapas da própria KDD (p. 3 e p. 6). A frase do artigo "a curadoria governa os dados e a descoberta transforma a base em conhecimento útil" é distinção do grupo e não pode ser atribuída a este trabalho. `[I]`
- **Escopo do dado.** O texto trata sobretudo de bases estruturadas; a mineração em texto livre aparece como oportunidade (p. 14). `[I]`
- **Não é um modelo de ciclo de vida de dados** no sentido da curadoria: não há preservação, reuso nem proveniência como etapas. `[I]`

## 8. Cálculos e leituras nossas (`[I]`)

- Correspondência entre a Figura 1 e o texto: etapa 2 com `Selection`, 3 com `Preprocessing`, 4 com `Transformation`, 7 com `Data Mining`, 8 com `Interpretation / Evaluation`. As etapas 1, 5, 6 e 9 não aparecem como operações na figura: são 4 das 9. Quem usar só a figura perde o entendimento do domínio, a escolha do método e a ação sobre o conhecimento. `[I]`
- Exemplo das comparações múltiplas: com 10.000 modelos testados ao nível 0,001 em dados aleatórios, seriam aceitos em média 10. `[I]`
- A definição de conhecimento depende de limiar escolhido pelo usuário (p. 5). Numa comparação com saídas de LLMs, é preciso dizer quem fixa o limiar e como ele fica registrado. `[I]`

## 9. Referências cruzadas

- [Ficha de Rethlefsen et al. (2021), PRISMA-S](Rethlefsen-2021-prisma-s.md): relato de buscas, outro lado do processo de pesquisa.
- [Ficha de McInnes, Healy e Astels (2017), hdbscan](McInnes-2017-hdbscan.md): agrupamento, um dos métodos de mineração listados aqui.
- O próprio artigo remete a um capítulo de título parecido no livro *Advances in Knowledge Discovery and Data Mining* (1996), que não foi lido. `[V]` (referência na lista); `[NV]` (conteúdo).

## 10. Para o autor reler

1. A frase do artigo ("trataram do percurso da mineração de dados à descoberta de conhecimento") repete o título e não diz o achado central: a mineração é uma etapa do processo de KDD (p. 3). Vale reescrever.
2. A referência está sem link em `refs.bib`; o endereço da revista está no índice dos PDFs. Acrescentar `url` e paginação muda a contagem de "52 das 53" na tabela de maturidade.
3. DOI: conferir na página da revista antes de pôr na bibliografia. `[NV]`
4. Decidir se o grupo quer usar as nove etapas como uma das grades da comparação entre períodos. É sugestão, não decisão.

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: levantamento. Abordagem: não se aplica.

Artigo de visão geral que define descoberta de conhecimento em bases de dados (KDD) e mineração de dados, separa as duas noções e descreve o processo em etapas, os métodos clássicos de mineração e alguns exemplos de aplicação. O material é a literatura e as aplicações da área até 1996, sem uso de LLM.

### Conclusões do estudo

- Conclui que o artigo esclarece a relação entre descoberta de conhecimento em bases de dados e mineração de dados. (p. 15: «In conclusion, we presented some definitions of basic notions in the KDD field. Our primary aim was to clarify the relation between knowledge discovery and data mining.»)
- Propõe o artigo como um passo rumo a um arcabouço comum para os objetivos e métodos do KDD. (p. 15: «This article represents a step toward a common framework that we hope will ultimately provide a unifying vision of the common overall goals and methods used in KDD.»)
- Recomenda cautela com alegações exageradas sobre sistemas de mineração, porque o estado da arte ainda é incipiente. (p. 13: «Second, beware the hype: The state of the art in automated methods in data mining is still in a fairly early stage of development.»)

### Subpergunta 1: tarefas e automação

- Uma das etapas é a limpeza e o pré-processamento, que inclui remover ruído e decidir como tratar campos faltantes. (p. 6: «Third is data cleaning and preprocessing. Basic operations include removing noise if appropriate, collecting the necessary information to model or account for noise, deciding on strategies for handling missing data»)
- O processo envolve seleção, pré-processamento, amostragem e transformações dos dados antes de aplicar os algoritmos de mineração. (p. 6: «The KDD process involves using the database along with any required selection, preprocessing, subsampling, and transformations of it; applying data-mining methods (algorithms) to enumerate patterns from it; and»)
- A mineração de dados é uma das etapas do processo KDD, que busca padrões em representações como regras, árvores, regressão e agrupamento. (p. 6: «Seventh is data mining: searching for patterns of interest in a particular representational form or a set of such representations, including classification rules or trees, regression, and clustering.»)

### Subpergunta 2: arquiteturas

- Os métodos de mineração podem ser vistos como três componentes: representação do modelo, avaliação do modelo e busca. (p. 7: «consisting of three primary algorithmic components: (1) model representation, (2) model evaluation, and (3) search.»)
- Dois formalismos principais para ajustar modelos: o estatístico e o lógico. (p. 7: «Two primary mathematical formalisms are used in model fitting: (1) statistical and (2) logical.»)
- Não há um método de mineração universal; a escolha do algoritmo para cada aplicação é, em boa parte, uma arte. (p. 12: «Thus, there is no universal data-mining method, and choosing a particular algorithm for a particular application is something of an art.»)
- No exemplo ilustrativo de classificação, uma fronteira linear não separa perfeitamente as duas classes. (p. 8: «note that it is not possible to separate the classes perfectly using a linear decision boundary.»)

### Subpergunta 3: papel das pessoas

- O processo KDD é interativo e iterativo, com muitas decisões tomadas pelo usuário. (p. 6: «The KDD process is interactive and iterative, involving numerous steps with many decisions made by the user.»)
- Aplicar métodos de mineração sem critério pode levar à descoberta de padrões sem sentido e inválidos. (p. 3: «data-mining methods (rightly criticized as data dredging in the statistical literature) can be a dangerous activity, easily leading to the discovery of meaningless and invalid patterns.»)
- A etapa de interpretação dos padrões pode voltar a etapas anteriores e pode usar visualização. (p. 6: «Eighth is interpreting mined patterns, possibly returning to any of steps 1 through 7 for further iteration.»)

### Subpergunta 4: qualidade e proveniência

- Os padrões descobertos devem valer em dados novos, com algum grau de certeza. (p. 5: «The discovered patterns should be valid on new data with some degree of certainty.»)
- Mineração de dados é legítima quando feita corretamente; feita sem atenção aos aspectos estatísticos, é um problema. (p. 4: «Thus, data mining is a legitimate activity as long as one understands how to do it correctly; data mining carried out poorly (without regard to the statistical aspects of the problem) is to»)
- Ao unificar dados de várias fontes, é preciso resolver a padronização de nomes. (p. 4: «they have to address the issues of mapping data to a single naming convention»)
- Buscar em muitos modelos cria um problema de significância estatística, ligado ao ajuste excessivo. (p. 13: «A problem (related to overfitting) occurs when the system is searching over many possible models.»)

### Subpergunta 5: avaliação

- Modelos descritivos podem ser avaliados por acurácia preditiva, novidade, utilidade e compreensibilidade. (p. 10: «Descriptive models can be evaluated along the dimensions of predictive accuracy, novelty, utility, and understandability of the fitted model.»)
- O texto afirma que é possível definir medidas quantitativas para avaliar padrões extraídos. (p. 5: «The previous discussion implies that we can define quantitative measures for evaluating extracted patterns.»)
- Segundo o texto, outro trabalho diz que o SKICAT pode superar humanos e técnicas tradicionais na classificação de objetos celestes fracos. (p. 2: «SKICAT can outperform humans and traditional computational techniques in classifying faint sky objects.»)
- O ajuste é ruim porque há só uma correlação fraca entre as duas variáveis do exemplo de regressão. (p. 8: «The fit is poor because only a weak correlation exists between the two variables.»)

### Subpergunta 6: lacunas

- O texto lista os principais desafios de pesquisa e aplicação do KDD. (p. 13: «We outline some of the current primary research and application challenges for KDD.»)
- Dados que mudam com o tempo podem tornar inválidos padrões já descobertos. (p. 14: «Changing data and knowledge: Rapidly changing (nonstationary) data can make previously discovered patterns invalid.»)
- Segundo o texto, dados do censo dos EUA têm taxas de erro de até 20% em alguns campos. (p. 14: «U.S. census data reportedly have error rates as great as 20 percent in some fields.»)
- Muitos métodos de KDD não são verdadeiramente interativos e só incorporam o conhecimento prévio do problema de forma simples. (p. 14: «User interaction and prior knowledge: Many current KDD methods and tools are not truly interactive and cannot easily incorporate prior knowledge about a problem except in simple ways.»)

### O que foi medido

- aumento no uso de cartão de crédito, em um caso de marketing com banco de dados de clientes: 10- to 15- percent (um caso, relatado pelo texto (American Express)) (p. 2: «for example, American Express reports a 10- to 15- percent increase in credit-card use.»)

### Limites

- Nem sempre é fácil separar fatos do exagero da mídia sobre sistemas de KDD. (p. 2: «Unfortunately, it is not always easy to separate fact from media hype.»)
- O estado da arte em mineração automatizada ainda está em fase inicial. (p. 13: «Second, beware the hype: The state of the art in automated methods in data mining is still in a fairly early stage of development.»)
- O texto cobre apenas um subconjunto de técnicas populares, não todas. (p. 10: «A wide variety of data-mining methods exist, but here, we only focus on a subset of popular techniques.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
