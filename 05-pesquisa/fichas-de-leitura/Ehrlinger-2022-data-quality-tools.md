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
> **Palavras-chave** declaradas pelo artigo: data quality; data quality tools; data quality measurement; data quality monitoring; data profiling · inferidas da leitura: Apache Griffin; DataCleaner; DataHub; Northwind; data steward; data cleansing; completeness; timeliness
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

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: levantamento. Abordagem: não se aplica.

O estudo faz um levantamento sistemático de ferramentas de qualidade de dados: identificou 667 ferramentas e avaliou 13 delas, com um catálogo de requisitos de perfilagem, medição e monitoramento. O material são as próprias ferramentas, testadas numa base Northwind modernizada; esta parte do texto não trata de LLMs.

### Conclusões do estudo

- Os autores não encontraram ferramenta que implemente uma gama ampla de métricas para as dimensões principais que a pesquisa propõe. (p. 2: «We did not find a tool that implements a wider range of DQ metrics for the most important DQ dimensions as proposed in research papers»)
- Em ferramentas de uso geral, o monitoramento de qualidade costuma ser recurso pago, disponível só nas versões profissionais. (p. 2: «In general-purpose DQ tools, DQ monitoring is considered a premium feature, which is liable to costs and only provided in professional versions.»)
- O levantamento permite discutir criticamente conceitos aceitos na pesquisa, mas quase não implementados nas ferramentas. (p. 1: «On the one hand, this survey allows a critical discussion of concepts that are widely accepted in research, but hardly implemented in any tool observed, for example, generally applicable data quality metrics.»)
- Os autores concluem que há forte necessidade de questionar o uso atual de dimensões e métricas de qualidade de dados. (p. 27: «We conclude that there is a strong need to question the current use of DQ dimensions and metrics.»)
- Os autores sugerem uma abordagem prática para automatizar a medição de qualidade, sem depender de dimensões. (p. 27: «Since our focus is the automation of DQ measurement, a practical approach would be required without the need for DQ dimensions»)
- Os autores pretendem usar análise de séries temporais para estudar resultados de monitoramento e prever tendências. (p. 28: «Part of our ongoing research is to exploit time-series analytics for further investigation of DQ monitoring results in order to predict trends and sudden changes in the DQ»)

### Subpergunta 1: tarefas e automação

- Na prática, as tarefas de limpeza que podem ser automatizadas são padronização de dados de clientes, deduplicação e pareamento. (p. 4: «In practice, automatable cleansing tasks include customer data standardization, deduplication, and matching.»)
- Segundo o texto, outro trabalho (pesquisa alemã) relata que 63 % das empresas determinam a qualidade de dados manualmente e de forma ad hoc. (p. 2: «Yet, according to a German survey, 66 % of companies use Excel or Access solutions to validate their DQ and 63 % of the companies determine their DQ manually and ad hoc»)
- Apache Griffin, Experian Pandora e SAS Data Quality permitem definir alertas quando ocorre um erro específico ou uma regra é violada. (p. 24: «Apache Griffin, Experian Pandora, and SAS Data Quality also allow alerts to be defined, when specific errors occur or when a defined rule is violated.»)
- Nas ferramentas atuais, o usuário escolhe recursos de perfilamento ou define regras, aplicadas a atributos ou tabelas isoladas. (p. 26: «Current DQ tools allow users to select data profiling features or to define rules, which are then applied to single attributes or tables.»)
- Para reduzir o esforço em grandes infraestruturas, seria preciso um perfilamento inicial mais automático e já útil de início. (p. 26: «To ease the high initialization effort for large information system infrastructures, more automated, initial and still meaningful out-of-the-box profiling would be required.»)

### Subpergunta 2: arquiteturas

- O DataCleaner usa aprendizado de máquina para detectar duplicatas, em dois modos: sem treino (considerado experimental) e com modelo treinado. (p. 22: «DataCleaner implements a ML-based approach that distinguishes between two modes: untrained detection (considered experimental) and a training mode plus duplicate detection using the trained ML model»)
- Nas ferramentas de detecção de duplicatas, a diferença entre elas está na escolha das funções de distância para os valores dos atributos. (p. 22: «The major difference in the implementations is the selection of distance functions for the attribute values.»)
- A instalação do Apache Griffin foi trabalhosa por causa das suas dependências, em contraste com as outras ferramentas. (p. 13: «Due to these dependencies, the installation was very cumbersome in contrast to other tools.»)
- Pesquisas recentes usam métodos de aprendizado de máquina no perfilamento, mas as ferramentas de uso geral não aproveitam totalmente essas funções. (p. 26: «In recent years, numerous research initiatives concerning data profiling have been carried out that also use ML-based methods. Current general-purpose DQ tools do not take full advantage of these features.»)
- Redes neurais exigem cuidado na medição de qualidade, por serem caixas-pretas e difíceis de interpretar. (p. 26: «A counterexample are neural networks, which are increasingly applied in recent research initiatives, but need to be handled with care for DQ measurement, because they are black-box and hard to interpret.»)

### Subpergunta 3: papel das pessoas

- No DataHub, além da visão do administrador, há uma visão de data steward para usuários de negócio, que resolvem duplicatas ambíguas. (p. 15: «DataHub (with its vision of a single customer view) offers in addition to the administrator’s view a data steward view, which is specifically dedicated to business users, for example, to resolve ambiguous duplicates.»)
- Segundo o texto, outro trabalho (a norma ISO 8000) exige validação pelos usuários na medição pragmática; por isso o monitoramento totalmente automático fica restrito aos aspectos sintáticos e semânticos. (p. 4: «According to the ISO standard 8,000 (ISO 8000-8:2015(E), 2015), pragmatic data quality measurement requires interaction with the respective users who validate the data. Consequently, fully automated DQ monitoring is …»)
- Segundo o texto, outras estratégias de qualidade de dados indicam que o usuário deve criar as métricas e ajustá-las aos dados. (p. 27: «Several DQ strategies also indicate the fact that DQ metrics should be created by the user and adjusted to the data»)
- Segundo o texto, outro trabalho (Piro, 2014) afirma que dimensões objetivamente mensuráveis exigem configuração manual pelo usuário. (p. 27: «Also Piro (2014) states that objectively measurable DQ dimensions previously require a manual configuration by a user.»)

### Subpergunta 4: qualidade e proveniência

- Segundo o texto, outro trabalho (Maydanchik) diz que a limpeza automática pode inserir erros novos, pouco compreendidos. (p. 4: «While automated data cleansing methods are very valuable for large amounts of data, they pose risks to insert new errors that are rarely well understood»)
- Segundo o texto, a literatura define a acurácia de várias formas, e ela às vezes é descrita como a dimensão mais importante. (p. 5: «Although accuracy is sometimes described as the most important data quality dimension, a number of different definitions exist»)
- Todas as ferramentas avaliadas permitem armazenar os resultados de medição e de perfilagem (CDQM-40). (p. 24: «The storage (CDQM-40) of DP or DQM results is possible in all tools.»)
- As métricas implementadas nas ferramentas têm limites: algumas só valem no nível de atributo, outras exigem padrão-ouro e outras têm erros. (p. 26: «Identified DQ metric implementations have several drawbacks: some are only applicable on attribute-level (e.g., no aggregation possibility), some require a gold standard that might not exist, and some have …»)
- Ao avaliar a qualidade de uma única fonte, métricas que dependem de padrão-ouro não servem, pois ele costuma faltar. (p. 26: «in scenarios where the quality of a single data source should be assessed, such metrics are not suitable since a reference or gold standard is often not available»)
- Só o Informatica DQ agrega métricas de coluna até o nível de tabela, e não além. (p. 26: «Informatica DQ is the only tool that allows to aggregate column-level metrics on table-level, but not higher.»)

### Subpergunta 5: avaliação

- Os casos de teste de perfilagem foram executados por dois pesquisadores, que conferiram os resultados um do outro. (p. 12: «All test cases were conducted by two researchers (one of whom is the lead author of this article), who verified each other’s results.»)
- Nos testes de quantis, as ferramentas interpretam de modos diferentes a notação e o tipo de quantil. (p. 19: «It can be summarized that the determination of quantiles is interpreted differently in the single DQ tools with respect to the notation»)
- Nos testes de cardinalidade, os resultados das ferramentas tiveram precisão diferente no cálculo dos percentuais. (p. 17: «The test case results also reveal different precision for the calculation of the percentages.»)
- Segundo os requisitos do estudo, o Informatica DQ foi considerado a ferramenta mais madura entre as avaliadas. (p. 25: «Overall and according to our requirements, we experienced Informatica DQ as the most mature DQ tool.»)
- Três ferramentas de código aberto foram instaladas a partir do GitHub e exigiram conhecimento técnico para a instalação. (p. 25: «Three open-source tools (Apache Griffin, MobyDQ, and OpenRefine) were installed from GitHub and thus required technical knowledge for the setup.»)

### Subpergunta 6: lacunas

- Nenhuma ferramenta avaliada faz detecção multivariada de valores discrepantes. (p. 21: «We have not found a tool that supports multivariate outlier detection»)
- Perfilagem multicoluna avançada quase nunca é bem suportada, e nenhuma ferramenta faz mineração de regras de associação. (p. 21: «Apart from duplicate detection, which is a widely supported feature, advanced multi-column features are rarely supported satisfactorily. No single tool offers association rule mining (DP- 26)»)
- Nenhuma ferramenta avaliada implementou a dimensão atualidade (timeliness) como descrita no texto. (p. 23: «We did not find an implementation for the timeliness dimension as discussed in Section 2.2.4.»)
- Entre as ferramentas livres, só o Apache Griffin oferece suporte abrangente ao monitoramento contínuo de qualidade (CDQM). (p. 24: «With respect to the open-source tools, only Apache Griffin provides comprehensive CDQM support»)
- Os autores consideram essencial uma declaração clara dos cálculos e algoritmos usados pelas ferramentas. (p. 28: «While we identified the need for more automation in data profiling and DQ measurement (with respect to initialization as well as continuous DQ monitoring), at the same time, a clear declaration and explanation of the …»)
- Fora a completude e a unicidade no nível do atributo, nenhuma dimensão de qualidade tem implementação e definição consensuais. (p. 27: «Apart from completeness and uniqueness on attribute-level, no DQ dimension finds wide-spread agreement in the implementation and definition in practice.»)

### O que foi medido

- Razão entre valores distintos e número de linhas (DP-5), caso de teste em Customer.Country: 23 % (Datamartist), 23,07 % (Informatica) e 23,08 % (demais ferramentas) (base Northwind modernizada; caso de teste em Customer.Country) (p. 19: «The test case for DP-5 yielded 23 % with Datamartist, 23.07 % with Informatica, and 23.08 % with the other tools.»)
- Coeficiente de correlação de Pearson entre OrderItem.UnitPrice e OrderItem.Quantity (DP-25): -0.045350608 no Aggregate Profiler, que não bateu com a conferência dos autores (base Northwind modernizada; só o Aggregate Profiler calcula Pearson) (p. 21: «However, our test case for DP-25 (Pearson correlation between OrderItem.UnitPrice and OrderItem.Quantity) yielded -0.045350608 with Aggregate Profiler, which did not conform to our cross-check»)
- Combinações únicas de colunas (UCC) com limiar de 98 %: cinco UCCs encontradas na tabela Order, com a Informatica DQ (tabela Order da base de teste) (p. 20: «With Informatica DQ, we discovered five UCCs in table Order of our test DB, using a threshold of 98 %»)
- Valores discrepantes (outliers) no caso de teste de valores muito altos em Order.TotalAmount, com configuração padrão do Experian Pandora: 18 valores discrepantes encontrados (caso de teste de valores muito altos em Order.TotalAmount; uma ferramenta) (p. 21: «By using the standard settings, we found 18 outlying values for our test case»)
- Parcela de ferramentas de qualidade de dados que são específicas de domínio: 50.82 % (ferramentas de qualidade de dados encontradas na busca sistemática) (p. 25: «approximately half (50.82 %) of the DQ tools that we found were domain specific, which means they were either dedicated to specific types of data»)

### Limites

- A seleção de ferramentas é, segundo os autores, a principal ameaça à validade do estudo. (p. 10: «For our survey, we consider the conduction of the selection process and consequently its inherent limitations (cf. Kitchenham et al., 2009) as main threats to its validity.»)
- Avaliar cada ferramenta levou cerca de uma pessoa-mês, o que impediu avaliar um conjunto maior de ferramentas. (p. 10: «Third, the time invested for each tool was about one person per month per tool.»)
- A solução Ataccama ONE completa não foi avaliada, porque a empresa não deu licença de teste; só o perfilador gratuito foi avaliado. (p. 13: «Unfortunately, Ataccama customer support did not provide us with a trial license of the complete ONE solution.»)
- Três ferramentas baseadas em SAP não entraram na avaliação, por falta de acesso a uma instalação SAP; foram só descritas. (p. 12: «Three of them were based on SAP (SAP Information Steward, DQ solution by ISO Professional Services, and dspCompose by BackOffice Associates GmbH) and since we had no access to a SAP installation, we did not include …»)
- Investigação aprofundada dos requisitos de perfilamento ficou fora do escopo, e as implementações merecem exame posterior. (p. 28: «Since a deep investigation of single DP requirements was out of scope for this survey, it would also be worth to further investigate specific implementations and their proper functionality»)
- As 339 ferramentas específicas de domínio excluídas não foram analisadas quanto a domínio e escopo. (p. 28: «further investigation of the 339 excluded domain-specific DQ tools with regard to their domains and their scope would be interesting.»)
- Segundo o texto, fornecedores afirmam usar métodos com ML, mas a documentação dos algoritmos é nula ou limitada. (p. 26: «Although, several vendors claim to implement ML-based methods, we found no or only limited documentation of concrete algorithms»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
