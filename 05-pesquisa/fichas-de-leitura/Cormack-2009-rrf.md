---
titulo: Ficha de leitura: Cormack, Clarke e Büttcher (2009), RRF: fusão de rankings por ranks recíprocos
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Cormack, Clarke e Büttcher (2009), RRF: fusão de rankings por ranks recíprocos"
description: "Texto de duas páginas do SIGIR 2009 (conferência de recuperação de informação) que propõe a fusão por ranks recíprocos (RRF, de Reciprocal Rank Fusion): soma-se 1/(k + posição) de cada documento em…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf"
  - resource: "https://doi.org/10.1145/1571941.1572114"
  - resource: ../referencias-md/Cormack-2009-rrf.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Cormack, Clarke e Büttcher (2009), RRF: fusão de rankings por ranks recíprocos

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf](https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf) · **DOI:** [https://doi.org/10.1145/1571941.1572114](https://doi.org/10.1145/1571941.1572114)
>
> **Texto extraído:** [`referencias-md/Cormack-2009-rrf.md`](../referencias-md/Cormack-2009-rrf.md) (marker-fast; 2 páginas, 4 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Cormack-2009-rrf.pdf`, SHA-256 `5c1f9f1fe0d8…`
>
> **Palavras-chave** declaradas pelo artigo: fusion; aggregation; ranking · inferidas da leitura: Condorcet Fuse; CombMNZ; learning-to-rank; LETOR 3; TREC; meta-learner; sign test; Wumpus Search
<!-- estudo:fim -->

Texto de duas páginas do SIGIR 2009 (conferência de recuperação de informação) que propõe a fusão por ranks recíprocos (RRF, de *Reciprocal Rank Fusion*): soma-se 1/(k + posição) de cada documento em cada lista, e a nova ordem sai dessa soma. Está na pesquisa porque o FiscalIA, a linha de base B1 (opcional e fora do semestre), funde SQL e busca vetorial com uma variante da RRF; esta ficha diz o que o texto mediu e o que ele não mediu.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Reciprocal Rank Fusion outperforms Condorcet and individual Rank Learning Methods*. G. V. Cormack e C. L. A. Clarke (Universidade de Waterloo, Canadá) e Stefan Büttcher (Google). SIGIR '09, Boston, 19 a 23/7/2009; 2 páginas | `[V]` PDF p. 1 |
| Link (DOI, arXiv ou página oficial) | DOI [10.1145/1571941.1572114](https://doi.org/10.1145/1571941.1572114): o índice local (`referencias.md`) registra o DOI conferido no Crossref com o título; não refeito nesta rodada `[NV]`. O PDF traz só o ISBN 978-1-60558-483-6 (p. 1) | `[V]` (ISBN); `[NV]` (DOI) |
| PDF local | `../referencias-pdf/Cormack-2009-rrf.pdf` (fora do git; o [PDF público](https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf) é o mesmo arquivo, conferido por SHA-256 em 08/12/2026; sha256 no INDEX) | `[V]` |
| Estado da evidência | Texto curto de conferência (© 2009 ACM). O PDF não diz se passou por revisão por pares, não tem seção de método, de limites nem de trabalhos futuros, e traz seis referências | `[V]` PDF pp. 1-2; `[NV]` (revisão) |
| Leitura | Texto inteiro lido (as 2 páginas); as 3 tabelas conferidas no PDF com `pdftotext` | `[V]` |

## 2. O que foi avaliado

- **Tarefa.** Combinar listas ordenadas de documentos, produzidas por vários sistemas de recuperação de informação (IR), em uma só lista, sem treinar nada. `[V]` p. 1.
- **Fórmula.** Para cada documento, soma sobre as listas de 1 / (k + posição do documento na lista), com k = 60, valor fixado em um piloto e não alterado depois. Só a posição entra; as pontuações originais dos sistemas não entram (p. 2: o método combina posições sem olhar as pontuações arbitrárias de cada método). `[V]` pp. 1-2.
- **Concorrentes.** *Condorcet Fuse* (ordena por voto majoritário par a par entre as listas); *CombMNZ* (soma das pontuações não calibradas vezes o número de listas em que o documento está até um ponto de corte c); o melhor sistema individual; e, no LETOR 3, quatro métodos de aprendizado de ranking (ListNet, AdaRank-MAP, RankSVM, RankBoost) e o LGD, um método de gradiente logístico que os próprios autores desenvolviam. `[V]` pp. 1-2, Tabela 3.
- **Dados.** (a) Quatro pilotos, cada um fundindo 30 configurações do Wumpus Search em quatro coleções do TREC (*Text REtrieval Conference*); só o primeiro é mostrado (Tabela 1, tópicos 351 a 400). (b) Execuções enviadas por participantes do TREC 3, 5 e 9 (tarefa *ad hoc*) e da trilha *Robust* de 2004 (Tabela 2). (c) LETOR 3 (conjunto de dados para aprendizado de ranking), com 583.850 pares documento-consulta, sete conjuntos combinados em um só (Tabela 3). O PDF não descreve idioma, número de tópicos por coleção nem quem julgou a relevância `[V]` (ausência no texto).
- **Métrica.** MAP (*mean average precision*, média da precisão média por consulta). O texto diz que P@k (precisão nas k primeiras posições), R-precision e NDCG dão resultados comparáveis, sem mostrar os números (p. 2). `[V]`.
- **Significância.** Teste do sinal sobre sete comparações (os três últimos pilotos e as quatro execuções do TREC) e, no LETOR 3, diferença de MAP com intervalo de confiança de 95% e valor-p. `[V]` pp. 1-2.
- **Execuções.** Uma por configuração; não há repetição declarada `[V]` (ausência no texto).

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| **k = 60** | Constante da fórmula: atenua o efeito de posições altas dadas por sistemas fora do padrão. Os autores dizem que 60 ficou perto do ótimo e que a escolha não é crítica | piloto 1 | p. 1 e Tabela 1 (p. 2) `[V]` |
| MAP 0,2072 (k = 0), 0,2145 (k = 60), 0,2098 (k = 500) | MAP da RRF para três valores de k; o máximo da linha é 0,2147 (k = 80) | fusão de 30 sistemas, tópicos 351 a 400 | p. 2, Tabela 1 `[V]` |
| 0,2016; 0,2074; 0,2039 | MAP do melhor sistema individual, do Condorcet Fuse e do CombMNZ no mesmo piloto | idem | p. 2, Tabela 1 `[V]` |
| 0,3686; 0,4350; 0,3394; 0,2830 | MAP da RRF fundindo as execuções enviadas ao TREC Robust, TREC 3, TREC 5 e TREC 9 | execuções reais de participantes | p. 2, Tabela 2 `[V]` |
| 0,4381 contra 0,4350 | CombMNZ à frente da RRF no TREC 3, o único caso em que isso acontece na Tabela 2 | TREC 3 | p. 2, Tabela 2 `[V]` |
| 0,3519 (0,2801) | TREC 9: a melhor execução, feita com humano no laço, e entre parênteses a melhor automática; a RRF (0,2830) fica abaixo da primeira e acima da segunda | TREC 9 | p. 2, Tabela 2; p. 1 `[V]` |
| 4% a 5% | Ganho médio da RRF sobre Condorcet, CombMNZ e o melhor sistema, nos pilotos e no TREC. O texto não mostra a conta | pilotos e TREC | p. 1 `[V]` (afirmação), conta ausente |
| 7 de 7 (p ≈ 0,008); 6 de 7 (p ≈ 0,04) | Vitórias da RRF sobre o Condorcet (7 de 7) e sobre o CombMNZ (6 de 7) no teste do sinal, sem o primeiro piloto; contra o melhor individual, 6 ou 7 (0,008 ≤ p ≤ 0,04), conforme se conte ou não a execução manual | 7 comparações | p. 1 `[V]` |
| 0,6051 | MAP da RRF fundindo os métodos de aprendizado do LETOR 3 (583.850 pares) | LETOR 3 | p. 2, Tabela 3 `[V]` |
| 0,5846 (ListNet) a 0,5622 (RankBoost) | MAP individual dos métodos de ranking; o melhor é o ListNet | LETOR 3 | p. 2, Tabela 3 `[V]` |
| +0,0205 (intervalo de confiança de 95%: 0,01 a 0,03; p = 0,001) | MAP da RRF menos MAP do ListNet | LETOR 3 | p. 2, Tabela 3 `[V]` |
| +0,0134 (p = 0,004) | MAP da RRF menos o do Condorcet Fuse (0,5917) | LETOR 3 | p. 2, Tabela 3 `[V]` |
| −0,0056 (p = 0,2) | MAP da RRF menos o do CombMNZ (0,6107): o CombMNZ fica à frente por pouco, sem significância | LETOR 3 | p. 2, Tabela 3 `[V]` |
| 65% | Nível de MAP que o texto diz ser alcançável com relevância julgada por humanos; o LETOR 3 se aproxima dele | citação da obra [5] | p. 2 `[V]` |

## 4. O que é comparado

- **Muda:** o método de fusão (RRF, Condorcet Fuse, CombMNZ) e, no LETOR 3, o método individual de ranking. **Não muda:** as listas de entrada de cada comparação e a métrica (MAP). A RRF e o Condorcet usam só posições; o CombMNZ exige pontuações e um corte c. `[V]` pp. 1-2.
- **Pilotos contra execuções reais.** Nos pilotos, os 30 rankings vêm da mesma máquina de busca em configurações diferentes; nas execuções do TREC, vêm de sistemas diferentes de equipes diferentes. `[V]` p. 1.
- **Não comparado:** RRF com pesos por sistema; valores de k fora de 0 a 500 e só em uma coleção; fusão de listas de natureza diferente (resultado de consulta estruturada com resultado de vetor); cortes curtos como P@5 com números; custo de tempo (o texto só diz que a RRF não exige guardar todas as listas na memória, p. 2). `[V]` (ausência no texto).

## 5. Limites declarados pelos autores

O texto **não tem** seção de limites nem de trabalhos futuros `[V]`. O que há de reserva, em frases soltas:

- k = 60 foi fixado em um piloto e a escolha não é crítica, segundo os autores (p. 1). `[V]`
- No TREC 9, a melhor execução usou humano no laço e a RRF só a supera se ela for desconsiderada (p. 1). `[V]`
- Por que a RRF vence o Condorcet (aproveita a diversidade entre as listas) e por que o CombMNZ varia mais (algumas pontuações se prestam melhor por acaso) são conjecturas dos autores, sem teste (p. 2). `[V]`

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

- Tipo: método ou sistema. Abordagem: sem LLM.
- Não trata de: papel das pessoas, qualidade e proveniência.

O estudo propõe e avalia o RRF (fusão de rankings por ranks recíprocos), um método não supervisionado que combina listas de documentos de vários sistemas de recuperação. Os testes usam resultados de experimentos TREC e o conjunto LETOR 3, comparados com Condorcet Fuse, CombMNZ e métodos de aprendizado para ranqueamento.

### Conclusões do estudo

- Os autores concluem que o RRF gera resultados melhores que qualquer sistema individual e melhores que o método padrão Condorcet Fuse. (p. 1: «Reciprocal Rank Fusion (RRF), a simple method for combining the document rankings from multiple IR systems, consistently yields better results than any individual system, and better results than the standard method»)
- Os autores concluem que o RRF, usado para construir um meta-aprendiz, ranqueia o conjunto LETOR 3 melhor que qualquer método relatado antes. (p. 1: «This result is demonstrated by using RRF to combine the results of several TREC experiments, and to build a meta-learner that ranks the LETOR 3 dataset better than any previously reported method.»)
- Segundo os autores, o meta-aprendiz formado pela fusão é o melhor método conhecido para o LETOR. (p. 2: «To our knowledge, no reported result matches or exceeds the performance of the meta-learner formed by applying fusion to the LETOR baseline rank learning methods.»)

### Subpergunta 1: tarefas e automação

- Os autores notam que métodos não supervisionados são atraentes porque não exigem exemplos de treino. (p. 1: «While supervised learning-to-rank methods have garnered much attention of late, unsupervised methods are attractive because they require no training examples.»)
- Combinar os resultados de métodos de recuperação, inclusive de aprendizado para ranqueamento, quase sempre melhorou o melhor dos resultados combinados. (p. 1: «We found that RRF, when used to combine the results of IR methods (including learning to rank), almost invariably improved on the best of the combined results.»)

### Subpergunta 2: arquiteturas

- O RRF igualou ou superou outros métodos testados, inclusive Condorcet Fuse e CombMNZ. (p. 1: «We also found that RRF consistently equaled or bettered other methods we tried, including established metaranking standards Condorcet Fuse and CombMNZ»)
- O RRF ordena os documentos por uma fórmula de pontuação simples. (p. 1: «RRF simply sorts the documents according to a naive scoring formula.»)

### Subpergunta 5: avaliação

- Nos experimentos piloto e TREC, o RRF supera Condorcet, CombMNZ e o melhor sistema, em média, em 4% a 5%. (p. 1: «The pilot and TREC experiments indicate that RRF outperforms Condorcet, CombMNZ and the best system by 4% to 5% on average.»)
- Os autores usam um teste de sinal simples para verificar a significância das diferenças. (p. 1: «We use a simple sign test to establish significance.»)

### Subpergunta 6: lacunas

- Os autores apenas conjecturam por que o RRF supera o Condorcet, e a explicação fica em aberto. (p. 2: «We conjecture that RRF outperforms Condorcet because it is better able to harness diversity within individual rankings.»)
- Segundo o texto, outro trabalho considera 65% o máximo alcançável com relevância julgada por humanos, e o MAP do LETOR 3 se aproxima disso. (p. 2: «the MAP scores for LETOR 3 approach the 65% considered achievable with human-adjudicated relevance»)

### O que foi medido

- MAP do RRF frente ao melhor indivíduo, fusão de execuções TREC Robust: .3686 (RRF) contra .3586 (melhor individual) (fusão de execuções submetidas ao TREC Robust) (p. 2: «TREC Robust | .3686 | .3586 | .3652 | .3575»)
- MAP do CombMNZ no LETOR 3, em relação ao RRF: 0.6107 (CombMNZ), com diferença para o RRF de -0.0056 (LETOR 3, pares documento-consulta) (p. 2: «CombMNZ | 0.6107 (0.58 - 0.64) | -0.0056 (-0.01 - 0) | .2»)

### Limites

- O valor de k foi fixado num estudo piloto e não foi alterado na validação posterior. (p. 1: «was fixed during a pilot investigation and not altered during subsequent validation.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
