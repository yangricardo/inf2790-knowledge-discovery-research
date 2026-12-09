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

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
