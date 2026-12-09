---
titulo: "Ficha de leitura: Kitchenham, Madeyski e Budgen (2022), SEGRESS, relato de estudos secundários em engenharia de software"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Kitchenham, Madeyski e Budgen (2022), SEGRESS, relato de estudos secundários em engenharia de software"
description: "Diretriz de relato de estudos secundários em engenharia de software (SE, software engineering), chamada SEGRESS (Software Engineering Guidelines for REporting Secondary Studies)."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://ieeexplore.ieee.org/ielx7/32/10070338/09772383.pdf"
  - resource: "https://doi.org/10.1109/TSE.2022.3174092"
  - resource: ../referencias-md/Kitchenham-2022-segress.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Kitchenham, Madeyski e Budgen (2022), SEGRESS, relato de estudos secundários em engenharia de software

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://ieeexplore.ieee.org/ielx7/32/10070338/09772383.pdf](https://ieeexplore.ieee.org/ielx7/32/10070338/09772383.pdf) · **DOI:** [https://doi.org/10.1109/TSE.2022.3174092](https://doi.org/10.1109/TSE.2022.3174092)
>
> **Texto extraído:** [`referencias-md/Kitchenham-2022-segress.md`](../referencias-md/Kitchenham-2022-segress.md) (marker-fast; 26 páginas, 13 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Kitchenham-2022-segress.pdf`, SHA-256 `8589bf4e1dcd…`
>
> **Palavras-chave** declaradas pelo artigo: Evidence-based software engineering; reporting guidelines; systematic reviews; quality reviews; mapping studies; mixedmethods reviews; threats to validity; risk of bias; quality assessment; PRISMA 2020 · inferidas da leitura: lista de verificação de relato; PRISMA-ScR; extensão da PRISMA para engenharia de software; revisões qualitativas (ENTREQ e RAMESES); certeza da evidência (GRADE); estudos terciários; relato de ferramentas de automação; sistema de classificação no mapeamento
>
> **Contribuição para a pesquisa:** Dá uma lista de relato para estudos secundários em engenharia de software, com o que é exigido ou opcional em mapeamentos, útil para a trilha de fontes, buscas, seleção e automação. Não orienta a condução, não mede ganho no relato nem trata de LLMs; a validação preliminar, feita pelos autores, concentrou-se em revisões quantitativas e qualitativas, não em mapeamentos. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Diretriz de relato de estudos secundários em engenharia de software (SE, *software engineering*), chamada SEGRESS (*Software Engineering Guidelines for REporting Secondary Studies*). Está na pesquisa como uma das candidatas a guia de relato do mapeamento sistemático previsto no artigo.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título e autores | *SEGRESS: Software Engineering Guidelines for REporting Secondary Studies*. Barbara Kitchenham, Lech Madeyski e David Budgen | `[V]` PDF p. 1 |
| Veículo da cópia lida | *IEEE Transactions on Software Engineering*, vol. 49, n. 3, março de 2023, pp. 1273-1298 | `[V]` PDF pp. 1 e 26 |
| Identificador | DOI [10.1109/TSE.2022.3174092](https://doi.org/10.1109/TSE.2022.3174092) | `[V]` PDF p. 1 |
| Datas | aceito em 6 de maio e publicado on-line em 10 de maio de 2022; versão corrente de 15 de março de 2023 | `[V]` PDF p. 1 |
| Licença | CC BY 4.0 | `[V]` PDF p. 1 |
| PDF local | `05-pesquisa/referencias-pdf/Kitchenham-2022-segress.pdf`, 26 páginas, fora do git | `[V]` |
| Entrada no artigo | chave `kitchenham2022segress`: título, autores, periódico e DOI conferem. Ano 2022 é o da publicação on-line; faltam volume, número e páginas | `[V]` `refs.bib` |

**O que foi lido:** o texto inteiro (PDF pp. 1-23); das referências (pp. 23-26), só o necessário para identificar os trabalhos citados. **O que não foi lido:** o material suplementar, que não está no PDF e traz as explicações e os exemplos de cada item.

## 2. O que foi avaliado

**Objetivo (PDF p. 1)** `[V]`: identificar diretrizes de relato que resolvam os problemas vistos nas revisões sistemáticas (SR, *systematic review*) de SE.

**Método (PDF pp. 1-2, Tabela 1)** `[V]`:

- revisão das críticas feitas por quatro estudos terciários;
- exame da PRISMA 2020 (*Preferred Reporting Items for Systematic Reviews and Meta-Analyses*, itens preferidos para relatar revisões sistemáticas e meta-análises);
- comparação, item a item, com a PRISMA-ScR (revisões de escopo) e com as listas ENTREQ e RAMESES (revisões qualitativas), pelos três autores, de forma independente e depois discutida;
- validação preliminar com exemplos publicados e um exemplo corrido, no material suplementar.

**Resultado:** a lista de verificação SEGRESS (Tabela 9, PDF pp. 20-22), uma extensão da PRISMA 2020 para revisões quantitativas, estudos de mapeamento e revisões qualitativas (PDF pp. 1 e 19) `[V]`.

**Mapeamento e escopo:**

- Estudo de mapeamento é o estudo secundário que classifica a literatura de um tema (PDF p. 1) `[V]`.
- Os autores tratam as diretrizes de mapeamento como tendo os mesmos itens básicos das de revisão de escopo, e registram que há quem separe os dois tipos (PDF p. 12) `[V]`.
- No mapeamento há menos ênfase em busca completa e mais em definir o processo e os limites da busca (PDF p. 14) `[V]`.
- Propõem trocar *Data Charting* por *Data Collection Process* e *Synthesis of Results* por *Analysis of Study Characteristics* (PDF pp. 14-15) `[V]`.

**Itens que tocam o projeto (Tabela 9)** `[V]`:

- item 1: dizer no título o tipo de estudo secundário (PDF p. 20);
- itens 6 e 7: todas as fontes com a data final da busca, e a estratégia completa (PDF p. 20);
- item 8: fases da seleção, avaliadores por estudo, tratamento de desacordos, ferramentas e concordância (PDF p. 20);
- item 9: coleta de dados, com as ferramentas de automação usadas (PDF p. 20);
- item 10b: no mapeamento, definir o sistema de classificação (PDF p. 20);
- itens 13c e 20a: tabelas, gráficos e mapas, discutidos por pergunta (PDF p. 21);
- item 23c: limitações do processo (PDF p. 22);
- itens 24b, 24c e 27: protocolo, emendas e materiais abertos, opcionais no mapeamento (PDF p. 22).

## 3. Os números e o que cada um mede

Nenhum número mede o efeito da SEGRESS. Os da Seção 2 da obra descrevem os estudos terciários que motivam a diretriz.

| Número | O que mede (definição) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 178 revisões | amostra de Budgen et al. sobre o relato | publicadas de 2010 a 2015 | PDF p. 2 `[V]` |
| 316 estudos: 178 revisões, 132 mapeamentos, 6 meta-análises | amostra de Zhou et al. sobre ameaças à validade | de 2004 a meados de 2015 | PDF p. 3 `[V]` |
| 449 estudos, 165 com ameaças, lista de 22 ameaças | Ampatzoglou et al. | de 2007 a 2016 | PDF p. 3 `[V]` |
| 241 revisões | amostra de Yang et al. com instrumento de qualidade | SE | PDF p. 4 `[V]` |
| 54% | razões para avaliar qualidade que eram selecionar estudos | Yang et al. | PDF p. 4 `[V]` |
| 27 itens | itens da PRISMA 2020 | alguns com subitens | PDF p. 5 `[V]` |
| 9 itens | informação essencial usada para testar a PRISMA 2020 | lista de Budgen et al. | PDF pp. 3 e 7, Tabela 2 `[V]` |
| 5 itens fora, 2 opcionais | o que a PRISMA-ScR retirou ou tornou opcional da PRISMA original | Tricco et al. | PDF p. 12 `[V]` |

### Figuras e tabelas em imagem (lidas na imagem)

Não há figura de resultado. A Figura 1 (PDF p. 9), sobre risco de viés e avaliação de certeza, não gerou imagem na extração `[V]`. As três imagens extraídas são pequenas e estão junto das biografias (PDF p. 26); pela posição e pelo tamanho, são retratos, sem conteúdo para a pesquisa `[I]`.

## 4. O que é comparado

- PRISMA 2020 com os problemas dos estudos terciários: os autores concluem que ela os cobre, mas exige explicação e exemplos para pesquisadores de SE (PDF pp. 7-8) `[V]`.
- PRISMA-ScR com PRISMA 2020: todos os itens necessários ao mapeamento têm correspondente, com definições a estender (PDF pp. 12-14, Tabela 5) `[V]`.
- ENTREQ e RAMESES com PRISMA 2020: os itens também têm correspondente (PDF pp. 16-18, Tabelas 7 e 8) `[V]`.
- Não há comparação empírica entre relatos feitos com e sem a SEGRESS `[I]`.

## 5. Limites

**Declarados pelos autores** `[V]`:

- a ENTREQ e a RAMESES são listas preliminares (PDF p. 19);
- a validação é preliminar e os exemplos se concentram em revisões quantitativas e qualitativas, em detrimento dos mapeamentos (PDF p. 19);
- avaliar risco de viés e certeza é a parte mais difícil e é subjetiva (PDF p. 19);
- seguir a lista pode alongar o relato, e parte das explicações reflete a visão dos autores sobre boa prática (PDF p. 22);
- o risco de adotar é maior para revisões qualitativas, e são esperadas versões novas da PRISMA-ScR (PDF p. 23).

**Achados na leitura:**

- A validação foi feita pelos próprios autores, em parte com revisões deles (PDF p. 19). Não há uso por terceiros relatado `[I]`.
- Os autores recomendam consultar o material suplementar para aplicar a lista (PDF p. 2), e ele não está na cópia local `[V]`.
- O texto não trata de LLM (*large language model*, grande modelo de linguagem). Pede o relato de ferramentas de automação (PDF p. 20) `[I]`.
- A Seção 3.2 aponta o item 23d para limitações do processo (PDF p. 8), mas as tabelas as põem no item 23c (PDF pp. 7 e 22) `[V]`.

## 6. O que o projeto usa

O [contexto da pesquisa](../contexto-da-pesquisa.md) ainda não tem eixos nem diferenciais, e não há lacuna registrada. As ligações abaixo são com as perguntas do artigo.

- **Pergunta sobre o processo** (rastreabilidade e reprodutibilidade): os itens 6 a 9, 24 e 27 dão campos concretos para a trilha: fontes e datas, fórmulas, avaliadores, ferramentas, emendas e materiais `[I]`.
- **Desenho do estudo:** a lista cobre mapeamento sistemático. Para o protocolo, SEGRESS e PRISMA-ScR não são alternativas separadas, porque a SEGRESS leva os itens da PRISMA-ScR para a estrutura da PRISMA 2020 `[I]`.
- **Ressalva de escopo:** a diretriz foi feita para SE. O tema do artigo (curadoria de dados e descoberta de conhecimento em apoio à decisão) não é, em si, SE. Adotá-la pede justificativa no protocolo `[I]`.
- **Pergunta central e subperguntas sobre o tema:** não responde. É instrumento de relato `[I]`.
- **Situação no artigo:** `fundamentacao.tex`, linha 17, e `discussao.tex`, linha 13, que a lista como candidata ao lado da PRISMA-ScR `[V]`.
- **Anotação:** rótulo da linha de base.

## 7. O que não podemos afirmar

- Que a etapa relatada no artigo segue a SEGRESS: a triagem não começou `[I]`.
- Que ela ensina a conduzir o mapeamento: é diretriz de relato (PDF p. 1) `[V]`.
- Que foi validada para mapeamentos: a validação preliminar se concentrou em outros tipos (PDF p. 19) `[V]`.
- Que melhora a qualidade dos relatos: não há medida `[I]`.
- Que serve sem adaptação fora da engenharia de software `[I]`.
- Que orienta o relato do uso de agentes ou LLMs além do que se pede para qualquer automação `[I]`.
- Que cobre um *Technology Outlook* como gênero: o alvo são estudos secundários `[I]`.

## 8. Cálculos e leituras nossas (`[I]`)

- Contagem nossa na Tabela 9 (PDF pp. 20-22). Não exigidos, ou em regra não exigidos, no mapeamento: 10a, 13b, 13d, 13e, 13f, 14, 15, 19, 20b, 20d, 21, 22 e 23b, ou seja, 13 itens ou subitens `[I]`.
- Opcionais especificamente no mapeamento: 11, 16b, 18, 24b e 24c, ou seja, 5. Os itens 24a e 27 são opcionais para todos os tipos `[I]`.
- Pelo resumo do artigo, as coletas e as fórmulas já dão material para os itens 6 e 7. O item 8 e o 16a ainda não têm o que relatar, e o protocolo segue como proposta `[I]`.

## 9. Referências cruzadas

- Artigo `artigo-outlook-v2`: `sections/fundamentacao.tex`, linha 17, e `sections/discussao.tex`, linha 13.
- [Page et al. (2021), PRISMA 2020](Page-2021-prisma-2020.md): a base da estrutura.
- [Rethlefsen et al. (2021), PRISMA-S](Rethlefsen-2021-prisma-s.md): base da lista de relato da busca citada nos itens 6 e 7.
- PRISMA-ScR: chave `tricco2018scr` no `refs.bib`.

## 10. Para o autor reler

- Completar a entrada do `refs.bib` com vol. 49, n. 3, pp. 1273-1298, e decidir entre o ano on-line (2022) e o do fascículo (2023).
- Em `discussao.tex`, linha 13, dizer que a SEGRESS é de engenharia de software e que, no mapeamento, já incorpora a PRISMA-ScR.
- Em `fundamentacao.tex`, linha 17, trocar "trata de estudos secundários" por "trata do relato de estudos secundários".
- Decidir se o material suplementar entra no acervo antes de usar a lista (baixar pede autorização).
- Conferir se saiu versão nova da PRISMA-ScR `[NV]`.

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: guia ou norma. Abordagem: não se aplica.
- Não trata de: tarefas e automação, arquiteturas.

O estudo propõe o SEGRESS, um conjunto de diretrizes para relatar revisões secundárias em engenharia de software, construído sobre o PRISMA 2020 e estendido a mapeamentos (com PRISMA-ScR) e a revisões qualitativas (com ENTREQ e RAMESES). Ele parte de críticas a estudos terciários sobre o relato de revisões sistemáticas em engenharia de software e testa a adequação do PRISMA 2020 comparando itens e com uma validação preliminar baseada em exemplos da literatura.

### Conclusões do estudo

- O SEGRESS é apresentado como um framework integrado para apoiar o relato de todos os tipos de revisão sistemática em engenharia de software. (p. 23: «SEGRESS attempts to address this issue and provide an overall integrated framework to support the reporting of all types of SE systematic reviews.»)
- Os autores consideram que adotar o SEGRESS traz mais risco em revisões qualitativas do que em revisões quantitativas e mapeamentos. (p. 23: «Adoption of SEGRESS presents a greater risk for qualitative reviews than quantitative reviews and mapping studies.»)
- Os autores pedem que pesquisadores de engenharia de software testem o checklist em síntese mista e qualitativa e relatem a experiência. (p. 23: «We hope that SE researchers interested in mixed-methods and qualitative synthesis will trial the SEGRESS checklist and comment on their experiences.»)

### Subpergunta 3: papel das pessoas

- A avaliação dos achados pelos domínios do GRADE é subjetiva e deve, em geral, ser feita por vários revisores, de forma independente. (p. 11: «The process of evaluating findings against the GRADE domains is subjective. It should usually be done by several reviewers independently.»)
- As diferenças entre as avaliações dos revisores devem ser discutidas e, se necessário, mediadas até haver acordo. (p. 11: «Differences among reviewer assessments should be discussed and, if necessary, mediated until agreement is reached.»)

### Subpergunta 4: qualidade e proveniência

- A avaliação de certeza depende do risco de viés dos estudos individuais, do risco de viés de publicação e de outros fatores, como a imprecisão das estimativas de efeito. (p. 9: «Certainty assessment relies on the results obtained by assessing RoB for individual studies, as well as the risk of publication bias and other factors such as imprecision in effect size estimates»)
- A diferença entre risco de viés e avaliação de qualidade é que o risco de viés identifica falhas metodológicas que podem enviesar o resultado dos estudos primários. (p. 8: «The important difference between RoB and quality assessment for individual studies is that RoB is about identifying potential methodological flaws that can bias the outcome of primary studies»)
- O viés de publicação ocorre porque resultados negativos podem não ser submetidos para publicação. (p. 9: «Publication bias occurs because negative results may not be submitted for publication»)
- Experimentos de laboratório pequenos, com estudantes, devem começar com alto risco de viés e, por isso, dar certeza muito baixa. (p. 10: «In SE, small-scale, student-based laboratory experiments should initially be regarded as having a high risk of bias, and thus provide very low certainty for evidence.»)

### Subpergunta 5: avaliação

- Os autores do PRISMA 2020 não fizeram validação empírica do checklist. (p. 19: «The PRISMA 2020 authors did not provide any empirical validation of their checklist.»)
- A validação preliminar do SEGRESS usa trechos de revisões quantitativas e qualitativas e deixa de lado os mapeamentos. (p. 19: «We concentrate on excerpts from a variety of quantitative and qualitative SRs, at the expense of mapping studies.»)
- Segundo os autores, o exemplo trabalhado mostra que os itens do SEGRESS tratam bem o relato de risco de viés e de qualidade da evidência. (p. 19: «The running example demonstrates that the SEGRESS items properly address the reporting of risk of bias and quality of evidence»)

### Subpergunta 6: lacunas

- Os itens de risco de viés e de certeza do SEGRESS são subjetivos de avaliar. (p. 19: «The problem with the items related to risk of bias and certainty is that assessing these issues is subjective.»)
- Segundo o texto, os autores de ENTREQ e RAMESES reconhecem que seus checklists são preliminares, o que é uma limitação do SEGRESS para revisões qualitativas. (p. 19: «A limitation of SEGRESS is that the authors of ENTREQ and RAMESES both acknowledge that their checklists are preliminary checklists.»)
- O PRISMA 2020 é fortemente orientado a revisões quantitativas e a meta-análises de experimentos formais e quase-experimentos, o que é uma desvantagem para a engenharia de software. (p. 23: «A major disadvantage of PRISMA 2020 for software engineering use is that it is strongly oriented towards quantitative systematic reviews and meta-analysis of formal experiments and quasi-experiments»)
- Os autores consideram necessária uma validação empírica mais extensa do SEGRESS pelo uso, sobretudo em revisões qualitativas. (p. 23: «undertake more extensive empirical validation through use, particularly for qualitative reviews.»)

### Limites

- Adotar o SEGRESS, ou o próprio PRISMA 2020, pode aumentar o tamanho dos relatos de revisão. (p. 22: «A practical concern is that conforming to SEGRESS (or indeed PRISMA 2020) may increase the length of reports of SRs.»)
- Os itens de risco de viés e de certeza são subjetivos de avaliar. (p. 19: «The problem with the items related to risk of bias and certainty is that assessing these issues is subjective.»)
- Os checklists qualitativos que servem de base (ENTREQ e RAMESES) são preliminares, o que o próprio estudo aponta como limitação. (p. 19: «A limitation of SEGRESS is that the authors of ENTREQ and RAMESES both acknowledge that their checklists are preliminary checklists.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
