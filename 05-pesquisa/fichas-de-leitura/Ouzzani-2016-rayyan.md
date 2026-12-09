---
titulo: "Ficha de leitura: Ouzzani et al. (2016), Rayyan, aplicativo de triagem para revisões sistemáticas"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: fichas de leitura
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Ouzzani et al. (2016), Rayyan, aplicativo de triagem para revisões sistemáticas"
description: "Artigo em que os desenvolvedores apresentam o Rayyan, aplicativo web e móvel para a triagem de títulos e resumos em revisões sistemáticas;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://systematicreviewsjournal.biomedcentral.com/track/pdf/10.1186/s13643-016-0384-4"
  - resource: "https://doi.org/10.1186/s13643-016-0384-4"
  - resource: ../referencias-md/Ouzzani-2016-rayyan.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Ouzzani et al. (2016), Rayyan, aplicativo de triagem para revisões sistemáticas

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://systematicreviewsjournal.biomedcentral.com/track/pdf/10.1186/s13643-016-0384-4](https://systematicreviewsjournal.biomedcentral.com/track/pdf/10.1186/s13643-016-0384-4) · **DOI:** [https://doi.org/10.1186/s13643-016-0384-4](https://doi.org/10.1186/s13643-016-0384-4)
>
> **Texto extraído:** [`referencias-md/Ouzzani-2016-rayyan.md`](../referencias-md/Ouzzani-2016-rayyan.md) (marker-fast; 10 páginas, 13 tabelas, 6 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Ouzzani-2016-rayyan.pdf`, SHA-256 `5d99744331ad…`
>
> **Palavras-chave** declaradas pelo artigo: Systematic reviews; Evidence-based medicine; Automation · inferidas da leitura: triagem de títulos e resumos; triagem cega entre revisores; classificador SVM; termos MeSH; WSS@95; motivos de exclusão; grafo de similaridade de citações
>
> **Contribuição para a pesquisa:** Apresenta o Rayyan, ferramenta de triagem colaborativa com opção de ocultar decisões e sugestões por classificador, anterior aos LLMs. Quem avalia é quem desenvolve: o classificador é medido em 15 revisões da saúde, o piloto não é cego e a economia de tempo é autorrelato; não vale como evidência para este corpus. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Artigo em que os desenvolvedores apresentam o Rayyan, aplicativo web e móvel para a triagem de títulos e resumos em revisões sistemáticas; está na pesquisa porque o artigo da disciplina o lista como ferramenta planejada para a triagem.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autoria, veículo e ano | Mourad Ouzzani, Hossam Hammady, Zbys Fedorowicz e Ahmed Elmagarmid. *Rayyan—a web and mobile app for systematic reviews*. *Systematic Reviews* 5:210, 2016; recebido em 21/01/2016, aceito em 16/11/2016, publicado em 05/12/2016 | `[V]` PDF pp. 1 e 10 |
| Link | [DOI 10.1186/s13643-016-0384-4](https://doi.org/10.1186/s13643-016-0384-4) | `[V]` PDF p. 1 |
| PDF local | `05-pesquisa/referencias-pdf/Ouzzani-2016-rayyan.pdf`, 10 páginas | `[V]` |
| Licença e tipo | CC BY 4.0; artigo do tipo *Methodology* | `[V]` PDF p. 1 |
| Vínculo dos autores | três autores são líderes técnicos do Rayyan e o quarto conduziu o teste; financiamento integral da Qatar Foundation; declaram não ter conflito de interesse | `[V]` PDF p. 10 |

## 2. O que foi avaliado

Três coisas diferentes, com métodos diferentes:

1. **O classificador de sugestões (PDF p. 5):** máquina de vetores de suporte (SVM) sobre palavras e pares de palavras de título e resumo, mais termos MeSH (*Medical Subject Headings*, vocabulário da área da saúde). Testado em 15 revisões de uma coleção pública (Cohen e colegas, 2006), com validação cruzada em duas partes (metade treino, metade teste), repetida dez vezes. Métricas: AUC (área sob a curva ROC, *receiver operating characteristic*) e WSS@95 (trabalho poupado em relação à amostragem aleatória com revocação de 0,95) `[V]`.
2. **Um piloto de uso (PDF pp. 6 e 7):** duas revisões Cochrane já publicadas, de um dos coautores, recarregadas no aplicativo por esse mesmo coautor. Ele já conhecia o resultado, e o artigo diz que o experimento não foi cego `[V]`.
3. **Retorno de usuários (PDF pp. 8 e 9):** comentários, oficinas e uma pesquisa de opinião que qualquer usuário podia responder `[V]`.

**O que a ferramenta faz** `[V]`:

- Importa arquivos de citações (por exemplo RIS e EndNote) e calcula metadados para filtrar (PDF pp. 3 e 4).
- Permite rótulos, motivos de exclusão e listas de palavras que sugerem incluir ou excluir (PDF p. 4).
- Agrupa citações parecidas num grafo de similaridade (PDF p. 4).
- Aprende com as decisões e mostra a sugestão como nota de uma a cinco estrelas (PDF p. 5).
- Filtra por autor da decisão, o que expõe discordâncias para discussão (PDF p. 8).
- Tem a opção de **ocultar as decisões dos outros revisores** sobre os estudos incluídos, acrescentada a pedido depois do lançamento (PDF p. 9).

## 3. Os números e o que cada um mede

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| AUC 0,87 ± 0,09 | qualidade da ordenação do classificador | média das 15 revisões | `[V]` p. 5 |
| WSS@95 0,49 ± 0,18 | trabalho poupado com revocação de 0,95 | mesma avaliação | `[V]` p. 5 |
| 310 a 3465 | tamanho das 15 revisões da coleção | segundo o texto | `[V]` p. 5 |
| 0,5 a 21,7% | proporção de artigos incluídos nas 15 revisões | segundo o texto; a Tabela 1 traz 27 numa delas | `[V]` p. 5 |
| 273 e 1030 registros | as duas revisões Cochrane do piloto | dezembro de 2013 | `[V]` p. 6 |
| 11 ensaios | estudos que o testador precisou reencontrar na revisão de 1030 registros, em algumas tentativas | piloto não cego | `[V]` p. 7 |
| 40% | economia média de tempo em relação a outras ferramentas | autorrelato na pesquisa de usuários | `[V]` p. 9 |
| 37% | respondentes que relataram mais de 50% de economia | corpo do texto | `[V]` p. 9 |
| 34% | a mesma proporção, no resumo | **diverge** do corpo | `[V]` p. 1 |
| 75% | respondentes que apontaram triagem e rotulagem, e colaboração, como as funções mais importantes | aproximado | `[V]` p. 9 |
| 66 | respondentes da pesquisa "até então" | sem taxa de resposta | `[V]` p. 9 |
| mais de 2000 usuários, 60 países, 1.6M citações | adoção em novembro de 2016 | registro dos autores | `[D]` p. 9 |

### Figuras e tabelas em imagem (lidas na imagem)

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![motivos de exclusão no Rayyan](../referencias-md/imagens/f4ee1f1a74da357c.jpg)](../referencias-md/imagens/f4ee1f1a74da357c.jpg) | PDF p. 8 | Figura 5 (`f4ee1f1a`) | tela com os botões *Include*, *Undecide*, *Exclude*, campos *Reason* e *Label* e a lista de motivos aberta `[V]` | motivos como *background article*, *foreign language*, *wrong population*, *wrong study design* `[V]` | o texto cita três motivos e diz que se pode criar outros |
| [![Mapa de interações do Rayyan, sem os rótulos](../referencias-md/imagens/df50034ff85ccf96.jpg)](../referencias-md/imagens/df50034ff85ccf96.jpg) | PDF p. 6 | Figura 3 (`df50034f`; os rótulos são texto do PDF e foram lidos na página renderizada) | mapa das interações com o aplicativo: importar, incluir ou excluir, sugerir, traduzir, colaborar, grafo, exportar `[V]` | o rótulo de colaboração anuncia ações rastreáveis e triagem cega (*blind screening*) `[V]` | o corpo só fala em ocultar decisões na p. 9 |
| [![Arquitetura em nuvem do Rayyan](../referencias-md/imagens/4ccbbd0f11f63eae.jpg)](../referencias-md/imagens/4ccbbd0f11f63eae.jpg) | PDF p. 4 | Figura 1 (`4ccbbd0f`) | Diagrama da arquitetura em nuvem do Rayyan, dos usuários aos servidores, ao armazenamento, aos trabalhos em fila e aos serviços externos. | New Relic, logentries by Rapid7, heroku, Memcached, websolr, heroku PostgreSQL, Pusher, Java (três); logotipo com letra M sem nome; três usuários, nuvem, caixas azuis, elásticos, abelhas, setas, documentos, gráfico de separação de classes (x1, x2) e cilindro. [V] | A legenda (p. 4) explica os componentes; o arquivo de imagem perdeu rótulos que a página do PDF mostra (título, Load Balancers, Web Worker, nomes dos trabalhos, Apache Thrift, SVMLight, PL/SQL Sim Join). [V] |
| [![Painel de revisões do Rayyan](../referencias-md/imagens/731e27c74a469e8b.jpg)](../referencias-md/imagens/731e27c74a469e8b.jpg) | PDF p. 5 | Figura 2 (`731e27c7`) | Tela com a lista de revisões de quem usa e gráficos de pizza do andamento `[V]` | os nomes e os valores pequenos não foram transcritos | O texto descreve o painel com o andamento das decisões (p. 4) |
| [![Mapa de similaridade entre estudos no Rayyan](../referencias-md/imagens/3761371681de181c.jpg)](../referencias-md/imagens/3761371681de181c.jpg) | PDF p. 7 | Figura 4 (`37613716`) | Tela de triagem com um grafo de similaridade em verde sobre fundo preto, filtros à esquerda e o resumo embaixo `[V]` | título "EMOLLIENTS 4984" | O texto diz que as citações podem ser exploradas por um grafo de similaridade |
| [![Contagem de decisões no Rayyan](../referencias-md/imagens/1553a3d9c5c3648e.jpg)](../referencias-md/imagens/1553a3d9c5c3648e.jpg) | PDF p. 9 | Figura 6 (`1553a3d9`) | Filtros por decisão e por quem decidiu `[V]` | "Undecided" 109, "Included" 128, "Excluded" 4698, "Conflict" 1; os nomes não foram transcritos | A legenda trata do filtro por decisão de cada autor |

A Figura 1 (`4ccbbd0f`, p. 4) é o desenho da infraestrutura em nuvem; a legenda já diz o essencial. As telas das Figuras 2 e 6 mostram nomes de usuários, que não foram transcritos.

## 4. O que é comparado

- **Com outras ferramentas:** só pela opinião dos usuários (40% de economia relatada). Não há comparação nos mesmos dados, e os autores dizem que uma comparação ampla pede mais estudos (PDF p. 10) `[V]`.
- **Com a seleção manual:** o piloto recarrega revisões já feitas à mão. O resumo anuncia que o teste olhou a acurácia contra o método manual (PDF p. 1), mas o artigo não relata um número de acurácia para o piloto `[I]`.
- **Com a ordem aleatória:** é a referência da métrica WSS@95 (PDF p. 5) `[V]`.

## 5. Limites

**Declarados** `[V]`:

- O piloto não foi cego (PDF p. 6).
- Falta comparação ampla com outros sistemas (PDF p. 10).
- Faltavam, em 2016, melhor tratamento de duplicatas, extração automática, avaliação de risco de viés e integração com o RevMan (PDF p. 10).

**Achados pela leitura** `[I]`:

- Quem avalia é quem desenvolve.
- A economia de tempo é autorrelato de quem escolheu responder.
- O classificador foi medido fora de uso, com metade dos dados rotulada de uma vez, e não no regime em que o revisor rotula aos poucos.
- Há duas divergências internas: 34% contra 37%, e o teto de 21,7% do texto contra 27 na Tabela 1.
- O artigo não mede a concordância entre revisores nem o efeito de ocultar as decisões.

## 6. O que o projeto usa

O contexto da pesquisa ainda não tem eixos, diferenciais nem lacunas registradas, e a linha de base `B1` não está descrita. As ligações abaixo são com o artigo da disciplina.

- **Tabela de ferramentas** (`sections/fundamentacao.tex`, linha 35): "triagem colaborativa, com avaliadores cegos entre si", situação "planejada". A colaboração e a opção de ocultar decisões estão no PDF (pp. 6 e 9) `[V]`. A cegueira é uma **opção**, que precisa ser ligada `[V]` (p. 9).
- **Pergunta sobre o processo (rastreável e reprodutível):** os autores ligam o registro das decisões de inclusão e exclusão à rastreabilidade da seleção (PDF p. 2) `[V]`. Motivos de exclusão e filtro por revisor ajudam a registrar a decisão humana (PDF p. 8) `[V]`.
- **Subpergunta sobre o papel das pessoas:** o modelo sugere e o revisor decide (PDF p. 5) `[V]`. É um exemplo de automação parcial **anterior aos LLMs** `[I]`.
- **Protocolo de triagem em dupla** (`sections/metodologia.tex`, linha 82): se o Rayyan for usado, registrar se o modo cego estava ligado e se as sugestões por estrelas estavam visíveis `[I]`.

## 7. O que não podemos afirmar

- Que o Rayyan poupa 40% do tempo: o número é opinião, comparada a ferramentas que o artigo não nomeia.
- Que o desempenho do classificador vale para o corpus desta pesquisa: foi medido em revisões da área da saúde, em resumos biomédicos, com termos MeSH. Nada sobre computação, curadoria de dados ou português.
- Que a ferramenta de 2026 é a descrita: funções, termos de uso e preço atuais não foram verificados (`[NV]`). Em 2016 era gratuita (PDF p. 1).
- Que o modo cego garante independência completa: o artigo não diz se as sugestões vistas por um revisor são treinadas com as decisões de outro (`[NV]`).
- Que há qualquer uso de LLM: o classificador é uma SVM.

## 8. Cálculos e leituras nossas (`[I]`)

- Somando a coluna *Total* da Tabela 1 (PDF p. 7), as 15 revisões têm 18.733 registros.
- Na linha *OralHypoglycemics*, 136 de 503 dá 27%, o que bate com a tabela e contradiz o teto de 21,7% do texto (que é a linha *Estrogens*, 80 de 368).
- Para a tabela do artigo da disciplina, o Rayyan também ordena por aprendizado a partir das decisões; hoje essa função aparece só na linha do ASReview.

## 9. Referências cruzadas

- [van de Schoot et al. (2021), ASReview](Vandeschoot-2021-asreview.md): a outra ferramenta de triagem planejada, com aprendizado ativo.
- [Page et al. (2021), PRISMA 2020](Page-2021-prisma-2020.md): relato das decisões de seleção.
- [Higgins (2008), ciclo de curadoria](Higgins-2008-ciclo-curadoria-dcc.md): avaliar e selecionar como etapa do ciclo.

## 10. Para o autor reler

- Se o Rayyan entrar no protocolo: decidir modo cego, sugestões visíveis ou não, e como exportar as decisões.
- Conferir a versão atual do aplicativo antes de descrever funções no artigo.
- A entrada `ouzzani2016rayyan` do `refs.bib` está sem volume 5 e número do artigo 210.
- As duas divergências internas (34% e 37%; 21,7% e 27%), caso algum número seja citado.

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: método ou sistema. Abordagem: sem LLM.

Apresenta o Rayyan, um app web e móvel que semiautomatiza a triagem inicial de títulos e resumos em revisões sistemáticas. Avalia o app com testes-piloto em duas revisões Cochrane, com um teste de classificador e com pesquisa de satisfação entre usuários.

### Conclusões do estudo

- O Rayyan pode aliviar a carga de revisores ao acelerar a parte tediosa da seleção de estudos, segundo os autores. (p. 10: «Rayyan has been shown to be a very useful app with significant potential to lighten the load of systematic review authors by speeding up the tedious part of the process of selection of studies for inclusion within the»)
- Os autores concluem que a predição embutida no Rayyan pode reduzir o tempo de triagem de artigos, com base em experimentos com 15 revisões. (p. 10: «Experiments on a set of 15 reviews showed that the prediction embedded in Rayyan can reduce the time for screening articles.»)
- Os autores afirmam que uma comparação completa do Rayyan com outros sistemas exige estudos adicionais. (p. 10: «A comprehensive comparison of Rayyan with other systems would require additional studies to be conducted, more especially those which build on several previous reports \[6, 19\].»)

### Subpergunta 1: tarefas e automação

- O Rayyan semiautomatiza a triagem inicial de títulos e resumos, para acelerar a etapa sem substituir o revisor. (p. 1: «We developed Rayyan (http://rayyan.qcri.org), a free web and mobile app, that helps expedite the initial screening of abstracts and titles using a process of semi-automation while incorporating a high level of usability.»)
- Os termos MeSH aparecem em nuvem de palavras, para o usuário ver os temas dos estudos. (p. 4: «MeSH terms are presented as a word cloud allowing users to quickly grasp the main topics presented in the studies.»)
- Listas de palavras-chave sugerem se um estudo deve ser incluído ou excluído. (p. 4: «In addition, users can filter studies based on two predefined lists of keywords that will most likely hint to either include or exclude a study.»)

### Subpergunta 2: arquiteturas

- O Rayyan roda sobre uma arquitetura elástica em nuvem, com camadas de serviço. (p. 3: «Rayyan is built on top of a cloud-based multi-tier serviceoriented elastic architecture (Fig. 1).»)
- O Rayyan extrai unigramas, bigramas e termos MeSH para alimentar o classificador de predição. (p. 5: «More specifically, after removing stop words and stemming the remaining words from the title and abstract, Rayyan extracts all the words (unigrams) and pairs of words (bigrams) and previously computed MeSH terms.»)
- Depois de rotulado, o classificador roda nos estudos pendentes e gera uma nota de proximidade com as classes de inclusão e exclusão. (p. 5: «The classifier then runs on the citations that await labeling and outputs a score of how close each study matches the include and exclude classes.»)

### Subpergunta 3: papel das pessoas

- Os usuários rotulam os estudos e definem os motivos de exclusão, o que facilita compartilhar e rastrear as decisões. (p. 4: «Users can also label their citations and define their individual reasons for exclusion which facilitates the sharing and tracking of these decisions.»)
- Os usuários validam a informação extraída automaticamente e anotam o texto completo, segundo o plano dos autores. (p. 10: «Again, users will be able to validate the extracted information and annotate the full text to extract more elements.»)

### Subpergunta 4: qualidade e proveniência

- Segundo o texto, transparência e reprodutibilidade dependem de documentar todas as decisões de inclusão e exclusão. (p. 2: «Transparency and reproducibility are assured through the documenting of all of the decisions taken to include or exclude studies throughout the review process.»)
- Segundo o texto, a documentação das decisões garante transparência, clareza e rastreabilidade do processo de seleção. (p. 2: «Moreover, the comprehensive documentation of these decisions by the review authors ensures the transparency, clarity, and traceability of the selection process»)
- A seleção cega e independente é considerada crítica, e a opção de ocultar as decisões de cada autor foi adicionada a pedido. (p. 9: «Blinded and independent selection of studies is a critical aspect of the review process, and the option to be able to hide individual authors decisions about included studies was also added by request.»)

### Subpergunta 5: avaliação

- A avaliação do classificador usou validação cruzada em duas dobras, com metade dos dados para treino e metade para teste. (p. 5: «A twofold cross-validation was used with 50% of the data going to training and 50% to testing.»)
- Segundo os autores, o resultado de 49% mostra que a predição automática pode economizar tempo. (p. 5: «The 49% result is important since it shows that Rayyan can help save time using the automatic prediction.»)
- Os autores ressalvam que a economia de tempo do Rayyan vem também das facetas, dos filtros e dos sinais visuais, não só da predição. (p. 6: «it is important to keep in mind that Rayyan offers much more time savings because of all the facets, filtering features, and visual cues which help expediting the screening process.»)
- Em pesquisa com usuários, eles relataram 40% de economia média de tempo frente a outras ferramentas, e 37% relataram mais de 50%. (p. 9: «Our users reported a 40% average time savings when using Rayyan compared to others tools, with 37% of the respondents reporting more than 50% time savings.»)

### Subpergunta 6: lacunas

- A melhora na detecção de duplicatas, com processo guiado pelo usuário, está entre os planos futuros. (p. 9: «Better detection of duplicates and a user-guided process for handling these duplicates.»)
- A avaliação automática de risco de viés, começando pelos domínios do Cochrane, ainda é plano futuro. (p. 9: «Assessment of risk of bias, with the initial focus on the domain-based criteria defined by Cochrane, to include identifying and extracting of supporting sentences from the full-text articles.»)
- A extração automática de PICO e de outros dados ainda está entre os planos futuros. (p. 10: «Automatic extraction of the values or the text related to PICO and other data elements.»)

### O que foi medido

- Economia de tempo relatada por usuários, em pesquisa (resumo; o corpo do texto dá 37%): 40% em média; 34% relataram mais de 50% (usuários do app, pesquisa própria dos autores) (p. 1: «The survey respondents reported 40% average time savings when using Rayyan compared to others tools, with 34% of the respondents reporting more than 50% time savings.»)
- Economia de tempo relatada por usuários, em pesquisa (corpo do texto): 40% em média; 37% relataram mais de 50% (usuários do app, pesquisa própria dos autores) (p. 9: «Our users reported a 40% average time savings when using Rayyan compared to others tools, with 37% of the respondents reporting more than 50% time savings.»)
- WSS@95 do classificador de predição (economia de triagem frente à amostragem aleatória): 49% (conjunto de revisões sistemáticas de outro estudo, com validação cruzada) (p. 5: «The 49% result is important since it shows that Rayyan can help save time using the automatic prediction.»)
- Ensaios já selecionados que o app precisou identificar no segundo teste-piloto: 11 ensaios, após várias iterações (teste-piloto com revisão Cochrane de 1030 registros) (p. 1: «The second review (1030 records) required several iterations to identify the previously identified 11 trials.»)

### Limites

- Os próprios autores dizem que o Rayyan precisa de melhorias em duplicatas, extração automática e análise de risco de viés. (p. 10: «Rayyan would benefit from several improvements including a better handling of duplicates, automatic data extraction from full text, automatic risk of bias analysis, and seamless integration with Review Manager (RevMan)»)
- Nos primeiros testes, algumas referências vieram incompletas, com pontos de interrogação no lugar dos dados. (p. 8: «It was also noted in the early testing phase that some of the references to citations were incomplete and in some instances that the detail was substituted by a series of question marks replacing these details.»)
<!-- extracao:fim -->

## Veja também

- [Texto extraído](../referencias-md/Ouzzani-2016-rayyan.md)
- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
