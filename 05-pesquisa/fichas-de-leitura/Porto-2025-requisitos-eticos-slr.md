---
titulo: "Ficha de leitura: Porto et al. (2025), requisitos éticos na era da IA (revisão sistemática)"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Porto et al. (2025), requisitos éticos na era da IA (revisão sistemática)"
description: "Revisão sistemática da literatura (SLR) brasileira sobre técnicas, métodos, processos, frameworks e ferramentas para elicitar, analisar, especificar, validar e gerir requisitos éticos, com 47 estudos…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://sol.sbc.org.br/index.php/sbsi/article/download/34383/34174"
  - resource: "https://doi.org/10.5753/sbsi.2025.246613"
  - resource: ../referencias-md/Porto-2025-requisitos-eticos-slr.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Porto et al. (2025), requisitos éticos na era da IA (revisão sistemática)

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://sol.sbc.org.br/index.php/sbsi/article/download/34383/34174](https://sol.sbc.org.br/index.php/sbsi/article/download/34383/34174) · **DOI:** [https://doi.org/10.5753/sbsi.2025.246613](https://doi.org/10.5753/sbsi.2025.246613)
>
> **Texto extraído:** [`referencias-md/Porto-2025-requisitos-eticos-slr.md`](../referencias-md/Porto-2025-requisitos-eticos-slr.md) (marker-fast; 10 páginas, 16 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Porto-2025-requisitos-eticos-slr.pdf`, SHA-256 `afb06a428719…`
>
> **Palavras-chave** declaradas pelo artigo: Ethical Requirements; Requirements Elicitation; Systematic Litera · inferidas da leitura: user stories; ECCOLA; data governance; interviews; modeling
<!-- estudo:fim -->

Revisão sistemática da literatura (SLR) brasileira sobre técnicas, métodos, processos, frameworks e ferramentas para elicitar, analisar, especificar, validar e gerir requisitos éticos, com 47 estudos aceitos; está na proposta como o mapa mais recente da literatura de requisitos éticos, com a conclusão de que **não há abordagem consolidada**. Tem **contagens internas inconsistentes**, listadas na seção 7.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Ethical Requirements in the Age of Artificial Intelligence: A Systematic Literature Review*. Daniel de Paula Porto, Renata De Castro Vianna Prado, Gilmar dos Santos Marques, André Luiz Marques Serrano, Fabio L. L. de Mendonça e Edna Dias Canedo (Universidade de Brasília; FAPDF). *Anais do XXI Simpósio Brasileiro de Sistemas de Informação* (SBSI 2025), Recife, 19-23/05/2025, pp. 663-672. 10 páginas | `[V]` PDF p. 1; Crossref (10.5753/sbsi.2025.246613) |
| Link (DOI, arXiv ou página oficial) | [DOI 10.5753/sbsi.2025.246613](https://doi.org/10.5753/sbsi.2025.246613); material de apoio: [DOI 10.5281/zenodo.14170192](https://doi.org/10.5281/zenodo.14170192) (citado na p. 10, não aberto) | `[V]` Crossref (2026-11-13); Zenodo `[NV]` |
| PDF local | [PDF original](https://sol.sbc.org.br/index.php/sbsi/article/download/34383/34174) (cópia local, fora do git: `05-pesquisa/referencias-pdf/Porto-2025-requisitos-eticos-slr.pdf`) (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | Anais de simpósio revisados por pares (versão publicada, que é a que temos) | `[V]` |

## 2. O que foi avaliado

Uma única pergunta de pesquisa: que técnicas, métodos, processos, frameworks e ferramentas a literatura descreve para elicitação, análise, especificação, validação e gestão de requisitos éticos (p. 2) `[V]`. Método: protocolo de Kitchenham e Charters, busca por PICO em ACM, IEEE Xplore, Scopus e Web of Science (título, resumo e palavras-chave), ferramenta StArt para duplicatas, critérios de inclusão (apresentar técnica, método, processo, framework ou ferramenta de requisitos éticos; artigo revisado por pares) e exclusão (fora do contexto, não revisado por pares, não primário ou duplicado, menos de seis páginas, antes de 2009, fora do inglês e do português), avaliação de qualidade com cinco perguntas (nota 0, 0,5 ou 1; cerca de 2,5 pontos para aceitar) e extração com dois revisores (p. 3) `[V]`. O texto **não** relata as notas de qualidade por estudo; remete ao material no Zenodo `[V]`.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 2344 → 1477 | Artigos devolvidos pela busca e artigos únicos após remover duplicatas | Antes da triagem | p. 3 `[V]` |
| 132 | Estudos escolhidos pelos critérios, todos lidos por inteiro | | p. 3 `[V]` |
| 47 (34,8%), 83 (62,9%), 3 (2,3%) | Aceitos; rejeitados na extração; marcados como duplicados | Entre os 132 | p. 3 `[V]` (não fecham com o total; ver seções 7 e 8) |
| 2013 a 2024 | Intervalo de publicação dos 47; picos em 2022 (10) e 2023 (9) | Fig. 1: 1, 1, 1, 2, 7, 5, 7, 10, 9 e 4, por ano de 2013 a 2024 (a soma está na seção 8) | p. 3 `[V]` (lido na imagem) |
| 7, 5, 4 | Estudos com análise de diretrizes e princípios éticos (7), ECCOLA (5) e técnicas centradas em histórias de usuário (4) | Tabela 2 | p. 5 `[V]` |
| 3 e 3 | Processos mais citados: elicitação, análise e priorização de requisitos (3) e gestão ágil (3) | Tabela 4 (o texto da p. 4 diz cinco para a gestão ágil) | p. 5 `[V]` |
| 38, 38, 11, 10, 8 | Estudos que tratam as fases de elicitação, especificação, validação, análise e gestão | Tabela 8 | p. 6 `[V]` |
| 6 de 47 | Estudos cujo domínio de aplicação é **IA** (os demais: agentes autônomos 4, saúde 4 ou 5, IoT 2, outros 4, e o restante sem domínio listado) | Tabela 10 | p. 7 `[V]` |
| 31 e 14 | Estudos conduzidos na academia e na indústria (mais 2 de "ilustração dos autores") | Contexto | p. 7 `[V]` |
| 43 (ou 44), 2, 1 | Análise qualitativa, quantitativa e mista | Tabela 13 (texto diz 44) | p. 7 `[V]` |
| 3, 4, 6, 9 e 24 | Avaliação por: entrevistas e análise qualitativa (3); aplicação prática e validação de ferramenta (4); estudos empíricos e oficinas (6); estudos de caso (9); **sem avaliação ou avaliação limitada (24)** | Tabela 14 | p. 8 `[V]` |
| 31, 26, 13, 6 | Estudos que apontam como lacunas: avaliar e melhorar processos éticos de projeto (31), integrar ética aos processos de desenvolvimento (26), estudos de caso e implementação prática (13) e novas ferramentas (6) | Tabela 15 | p. 9 `[V]` |
| 17 e 8 | Estudos que citam como impacto positivo transparência, accountability e confiança (17) e como impacto negativo mais complexidade e carga de trabalho (8) | Seção 5.2 | p. 8 `[V]` |

## 4. O que é comparado

Nada é comparado entre condições. A revisão **agrupa** as abordagens por tipo (técnica, método, processo, framework, ferramenta) e conta ocorrências; nenhuma abordagem é testada contra outra nem contra uma linha de base `[V]`. Os autores destacam que as técnicas mais encontradas são análise de diretrizes éticas e ECCOLA e que nenhum método se sobressai (pp. 4 e 9) `[V]`.

## 5. Limites declarados pelos autores

- Ameaças por referência a Zhou et al.: pergunta de pesquisa que pode não cobrir todos os aspectos; bases consultadas; duplicatas (mitigadas com a StArt); viés de seleção, mitigado por critérios e por sessões de revisão de até quatro horas; viés de extração, com um segundo autor para dúvidas (pp. 9-10) `[V]`.
- Os resultados se baseiam **só no que cada estudo explicitamente relata**, e muitos estudos são de pesquisa em estágio inicial, o que pode obscurecer aspectos (p. 10) `[V]`.
- A busca foi só em inglês e português, e só em quatro bases (p. 3) `[V]`.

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

- Tipo: levantamento. Abordagem: não se aplica.

O estudo faz uma revisão sistemática da literatura sobre requisitos éticos em sistemas de IA e software, seguindo Kitchenham e Charters. Foram aceitos 47 estudos, publicados entre 2013 e 2024, sobre técnicas, métodos, processos, frameworks e ferramentas para elicitar e especificar requisitos éticos.

### Conclusões do estudo

- Conclui que não há uma abordagem consolidada para requisitos éticos, nem uma que a comunidade tenha adotado de forma ampla. (p. 10: «No consolidated approach was identified or widely adopted by the community.»)
- Recomenda que a preocupação com a ética se estenda por todo o ciclo de vida do software, e não só às fases iniciais. (p. 10: «However, this concern must extend throughout the software lifecycle, ensuring that ethical principles are considered at all stages.»)

### Subpergunta 1: tarefas e automação

- As fases de elicitação e especificação são as mais tratadas pelos estudos primários. (p. 2: «The requirements elicitation and specification phases are the most frequently addressed by primary studies.»)
- A maioria dos estudos fez análise qualitativa de dados. (p. 2: «Additionally, most studies conducted qualitative data analysis»)

### Subpergunta 2: arquiteturas

- Técnicas baseadas em histórias de usuário aparecem em quatro estudos, e a “Ethical User Story” em dois. (p. 3: «Techniques centered on user stories were standard, appearing in four studies, including the “Ethical User Story” in two.»)
- Os frameworks dos estudos variam muito e integram princípios e valores éticos aos projetos de sistemas em abordagens diversas. (p. 4: «The frameworks used in the studies analyzed reflect a variety of approaches to integrating ethical principles and values into systems projects.»)
- Várias ferramentas foram apresentadas, mas nenhuma foi tratada em mais de um estudo. (p. 9: «Several tools were presented, but none were directly addressed in more than one study.»)

### Subpergunta 3: papel das pessoas

- Pesquisas indicam que requisitos éticos são raramente priorizados em níveis gerenciais, sobretudo pelo baixo impacto percebido e pela falta de valor financeiro. (p. 2: «Research indicates that ethical requirements are rarely prioritized at management levels, primarily due to their perceived low impact on human lives and lack of financial value.»)
- A educação ética de estudantes e profissionais é foco de vários estudos. (p. 7: «Ethical education for students and professionals is a key focus in several studies.»)

### Subpergunta 4: qualidade e proveniência

- Um dos requisitos éticos listados é a responsabilidade: definir responsabilidades claras pelos resultados produzidos pelo sistema. (p. 4: «(4) Responsibility: Establish clear responsibilities for the results produced by the systems.»)
- Um dos requisitos éticos listados é a privacidade: proteger os dados dos usuários contra acesso não autorizado e vazamentos. (p. 4: «(9) Privacy: Protect users’ data from unauthorized access and breaches.»)
- Um dos requisitos éticos listados é a transparência: tornar processos e decisões do sistema acessíveis e compreensíveis aos usuários. (p. 4: «(6) Transparency: Making system processes and decisions accessible and understandable to users.»)

### Subpergunta 5: avaliação

- Os autores avaliaram a força da evidência dos estudos aceitos com critérios de qualidade. (p. 3: «We performed a quality assessment on the accepted papers to evaluate the relative strength of the empirical evidence or findings reported.»)
- Os estudos foram avaliados com métodos variados para analisar e validar as práticas e teorias discutidas. (p. 7: «The studies were evaluated using various methods, reflecting different approaches to analyzing and validating the practices and theories discussed.»)
- Os autores conferiram se a string de busca retornava os estudos já conhecidos, como forma de validá-la. (p. 9: «We checked whether it could return all the previously known studies to validate the search string used.»)

### Subpergunta 6: lacunas

- A recomendação mais frequente é adotar frameworks, métodos ou modelos, citada por 13 estudos. (p. 8: «Adoption of Frameworks, Methods, or Models is the most frequent recommendation, with 13 studies suggesting that frameworks and structured methods can improve the integration of ethical requirements.»)
- Uma análise mais ampla dos impactos sociais é a recomendação menos frequente, citada por três estudos. (p. 8: «Social Impacts and Expanded Considerations is the least frequent recommendation, with three studies suggesting that a broader analysis of social impacts should be considered.»)
- Os autores pretendem pesquisar como a IA pode ajudar nessas atividades de requisitos, o que fica em aberto no estudo. (p. 10: «We intend to research how AI can help in these activities.»)

### O que foi medido

- número de artigos retornados pela busca inicial, antes da remoção de duplicados: 2344 (busca em ACM, IEEE Xplore, Scopus e Web of Science, por título, resumo e palavras-chave) (p. 3: «Initially, 2344 papers were returned through the search string»)
- número de estudos que usam análise qualitativa de dados: 44 (estudos aceitos na revisão) (p. 7: «Qualitative analysis is predominant and used in 44 studies»)
- número de estudos realizados em academia: 31 (estudos aceitos na revisão, por local de realização) (p. 7: «“Academia” is the most common location, with 31 studies conducted in academic institutions»)

### Limites

- As conclusões se baseiam só no que cada estudo relata, então só valem as características explicitamente citadas. (p. 10: «It’s important to note that the conclusions in this RSL were based solely on the reports from each study, which means only the characteristics explicitly mentioned were analyzed.»)
- Muitos estudos ainda estão em desenvolvimento, o que pode deixar aspectos de pesquisa pouco claros e afetar as conclusões. (p. 10: «Additionally, many studies are still in development (i.e., early-stage research), which may result in unclear research aspects.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
