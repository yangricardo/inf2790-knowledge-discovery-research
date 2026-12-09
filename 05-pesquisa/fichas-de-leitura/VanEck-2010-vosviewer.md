---
titulo: "Ficha de leitura: van Eck e Waltman (2009), VOSviewer, programa para mapas bibliométricos"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: fichas de leitura
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: van Eck e Waltman (2009), VOSviewer, programa para mapas bibliométricos"
description: "Texto de apresentação de um programa que constrói e mostra mapas bibliométricos pela técnica VOS (visualization of similarities, visualização de similaridades);"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://link.springer.com/content/pdf/10.1007/s11192-009-0146-3.pdf"
  - resource: "https://doi.org/10.1007/s11192-009-0146-3"
  - resource: ../referencias-md/VanEck-2010-vosviewer.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: van Eck e Waltman (2009), VOSviewer, programa para mapas bibliométricos

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://link.springer.com/content/pdf/10.1007/s11192-009-0146-3.pdf](https://link.springer.com/content/pdf/10.1007/s11192-009-0146-3.pdf) · **DOI:** [https://doi.org/10.1007/s11192-009-0146-3](https://doi.org/10.1007/s11192-009-0146-3)
>
> **Texto extraído:** [`referencias-md/VanEck-2010-vosviewer.md`](../referencias-md/VanEck-2010-vosviewer.md) (marker-fast; 16 páginas, 6 tabelas, 7 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/VanEck-2010-vosviewer.pdf`, SHA-256 `fbc5b51f6563…`
>
> **Palavras-chave** declaradas pelo artigo: Bibliometric mapping; Science mapping; Visualization · inferidas da leitura: matriz de coocorrência; força de associação; mapas baseados em distância; vista de densidade; mapas de palavras-chave; cocitação de periódicos
>
> **Contribuição para a pesquisa:** Fonte do programa usado nos mapas exploratórios: mapas de distância a partir de matriz de coocorrência, com força de associação, técnica VOS e quatro vistas, demonstrados em cocitação de periódicos, sem métrica nem avaliação com usuários. Não descreve extração de termos de texto, agrupamento próprio, filtro de relevância nem análise temporal. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Texto de apresentação de um programa que constrói e mostra mapas bibliométricos pela técnica VOS (*visualization of similarities*, visualização de similaridades); está na pesquisa porque o VOSviewer foi usado em mapas exploratórios de termos do corpus das buscas.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Software survey: VOSviewer, a computer program for bibliometric mapping*. Nees Jan van Eck e Ludo Waltman (Universidade de Leiden). *Scientometrics* (2010) 84:523–538; publicado on-line em 31/12/2009 | `[V]` PDF p. 1 |
| Link (DOI, arXiv ou página oficial) | DOI (identificador de objeto digital) [10.1007/s11192-009-0146-3](https://doi.org/10.1007/s11192-009-0146-3) | `[V]` PDF p. 1 |
| PDF local | `05-pesquisa/referencias-pdf/VanEck-2010-vosviewer.pdf` (fora do git) | `[V]` |
| Licença | Creative Commons Atribuição Não Comercial (o PDF não diz a versão) | `[V]` PDF p. 14 |
| Estado da evidência | Artigo de periódico, versão ampliada de trabalho apresentado em conferência de 2009 (p. 1); agradece a dois pareceristas anônimos (p. 14). Escrito pelos autores do programa | `[V]` |
| Versão do programa | O texto não dá número de versão. O artigo da disciplina usou a 1.6.21 | `[V]` (ausência no texto); `[D]` (versão usada, texto do artigo) |
| Leitura | Texto extraído lido por inteiro (pp. 1 a 14); referências (pp. 14 a 16) não lidas item a item. Figuras vistas nas imagens extraídas | `[V]` |

O ano pede cuidado: a publicação on-line é de 2009 e o volume é de 2010. O nome do arquivo e a chave usam 2010; o índice dos PDFs e a bibliografia do artigo usam 2009. `[V]`

## 2. O que foi avaliado

Não há avaliação com usuários nem métrica. É uma descrição de programa com demonstração.

- **Pergunta.** Como construir e mostrar mapas bibliométricos grandes de modo legível. `[V]` pp. 1-2.
- **Construção do mapa.** Parte de uma matriz de coocorrência, em três passos: (1) matriz de similaridade pela força de associação; (2) técnica VOS, que põe em duas dimensões os itens mais similares mais perto; (3) translação, rotação e reflexão para o resultado ficar consistente. `[V]` pp. 8-10.
- **Itens e dados.** Exemplos de uso: mapas de autores ou periódicos por cocitação e mapas de palavras-chave por coocorrência. `[V]` p. 2.
- **Tipo de mapa.** Só mapas baseados em distância, não em grafo. `[V]` p. 3.
- **Visualização.** Quatro vistas: rótulos, densidade, densidade por agrupamento e dispersão. A densidade por agrupamento só existe se os itens já tiverem agrupamento atribuído. `[V]` pp. 4-7.
- **Demonstração.** Um mapa de cocitação de periódicos de negócios, economia, gestão e pesquisa operacional (p. 4) e um de 5.000 periódicos de várias áreas (p. 12).

## 3. Os números e o que cada um mede

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| 232 periódicos | Itens do exemplo, com ao menos 25 cocitações | cinco categorias da Thomson Reuters; citações de artigos de 2005 a 2007 a artigos de 2005 | p. 4 `[V]` |
| cinco grupos | Divisão dos 232 periódicos por "uma técnica de agrupamento" que o texto não descreve | exemplo | p. 4 `[V]` |
| mais de 10.000 itens | Tamanho de mapa que o programa consegue mostrar; constrói mapas de "vários milhares" | afirmação sem tempo, memória ou máquina | p. 8 `[D]` |
| 17,5 milhões de citações | Dados do mapa grande: documentos de 2007 citando documentos de 1997 a 2006 | Web of Science | p. 12 `[V]` |
| 10.603 e depois 5.000 periódicos | Periódicos citados ao menos uma vez e os selecionados para o mapa | citações normalizadas pela fonte | p. 12 `[V]` |
| h = 0,125 | Largura do núcleo usada por padrão na vista de densidade | os autores dizem que em geral funciona bem | p. 11 `[V]` |

### Figuras e tabelas em imagem (lidas na imagem)

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Janela principal](../referencias-md/imagens/9bf848fbbd381297.jpg)](../referencias-md/imagens/9bf848fbbd381297.jpg) | PDF p. 6 | Figura 3 (`9bf848fb`) | Janela principal do programa | Abas `Label View`, `Density View`, `Cluster Density View`, `Scatter View`; painel `Action`, `Find`, `VOS`, `Options`; botões `Open map...`, `Save similarities...`, `Save coordinates...`, `Save...`, `Print...`; arquivos de itens e de coordenadas no título `[V]` | Nomeia as quatro vistas; não descreve botões nem arquivos `[V]` |
| [![Vista de rótulos](../referencias-md/imagens/35d3f17f0f4dab70.jpg)](../referencias-md/imagens/35d3f17f0f4dab70.jpg) | PDF p. 7 | Figura 4 (`35d3f17f`) | Mapa de periódicos na vista de rótulos, colorido por grupo | Cinco cores; rótulos como `j financ`, `am econ rev`, `acad manage j`, `j marketing`, `eur j oper res` `[V]` | Nomeia os cinco campos dos grupos `[V]` |
| [![Vista de densidade](../referencias-md/imagens/954270dc2a3b50c7.jpg)](../referencias-md/imagens/954270dc2a3b50c7.jpg) | PDF p. 8 | Figura 5 (`954270dc`) | O mesmo mapa na vista de densidade | Vermelho nas áreas mais densas, azul nas menos densas; sem escala numérica `[V]` | Descreve o esquema de cores (p. 11) `[V]` |
| [![Mapa de 5.000 periódicos](../referencias-md/imagens/24731d72b058c3b5.jpg)](../referencias-md/imagens/24731d72b058c3b5.jpg) | PDF p. 13 | Figura 6 (`24731d72`) | Mapa de cocitação dos periódicos | Forma aproximadamente circular, centro pouco ocupado `[I]` | Descreve a forma e as áreas (p. 12) `[V]` |
| [![Mapa em grafo no Pajek](../referencias-md/imagens/1b8820482ffd3894.jpg)](../referencias-md/imagens/1b8820482ffd3894.jpg) | PDF p. 5 | Figura 2 (`1b882048`) | Mapa de cocitação de periódicos em forma de grafo, com rótulos e arestas muito sobrepostos. | Nós vermelhos, amarelos, azuis, verdes e roxos. Legíveis na borda: int j serv ind manag, group organ manage, supply chain manag, j global optim, interfaces, rev world econ, auditing-j pract th, bus ethics q. Centro ilegível; sem legenda de cores. [V] | Na p. 4 o texto diz que é um mapa Kamada-Kawai feito no Pajek, com problemas sérios de sobreposição; a legenda não saiu na extração (o número vem dessa menção) e a imagem acrescenta nós coloridos que a menção não explica. [V] |
| [![Mapa de distâncias no SPSS](../referencias-md/imagens/544aa2fad756ad1f.jpg)](../referencias-md/imagens/544aa2fad756ad1f.jpg) | PDF p. 5 | Figura 1 (`544aa2fa`) | Mapa de cocitação de periódicos por escalonamento multidimensional, com muitos rótulos sobrepostos. | Eixos de -1.0 a 1.0. Círculos vazados com nomes abreviados de periódicos. Legíveis na borda: auditingpractth, foodpolicy, grouporganmanage, jmanageinquiry, interfaces, mathprogram, transportreselog, orspectrum. Miolo em grande parte ilegível. [V] | Na p. 4 o texto diz que é um mapa por escalonamento multidimensional feito no SPSS, representação simples com sobreposição de rótulos (legenda na p. 5); a imagem ilustra o problema. [V] |
| [![Zoom entre computação e economia](../referencias-md/imagens/de0c7c869f547098.jpg)](../referencias-md/imagens/de0c7c869f547098.jpg) | PDF p. 14 | Figura 7 (`de0c7c86`) | Ampliação do mapa de cocitação no VOSviewer na área entre ciência da computação e economia. | lect n comp, lect n a i, ieee patt a, p ieee, eur j oper, transp r re, energ polic, j am stat a, comm acm, manag sci, econometric, j finance, am econ rev, world dev, math financ. Círculos de tamanhos variados, principalmente em oliva e azul; sem eixos. [V] | Na p. 13 o texto aponta como áreas de fronteira inteligência artificial e aprendizado de máquina, pesquisa operacional, estatística e transporte (legenda na p. 14); a imagem acrescenta os tamanhos e cores dos periódicos. [V] |

## 4. O que é comparado

- **SPSS e Pajek.** Os autores mostram os mesmos dados nos dois programas e apontam rótulos sobrepostos; a comparação é visual, sem medida. `[V]` pp. 4-6.
- **Técnica VOS contra escalonamento multidimensional.** O texto diz que a VOS em geral produz mapas mais bem estruturados e remete a outro trabalho; não mostra o dado aqui. `[D]` p. 3.
- **Força de associação contra cosseno e Jaccard.** A escolha é justificada por remissão a outro trabalho. `[D]` p. 9.
- **Mapa grande contra o de Boyack e colegas (2005).** Comparação qualitativa de forma e posição das áreas. `[V]` pp. 12-13.

## 5. Limites

**Declarados pelos autores:**

- A solução de otimização não é única; o programa aplica transformações para que a mesma matriz dê o mesmo mapa, salvo diferenças por ótimos locais. `[V]` p. 10.
- O algoritmo pode ser rodado várias vezes com soluções iniciais aleatórias para aumentar a chance de achar o ótimo global. `[V]` p. 10.
- O programa só constrói mapas em duas dimensões. `[V]` p. 9, nota.
- Mapas voltados a mostrar evolução no tempo ficam fora da classificação de mapas considerada. `[V]` p. 3, nota.
- Não há seção de limitações. `[V]` (ausência no texto).

**Achados pela leitura:**

- O texto **não** descreve extração de termos ou de expressões nominais de textos, tesauro, filtro de relevância, contagem binária por documento nem mapa colorido por ano. `[V]` (busca no PDF).
- O texto **não** descreve um algoritmo de agrupamento do programa: no exemplo, os grupos vêm de uma técnica aplicada pelos autores (pp. 4 e 6). `[V]`
- A identificação automática de termos aparece só como outro trabalho dos autores, então no prelo, na lista de referências (p. 15). `[V]`

## 6. O que o projeto usa

O artigo (`artigo-outlook-v2`) cita o texto na tabela de ferramentas (`sections/fundamentacao.tex`) e na seção dos mapas de termos (`sections/grafos.tex`), com o VOSviewer 1.6.21 sobre título e resumo das obras. A ligação com a pesquisa é à linha de base `B1` como estudo de fundo.

- **Pergunta central** (transição pré e pós-LLM): o programa ajuda a olhar o vocabulário do corpus antes da triagem; o artigo trata os mapas como exploratórios. `[I]`
- **Pergunta sobre o processo** (rastreável e reprodutível): o texto avisa que ótimos locais podem mudar o mapa (p. 10). Convém registrar versão, parâmetros, tesauro e os arquivos de mapa e de rede. `[I]`
- **O que sustenta:** mapas de coocorrência, posição por similaridade (força de associação) e vistas de leitura. `[V]` pp. 2 e 8-11.

## 7. O que não podemos afirmar

- **Que este texto descreve o que o artigo fez.** A extração de termos, o agrupamento do programa, o filtro de relevância, o tesauro e a cor por ano médio não estão nele. Pedem outra fonte (manual da versão usada ou publicações posteriores dos autores), não conferida aqui. `[V]` (ausência); `[NV]` (qual fonte).
- **Que os mapas mostram a literatura da área ou sua evolução.** O texto não valida mapas de termos nem análise temporal (p. 3, nota). `[V]`
- **Que os grupos são temas estáveis.** O texto não mede estabilidade de grupos nem qualidade do mapa de palavras. `[V]` (ausência no texto).
- **Escopo do demonstrado.** Cocitação de periódicos, em inglês, em base comercial; nenhum exemplo com texto de título e resumo. `[V]` pp. 4 e 12.
- **Quem avaliou.** Os próprios autores, por inspeção visual. `[I]`

## 8. Cálculos e leituras nossas (`[I]`)

- Dos 10.603 periódicos citados ao menos uma vez, os 5.000 selecionados são cerca de 47%. `[I]`
- Confronto da frase do artigo sobre o programa com este texto: "põe mais perto os termos que mais se associam" tem apoio (p. 9); "conta em quantas obras cada par aparece junto" não é descrito, porque a entrada aqui é a matriz já pronta (pp. 8 e 12); "extrai expressões nominais" e "os separa em grupos" não têm apoio neste texto. `[I]`
- A cor por ano médio e os mapas temporais previstos no desenho precisam de fonte própria. `[I]`

## 9. Referências cruzadas

- [Ficha de McInnes, Healy e Astels (2017), hdbscan](McInnes-2017-hdbscan.md): outro agrupamento usado no projeto, sobre vetores e não sobre coocorrência.
- [Ficha de Rethlefsen et al. (2021), PRISMA-S](Rethlefsen-2021-prisma-s.md): relato das buscas que geram o corpus mapeado.
- [Ficha de Fayyad, Piatetsky-Shapiro e Smyth (1996), KDD](Fayyad-1996-kdd.md).

## 10. Para o autor reler

1. Corrigir a frase de `sections/grafos.tex` que atribui ao texto de 2009/2010 a extração de expressões nominais e o agrupamento, ou acrescentar a fonte que descreve essas funções.
2. Acertar o ano em `refs.bib` (volume de 2010, on-line em 2009) e incluir volume e páginas.
3. A licença consta no PDF (não comercial); o índice dos PDFs a marca como não conferida.
4. Escolher a fonte para o filtro de relevância (os 60% citados no artigo não vêm deste texto).

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: método ou sistema. Abordagem: não se aplica.
- Não trata de: papel das pessoas.

O texto apresenta o VOSviewer, programa gratuito para construir e visualizar mapas bibliométricos, com foco na representação gráfica de mapas grandes. O material são conjuntos de periódicos: um exemplo de 232 periódicos de categorias de negócios e economia e um mapa de cocitação de 5.000 periódicos.

### Conclusões do estudo

- Apresenta o VOSviewer como programa gratuito para construir e visualizar mapas bibliométricos. (p. 14: «In this paper, we have presented VOSviewer, a freely available computer program for constructing and viewing bibliometric maps»)
- Conclui que a funcionalidade do programa é especialmente útil para exibir mapas bibliométricos grandes de forma fácil de interpretar. (p. 14: «The functionality of VOSviewer is especially useful for displaying large bibliometric maps in an easy-to-interpret way»)

### Subpergunta 1: tarefas e automação

- O VOSviewer monta o mapa a partir de uma matriz de coocorrência, em três etapas. (p. 8: «VOSviewer constructs a map based on a co-occurrence matrix. The construction of a map is a process that consists of three steps»)
- Ao exibir um mapa, o VOSviewer usa um algoritmo especial para escolher quais rótulos aparecem sem se sobrepor. (p. 8: «When displaying a map, VOSviewer uses a special algorithm to determine which labels can be displayed and which labels cannot be displayed without having labels that overlap each other»)
- Para o mapa de periódicos, as citações foram coletadas na Web of Science: documentos de 2007 citando documentos de 1997 a 2006. (p. 12: «In the Web of Science database, we collected all citations from documents published in 2007 to documents published between 1997 and 2006»)

### Subpergunta 2: arquiteturas

- O VOSviewer escolheu suportar só mapas baseados em distância, e não os de grafo. (p. 3: «Distance-based and graph-based maps both have advantages and disadvantages. In VOSviewer, we have chosen to support only distance-based maps»)
- A técnica de mapeamento VOS usa uma matriz de similaridade como entrada. (p. 9: «The VOS mapping technique requires a similarity matrix as input»)
- O VOSviewer usa a força de associação como medida de similaridade. (p. 9: «similarity measures. Instead, it uses a similarity measure known as the association strength»)

### Subpergunta 4: qualidade e proveniência

- Os autores consideram importante que o VOSviewer produza resultados consistentes. (p. 10: «It is of course important that VOSviewer produces consistent results»)
- O problema de otimização não tem solução única: cópias transladadas, rotacionadas ou refletidas de uma solução ótima também são ótimas. (p. 10: «The optimization problem discussed in Step 2 does not have a unique globally optimal solution. This is because, if a solution is globally optimal, any translation, rotation, or reflection of the solution is also …»)

### Subpergunta 5: avaliação

- A capacidade com mapas grandes é demonstrada com um mapa de cocitação de 5.000 periódicos. (p. 1: «Finally, in the third part, VOSviewer’s ability to handle large maps is demonstrated by using the program to construct and display a co-citation map of 5,000 major scientific journals»)
- Na comparação visual, o SPSS e o Pajek tiveram problemas sérios com rótulos sobrepostos. (p. 4: «As can be seen, SPSS and Pajek both provide rather simple graphical representations of bibliometric maps. The programs both have serious problems with overlapping labels»)

### Subpergunta 6: lacunas

- O VOSviewer não constrói mapas em mais de duas dimensões, embora a técnica VOS possa. (p. 9: «The VOS mapping technique can also be used to construct maps in more than two dimensions. However, VOSviewer does not support this»)
- Mapas feitos principalmente para mostrar a evolução no tempo ficam fora da análise do texto. (p. 3: «We do not consider maps that are primarily intended for showing developments over time»)
- A visão de densidade por cluster não pode ser mostrada de forma satisfatória em preto e branco. (p. 7: «Unfortunately, the cluster density view cannot be shown satisfactorily in black and white»)

### O que foi medido

- Capacidade do programa de construir e exibir mapas com muitos itens (afirmação do próprio programa): vários milhares de itens para construir; mais de 10.000 itens para exibir (mapas bibliométricos em geral; sem caso específico medido) (p. 8: «VOSviewer can easily construct maps that contain several thousands of items, and it can display maps that contain more than 10,000 items»)

### Limites

- Só dá suporte a mapas baseados em distância; mapas de grafo não entram. (p. 3: «Distance-based and graph-based maps both have advantages and disadvantages. In VOSviewer, we have chosen to support only distance-based maps»)
- Não constrói mapas em mais de duas dimensões. (p. 9: «The VOS mapping technique can also be used to construct maps in more than two dimensions. However, VOSviewer does not support this»)
- Mapas feitos para mostrar a evolução no tempo ficam fora do escopo. (p. 3: «We do not consider maps that are primarily intended for showing developments over time»)
- A visão de densidade por cluster não pode ser mostrada de forma satisfatória em preto e branco. (p. 7: «Unfortunately, the cluster density view cannot be shown satisfactorily in black and white»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
