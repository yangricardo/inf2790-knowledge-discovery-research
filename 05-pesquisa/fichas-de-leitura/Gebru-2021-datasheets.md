---
titulo: Ficha de leitura: Gebru et al. (2021), Datasheets for Datasets: perguntas por fase do ciclo de vida para documentar um conjunto de dados
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Gebru et al. (2021), Datasheets for Datasets: perguntas por fase do ciclo de vida para documentar um conjunto de dados"
description: "Artigo que propõe uma ficha padronizada (datasheet) para todo conjunto de dados de aprendizado de máquina, com perguntas agrupadas pelas fases do ciclo de vida do dado;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/1803.09010"
  - resource: ../referencias-md/Gebru-2021-datasheets.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Gebru et al. (2021), Datasheets for Datasets: perguntas por fase do ciclo de vida para documentar um conjunto de dados

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/1803.09010](https://arxiv.org/pdf/1803.09010) · **Página do artigo:** [https://arxiv.org/abs/1803.09010](https://arxiv.org/abs/1803.09010)
>
> **Texto extraído:** [`referencias-md/Gebru-2021-datasheets.md`](../referencias-md/Gebru-2021-datasheets.md) (marker-fast; 18 páginas, 2 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Gebru-2021-datasheets.pdf`, SHA-256 `c7f595988ee2…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.DB
<!-- estudo:fim -->

Artigo que propõe uma ficha padronizada (*datasheet*) para todo conjunto de dados de aprendizado de máquina, com perguntas agrupadas pelas fases do ciclo de vida do dado; está na pesquisa como roteiro para documentar o *snapshot* do banco de emendas, e esta ficha diz o que o texto pede, o que ele deixa de pedir e o que não mede.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Datasheets for Datasets*. Timnit Gebru (Black in AI) e mais seis autores (University of Washington, Cornell University, Microsoft Research e University of Maryland). O PDF lido é a **versão 8 do arXiv** ([cs.DB], carimbo de 1/12/2021), 18 páginas. O INDEX do projeto registra a publicação em *Communications of the ACM* 64(12):86-92, 2021; o PDF lido **não traz o veículo** | `[V]` PDF p. 1; veículo `[NV]` no PDF (vem do INDEX) |
| Link (DOI, arXiv ou página oficial) | [arXiv 1803.09010](https://arxiv.org/abs/1803.09010); DOI [10.1145/3458723](https://doi.org/10.1145/3458723), o mesmo que as fichas de Lu et al. (2024) e Lee et al. (2025) usam para citá-lo; o DOI não foi reconsultado (sem rede nesta rodada) | `[V]` arXiv; DOI `[NV]` |
| PDF local | `../referencias-pdf/Gebru-2021-datasheets.pdf` (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | **Proposta metodológica, sem experimento.** Não há base de teste, modelo, métrica nem execução. O que sustenta a proposta é o processo de desenvolvimento (cerca de dois anos, p. 3) e a adoção relatada pelos autores (pp. 10-11). O tipo de revisão por pares da versão de periódico não foi conferido | `[V]` pp. 3, 10-11; `[NV]` revisão |

## 2. O que foi avaliado

Nada foi avaliado de forma quantitativa; o artigo **define um instrumento**. Resumo do que ele faz:

- **Objetivo.** Atender dois grupos: criadores do conjunto de dados (refletir sobre criar, distribuir e manter, com premissas, riscos e implicações de uso) e consumidores (ter a informação para decidir se usam). Um objetivo secundário é a reprodutibilidade, porque a ficha permitiria recriar um conjunto parecido (pp. 2-3). `[V]`
- **Analogia.** Todo componente eletrônico traz uma folha de dados com características de operação, resultados de teste e uso recomendado; o artigo propõe o mesmo para conjuntos de dados (pp. 1-2). `[V]`
- **Processo de desenvolvimento** (p. 3): perguntas iniciais a partir da experiência dos autores; teste escrevendo fichas de exemplo para dois conjuntos muito usados (*Labeled Faces in the Wild* e o de polaridade de resenhas de Pang e Lee), escolhidos porque a documentação original era exemplar; refinamento com equipes de produto de duas empresas de tecnologia dos EUA; circulação de um rascunho a colegas (arXiv, 23/3/2018) e revisão por uma equipe de advogados. `[V]`
- **Estrutura** (p. 4): sete seções que acompanham as fases do ciclo de vida: motivação, composição, processo de coleta, pré-processamento/limpeza/rotulagem, usos, distribuição e manutenção. `[V]`
- **Fluxo de trabalho.** Nas seções de composição, coleta e pré-processamento, os criadores devem **ler as perguntas antes** da etapa e **responder depois** que ela termina (pp. 5, 6, 8); nas de distribuição e manutenção, responder antes de distribuir (pp. 9-10). Perguntas que não se aplicam são puladas, e responder que a informação é desconhecida dos autores da ficha é aceito (p. 4). `[V]`
- **Não prescritivo e não automático.** Os autores dizem que as perguntas não são prescritivas e que as fichas variam por domínio (p. 2). Dizem também que o processo de criar a ficha não se destina a ser automatizado, porque a automação contraria o objetivo de levar o criador a refletir (p. 3). `[V]`
- **Exemplo completo** no apêndice: a ficha do conjunto de polaridade de resenhas de Pang e Lee, feita por quem não criou o conjunto (pp. 15-18). `[V]`

## 3. Os números e o que cada um mede

O artigo quase não traz números. Os que existem contam o processo, a estrutura e a adoção; **nenhum mede qualidade de dado nem efeito da ficha**.

| Número | O que mede | Condição | Onde (página, tabela) |
|---|---|---|---|
| cerca de 2 anos | Duração do refinamento das perguntas e do fluxo, com várias rodadas de comentário | desenvolvimento da proposta | p. 3 `[V]` |
| 2 conjuntos | Conjuntos de dados para os quais os autores escreveram fichas de teste (*Labeled Faces in the Wild* e polaridade de resenhas de Pang e Lee) | fase de teste das perguntas | p. 3 `[V]` |
| 2 empresas | Equipes de produto de duas empresas de tecnologia dos EUA que receberam as perguntas; em alguns casos os autores ajudaram a preencher e observaram onde as perguntas falhavam | fase de refinamento | p. 3 `[V]` |
| 23/3/2018 | Data do rascunho inicial posto no arXiv; dezenas de pesquisadores, profissionais e formuladores de política comentaram, segundo os autores | circulação do rascunho | p. 3 `[D]` (a contagem de comentaristas é dos autores) |
| 7 seções | Fases do ciclo de vida cobertas: motivação, composição, coleta, pré-processamento/limpeza/rotulagem, usos, distribuição, manutenção | estrutura final | p. 4 `[V]` |
| 57 itens = 50 perguntas + 7 "Algum outro comentário?" | **Contagem nossa** dos marcadores: motivação 4, composição 16, coleta 12, pré-processamento 4, usos 6, distribuição 7, manutenção 8 | texto das pp. 4-10 | pp. 4-10 `[V]` (contagem conferida com `pdftotext`) |
| 9 de 50 | Perguntas que valem **só para dado que se relaciona a pessoas** (composição 3, coleta 5, manutenção 1); as demais valem para qualquer conjunto | contagem nossa | pp. 6-8, 10 `[V]` |
| 6 respostas "desconhecido" | Quantas vezes a ficha de exemplo responde "Unknown to the authors of the datasheet" (5 na p. 16 e 1 na p. 18): é o que acontece quando quem preenche não é quem criou o conjunto | ficha do conjunto de polaridade de resenhas | pp. 16 e 18 `[V]` (contagem nossa) |
| 3 empresas | Microsoft, Google e IBM "começaram a pilotar" fichas dentro de equipes de produto; o artigo não diz quantas equipes nem quantas fichas | adoção relatada | p. 10 `[D]` |
| sem número | Custo de preencher e manter a ficha: o artigo diz apenas que criar a ficha sempre leva tempo e que fluxos e incentivos terão de mudar | desafios de implantação | p. 11 `[V]` (ausência de medida) |

## 4. O que é comparado

- **Nada é comparado de forma experimental.** Não há condições, grupos de controle nem medida de efeito. `[V]` (ausência no texto)
- **Entre versões do próprio artigo** (pp. 3-4): foram adicionadas e removidas perguntas; a seção "Usos" foi acrescentada; a seção de considerações legais e éticas foi **removida e diluída** nas fases a que pertencem, porque equipes de produto respondiam mais quando a pergunta vinha na fase certa; as perguntas foram reescritas para evitar respostas sim/não; as que pediam conformidade com regulamentos foram trocadas por perguntas factuais, depois da revisão dos advogados. `[V]`
- **Contra outros instrumentos de documentação**, só por citação: a proposta de Bender e Friedman para dados de linguagem (p. 3, "pode ser integrada" à ficha), os *model cards*, os *data cards* do Open Images, as *factsheets* da IBM, o *Dataset Nutrition Label* e o trabalho em andamento da Partnership on AI (pp. 10-11). O artigo não os compara em desempenho. `[V]`

## 5. Limites declarados pelos autores

- As perguntas não são prescritivas; as fichas vão variar por domínio e por infraestrutura organizacional; algumas perguntas servem a pesquisadores que publicam e valem menos a equipes que criam conjuntos internos (pp. 2-3). `[V]`
- Nem todas as perguntas se aplicam a todos os conjuntos, e mesmo os criadores podem não conseguir responder a todas; recomenda-se responder o que der em vez de desistir da ficha (p. 4). `[V]`
- Principal desafio de adoção: o criador precisa **adaptar** as perguntas ao fluxo existente. Para **conjuntos dinâmicos** as perguntas e o fluxo "podem trazer problemas"; se o conjunto muda só raramente, recomenda-se acompanhar cada versão nova de uma ficha atualizada (p. 11). `[V]`
- A ficha **não resolve** vieses sociais nem riscos: os criadores não preveem todo uso, e identificar vieses costuma exigir rótulos demográficos que podem faltar por proteção de dados (p. 11). `[V]`
- Para conjuntos sobre pessoas, pode ser preciso trabalhar com especialistas de outras áreas (antropologia, sociologia, estudos de ciência e tecnologia) (p. 11). `[V]`
- Criar a ficha impõe sobrecarga de tempo ao criador, e fluxos e incentivos organizacionais terão de mudar (p. 11). `[V]`
- Escopo do teste: dois conjuntos com boa documentação prévia e algumas equipes de produto (p. 3). Os autores não relatam quantas equipes nem se as fichas foram usadas por consumidores. `[V]` (ausência no texto)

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
