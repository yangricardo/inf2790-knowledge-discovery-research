---
titulo: "Ficha de leitura: Ahmad et al. (2023), engenharia de requisitos para IA (mapeamento sistemático)"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Ahmad et al. (2023), engenharia de requisitos para IA (mapeamento sistemático)"
description: "Mapeamento sistemático de 43 estudos primários (de 2010 a meados de 2021) sobre engenharia de requisitos para sistemas de IA (RE4AI): frameworks, notações, ferramentas, métodos de avaliação,…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2212.10693"
  - resource: "https://doi.org/10.1016/j.infsof.2023.107176"
  - resource: ../referencias-md/Ahmad-2023-re-for-ai-mapeamento.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Ahmad et al. (2023), engenharia de requisitos para IA (mapeamento sistemático)

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2212.10693](https://arxiv.org/pdf/2212.10693) · **DOI:** [https://doi.org/10.1016/j.infsof.2023.107176](https://doi.org/10.1016/j.infsof.2023.107176) · **Página do artigo:** [https://arxiv.org/abs/2212.10693](https://arxiv.org/abs/2212.10693)
>
> **Texto extraído:** [`referencias-md/Ahmad-2023-re-for-ai-mapeamento.md`](../referencias-md/Ahmad-2023-re-for-ai-mapeamento.md) (marker-fast; 45 páginas, 25 tabelas, 12 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Ahmad-2023-re-for-ai-mapeamento.pdf`, SHA-256 `5d348668d69c…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.SE
<!-- estudo:fim -->

Mapeamento sistemático de 43 estudos primários (de 2010 a meados de 2021) sobre engenharia de requisitos para sistemas de IA (RE4AI): frameworks, notações, ferramentas, métodos de avaliação, domínios, limites e desafios, com sete recomendações de pesquisa; está na proposta como a visão de conjunto da etapa de requisitos, e o seu recorte temporal é **anterior aos LLM**.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Requirements Engineering for Artificial Intelligence Systems: A Systematic Mapping Study*. Khlood Ahmad (Deakin), Mohamed Abdelrazek (Deakin), Chetan Arora (Deakin), Muneera Bano (CSIRO Data61) e John Grundy (Monash). *Information and Software Technology* 158, art. 107176, junho de 2023. Cópia: arXiv v1, 20/12/2022, 45 páginas, marca de preprint submetido à Elsevier | `[V]` PDF p. 1; Crossref (10.1016/j.infsof.2023.107176); arXiv |
| Link (DOI, arXiv ou página oficial) | [DOI 10.1016/j.infsof.2023.107176](https://doi.org/10.1016/j.infsof.2023.107176); [arXiv 2212.10693](https://arxiv.org/abs/2212.10693) | `[V]` Crossref e arXiv (2026-11-13) |
| PDF local | [PDF original](https://arxiv.org/pdf/2212.10693) (cópia local, fora do git: `05-pesquisa/referencias-pdf/Ahmad-2023-re-for-ai-mapeamento.pdf`) (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | Artigo de periódico revisado por pares; a cópia lida é o **preprint** (dez/2022), que pode diferir do publicado. É versão estendida de um artigo de RE 2021 com 27 estudos (p. 2) | `[V]` / diferença `[NV]` |

## 2. O que foi avaliado

Não é um estudo de um sistema: é um **mapeamento** da literatura, seguindo Kitchenham e Petersen, com quatro perguntas: quais frameworks, notações, linguagens de modelagem e ferramentas existem (RQ1), quais métodos de avaliação se usam (RQ2), quais domínios e áreas de IA são alvo (RQ3) e quais limitações e desafios há (RQ4) (p. 2) `[V]`. Seis bases (IEEE Xplore, ACM DL, Google Scholar, ScienceDirect, SpringerLink e Scopus), busca por *string* sobre o resumo, com o princípio de que a *string* só era fechada depois de reencontrar os trabalhos já conhecidos (p. 7) `[V]`. **Janela temporal: 2010 a meados de 2021** (pp. 6 e 29) `[V]`.

Critérios: entram estudos primários de RE para IA, em inglês e revisados por pares; saem revisões, estudos que usam IA para fazer RE (o inverso), resumos sem texto completo e capítulos e artigos de revista não científica (p. 7) `[V]`. Os estudos foram classificados em **empíricos** (30, com componente de avaliação) e **não empíricos** (13, só ideia, modelo ou protótipo sem avaliação) e passaram por avaliação de qualidade, **sem descartar nenhum** por causa do pequeno número (pp. 8-9) `[V]`. A busca incluiu termos como "chatbot", mas é de antes dos LLM `[V]`/`[I]`.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 2787 | Artigos recuperados pela busca inicial | Antes de triagem; 26 duplicados removidos | p. 8 `[V]` |
| 87, 18, 105 | Artigos após a seleção inicial; novos por *snowballing*; total lido por inteiro | Sem novos na 2ª rodada de *snowballing* | p. 8 `[V]` |
| 26, 23, 1, 9, 2 | Excluídos do conjunto de 105: secundários (26), irrelevantes (23), voltados a IA para RE (1), com foco não relacionado a IA (9) e *preprints* não publicados (2) | | p. 8 `[V]` |
| 44 → **43** | Estudos primários; um é retirado por ser a mesma pesquisa publicada duas vezes | Base do mapeamento | p. 8 `[V]` |
| 30 e 13 | Estudos empíricos e não empíricos | Classificação dos autores | p. 9 `[V]` |
| 3, 6, 2 e 3 | Frameworks, linguagens de modelagem ou notações, ferramentas e métodos de avaliação identificados | Contribuição declarada | p. 3 `[V]` |
| 9 e 7 | Limitações e desafios de RE4AI identificados; recomendações de pesquisa | Seções 4.4 e 6 | pp. 3, 25-28 e 30-35 `[V]` |
| 9 de 30 | Estudos empíricos que não relatam resultados negativos nem tratam validade | Ameaça de viés de publicação | p. 29 `[V]` |

Resultados qualitativos: a maioria dos estudos usa UML e modelagem orientada a objetivos (GORE) para modelar requisitos, com crescente interesse em modelagem específica de domínio (p. 36) `[V]`; os estudos empíricos concentram-se em veículos autônomos e em requisitos de dados, com poucas avaliações empíricas de ética, explicabilidade e confiança (resumo, p. 1; seção 4.3, p. 22-23) `[V]`; os desafios mais recorrentes são os requisitos de dados e a decisão de trade-offs, seguidos do surgimento de novos requisitos (p. 25, Fig. 13) `[V]`; entre os métodos de avaliação, o estudo de caso é o mais comum, depois o experimento, e a entrevista é a forma de coleta mais popular (p. 19) `[V]`.

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Leitura da imagem em tamanho cheio. `[V]` é o que está impresso na imagem; `[I]` é leitura nossa.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Fig. 1, processo de extração dos artigos](../referencias-md/imagens/91a951e15bd49353.png)](../referencias-md/imagens/91a951e15bd49353.png) | 6 (`91a951e1`) | Fig. 1, processo de extração dos artigos | Fluxograma em cinco colunas (busca inicial, critérios iniciais de seleção, snowballing, leitura do texto completo, critérios de qualidade), com um cilindro por base e a contagem de artigos em cada etapa | `[V]` Busca inicial, por base: Science Direct 44; Scopus 619; Google Scholar 537; IEEE 440; ACM 346; SpringerLink 801; resultado "2787 papers extracted". Seleção inicial, por base: Science Direct 2; Scopus 12; Google Scholar 26; IEEE 30; ACM 10; SpringerLink 7; resultado "87 papers selected". Snowballing: "Forward & backward snowballing = 8" mais "Author & RE venue search = 10", resultado "18 papers". "105 papers"; "Selection based on full text" mais "Remove out of scope + review papers", resultado "43 papers". Critérios de qualidade: "Empirical evaluations = 30", com Case study = 14, Experiment = 8 e Survey = 10; e "Primary with no evaluation papers = 13". `[I]` As contagens por base somam 2787 e 87, e 8 + 10 = 18, como no texto. Case study 14 + Experiment 8 + Survey 10 dá 32, e não os 30 empíricos: a Fig. 7 do texto (p. 19) traz Survey 8 e Experiment 8, que somam 30 com os 14 estudos de caso. O "Survey = 10" da Fig. 1 destoa. A figura não mostra os 26 duplicados nem os 44 antes do duplicado retirado | Os totais 2787, 87, 18, 105 e 43 e a divisão 30 e 13 estão no texto (p. 8-9); o texto extraído da figura saiu como tabela truncada ("Direct 44", "Scholar 537"), sem as demais contagens por base |
| [![Veículos dos estudos selecionados](../referencias-md/imagens/347747e4e6f13ebf.png)](../referencias-md/imagens/347747e4e6f13ebf.png) | PDF p. 13 | Figura 5 (`347747e4`) | Rosca com a distribuição dos estudos por tipo de veículo e, no anel externo, entre empíricos e não empíricos. | Anel interno: Conferences 51%, Workshops 30%, Journals 19%. Anel externo: Conferences Empirical 32%, Conferences Non-empirical 20%, Workshops Empirical 19%, Workshops Non-empirical 8%, Journals Empirical 19%. [V] | Na p. 13 o texto ordena conferências, workshops e periódicos sem dar percentuais; a imagem os acrescenta, e neles os workshops do anel externo somam 27% contra 30% no interno (conferências, 52% contra 51%). [V] |

## 4. O que é comparado

Nada é medido entre condições. O mapeamento **conta e descreve** abordagens; o que se compara é a ocorrência de temas (domínios, métodos, desafios) entre os 43 estudos `[V]`. Os autores registram que, entre a primeira busca (27 estudos, até meados de 2020) e a segunda (16 novos, até meados de 2021), os desafios mudaram pouco e os estudos novos tenderam a avaliar soluções propostas em vez de apontar problemas (pp. 2 e 25) `[V]`.

## 5. Limites declarados pelos autores

- O recorte é de **2010 a meados de 2021**; qualquer estudo fora disso não aparece (p. 29) `[V]`.
- Validade interna: um único autor fez a primeira triagem, com verificação por outros; vieses de seleção mitigados por reuniões; a codificação foi feita pela primeira autora, com reuniões para mitigar viés (pp. 29-30) `[V]`.
- 9 dos 30 estudos empíricos não relatam resultados negativos nem ameaças (p. 29) `[V]`.
- Para evitar viés, nenhum estudo foi descartado na avaliação de qualidade, **dado o pequeno número**; a avaliação só serviu para ordenar os estudos (p. 9) `[V]`.
- Os autores **não** se concentram em subáreas da IA, por falta de pesquisa específica de cada uma (p. 2) `[V]`.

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
