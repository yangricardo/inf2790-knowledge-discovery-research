---
titulo: "Ficha de leitura: Abedjan et al. (2016), Detecting data errors"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Abedjan et al. (2016), Detecting data errors"
description: "Estudo empírico que roda oito ferramentas de detecção de erros (regras, padrões, estatística, duplicatas) em cinco bases reais com gabarito e mostra que nenhuma domina e que, combinadas, ainda deixam…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://www.vldb.org/pvldb/vol9/p993-abedjan.pdf"
  - resource: "https://doi.org/10.14778/2994509.2994518"
  - resource: ../referencias-md/Abedjan-2016-detecting-data-errors.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Abedjan et al. (2016), Detecting data errors

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://www.vldb.org/pvldb/vol9/p993-abedjan.pdf](https://www.vldb.org/pvldb/vol9/p993-abedjan.pdf) · **DOI:** [https://doi.org/10.14778/2994509.2994518](https://doi.org/10.14778/2994509.2994518)
>
> **Texto extraído:** [`referencias-md/Abedjan-2016-detecting-data-errors.md`](../referencias-md/Abedjan-2016-detecting-data-errors.md) (marker-fast; 12 páginas, 12 tabelas, 5 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Abedjan-2016-detecting-data-errors.pdf`, SHA-256 `a6e6653f81d4…`
>
> **Palavras-chave** inferidas da leitura: data cleaning; error detection; Outlier Detection; Duplicate Detection; Rule-based Error Detection; integrity constraints; data enrichment; Pattern-based Detection
<!-- estudo:fim -->

Estudo empírico que roda oito ferramentas de detecção de erros (regras, padrões, estatística, duplicatas) em cinco bases reais com gabarito e mostra que nenhuma domina e que, combinadas, ainda deixam erros sem detecção; está na proposta como limite do que um conjunto de regras declaradas consegue pegar.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Detecting Data Errors: Where are we and what needs to be done?* Z. Abedjan, X. Chu, D. Deng, R. Castro Fernandez, I. F. Ilyas, M. Ouzzani, P. Papotti, M. Stonebraker, N. Tang. *Proceedings of the VLDB Endowment* 9(12):993-1004, ago. 2016 | `[V]` PDF p. 1; Crossref (título curto "Detecting data errors", 9 autores, vol. 9, n. 12, pp. 993-1004) |
| Link (DOI, arXiv ou página oficial) | [10.14778/2994509.2994518](https://doi.org/10.14778/2994509.2994518); PDF do editor: [vldb.org](https://www.vldb.org/pvldb/vol9/p993-abedjan.pdf) | `[V]` Crossref e HTTP 200 em 2026-11-13 |
| PDF local | `../referencias-pdf/Abedjan-2016-detecting-data-errors.pdf` (12 páginas; sha256 conferido contra o INDEX) | `[V]` |
| Estado da evidência | revisado por pares (PVLDB); estudo experimental, licença CC BY-NC-ND 4.0 (PDF p. 1). Várias bases são proprietárias, sob NDA, e por isso não foram publicadas como benchmark (p. 2) | `[V]` |

## 2. O que foi avaliado

- **Pergunta.** (1) As ferramentas de limpeza são robustas o bastante para achar a maior parte dos erros de dados reais? (2) Qual a melhor estratégia para rodar várias em conjunto? (PDF p. 1). Só a **detecção** foi avaliada; o reparo automático ficou de fora porque, segundo os autores, raramente é permitido na prática (p. 2).
- **Definição de erro.** Um erro é uma célula cujo valor difere do valor do gabarito (p. 3). Taxonomia de quatro tipos: *outliers*, *duplicatas*, *violações de regras* (restrições de integridade como Not Null e unicidade) e *violações de padrão* (sintáticas e semânticas) (p. 3, Fig. 1).
- **Bases (Tab. 1, p. 3).** MIT VPF (cadastro de fornecedores: 42 colunas, 24 mil linhas, gabarito parcial de 13 mil, 6,7% de erro); Merck (61 colunas, 2.262 linhas, gabarito completo, 19,7%); Animal (14 colunas, 60 mil linhas, 0,1%); Rayyan Bib (11 colunas, 1 milhão de linhas, gabarito parcial de mil, 35%); BlackOak (12 colunas, 94 mil linhas, 34%, versão suja gerada pelo fornecedor). O gabarito veio de curadoria manual (MIT, Animal, Rayyan), do script de limpeza do dono (Merck) e da versão limpa que o fornecedor usa para avaliar (BlackOak) (p. 3-4).
- **Ferramentas (p. 4-6).** dBoost (outliers: gaussiana, histograma, GMM); DC-Clean (restrições de negação); OpenRefine, Trifacta, Pentaho, KNIME (padrões e formatação); Katara (padrões semânticos contra uma base de conhecimento, montada à mão por base); Tamr (duplicatas).
- **O que valida e como declara regras.** O DC-Clean valida **restrições de integridade**: dependências funcionais (FD), restrições de negação (DC) e *checks* de coluna; as regras são escritas pelo usuário, uma coleção por base (Tab. 4, p. 7: MIT 3 FD + 5 DC; Merck 14 *checks*; Animal 2 FD + 2 DC; Rayyan 14 *checks* + 9 FD + 1 DC; BlackOak 5 FD). As regras vieram do dono dos dados (MIT), do script de limpeza (Merck) e de relações n-para-1 óbvias montadas à mão (p. 7). As demais ferramentas usam facetas, scripts de transformação, nós de ETL e parâmetros estatísticos.
- **Níveis de severidade.** Não há: cada ferramenta devolve um conjunto de células suspeitas (detecção binária). `[V]` (ausência no texto)
- **Métricas.** Precisão, revocação e F1 **por célula**, contra o gabarito (p. 6, §4.1). Nas regras e nas duplicatas, todas as células de uma inconsistência contam como erro, o que favorece a revocação em prejuízo da precisão (p. 6). Cada ferramenta foi configurada "no melhor esforço", com ajuste iterativo olhando o gabarito (p. 4); a **revocação-limite** (*upper-bound recall*) estima o que uma configuração ideal alcançaria, contando os erros restantes cujo tipo a ferramenta saberia pegar (p. 2, p. 4, p. 10). Uma execução por par ferramenta-base; variância não relatada.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| DC-Clean (regras): P/R/F = 0,25/0,14/0,18 (MIT); 0,99/0,78/0,87 (Merck); 0,12/0,53/0,20 (Animal); 0,740/0,549/0,630 (Rayyan); 0,46/0,43/0,44 (BlackOak) | Células marcadas como erro por violar alguma regra escrita para a base, contra o gabarito | Regras ajustadas com acesso ao gabarito (melhor esforço) | p. 7, Tab. 5 `[V]` |
| Trifacta e OpenRefine: F de 0,90 e 0,90 (MIT); 0,87 (Merck); 0,06 e 0,002 (Animal); 0,647 e 0,737 (Rayyan); 0,94 e 0,97 (BlackOak) | Mesma métrica, para ferramentas de padrão e formatação | idem | p. 7, Tab. 5 `[V]` |
| *Union* de todas as ferramentas: P/R = 0,24/0,93 (MIT); 0,33/0,85 (Merck); 0,128/0,575 (Animal); 0,473/0,850 (Rayyan); 0,39/0,99 (BlackOak) | União das células marcadas: sobe a revocação e a precisão cai | todas as ferramentas aplicáveis | p. 7, Tab. 5 `[V]` |
| Revocação com a ferramenta ideal: 0,92 → 0,98 (MIT, +1.950); 0,85 → 0,99 (Merck, +4.101); 0,57 → 0,57 (Animal); 0,85 → 0,91 (Rayyan, +231); 0,99 → 0,99 (BlackOak) | Revocação da combinação (melhor esforço) e revocação-limite | contando erros que uma regra a mais pegaria | p. 10, Tab. 7 `[V]` |
| Erros que nenhuma ferramenta pega: 798 (MIT), 58 (Merck), 592 (Animal), 347 (Rayyan), 75 (BlackOak) | Erros restantes depois da revocação-limite | idem | p. 10, Tab. 7 `[V]` |
| Média das ferramentas individuais: 47% de precisão e 36% de revocação | Resumo dos autores sobre a Tab. 5 | cinco bases | p. 11 `[D]` (não reproduzido, ver seção 8) |
| Ordenação por precisão estimada: +28% de precisão média e −3,5% de revocação média, contra a união, com limiar de 0,1 | Efeito de rodar as ferramentas em ordem, amostrando 5% das detecções de cada uma, para poupar verificação humana | limiar σ = custo/valor entre 0,1 e 0,5 | p. 11 (texto) e p. 9-10 (Fig. 3, 4) `[D]` |
| AddressCleaner: P/R = 0,71/0,68 (MIT) e 0,72/0,61 (BlackOak); recall da união 0,95 e 0,999 | Ferramenta de endereço (domínio específico) | amostra de 1.000 linhas | p. 11, Tab. 8 `[V]` |
| Enriquecimento: regras +6% P e +6% R (MIT); duplicatas +5% R (BlackOak) | Efeito de juntar colunas de outras tabelas | melhor caso, colunas escolhidas à mão | p. 11, Tab. 9 `[V]` |

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Lidas em tamanho cheio em 19/11/2026. Páginas do PDF; entre crases, os 8 primeiros caracteres do arquivo da imagem. As cinco imagens são os cinco diagramas de Venn da Fig. 2 (p. 9), um por base, que a extração colocou junto do texto das Figs. 3 e 4. Nenhuma traz título nem nome da base; a base de cada uma foi atribuída por `[I]` somando as regiões e comparando com o total detectado da seção 8 desta ficha. Nos cinco, os quatro conjuntos são rotulados T1 a T4 e, pela legenda do artigo, T1 é duplicatas, T2 violações de regra, T3 outliers e T4 violações de padrão. Os valores das interseções são listados sem dizer a que par ou trio de conjuntos pertence cada um, porque a posição na imagem não permite afirmar.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Fig. 2, sobreposição dos tipos de erro, base MIT VPF I, d746](../referencias-md/imagens/d746c6ae79819ae5.png)](../referencias-md/imagens/d746c6ae79819ae5.png) | 9 | Fig. 2, sobreposição dos tipos de erro, base MIT VPF `[I]`, `d746c6ae` | Venn de quatro conjuntos com as 15 regiões preenchidas | `[V]` Só T1: 79; só T2: 152; só T3: 1654; só T4: 18718; nos quatro: 24. Outras regiões: 26, 339, 9646, 55, 1085, 3894, 94, 276, 58 e 310. `[I]` A soma das 15 regiões é 36.410, o detectado da MIT | Só a legenda de T1 a T4 e a frase de que cada número é a quantidade de erros corretamente detectados que pertencem àquela interseção; as contagens desta base não estão no texto |
| [![Fig. 2, base Merck I, 8b1e2679](../referencias-md/imagens/8b1e26790103278f.png)](../referencias-md/imagens/8b1e26790103278f.png) | 9 | Fig. 2, base Merck `[I]`, `8b1e2679` | Venn de quatro conjuntos; a maioria das regiões é zero | `[V]` Só T1: 0; só T2: 2; só T3: 1607; só T4: 15; nos quatro: 0. Outras regiões: 6, 27, 7620 e 13772; as demais são 0. `[I]` Soma 23.049, o detectado da Merck | Idem; contagens da Merck só na imagem |
| [![Fig. 2, base Animal I, 79162939](../referencias-md/imagens/7916293931493894.png)](../referencias-md/imagens/7916293931493894.png) | 9 | Fig. 2, base Animal `[I]`, `79162939` | Venn de quatro conjuntos com três regiões não nulas | `[V]` Só T2: 701; só T4: 59; uma região de interseção: 42; todas as outras: 0. `[I]` Soma 802, o detectado da Animal; 701 + 59 = 760, ou 94,8% de 802 | O texto diz que 94% dos erros detectados vêm de uma só ferramenta: 87% (701) de violações de regra e 7% (59) de violações de padrão. O 42 só está na imagem |
| [![Fig. 2, base Rayyan Bib I, 483e0fb2](../referencias-md/imagens/483e0fb2dc51801c.png)](../referencias-md/imagens/483e0fb2dc51801c.png) | 9 | Fig. 2, base Rayyan Bib `[I]`, `483e0fb2` | Venn de quatro conjuntos com sete regiões não nulas | `[V]` Só T1: 0; só T2: 4; só T3: 443; só T4: 284; nos quatro: 0. Outras regiões: 2, 432, 1052 e 1058; as demais são 0. `[I]` Soma 3.275, o detectado da Rayyan | Só a legenda; contagens da Rayyan só na imagem |
| [![Fig. 2, base BlackOak I, d569d568](../referencias-md/imagens/d569d568263f22f3.png)](../referencias-md/imagens/d569d568263f22f3.png) | 9 | Fig. 2, base BlackOak `[I]`, `d569d568` | Venn de quatro conjuntos com as 15 regiões preenchidas, quase todas grandes | `[V]` Só T1: 87; só T2: 36; só T3: 525; só T4: 5984; nos quatro: 99959. Outras regiões: 46, 2310, 3843, 58257, 76324, 568, 261, 128543, 492 e 5693. `[I]` Soma 382.928, o detectado da BlackOak; 87 + 36 + 525 + 5984 = 6.632 | O texto diz que 26% (99.959) dos erros detectados pertencem aos quatro tipos e só 1,7% (6.632) a exatamente um tipo; as demais regiões só estão na imagem |

## 4. O que é comparado

- **Muda:** a ferramenta, a base e a estratégia de combinação (uma ferramenta; união; mínimo de *k* ferramentas, Tab. 6, p. 8; ordenação por benefício com limiar σ, p. 9-10); depois, a adição de uma ferramenta de domínio e de colunas de enriquecimento (p. 11).
- **Não muda:** o gabarito por célula, o critério de erro (valor diferente do gabarito) e o esforço de configuração por ferramenta (melhor esforço, sem código específico por base, p. 2).
- **Observação dos autores sobre regras:** o DC-Clean foi bem onde as regras cobriam as colunas propensas a erro (Merck, Animal, Rayyan, p. 8). As ferramentas de padrão foram mal na base Animal, onde o valor é "syntactically valid and from the correct domain but wrong" (Abedjan et al., p. 8). Os *outliers* quase não funcionaram porque a sujeira era frequente, não rara (p. 8).

## 5. Limites declarados pelos autores

- Com mais regras, padrões ou parâmetros melhores, as ferramentas poderiam achar mais erros; por isso a revocação-limite (p. 2).
- Bases proprietárias não podem ser publicadas, de modo que o estudo não é reproduzível por terceiros (p. 2).
- MIT VPF e Rayyan foram avaliadas só na amostra com gabarito (p. 6); as bases Katara foram montadas à mão (p. 7); o AddressCleaner rodou só em 1.000 linhas (p. 11); o enriquecimento é "melhor caso" (p. 11).
- Diferentes configurações podem mudar o desempenho (p. 6). A base BlackOak é sintética e favorece as ferramentas; trabalhos futuros não devem usar falhas sintéticas (p. 8).
- Os erros restantes (nomes errados, endereços incompletos, valores aleatórios) só seriam pegos por especialista ou dicionário de domínio (p. 10).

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

- Tipo: avaliação empírica. Abordagem: sem LLM.

O estudo testa experimentalmente ferramentas de limpeza de dados (regras, padrões, outliers e duplicatas) na detecção de erros, medindo precisão e recall. O material são cinco bases reais, algumas com verdade de referência montada à mão, e estratégias para combinar as ferramentas.

### Conclusões do estudo

- Não há uma ferramenta dominante; é preciso combinar ferramentas para cobrir os erros. (p. 11: «(1) There is no single dominant tool for the various data sets and diversified types of errors.»)
- A ordem de aplicação das ferramentas melhora a precisão e reduz o custo de validação humana. (p. 11: «(2) Picking the right order in applying the tools can improve the precision and help reduce the cost of validation by humans.»)
- Se o recall for prioridade, começar com um limiar conservador; se o orçamento for curto, a ordenação reduz o custo. (p. 10: «In general, the experiments suggest that it is better to start with a conservative threshold if recall is a priority. However, if the budget is constrained, the ordering can reduce the cost while preserving high coverage»)

### Subpergunta 1: tarefas e automação

- O estudo trata da descoberta automática de erros, e não da correção automática. (p. 2: «Note that in this study, we are interested in the automatic error discovery and not in automatic repair, since automatic repairing is rarely»)
- O Knime cobre fluxos de curadoria e funções de aprendizado de máquina em nós combináveis. (p. 5: «Knime4 focuses on workflow authoring and encapsulating data processing tasks, including curation and machine learning-based functionality in compassable nodes.»)

### Subpergunta 2: arquiteturas

- As ferramentas foram escolhidas porque, juntas, cobrem os tipos de erro encontrados na prática. (p. 2: «These tools were chosen because, in aggregate, they are capable of detecting the error types (Section 2.1) found in practice»)
- Sistemas baseados em regras detectam erros por meio de regras de qualidade, muitas vezes expressas como restrições de integridade. (p. 4: «Rule-based data cleaning systems rely on data quality rules to detect errors. Data quality rules are often expressed using integrity constraints, such as functional dependencies or denial constraints \[6\].»)
- O Katara depende de bases de conhecimento externas, como o Yago, para achar erros que violam um padrão semântico. (p. 5: «Katara relies on external knowledge bases, such as Yago \[31\], to detect and correct errors that violate a semantic pattern \[7\].»)
- O Tamr é baseado em modelos de aprendizado de máquina que aprendem atributos de duplicata com especialistas. (p. 5: «Tamr is based on machine learning models that learn duplicate features through expert sourcing and similarity»)

### Subpergunta 3: papel das pessoas

- Quase todas as ferramentas práticas dependem de pessoas para verificar erros, definir regras ou dar retorno ao aprendizado. (p. 2: «Almost all practical tools involve humans, for example, to verify detected errors, to specify cleaning rules, or to provide feedback that can be part of a machine learning algorithm.»)
- O usuário configura as ferramentas declarando regras e padrões que conhece e que a ferramenta pode validar. (p. 8: «The user configures the tools by declaring and specifying rules and patterns that she is aware of and can be validated by the given tool.»)
- O usuário tem de percorrer à mão os erros restantes e tentar classificá-los pelo tipo de erro. (p. 8: «The user has to manually go through the remaining errors and try to categorize them based on the given error types.»)

### Subpergunta 4: qualidade e proveniência

- Na base MIT VPF, a verdade de referência veio de funcionários que revisaram à mão uma amostra aleatória de 13.603 registros. (p. 3: «To obtain ground truth for this data set, employees of VPF manually curated a random sample of 13,603 records (more than half of the data set) and marked erroneous fields.»)
- Examinar o script de limpeza só permite capturar parte das regras e transformações. (p. 3: «Hence, we can only capture a subset of the rules and transformations by examining the script.»)
- A comparação mostra que a maioria das ferramentas se sai muito melhor no BlackOak, sintético, do que no MIT VPF. (p. 8: «By comparing the results on MIT VPF and BlackOak, we clearly see that most of the tools are much more effective on the synthetic BlackOak data.»)

### Subpergunta 5: avaliação

- Trifacta e OpenRefine tiveram o maior ou o segundo maior recall nas três bases em que problemas de formatação mais importavam. (p. 8: «The two data transformation tools, Trifacta and OpenRefine, have either the highest or the second highest results with regard to recall on the MIT VPF, Merck, and BlackOak data sets where formatting issues mattered most.»)
- O DC-Clean, baseado em regras, teve desempenho comparável nas bases Merck, Animal e Rayyan Bib, porque as regras cobriam colunas propensas a erro. (p. 8: «The rule based system DC-Clean had comparably good performance on the Merck, Animal, and Rayyan Bib data sets in terms of F-measure because the rules in these data sets covered particular error-prone columns.»)
- A união de todas as ferramentas aumenta o recall, mas a precisão cai muito por causa do excesso de falsos positivos. (p. 8: «While the union of all tools results in higher recall than any single tool, the precision suffers significantly, as the union of all results increases the set of false positives.»)

### Subpergunta 6: lacunas

- Os erros restantes no Animal só podem ser achados por especialista ou por dicionário específico do domínio. (p. 10: «Similarly, the remaining errors in the Animal data set can only be exposed through an expert or the use of domain-specific dictionaries.»)
- No BlackOak, a maior parte dos erros restantes são sobrenomes errados ou com grafia errada. (p. 10: «For BlackOak, the bigger portion of the remaining errors relates to wrong or misspelled last names.»)
- Entre as direções futuras, o texto propõe um painel interativo novo para o usuário participar da limpeza. (p. 12: «(3) A novel interactive dashboard. Throughout this paper, it is clear that user engagement is central to any data cleaning activities.»)

### O que foi medido

- células a verificar na união de todas as ferramentas, para achar os erros reais: 982.000 células a verificar; 382.928 erros reais (base BlackOak (endereços; o texto a chama de sintética)) (p. 6: «For example, for the BlackOak data set, a user would have to verify the 982,000 cells identified as possibly erroneous to discover 382,928 actual errors.»)
- erros detectados a mais com as novas regras de enriquecimento: 32 erros a mais (base MIT VPF) (p. 11: «MIT VPF clearly benefited from the new rules, which exposed 32 more errors and generated higher precision and recall.») **Nota da conferência:** 32 erros são menos de 0,1% dos 39.158 erros dessa base e não explicam o ganho de 6 pontos de revocação da Tabela 9; os dois números do estudo não fecham.
- cobertura das duplicatas achadas pela ferramenta de duplicatas: maioria, mas não todas, das duplicatas (base BlackOak) (p. 8: «In the case of BlackOak, we found most (but not all) of the duplicates.»)
- recall de duplicatas depois do enriquecimento: 5% a mais de recall (base BlackOak) (p. 11: «Duplicate detection leads to 5% better recall on BlackOak because Tamr found more duplicate pairs that contained conflicting values.»)

### Limites

- O min-k depende de um k escolhido à mão, que pode variar com a base e com o conjunto de ferramentas. (p. 9: «The main problem of the min-k approach is that it depends on a manually picked k, which can depend on the given data set and the set of tools.»)
- O conhecimento externo do Katara é específico de domínio e foi montado à mão para cada base. (p. 7: «Since knowledge bases are inevitably domain-specific, we manually constructed one for each data set.»)
- O serviço de endereços gratuito tinha limite de acesso, e só foi aplicado a uma amostra de 1000 linhas. (p. 11: «Since the free service has access limitations, we could only apply it on a 1000 row sample of MIT VPF and BlackOak.»)
- Os resultados com enriquecimento são um cenário de melhor caso, e não o desempenho típico. (p. 11: «As a result, the results below are a best case scenario.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
