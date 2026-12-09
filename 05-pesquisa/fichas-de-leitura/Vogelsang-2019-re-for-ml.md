---
titulo: "Ficha de leitura: Vogelsang e Borg (2019), engenharia de requisitos para ML (cientistas de dados)"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Vogelsang e Borg (2019), engenharia de requisitos para ML (cientistas de dados)"
description: "Estudo exploratório com quatro entrevistas a cientistas de dados sobre como o paradigma de treinar em vez de programar muda a engenharia de requisitos (RE) de sistemas de aprendizado de máquina (ML);"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/1908.04674"
  - resource: "https://doi.org/10.1109/rew.2019.00050"
  - resource: ../referencias-md/Vogelsang-2019-re-for-ml.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Vogelsang e Borg (2019), engenharia de requisitos para ML (cientistas de dados)

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/1908.04674](https://arxiv.org/pdf/1908.04674) · **DOI:** [https://doi.org/10.1109/rew.2019.00050](https://doi.org/10.1109/rew.2019.00050) · **Página do artigo:** [https://arxiv.org/abs/1908.04674](https://arxiv.org/abs/1908.04674)
>
> **Texto extraído:** [`referencias-md/Vogelsang-2019-re-for-ml.md`](../referencias-md/Vogelsang-2019-re-for-ml.md) (marker-fast; 8 páginas, 1 tabela) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Vogelsang-2019-re-for-ml.pdf`, SHA-256 `0ce2e3bd8706…`
>
> **Palavras-chave** declaradas pelo artigo: machine learning; requirements engineering; interview study; data science; arXiv cs.LG · inferidas da leitura: explainability; fitness function; training data; discrimination; performance measures; legal requirements; quality requirements; bias
<!-- estudo:fim -->

Estudo exploratório com quatro entrevistas a cientistas de dados sobre como o paradigma de treinar em vez de programar muda a engenharia de requisitos (RE) de sistemas de aprendizado de máquina (ML); está na proposta como a base, mais antiga, de que a RE para ML precisa de tipos novos de requisito (explicabilidade, ausência de discriminação, dados) e de metas quantitativas de desempenho, e figura entre os estudos primários do mapeamento de Ahmad et al.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Requirements Engineering for Machine Learning: Perspectives from Data Scientists*. Andreas Vogelsang (TU Berlin) e Markus Borg (RISE, Suécia). *2019 IEEE 27th International Requirements Engineering Conference Workshops* (REW), setembro de 2019. Cópia: arXiv v1, 13/08/2019, 8 páginas | `[V]` PDF p. 1; Crossref (10.1109/REW.2019.00050) |
| Link (DOI, arXiv ou página oficial) | [DOI 10.1109/REW.2019.00050](https://doi.org/10.1109/REW.2019.00050); [arXiv 1908.04674](https://arxiv.org/abs/1908.04674); guia de entrevista no figshare (citado na p. 2, DOI 10.6084/m9.figshare.8067593.v1), não aberto | `[V]` Crossref e arXiv (2026-11-13); figshare `[NV]` |
| PDF local | [PDF original](https://arxiv.org/pdf/1908.04674) (cópia local, fora do git: `05-pesquisa/referencias-pdf/Vogelsang-2019-re-for-ml.pdf`) (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | Artigo de oficina (o INDEX o registra como da oficina AIRE 2019), descrito pelos autores como **primeiro passo** de uma pesquisa em andamento; a cópia é o preprint v1 | `[V]` p. 1; oficina `[D]` (INDEX) |

## 2. O que foi avaliado

Três perguntas: como cientistas de dados elicitam, documentam e analisam requisitos de ML (RQ1), que processos seguem e quais partes se ligam a requisitos (RQ2) e que desafios relacionados a requisitos enfrentam (RQ3) (p. 2) `[V]`. Método: **entrevistas semiestruturadas** com **quatro** cientistas de dados, de cerca de uma hora cada, gravadas e transcritas; P1 e P2 em pesquisa (3 a 4 anos de experiência; dados de integração, perfilamento e engenharia), P3 na indústria de mobilidade (mais de 20 anos) e P4 em finanças (4 anos, crédito e perdas de empréstimo) (p. 3) `[V]`. Codificação temática pelos dois autores com validação cruzada (p. 3) `[V]`. Na parte final, os entrevistados passaram por uma lista de boas práticas de RE e disseram quais usam (p. 2) `[V]`.

Resultado: uma lista de **características e desafios** de RE para ML e um esboço de impacto por atividade de RE (elicitação, análise, especificação e verificação e validação; Tabela I, p. 6) `[V]`. Não há medida de desempenho nem avaliação de uma intervenção.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 4 | Cientistas de dados entrevistados (2 de pesquisa e 2 da indústria) | Amostra de conveniência `[I]`, o texto não descreve como foram escolhidos | p. 3 `[V]` |
| cerca de 1 hora | Duração de cada entrevista | | p. 3 `[V]` |
| 90% | Acurácia de um classificador trivial que sempre responde "sem erro" quando só 10% dos casos são erros | Exemplo dado por P1 para mostrar que acurácia engana em dados desbalanceados | p. 3 `[V]` (exemplo, não resultado) |
| 15%, 60%, lift 4 | Exemplo de P3: mulheres entre 20 e 40 anos são 15% da população; um modelo com precisão de 60% tem *lift* 4 | *Lift* = precisão sobre a prevalência a priori | p. 3 `[V]` (exemplo, não resultado) |
| 5 anos | Exigência de dados de pelo menos cinco anos para modelos de perda de empréstimo, em domínio regulado (P4) | Citação | p. 5 `[V]` |
| 4 colunas | Impacto da RE para ML por atividade: elicitação, análise, especificação e verificação e validação | Tabela I | p. 6 `[V]` |

Não há nenhum resultado quantitativo próprio; os números acima são exemplos citados pelos entrevistados `[V]`.

## 4. O que é comparado

Não há condições nem grupo de controle. O artigo **contrasta** conceitualmente RE para ML com RE para sistemas convencionais e com RE para sistemas autoadaptativos e de análise de dados (pp. 2 e 6) e conclui que a RE para ML tem características que esses casos não cobrem `[V]`. Essa conclusão é argumento dos autores, sustentado por quatro depoimentos, não resultado de comparação `[I]`.

## 5. Limites declarados pelos autores

- Ameaças tratadas (pp. 3-4): validade descritiva (gravação das entrevistas e anotações com ponteiros), validade de interpretação (explicação prévia do objetivo e revisão do roteiro), viés do pesquisador e de teoria (validação cruzada dos códigos entre os dois autores, que não haviam trabalhado juntos no tema) e reatividade (reconhecida, sem como eliminar) `[V]`.
- É o **primeiro passo**: sem metodologia de RE específica a promover (p. 3); é preciso ampliar o estudo com a visão de engenheiros de requisitos de sistemas de ML e de engenheiros de sistemas ciberfísicos críticos de segurança, e integrar a RE para ML com a RE do restante do software convencional (p. 7) `[V]`.
- Não cobre a análise de **viabilidade** de usar ML (se ML sequer é apropriado) nem atividades de RE gerais, como entender metas de negócio e necessidades das partes interessadas (p. 5) `[V]`.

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

- Tipo: levantamento. Abordagem: sem LLM.

O estudo entrevista quatro cientistas de dados para saber como eles elicitam, documentam e analisam requisitos de sistemas de ML. Conclui que o engenheiro de requisitos precisa entender medidas de desempenho de ML, tratar requisitos novos (explicabilidade, liberdade de discriminação, requisitos legais) e integrar as especificidades de ML ao processo de RE.

### Conclusões do estudo

- Engenheiros de requisitos precisam entender medidas de desempenho de ML para especificar bons requisitos. (p. 1: «We conclude that development of ML systems demands requirements engineers to: (1) understand ML performance measures to state good»)
- A mudança do paradigma de programar para treinar exige mudanças também na engenharia de requisitos. (p. 1: «development paradigm, i.e., from coding to training, also demands changes in RE»)
- Recomendam integrar as especificidades de ML ao processo de RE. (p. 1: «(3) integrate ML specifics in the RE process»)

### Subpergunta 1: tarefas e automação

- As regras são geradas a partir de exemplos de treino e de uma função de aptidão, e não escritas à mão. (p. 1: «Instead, most ML approaches generate rules based on a set of examples (training data) and a specific fitness function»)
- O pré-processamento é só em parte automatizado e exige manter a reprodutibilidade, senão os sistemas ficam frágeis. (p. 6: «Preprocessing is an acquired skill in data science, the activity is only partly automated, and one must carefully maintain reproduceability or the resulting ML-systems will turn brittle»)

### Subpergunta 2: arquiteturas

- Explicar decisões é mais difícil em técnicas complexas, como redes neurais, mas não é impossível. (p. 4: «it is harder, yet not impossible, to trace back decisions in more complex techniques such as Neural Networks»)
- O tipo de ML que domina a indústria hoje exige dados de alta qualidade. (p. 1: «This typ e of ML dominates industrial applications today, but require s high-quality data»)

### Subpergunta 3: papel das pessoas

- Os cientistas de dados tomam a maioria das decisões de desenvolvimento de ML. (p. 1: «most decisions in the development of ML systems are made by data scientists»)
- Segundo um entrevistado, se pessoas rotulam os dados, é quase certo que os dados são viesados. (p. 5: «If humans label data, you can almost be sure that your data is biased»)
- Um erro comum é usar os dados coletados também para outros fins, além de treinar o modelo. (p. 5: «A common mistake is to use the collected data not only to train an ML model but also for other purposes»)

### Subpergunta 4: qualidade e proveniência

- Entre as dimensões de qualidade, um entrevistado destaca completude, consistência e correção. (p. 5: «the most important ones are completeness, consistency, and correctness»)
- Os engenheiros de requisitos devem entender a linhagem prescritiva dos dados, ou seja, os passos explícitos até o estado final. (p. 6: «prescriptive data lineage \[34\], i.e., the specification of explicit steps to process a dataset into its final state»)
- Os engenheiros de requisitos devem entender a importância da proveniência dos dados e questionar as fontes. (p. 5: «Requirements engineers must understand the importance of data provenance \[31\], i.e., to critically question the data sources»)
- A liberdade de discriminação é um requisito de qualidade novo, fora de normas como a ISO/IEC 25010. (p. 4: «Freedom from discrimination is a new quality requirement not part of the established standards such as ISO/ IEC 25010»)

### Subpergunta 5: avaliação

- A evidência vem de entrevistas com quatro cientistas de dados, de cerca de uma hora cada. (p. 3: «We interviewed four data scientists with each interview lasting approximately one hour»)
- Para reduzir o viés do pesquisador, os autores validaram cruzadamente os códigos de análise. (p. 3: «we tried to lower researcher bias by cross-validating the annotated codes by the two authors»)

### Subpergunta 6: lacunas

- Os autores planejam ampliar o estudo com a visão de engenheiros de requisitos de sistemas de ML. (p. 7: «we plan to extend our interview study and augment it with the view of requirements engineers of ML systems»)
- Os autores preveem que sistemas reais nunca serão puramente de ML. (p. 7: «we envision that systems in practice will never be pure ML systems»)

### Limites

- Os autores admitem que não dá para eliminar a reatividade, isto é, o efeito da presença do entrevistador. (p. 3: «Getting rid of reactivity is not possible, however we are aware of it and the way it may influence what is being observed»)
- É um primeiro passo, com só quatro cientistas de dados entrevistados. (p. 1: «As a first step, we interviewed four data scientists to understand how ML experts approach elicitation»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
