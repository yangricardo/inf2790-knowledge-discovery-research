---
titulo: "Ficha de leitura: Rahm e Do (2000), Data cleaning: problems and current approaches"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Rahm e Do (2000), Data cleaning: problems and current approaches"
description: "Artigo de visão geral (sem experimento) que classifica os problemas de qualidade de dados em nível de esquema e de instância e situa a limpeza na área de preparação do ETL;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://dbs.uni-leipzig.de/files/research/publications/2000-1/pdf/TBDE2000.pdf"
  - resource: ../referencias-md/RahmDo-2000-data-cleaning.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Rahm e Do (2000), Data cleaning: problems and current approaches

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://dbs.uni-leipzig.de/files/research/publications/2000-1/pdf/TBDE2000.pdf](https://dbs.uni-leipzig.de/files/research/publications/2000-1/pdf/TBDE2000.pdf)
>
> **Texto extraído:** [`referencias-md/RahmDo-2000-data-cleaning.md`](../referencias-md/RahmDo-2000-data-cleaning.md) (marker-fast; 11 páginas, 7 tabelas, 2 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/RahmDo-2000-data-cleaning.pdf`, SHA-256 `a30c20fdd00a…`
>
> **Palavras-chave** inferidas da leitura: data cleaning; data quality; ETL; data warehouse; schema translation; Conflict resolution; duplicate information; data staging area
<!-- estudo:fim -->

Artigo de visão geral (sem experimento) que classifica os problemas de qualidade de dados em nível de esquema e de instância e situa a limpeza na área de preparação do ETL; está na proposta porque pôs as violações de restrição de integridade dentro dos problemas de qualidade e mostrou, já em 2000, que as restrições não impedem dado válido porém errado.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Data Cleaning: Problems and Current Approaches*. Erhard Rahm e Hong Hai Do, Universidade de Leipzig (Do em licença na Microsoft Research). *Bulletin of the IEEE Computer Society Technical Committee on Data Engineering* 23(4):3-13, dez. 2000 | `[V]` PDF p. 1 (autores, afiliação, copyright IEEE 2000); volume, número e páginas conferidos em citações de Abedjan et al. (ref. 29) e Glock et al. (ref. 34) |
| Link (DOI, arXiv ou página oficial) | Sem DOI. PDF no site do grupo: [dbs.uni-leipzig.de](https://dbs.uni-leipzig.de/files/research/publications/2000-1/pdf/TBDE2000.pdf) | `[V]` HTTP 200 em 2026-11-13; OpenAlex [W1610496399](https://openalex.org/W1610496399) |
| PDF local | `../referencias-pdf/RahmDo-2000-data-cleaning.pdf` (11 páginas do PDF, que correspondem às páginas impressas 3 a 13; sha256 conferido contra o INDEX) | `[V]` |
| Estado da evidência | boletim técnico de comitê do IEEE, texto de visão geral; o PDF não declara processo de revisão (`[NV]`) | `[V]` PDF p. 1 |

## 2. O que foi avaliado

- **Tarefa.** Classificar os problemas de qualidade tratados pela limpeza de dados (p. 1-5), descrever as fases e abordagens de limpeza (análise, transformação, verificação, backflow; p. 5-8) e listar ferramentas comerciais de 2000 (p. 9-10). Não há base de dados, modelo, métrica nem execução: é um panorama conceitual `[V]`.
- **Classificação (Fig. 2, p. 3).** Duas dimensões: fonte única × várias fontes e nível de **esquema** × nível de **instância**. Os problemas de esquema aparecem também nas instâncias e podem ser tratados por melhor desenho de esquema; os de instância são erros e inconsistências do conteúdo que não se enxergam no nível do esquema, e são o foco da limpeza (p. 3).
- **O que valida e como declara regras.** Os problemas de fonte única em nível de esquema são violações de restrições de integridade (Tab. 1, p. 3): valor ilegal em atributo (fora do domínio), dependência entre atributos violada, violação de unicidade e violação de integridade referencial. As transformações e a limpeza devem ser especificadas de modo **declarativo** e reutilizável, por linguagem de consulta e de mapeamento, com SQL:99 e funções definidas pelo usuário como caminho geral (p. 5-7); as ferramentas de ETL usam linguagens proprietárias de regras (p. 10). A análise de dados deriva regras por perfilamento (p. 6, Tab. 3) e por mineração de regras de associação (p. 6).
- **Níveis de severidade.** Não há. `[V]` (ausência no texto)
- **Verificação.** O artigo recomenda testar o fluxo de transformação e as definições em uma amostra ou cópia dos dados e iterar (p. 5) e registrar linhagem e informações de completude e atualidade da fonte (p. 6).

## 3. Os números e o que cada um mede

O artigo **não mede desempenho** (sem precisão, revocação nem F1). Os números que existem são descritivos:

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| Sem número de desempenho | Nenhum experimento | Artigo de visão geral | p. 1-10 `[V]` |
| Tab. 1: 4 exemplos de problema de esquema (valor ilegal, dependência violada, unicidade, integridade referencial) | Exemplos ilustrativos com dado fictício (`bdate=30.13.70`, `deptno=127` sem departamento) | Fonte única, esquema | p. 3 `[V]` |
| Tab. 2: 10 exemplos de problema de instância (valores faltantes, erros de grafia, valores crípticos, embutidos, no campo errado, dependência violada, transposição, duplicata, registros contraditórios, referência errada) | Exemplos ilustrativos | Fonte única, instância | p. 4 `[V]` (contagem das linhas é nossa, `[I]`) |
| Regra de associação com confiança de 99% (1% dos registros não a cumprem) | Exemplo didático de como uma regra aproximada indica registros a examinar | Mineração de dependências | p. 6 `[V]` |
| Mais de 200.000 regras de negócio no analisador e comparador de um produto comercial | Afirmação de fornecedor, sem verificação | Ferramentas de nome e endereço | p. 9 `[D]` |

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Lidas em tamanho cheio em 19/11/2026 (a Fig. 1 é pequena, 343 por 237 pixels, e foi ampliada para a leitura). Páginas do PDF; entre crases, os 8 primeiros caracteres do arquivo da imagem. As duas imagens não trazem número de desempenho.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Fig. 1, etapas da construção de um data warehouse (o process](../referencias-md/imagens/db1d0cad5f458adb.jpg)](../referencias-md/imagens/db1d0cad5f458adb.jpg) | 2 | Fig. 1, etapas da construção de um data warehouse (o processo de extração, transformação e carga, ETL, da sigla inglesa), `db1d0cad` | Diagrama de blocos: fontes operacionais à esquerda, bloco central em três colunas e o data warehouse à direita; duas setas horizontais, uma de metadados e outra de dados | `[V]` Cabeçalhos: "Operational sources" (três cilindros), "Extraction, Transformation, Loading", "Data warehouse". Colunas do bloco central: "Extraction", "Integration", "Aggregation". Faixa de cima (fluxo de metadados): "Schema extraction and translation", "Schema matching and integration", "Schema implementation". Faixa de baixo (fluxo de dados): "Instance extraction and transformation", "Instance matching and integration", "Filtering, aggregation". Entre Integration e Aggregation, um cilindro "Data staging area". Rodapé do bloco: "Scheduling, logging, monitoring, recovery, backup". Legenda: seta clara "Metadata flow"; seta cinza "Data flow"; números 1 e 3 "Instance characteristics (real metadata)"; 2 "Translation rules"; 4 "Mappings between source and target schema"; 5 "Filtering and aggregation rules". Os círculos numerados 1 a 5 aparecem em setas curvas entre as duas faixas | A legenda "Steps of building a data warehouse: the ETL process" e a frase de que, como a figura indica, toda a limpeza costuma ocorrer numa área de preparação separada, antes de carregar o data warehouse. As colunas, as duas faixas e a legenda numerada só estão na imagem |
| [![Fig. 2, classificação dos problemas de qualidade de dados em](../referencias-md/imagens/50ce4ea435e47481.png)](../referencias-md/imagens/50ce4ea435e47481.png) | 3 | Fig. 2, classificação dos problemas de qualidade de dados em fontes, `50ce4ea4` | Árvore de dois níveis: raiz, duas ramificações (uma fonte, várias fontes) e, em cada uma, esquema e instância | `[V]` Raiz "Data Quality Problems". "Single-Source Problems": "Schema Level" ("Lack of integrity constraints, poor schema design"; exemplos "Uniqueness", "Referential integrity", "..."); "Instance Level" ("Data entry errors"; "Misspellings", "Redundancy/duplicates", "Contradictory values", "..."). "Multi-Source Problems": "Schema Level" ("Heterogeneous data models and schema designs"; "Naming conflicts", "Structural conflicts", "..."); "Instance Level" ("Overlapping, contradicting and inconsistent data"; "Inconsistent aggregating", "Inconsistent timing", "..."). `[I]` Em esquema de fonte única a figura nomeia só dois exemplos, unicidade e integridade referencial, enquanto a Tab. 1 (p. 3) lista quatro tipos | O texto extraído traz os mesmos rótulos em tabela HTML (com erros de reconhecimento, como "Uriqueness"), sem as setas da árvore; o parágrafo diz que se distinguem fonte única e várias fontes, e esquema e instância |

## 4. O que é comparado

Não há comparação experimental. O texto contrasta (a) **esquema × instância** (o que uma restrição declarada impede e o que não impede) e (b) **uma fonte × várias fontes** (heterogeneidade de nomes, estruturas e representações). O que o texto **não** compara: ferramentas por desempenho, e regras por severidade.

## 5. Limites declarados pelos autores

- Há pouca pesquisa em limpeza de dados em 2000; a quantidade de ferramentas mostra a importância e a dificuldade do problema (p. 10).
- As ferramentas cobrem só parte do problema, exigem esforço manual ou programação própria e têm interoperabilidade limitada (APIs e metadados proprietários, p. 10).
- Faltam linguagens que unifiquem transformação de esquema e de dados, e o tratamento de dados semiestruturados (XML) e de consultas sobre fontes heterogêneas (p. 10).
- O artigo trata de detectar e remover erros, não de decidir se uma carga entra ou não.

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

O texto classifica os problemas de qualidade de dados que a limpeza de dados trata e resume as abordagens de solução, sobretudo na integração de fontes e no processo ETL de armazéns de dados. Também descreve o suporte de ferramentas comerciais, sem experimento próprio.

### Conclusões do estudo

- O texto conclui que as ferramentas de limpeza, embora avançadas, cobrem só parte do problema e ainda exigem muito esforço manual ou programação própria. (p. 10: «While the state-of-the-art in these tools is quite advanced, they do typically cover only part of the problem and still require substantial manual effort or self-programming.»)
- O texto recomenda mais pesquisa sobre a melhor linguagem para suportar, ao mesmo tempo, transformações de esquema e de dados. (p. 10: «First of all, more work is needed on the design and implementation of the best language approach for supporting both schema and data transformations.»)

### Subpergunta 1: tarefas e automação

- O texto diz que a análise de dados é a primeira fase da limpeza, para detectar quais erros e inconsistências tratar. (p. 5: «Data analysis: In order to detect which kinds of errors and inconsistencies are to be removed, a detailed data analysis is required.»)
- Os metadados dos esquemas costumam ser insuficientes para avaliar a qualidade de uma fonte, sobretudo quando poucas restrições de integridade são impostas. (p. 6: «Metadata reflected in schemas is typically insufficient to assess the data quality of a source, especially if only a few integrity constraints are enforced.»)
- Uma regra de associação com alta confiança pode apontar instâncias que a violam, e essas instâncias podem precisar de revisão. (p. 6: «For example, an association rule with high confidence can hint to data quality problems in instances violating this rule.»)

### Subpergunta 2: arquiteturas

- O texto propõe SQL com funções definidas pelo usuário (UDFs) como abordagem mais geral e flexível para as transformações. (p. 7: «A more general and flexible approach is the use of the standard query language SQL to perform the data transformations and utilize the possibility of application-specific language extensions, in particular user-defined …»)
- Sem chave comum ou com dados sujos, a junção por chave exata costuma ser restritiva demais, o que exige correspondência aproximada. (p. 8: «Unfortunately, without common key attributes or in the presence of dirty data such straightforward approaches are often too restrictive.»)
- Segundo o texto, outro trabalho propôs uma abordagem de múltiplas passagens para reduzir o custo de comparar registros na correspondência de instâncias. (p. 8: «In \[15\] a multi-pass approach is proposed for instance matching to reduce the overhead.»)
- As ferramentas ETL têm pouca limpeza embutida e deixam o usuário programar a limpeza por uma API proprietária. (p. 10: «ETL tools typically have little built-in data cleaning capabilities but allow the user to specify cleaning functionality via a proprietary API.»)

### Subpergunta 3: papel das pessoas

- Na ferramenta INTEGRITY, um método estatístico ranqueia possíveis duplicatas e o usuário escolhe as reais. (p. 9: «INTEGRITY identifies and consolidates records using a statistical matching technique. Automated weighting factors are used to compute scores for ranking matches based on which the user can select the real duplicates.»)
- Os passos de transformação podem pedir ao usuário feedback sobre instâncias para as quais não têm lógica de limpeza. (p. 5: «The transformation steps may request user feedback on data instances for which they have no built-in cleaning logic.»)
- Em ETL, a extração de valores de campos livres não é totalmente automática, pois o usuário deve definir os delimitadores. (p. 10: «Extraction of values from free-form attributes is not completely automatic but the user has to specify the delimiters separating sub-values.»)

### Subpergunta 4: qualidade e proveniência

- Para apoiar a qualidade, o texto manda registrar o processo de transformação no repositório e nas instâncias transformadas, com completude e atualidade das fontes. (p. 6: «To support data quality, detailed information about the transformation process is to be recorded, both in the repository and in the transformed instances, in particular information about the completeness and freshness …»)
- O texto recomenda manter os metadados em um repositório baseado em DBMS, por consistência, flexibilidade e reuso. (p. 6: «For consistency, flexibility and ease of reuse, this metadata should be maintained in a DBMS-based repository \[4\].»)
- Como limpar fontes é caro, prevenir a entrada de dados sujos é um passo importante, o que pede bom projeto de esquema e de restrições. (p. 3: «Given that cleaning data sources is an expensive process, preventing dirty data to be entered is obviously an important step to reduce the cleaning problem.»)

### Subpergunta 5: avaliação

- O texto recomenda testar e avaliar o fluxo de transformação e suas definições numa amostra ou cópia dos dados antes de usá-lo. (p. 5: «Verification: The correctness and effectiveness of a transformation workflow and the transformation definitions should be tested and evaluated, e.g., on a sample or copy of the source data, to improve the definitions if …»)
- Pode ser preciso repetir análise, projeto e verificação, porque alguns erros só aparecem depois de algumas transformações. (p. 5: «Multiple iterations of the analysis, design and verification steps may be needed, e.g., since some errors only become apparent after applying some transformations.»)

### Subpergunta 6: lacunas

- O texto diz que há pouca pesquisa sobre limpeza de dados, apesar do grande número de ferramentas, o que mostra sua importância e dificuldade. (p. 10: «So far only a little research has appeared on data cleaning, although the large number of tools indicates both the importance and difficulty of the cleaning problem.»)
- O texto diz que a limpeza também é necessária para consultas sobre fontes heterogêneas, como sistemas de informação na web. (p. 10: «Data cleaning is not only needed for data warehousing but also for query processing on heterogeneous data sources, e.g., in web-based information systems.»)
- O texto aposta que a limpeza de dados semiestruturados, como XML, vai ganhar muita importância. (p. 10: «Furthermore, data cleaning for semi-structured data, e.g., based on XML, is likely to be of great importance given the reduced structural constraints»)

### Limites

- O texto declara que a interoperabilidade das ferramentas ETL é limitada por APIs e formatos de metadados proprietários. (p. 9: «A general problem of ETL tools is their limited interoperability due to proprietary application programming interfaces (API) and proprietary metadata formats»)
- O texto declara que as ferramentas especializadas em duplicatas costumam exigir fontes já limpas para a correspondência. (p. 9: «Usually, they require the data sources already be cleaned for matching.»)
- O texto declara que as UDFs exigem esforço de implementação considerável e não cobrem todas as transformações de esquema necessárias. (p. 7: «UDFs may still imply a substantial implementation effort and do not support all necessary schema transformations.»)
- O texto declara que as ferramentas costumam não ter apoio de análise de dados para detectar erros automaticamente. (p. 10: «There is usually no data analysis support to automatically detect data errors and inconsistencies.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
