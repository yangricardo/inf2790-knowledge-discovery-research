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
> **Palavras-chave** declaradas pelo artigo: machine learning; requirements engineering; interview study; data science; arXiv cs.LG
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

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
