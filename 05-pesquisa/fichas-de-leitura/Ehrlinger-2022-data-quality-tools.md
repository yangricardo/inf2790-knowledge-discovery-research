---
titulo: "Ficha de leitura: Ehrlinger e Wöß (2022), A survey of data quality measurement and monitoring tools"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Ehrlinger e Wöß (2022), A survey of data quality measurement and monitoring tools"
description: "Revisão sistemática de ferramentas de qualidade de dados (667 achadas, 13 avaliadas) quanto a perfilamento, métricas de dimensões e monitoramento contínuo;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://www.frontiersin.org/journals/big-data/articles/10.3389/fdata.2022.850611/pdf"
  - resource: "https://doi.org/10.3389/fdata.2022.850611"
  - resource: ../referencias-md/Ehrlinger-2022-data-quality-tools.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Ehrlinger e Wöß (2022), A survey of data quality measurement and monitoring tools

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://www.frontiersin.org/journals/big-data/articles/10.3389/fdata.2022.850611/pdf](https://www.frontiersin.org/journals/big-data/articles/10.3389/fdata.2022.850611/pdf) · **DOI:** [https://doi.org/10.3389/fdata.2022.850611](https://doi.org/10.3389/fdata.2022.850611)
>
> **Texto extraído:** [`referencias-md/Ehrlinger-2022-data-quality-tools.md`](../referencias-md/Ehrlinger-2022-data-quality-tools.md) (marker-fast; 30 páginas, 13 tabelas, 2 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Ehrlinger-2022-data-quality-tools.pdf`, SHA-256 `dc3339db2093…`
>
> **Palavras-chave** declaradas pelo artigo: data quality; data quality tools; data quality measurement; data quality monitoring; data profiling
<!-- estudo:fim -->

Revisão sistemática de ferramentas de qualidade de dados (667 achadas, 13 avaliadas) quanto a perfilamento, métricas de dimensões e monitoramento contínuo; está na proposta porque mostra, com a ferramenta na mão, o que as ferramentas de regras de fato fazem (regras escritas pelo usuário, nenhuma métrica de consistência pronta) e onde "integridade" aparece no vocabulário do campo.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *A Survey of Data Quality Measurement and Monitoring Tools*. Lisa Ehrlinger e Wolfram Wöß (Johannes Kepler University Linz; Software Competence Center Hagenberg). *Frontiers in Big Data* 5:850611, publicado em 31/03/2022 (recebido em 07/01/2022, aceito em 08/03/2022); tipo "Systematic Review" | `[V]` PDF p. 1; Crossref |
| Link (DOI, arXiv ou página oficial) | [10.3389/fdata.2022.850611](https://doi.org/10.3389/fdata.2022.850611) | `[V]` Crossref (licença CC BY 4.0) |
| PDF local | `../referencias-pdf/Ehrlinger-2022-data-quality-tools.pdf` (30 páginas; sha256 conferido contra o INDEX) | `[V]` |
| Estado da evidência | revisado por pares (revisores listados no PDF); estudo de funcionalidade, sem medida de eficácia | `[V]` PDF p. 1 |

## 2. O que foi avaliado

- **Tarefa.** Pergunta central: como conceitos de medição e monitoramento de qualidade são implementados em ferramentas atuais. Subperguntas: perfilamento, dimensões e métricas, monitoramento ao longo do tempo (p. 7).
- **Seleção das ferramentas.** Busca sistemática em seis fontes (ACM, GitHub, Google Scholar, IEEE, ScienceDirect, Springer), com os termos "data quality" ou "information quality" e "tool": 1.298 artigos citam 567 ferramentas; mais 110 de levantamentos anteriores e 43 da busca livre no Google; 720 depois de unir e 667 distintas (p. 8-9). Seis critérios de exclusão (domínio específico, tarefa específica, não pública, obsoleta, sem informação, paga sem teste); 17 selecionadas, 13 avaliadas, 8 comerciais e 5 abertas (p. 10). Três ferramentas baseadas em SAP e o IBM InfoSphere não puderam ser avaliados (p. 10).
- **Catálogo de requisitos.** 43 requisitos: perfilamento de dados (30), medição em dimensões e regras de negócio (8: métricas de acurácia, completude, consistência, pontualidade, outras métricas, criação de regras, regras gerais, verificação) e monitoramento (5: agendar, armazenar, recuperar, comparar, visualizar no tempo) (Tab. 3, p. 11). Cada requisito é marcado como cumprido, parcial ou não cumprido.
- **Base de teste.** Versão modernizada do banco Northwind (cinco tabelas); só o perfilamento tem casos de teste numéricos; os demais requisitos são avaliados por funcionalidade. Dois pesquisadores conferiram os resultados um do outro (p. 12). Cerca de um mês-pessoa por ferramenta (p. 10).
- **O que valida.** As ferramentas medem e monitoram qualidade sem alterar o dado (a limpeza foi excluída de propósito, porque a modificação automática raramente é possível em sistemas produtivos críticos, p. 2).
- **Como declaram regras.** O artigo não compara linguagens de regras. Registra que 10 das 13 ferramentas criam e aplicam regras de negócio, que o módulo IZDQ do InfoZoom exige escrever SQL (p. 16) e que as dimensões (acurácia, completude, consistência, pontualidade) são usadas na prática para **agrupar regras específicas do domínio** (p. 27).
- **Níveis de severidade.** A pesquisa não avalia severidade. O que há: três ferramentas (Apache Griffin, Experian Pandora, SAS Data Quality) permitem alertas quando uma regra é violada (p. 24); a métrica de consistência de Hinrichs (2002) pondera cada regra por um **grau de severidade** (Eq. 9-10, p. 6), mas nenhuma ferramenta a implementa.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 667 ferramentas; 17 selecionadas; 13 avaliadas (8 comerciais, 5 abertas) | Contagem de ferramentas "de qualidade de dados" achadas e depois filtradas | Busca de jan. 2022; critérios de exclusão EC1 a EC6 | p. 2, p. 8-10 `[V]` |
| 50,82% das 667 de domínio específico; 16,67% voltadas à limpeza sem medição própria | Fatias das 667 | idem | p. 2 `[V]` |
| Acurácia: 1 de 13 ferramentas com métrica pronta (Apache Griffin, exige base de referência); completude: 1 com métrica cumprida (MobyDQ) e 6 parciais; consistência: 0 de 13; pontualidade: 0 de 13 | Presença de métrica de dimensão pronta na ferramenta | Marcação X, parcial ou ausente | p. 23, Tab. 9 `[V]` |
| Regras de negócio: 10 de 13 ferramentas criam e aplicam; regras gerais prontas: 4 cumprem, 1 parcial | Capacidade de definir e verificar regras; regras prontas aplicáveis em geral (ex.: data de nascimento no futuro; endereços) | idem | p. 23, Tab. 9 (linhas 36 a 38); p. 24 `[V]` |
| Perfilamento: 11 de 13 ferramentas oferecem ao menos em parte; descoberta de dependências de forma completa em só 2 | Cumprimento dos requisitos 1 a 30 | Northwind | p. 25 `[V]` |
| Monitoramento ao longo do tempo: recurso premium nas ferramentas gerais; Apache Griffin é a única aberta com suporte amplo | Requisitos 39 a 43 | idem | p. 24-25, Tab. 10; p. 27 `[V]` |
| Não há precisão, revocação nem F1 | O artigo não mede eficácia de detecção | — | `[V]` (ausência no texto) |

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Rótulos em inglês, como impressos. EC é critério de exclusão (*exclusion criterion*).

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Figura 1, "Systematic search" (24330187)](../referencias-md/imagens/243301878dc0a4d3.jpg)](../referencias-md/imagens/243301878dc0a4d3.jpg) | 9 | Figura 1, "Systematic search" (`24330187`) | quadro de contagens da busca: artigos e ferramentas por fonte, soma sem duplicatas e ferramentas excluídas por critério | `[V]` colunas "Sources", "#Papers" e "#Tools". "Systematic Search" (artigos; ferramentas): ACM Digital Library 84; 34. GitHub 418; 296. Google Scholar 44; 21. IEEE Xplore Digital Library 297; 86. Science Direct 118; 20. Springer Link 337; 127. Colchete: 567. "Related Surveys" (só ferramentas): Barateiro & Galhardas 2005, 37; Fraunhofer IAO 2012, 17; Gao et al. 2016, 11; Gartner Inc. 2017, 46; Pulla et al. 2016, 10; Pushkarev et al. 2010, 6. Colchete: 110. "Random Search": Google, 43; colchete 43. Coluna "#Tools w/o duplicates": 667. Quadro "Exclude tools based on 6 exclusion criteria (EC)", com "(multi-choice)": EC1 339; EC2 267; EC3 92; EC4 102; EC5 65; EC6 10. Seta final: 17. `[I]` a soma de artigos por fonte é 1.298 (confere com o texto); a soma de ferramentas por fonte é 584 e a dos levantamentos é 127, enquanto os colchetes imprimem 567 e 110 (diferença de 17 nos dois casos, que o texto extraído não explica); a soma dos seis critérios é 875, maior que as 650 excluídas, o que casa com "multi-choice"; 339 de 667 é 50,82%, o valor que a ficha registra para domínio específico | o texto extraído traz os totais (1.298 artigos, 567, 110, 43, 720 somados e 667 distintas), diz que 567 e 110 incluem duplicatas e dá os 267 do critério 2 com a divisão em 111, 46 e 110; as contagens por fonte, por levantamento e por critério (exceto o critério 2) só estão na imagem |

## 4. O que é comparado

- **Muda:** a ferramenta (8 comerciais, 5 abertas) e o requisito (43). Cada ferramenta recebe X, p ou "−" por requisito e notas de interface e suporte de 1 a 5 (Tab. 4, p. 14).
- **Não muda:** a base de teste (Northwind), o catálogo e o procedimento de avaliação.
- **Não compara:** ferramentas por eficácia na detecção de erros, nem linguagens de regra, nem severidade. Great Expectations e a biblioteca da Amazon (Schelter et al.) **não** estão entre as 13 (`[V]`: não aparecem no texto).

## 5. Limites declarados pelos autores

- A seleção é o principal risco à validade; só 17 das 667 foram estudadas, com critérios rígidos (p. 10).
- As ferramentas mudam rápido, sobretudo as abertas (p. 24); versões de 2018 e 2019 (p. 13, Tab. 4).
- Três ferramentas SAP e o IBM InfoSphere não foram avaliados; duas ferramentas (Ataccama ONE e Talend) têm versões pagas com monitoramento que não foram testadas (p. 24).
- Métricas de dimensão são avaliadas por funcionalidade, sem casos de teste numéricos (p. 12).
- Os próprios autores concluem que as dimensões e métricas gerais têm pouca relevância prática e que um enfoque sem dimensões, centrado em dado faltante e duplicata, seria mais realista (p. 27).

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
