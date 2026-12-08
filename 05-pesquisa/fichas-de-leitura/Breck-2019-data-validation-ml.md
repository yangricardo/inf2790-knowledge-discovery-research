---
titulo: "Ficha de leitura: Breck et al. (2019), Data validation for machine learning"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Breck et al. (2019), Data validation for machine learning"
description: "Artigo de sistema do Google sobre o validador de dados do TFX, que compara cada lote com um esquema curado (tipo, presença, domínio, estágio do ciclo de vida) e alerta o plantonista;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://mlsys.org/Conferences/2019/doc/2019/167.pdf"
  - resource: ../referencias-md/Breck-2019-data-validation-ml.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Breck et al. (2019), Data validation for machine learning

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://mlsys.org/Conferences/2019/doc/2019/167.pdf](https://mlsys.org/Conferences/2019/doc/2019/167.pdf)
>
> **Texto extraído:** [`referencias-md/Breck-2019-data-validation-ml.md`](../referencias-md/Breck-2019-data-validation-ml.md) (marker-fast; 14 páginas, 7 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Breck-2019-data-validation-ml.pdf`, SHA-256 `4c2671846068…`
<!-- estudo:fim -->

Artigo de sistema do Google sobre o validador de dados do TFX, que compara cada lote com um esquema curado (tipo, presença, domínio, estágio do ciclo de vida) e alerta o plantonista; está na proposta como precedente de validação por esquema em produção e de esquema que evolui com o dado e com o humano no circuito (braços K0 e K2).

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Data Validation for Machine Learning*. Eric Breck, Neoklis Polyzotis, Sudip Roy, Steven Euijong Whang (KAIST, trabalho feito no Google) e Martin Zinkevich. *Proceedings of the 2nd SysML Conference*, Palo Alto, CA, 2019 (hoje MLSys) | `[V]` PDF p. 1 (o primeiro autor na página 1 é Breck) |
| Link (DOI, arXiv ou página oficial) | Sem DOI. PDF dos anais: [mlsys.org](https://mlsys.org/Conferences/2019/doc/2019/167.pdf); biblioteca aberta: [github.com/tensorflow/data-validation](https://github.com/tensorflow/data-validation) | `[V]` HTTP 200 em 2026-11-13; a biblioteca é a citada na p. 3, nota 1; OpenAlex [W2946595616](https://openalex.org/W2946595616) |
| PDF local | `../referencias-pdf/Breck-2019-data-validation-ml.pdf` (14 páginas; sha256 conferido contra o INDEX) | `[V]` |
| Estado da evidência | artigo de conferência (SysML 2019); relato de experiência de produção, sem experimento controlado; os números de uso são do próprio Google | `[V]` |

## 2. O que foi avaliado

- **O que o sistema é.** Três componentes: um analisador de dados (estatísticas por lote), um **validador** que compara as estatísticas com o esquema, e um **testador unitário de modelo** que gera dados sintéticos a partir do esquema para expor suposições escondidas no código de treino (p. 3-4, p. 7-8). <!-- revisar: trecho escrito para a pesquisa sobre emendas -->
- **Três tipos de validação.** (1) Lote único: há anomalias neste lote? (2) Entre lotes: há mudança relevante entre treino e serviço, ou entre lotes sucessivos de treino (desvio, assimetria)? (3) Teste de modelo: o código de treino supõe algo que os dados não garantem? (p. 4).
- **O que valida e como declara regras.** O **esquema** é uma mensagem *protocol buffer* com restrições por atributo: tipo, presença (fração mínima de exemplos com o atributo), contagem de valores, domínio (inteiro, real, texto, booleano, domínio compartilhado) e estágio do ciclo de vida do atributo; mais comparadores de assimetria e de desvio entre lotes (Fig. 2, p. 4; Apêndice A, p. 13). Qualquer divergência entre o lote e o esquema é uma "anomalia" e dispara alerta ao plantonista (p. 5). Os autores dizem que o esquema generaliza o esquema de banco de dados (p. 4).
- **Esquema evolui.** O esquema inicial é inferido dos lotes por heurísticas e depois editado por pessoas; o validador sugere mudanças quando o dado muda naturalmente, e o esquema é versionado como código (p. 5-6). A suposição de que o esquema é curado por quem é dono do pipeline serve para evitar falsos positivos (p. 5). <!-- revisar: trecho escrito para a pesquisa sobre emendas -->
- **Níveis de severidade.** **Não há níveis formais.** Todo desacordo é uma anomalia com alerta; o apêndice diz que a gravidade das anomalias difere conforme o estágio do ciclo de vida do atributo (de planejado a produção, passando por alfa e beta) (p. 13) e que a mudança de tipo é tratada como anomalia séria (p. 13). O texto não descreve bloqueio automático do pipeline: descreve alerta e investigação por plantonista (p. 2, p. 5). `[V]` (ausência no texto)
- **Distribuição.** Em vez de teste de qui-quadrado (sensível demais em escala), usa a distância máxima entre probabilidades, de leitura simples, que aponta o valor culpado (p. 6-7).

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| Mais de 700 pipelines de ML; esquema editado à mão: a maioria com até 5 revisões | Número de edições manuais do esquema por pipeline | Produção no Google | p. 8, Fig. 6 `[V]` (histograma; valores exatos só na figura) |
| Tab. 1: 10 categorias de anomalia; "Usada" de 14% a 100%; "Disparou" de menos de 1% a 10%; "Corrigida dado que disparou" de 28% a 100% | *Usada*: fração de pipelines cujo esquema poderia disparar o alerta. *Disparou*: fração que teve a anomalia em algum dia dos últimos 30. *Corrigida*: não voltou em dois dias seguidos | 30 dias, "pipelines de avaliação" (N da tabela não dito; ver seção 10) | p. 9, Tab. 1 `[V]` |
| Mais de 70% dos pipelines com ao menos um teste unitário de modelo; mais de 80 mil execuções em um mês; 6% falharam | Execuções de testes de modelo e fração com falha (código com suposição errada ou esquema subespecificado) | Plataforma interna | p. 9 `[V]` |
| Qui-quadrado dispara alarme em 7 de 10 repetições | Sensibilidade do teste: 100 milhões de pontos de N(0,1), com 10 mil trocados por N(0,2) (ruído de 0,01%); limiar de 1% | Experimento sintético | p. 7, Fig. 5 `[V]` |
| Caso Google Play: +2% na taxa de instalação da página inicial | Teste A/B depois de remover assimetria entre treino e serviço (atributos sempre ausentes no log) | Um caso | p. 9 `[D]` |
| Caso recomendação de vídeos: dois dias para diagnosticar, contra meses em problemas parecidos | Tempo de depuração relatado | Um caso | p. 9-10 `[D]` |
| Não há precisão, revocação nem F1 da detecção de anomalias | — | — | `[V]` (ausência no texto) |

## 4. O que é comparado

- **Muda:** o tipo de anomalia (10 categorias da Tab. 1); o teste estatístico de desvio (qui-quadrado contra a distância máxima, p. 6-7); o número de edições do esquema por pipeline (Fig. 6).
- **Não muda:** o esquema como forma de declarar expectativas e o alerta ao plantonista.
- **Não compara:** o validador com outras ferramentas em desempenho. A comparação conceitual com o sistema da Amazon ([Schelter et al.](Schelter-2018-deequ.md)) está na p. 10: aquele aceita restrições arbitrárias, este opta por um esquema restrito, para permitir ferramentas que ajudem a manter o esquema. <!-- revisar: trecho escrito para a pesquisa sobre emendas -->

## 5. Limites declarados pelos autores

- As verificações não são exaustivas; segundo os autores cobrem a grande maioria dos erros vistos em produção (p. 4, `[D]`).
- O esquema não codifica todas as propriedades do dado: "we do not make any claims on completeness" (p. 5, sobre o esquema).
- O esquema inicial inferido pode se ajustar demais a um lote e gerar alertas espúrios, o que reduz a confiança e pode levar a desligar a validação; uma solução formal é trabalho futuro (p. 5).
- O teste por *fuzzing* não é infalível: dados aleatórios podem passar sem ativar o erro (p. 8).
- Alguns alertas não são corrigidos porque o lote pode sair da janela móvel, ou porque o plantonista ignora o alerta por carga cognitiva (p. 9).
- A heurística de "corrigido" pode errar: se um novo alerta do mesmo tipo chega no dia seguinte, ou se o pipeline parou (p. 9, legenda da Tab. 1).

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
