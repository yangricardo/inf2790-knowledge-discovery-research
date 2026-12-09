---
titulo: Ficha de leitura: Allemang e Sequeda (2024), ontologia para checar e reparar consultas SPARQL geradas por LLM
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Allemang e Sequeda (2024), ontologia para checar e reparar consultas SPARQL geradas por LLM"
description: "Segundo relatório técnico da data.world sobre o mesmo benchmark de seguros: acrescenta uma checagem determinística da consulta contra a ontologia (OBQC) e um reparo por LLM em até 3 ciclos, com…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2405.11706"
  - resource: "https://doi.org/10.1007/978-3-031-77847-6_18"
  - resource: ../referencias-md/Allemang-2024-ontologies-to-the-rescue.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Allemang e Sequeda (2024), ontologia para checar e reparar consultas SPARQL geradas por LLM

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2405.11706](https://arxiv.org/pdf/2405.11706) · **DOI:** [https://doi.org/10.1007/978-3-031-77847-6_18](https://doi.org/10.1007/978-3-031-77847-6_18) · **Página do artigo:** [https://arxiv.org/abs/2405.11706](https://arxiv.org/abs/2405.11706)
>
> **Texto extraído:** [`referencias-md/Allemang-2024-ontologies-to-the-rescue.md`](../referencias-md/Allemang-2024-ontologies-to-the-rescue.md) (marker-fast; 16 páginas, 10 tabelas, 3 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Allemang-2024-ontologies-to-the-rescue.pdf`, SHA-256 `429d6a0914f7…`
>
> **Palavras-chave** declaradas pelo artigo: Ontologies; Knowledge Graphs; Large Language Models; Question Answering; Retrieval Augmented Generation (RAG); GraphRAG; SQL Databases; arXiv cs.AI
<!-- estudo:fim -->

Segundo relatório técnico da data.world sobre o mesmo *benchmark* de seguros: acrescenta uma checagem determinística da consulta contra a ontologia (OBQC) e um reparo por LLM em até 3 ciclos, com resposta "não sei" quando o reparo falha. Está na proposta como origem de **42,88%**, **72,55%**, **8%** e **19,44%**; esta ficha separa o que o artigo mede do que a proposta calculou por cima dele.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | PDF local: *Increasing the LLM Accuracy for Question Answering: Ontologies to the Rescue!* (título da p. 1; o cabeçalho corrente das pp. 2-16 diz *Increasing the Accuracy of LLM QA Systems with Ontologies*). Dean Allemang e Juan F. Sequeda (data.world AI Lab). Relatório técnico, **arXiv v1, 20/05/2024**, 16 páginas. Versão publicada: capítulo *Increasing the Accuracy of LLM Question-Answering Systems with Ontologies*, *The Semantic Web, ISWC 2024* (Springer, LNCS), pp. 324-339, online em 27/11/2024 | `[V]` PDF p. 1; API do arXiv; Crossref (consulta de 2026-11-13) |
| Link (DOI, arXiv ou página oficial) | [arXiv 2405.11706](https://arxiv.org/abs/2405.11706) (DOI do preprint 10.48550/arXiv.2405.11706); versão ISWC: [10.1007/978-3-031-77847-6_18](https://doi.org/10.1007/978-3-031-77847-6_18) | `[V]` |
| PDF local | `../referencias-pdf/Allemang-2024-ontologies-to-the-rescue.pdf` (sha256 no [INDEX](../referencias-pdf/INDEX.md)); é a **v1 do arXiv**, não o capítulo do ISWC | `[V]` carimbo da p. 1 |
| Estado da evidência | Relatório técnico (preprint) de autores de um fornecedor (a p. 15 diz que OBQC e reparo são componentes do produto *AI Context Engine* da data.world). O capítulo do ISWC tem 10 referências na Crossref contra 18 no PDF v1: é texto revisado, e **os números do capítulo não foram conferidos** | `[V]` (PDF); `[NV]` (capítulo ISWC) |

**Erro do `.bib` já resolvido (histórico).** Em 2026-11-18 esta ficha registrou que o item `allemang2024ontologies` de [`../referencias.bib`](../referencias.bib) apontava para `arxiv.org/abs/2610.36335` e trazia a nota "Preprint v1, 2026-10-26", valores que pareciam copiados do artigo OA-RAG. Em 2026-11-19 conferiu-se que o item já traz `eprint = {2405.11706}` e a nota "Preprint", e que o `refs.bib` do LaTeX cita o capítulo do ISWC 2024 por DOI (`10.1007/978-3-031-77847-6_18`) com a observação de que os números vêm do relatório técnico arXiv:2405.11706v1. O identificador correto deste trabalho é **2405.11706**, v1 de 20/05/2024 `[V]` (API do arXiv). Nada a corrigir no `.bib`.

## 2. O que foi avaliado

- **Tarefa.** A mesma do estudo anterior: perguntas em linguagem natural sobre o banco de seguros, respondidas por SPARQL gerado pelo GPT-4 sobre o grafo virtualizado. Novidade: antes de executar, a consulta passa pela OBQC (*Ontology-based Query Check*), um conjunto de regras determinísticas, sem LLM, que checa a consulta contra a ontologia; se reprovar, um LLM recebe a consulta e a explicação do erro e reescreve, até 3 ciclos; se continuar reprovada, o resultado é `unknown` e nada é executado. `[V]` pp. 2-4, 10.
- **Base.** O mesmo *benchmark* de [Sequeda et al. (2023)](Sequeda-2023-kg-enterprise-sql.md): 13 tabelas do modelo OMG de seguros, 43 perguntas em quatro quadrantes, ontologia OWL e mapeamento R2RML. `[V]` p. 11.
- **Modelo e prompt.** GPT-4, prompt *zero-shot* de SPARQL idêntico ao do estudo anterior; o prompt de reparo traz só a consulta e a lista de problemas, sem repetir pergunta nem ontologia. `[V]` pp. 10-11.
- **Regras da OBQC.** Corpo da consulta (cláusula WHERE): domínio, imagem (*range*), domínio duplo, imagem dupla, domínio-imagem, propriedade inexistente. Cabeça (SELECT): saída que seja IRI e saída de sujeito. `[V]` pp. 4-10.
- **Métrica.** *Execution Accuracy* (EA) como no Spider; média por pergunta (AOEA, ver [ficha de Sequeda](Sequeda-2023-kg-enterprise-sql.md)); três categorias de resultado por execução: EA na primeira vez, EA depois de reparos e `unknown` depois de reparos. `[V]` p. 11.
- **Execuções.** O número de execuções por pergunta não é informado `[NV]`; sem repetição declarada e sem intervalo de confiança.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| **42,88%** | AOEA *First Time*: a primeira consulta passa na OBQC e a execução está correta | Todas as 43 perguntas | p. 11-12, Tabela 1 `[V]` |
| **72,55%** | AOEA *with Repairs*: **cumulativo**, a execução está correta, seja na primeira passada, seja depois de até 3 reparos | idem | p. 11-12, Tabela 1 `[V]` |
| **+29,67** | 72,55 − 42,88; os autores chamam de aumento sobre o *First Time* | | p. 11 `[V]` |
| **8%** | AOEA *Unknown with Repairs*: a OBQC ainda reprova depois de 3 reparos e o sistema devolve `unknown` em vez de executar | idem | p. 12, Tabela 1 `[V]` |
| 80,56% | acerto + `unknown` | idem | p. 12, Tabela 1 `[V]` |
| **19,44%** | Taxa de erro = 100 − 80,56: respostas **erradas entregues**; não inclui os `unknown` | idem | p. 12, Tabela 1 `[V]` |
| **54,2%** e 45,8% | Linha de base do estudo anterior (mesmo prompt *zero-shot* de SPARQL com grafo) e seu complemento | | p. 3 e p. 12 `[V]` |
| 16,7% e 83,3% | SQL direto no estudo anterior e seu complemento | | pp. 2-3 `[V]` |
| mais de 4x | 72,55 / 16,7, razão sobre o SQL sem grafo | | pp. 2-3 `[V]` |
| 10,46% | Erro no quadrante pergunta simples / esquema simples (nível que os autores consideram aceito pelos usuários) | | p. 2 e p. 12, Tabela 1 `[V]` |
| 28,17% → 60,62% | AOEA *First Time* → *with Repairs* no quadrante complexo/complexo | | p. 12, Tabela 1 `[V]` |
| 55,57% | *Achievable improvement*: dos erros da primeira passada, a fração reparada | | p. 14, Tabela 2 `[V]` |
| 70% / 30% | Uso das regras: 70% no corpo da consulta, 30% na cabeça (SELECT); a regra de domínio duplo responde por 37,47% | | p. 14, Tabela 3 `[V]` |

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Lidas em tamanho cheio em 19/11/2026. Páginas do PDF; entre crases, os 8 primeiros caracteres do arquivo da imagem. Nas barras, os valores abaixo são os impressos na imagem, com a casa decimal que a imagem usa.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Fig. 1, visão geral do verificador de consultas baseado em o](../referencias-md/imagens/96f0882e2c4bc0d2.png)](../referencias-md/imagens/96f0882e2c4bc0d2.png) | 3 | Fig. 1, visão geral do verificador de consultas baseado em ontologia (OBQC) e do reparo por LLM, `96f0882e` | Diagrama de caixas e setas azuis sobre fundo preto. Os rótulos soltos, em preto sobre o preto, estão ilegíveis na imagem | `[V]` Legíveis: caixa "Ontology-based Query Checker (OBQC)" com "Rules" e um losango "Pass ?" cujas saídas são "Yes" (desce), "No" (vai à direita) e "Too many tries" (vai à esquerda); caixa "LLM Repair" com "GPT-4" e "Explanation Zero-shot Prompt"; caixa "Virtualized Knowledge Graph"; cilindro "SQL Database". `[I]` Pelo desenho, "Yes" leva ao grafo virtualizado, "No" leva ao reparo e do reparo uma seta volta ao verificador, e "Too many tries" sai por uma seta que sobe. As demais setas, sem rótulo legível, não são descritas | O texto extraído guarda os rótulos soltos que a imagem não mostra: "Answer", "Unknown", "Question", "Zero-shot Prompt", "Ontology of Knowledge Graph", "SPARQL", "Repaired SPARQL", "Explanation", "Error", "Inaccurate SPARQL", "Mapping". O texto corrido diz que o reparo recebe a consulta incorreta e a explicação da regra disparada e devolve nova consulta ao verificador |
| [![Fig. 2, acurácia média geral (AOEA, da sigla inglesa) de tod](../referencias-md/imagens/7f919cdcfb0d6a86.png)](../referencias-md/imagens/7f919cdcfb0d6a86.png) | 13 | Fig. 2, acurácia média geral (AOEA, da sigla inglesa) de todas as perguntas, `7f919cdc` | Gráfico de barras empilhadas, eixo de 0,0% a 100,0%; legenda "Unknown Answer" (amarelo) e "Accurate Answer" (azul) | `[V]` "w/o KG (SQL) [Sequeda et.al 2023]": 16.7%. "w/ KG (SPARQL) [Sequeda et.al 2023]": 54.2%. "KG (SPARQL) + OBQC + LLM Repair": 72.6% de resposta correta, 8.0% de desconhecida e 80.6% no topo. `[I]` A imagem arredonda para uma casa (72.6 e 80.6); a Tabela 1 traz 72,55% e 80,56% | A legenda da figura e os números 16,7%, 54,2%, 72,55% e 8%, já registrados acima; o texto extraído da figura saiu como tabela HTML com os mesmos valores |
| [![Fig. 3, acurácia média geral por quadrante de complexidade, ](../referencias-md/imagens/279f291788c52a53.png)](../referencias-md/imagens/279f291788c52a53.png) | 13 | Fig. 3, acurácia média geral por quadrante de complexidade, `279f2917` | Quatro painéis de barras empilhadas: linhas "High Question Complexity" (em cima) e "Low Question Complexity" (embaixo); colunas "Low Schema Complexity" (esquerda) e "High Schema Complexity" (direita). Em cada painel, as mesmas três barras da Fig. 2 | `[V]` Pergunta alta, esquema baixo: SQL 37.40%; SPARQL 66.90%; reparo 75.10% correta, 6.02% desconhecida, 81.12% no topo. Pergunta alta, esquema alto: SQL 0.00%; SPARQL 38.50%; reparo 60.62% correta, 8.40% desconhecida, 69.03% no topo. Pergunta baixa, esquema baixo: SQL 25.50%; SPARQL 71.10%; reparo 76.67% correta, 12.87% desconhecida, 89.54% no topo. Pergunta baixa, esquema alto: SQL 0.00%; SPARQL 35.70%; reparo 76.33% correta, 3.45% desconhecida, 79.79% no topo. `[I]` 100 − 89,54 = 10,46, o erro do quadrante simples/simples da seção 3; os valores do SPARQL batem com os do estudo anterior usados na seção 8 | A figura saiu truncada ("High Question 500 Complexity 25.00"), sem os valores. O texto corrido dá os ganhos por quadrante (+25,48; +5,34; +59,13; +32,45) e as taxas de erro (10,46%; 18,88%; 20,21%; 30,97%), não as barras | <!-- revisar: trecho escrito para a pesquisa sobre emendas -->

## 4. O que é comparado

- **Dentro do artigo:** *First Time* contra *with Repairs*. Muda: entra a OBQC (regras determinísticas), entra o reparo por LLM com a explicação, e passa a existir o resultado `unknown`. Não muda: modelo, prompt de geração, ontologia, mapeamento, 43 perguntas, gabarito e métrica `[V]` pp. 10-11.
- **Contra o estudo anterior:** o artigo compara 72,55% e 19,44% de erro com os 54,2% e 45,8% de [Sequeda et al.](Sequeda-2023-kg-enterprise-sql.md), dizendo que o prompt de geração é o mesmo `[V]` pp. 11-12. Mas o próprio *First Time* (42,88%) **é menor** que os 54,2% da campanha anterior, e o artigo não explica a diferença de 11,32 pontos (conta nossa na seção 8 `[I]`) `[V]`.
- **O que não é comparado:** não há condição em que o LLM simplesmente tenta de novo, sem a explicação derivada da ontologia, nem uma com a mesma quantidade de chamadas ao LLM. Parte do ganho pode vir de mais tentativas e não da ontologia `[I]`. Também não há condição SQL com o mesmo laço de reparo (o artigo só trata SPARQL).

## 5. Limites declarados pelos autores

Não há seção de limitações; os limites aparecem em §3.3, §6.1 e §7:

- a OBQC só examina os padrões básicos de grafo do WHERE; ignora SELECT (salvo duas regras de saída), subconsultas, filtros, UNION e OPTIONAL `[V]` p. 4;
- domínio e imagem precisam ser IRIs; classes definidas por união ou interseção quebram as regras `[V]` pp. 6 e 10;
- assume que classes sem relação de subclasse são disjuntas, o que a hipótese de mundo aberto do OWL não garante `[V]` p. 10;
- o reparo é medido pelo *achievable improvement*: só cerca de metade dos erros é reparada (55,57%), e a melhora no quadrante pergunta complexa/esquema simples (+5,34 pontos) é a menor, sem explicação (os autores escrevem que não está claro o motivo) `[V]` pp. 12 e 14;
- parte dos erros restantes seria o tipo de respostas parciais (colunas corretas mas incompletas), que as regras de cabeça só tratam em parte `[V]` p. 14.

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
