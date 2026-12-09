---
titulo: Ficha de leitura: Shankar e Parameswaran (2022), Observabilidade para pipelines de aprendizado de máquina em produção
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Shankar e Parameswaran (2022), Observabilidade para pipelines de aprendizado de máquina em produção"
description: "Artigo de visão (vision paper) que define observabilidade de pipelines de aprendizado de máquina (ML, do inglês machine learning) em produção como detectar, diagnosticar e reagir a erros silenciosos,…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2108.13557"
  - resource: "https://doi.org/10.14778/3565838.3565853"
  - resource: ../referencias-md/Shankar-2022-observabilidade-ml.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Shankar e Parameswaran (2022), Observabilidade para pipelines de aprendizado de máquina em produção

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2108.13557](https://arxiv.org/pdf/2108.13557) · **DOI:** [https://doi.org/10.14778/3565838.3565853](https://doi.org/10.14778/3565838.3565853) · **Página do artigo:** [https://arxiv.org/abs/2108.13557](https://arxiv.org/abs/2108.13557)
>
> **Texto extraído:** [`referencias-md/Shankar-2022-observabilidade-ml.md`](../referencias-md/Shankar-2022-observabilidade-ml.md) (marker-fast; 11 páginas, 7 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Shankar-2022-observabilidade-ml.pdf`, SHA-256 `1c78b5afd9f1…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.SE
<!-- estudo:fim -->

Artigo de visão (*vision paper*) que define observabilidade de pipelines de aprendizado de máquina (ML, do inglês *machine learning*) em produção como detectar, diagnosticar e reagir a erros silenciosos, e propõe uma arquitetura que envolve as ferramentas existentes sem reescrevê-las (*bolt-on*); está na pesquisa pelo vocabulário de falhas silenciosas e pela ideia de camada não intrusiva, e esta ficha separa o que é proposta do que foi medido (nada foi medido).

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Towards Observability for Production Machine Learning Pipelines*. Shreya Shankar e Aditya G. Parameswaran (UC Berkeley). O PDF lido é a **versão 3 do arXiv** ([cs.SE], carimbo de 15/7/2022), 11 páginas, marcada "[Vision Paper]". O INDEX do projeto registra a publicação no PVLDB 15(13):4015-4022, 2022; o PDF **não traz o veículo** | `[V]` PDF p. 1; veículo `[NV]` no PDF (vem do INDEX) |
| Link (DOI, arXiv ou página oficial) | [arXiv 2108.13557](https://arxiv.org/abs/2108.13557); DOI [10.14778/3565838.3565853](https://doi.org/10.14778/3565838.3565853) conforme o INDEX; o DOI não foi reconsultado (sem rede nesta rodada) | `[V]` arXiv; DOI `[NV]` |
| PDF local | `../referencias-pdf/Shankar-2022-observabilidade-ml.pdf` (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Código | O protótipo `mltrace` é citado como público no GitHub e no PyPI (refs. [92] e [93]; pp. 8 e 10-11); **não aberto** nesta rodada | `[V]` citação; `[NV]` conteúdo |
| Estado da evidência | **Artigo de visão, sem avaliação experimental.** Os autores apresentam desafios de pesquisa e ideias preliminares de solução (resumo, p. 1). As duas ilustrações empíricas são um exemplo com dado público de corridas de táxi e um estudo de caso anonimizado (seção 2 abaixo). Se houve revisão por pares na versão do PVLDB, não foi conferido | `[V]` pp. 1, 6, 7-8; `[NV]` revisão |

## 2. O que foi avaliado

**Nada foi avaliado de forma quantitativa.** O artigo propõe um quadro conceitual e discute como cada parte poderia ser feita. A estrutura:

- **Problema** (pp. 1-2). Depois da implantação, os rótulos (o "gabarito" das previsões) chegam atrasados ou só para poucas previsões, de modo que métricas como a acurácia não podem ser acompanhadas em tempo real; erros silenciosos podem surgir em qualquer componente do pipeline (deriva da distribuição, atributos anômalos, subconjuntos corrompidos ou velhos). Os autores dizem que ferramentas de ponta a ponta (TFX, SageMaker) monitoram o estado interno com métricas de distância e produzem alarmes demais, e que bibliotecas de asserções não dizem quais asserções embutir (p. 2). `[V]`
- **Observabilidade** (p. 1), em oposição a monitoramento: além de acompanhar métricas predefinidas (o que já se sabe que precisa ser medido), permitir **perguntar sobre o comportamento histórico** do sistema, inclusive o que não se previa, sem coletar dado novo. `[V]`
- **Três frentes** (Figura 2, p. 3): **detectar** (como o pipeline está indo agora, sem rótulo ou com rótulo atrasado), **diagnosticar** (quais componentes têm erro em um dado momento) e **reagir** (quais correções ajudam, entre componentes e ao longo do tempo). `[V]`
- **Técnicas propostas**, todas em nível de ideia: estimar a acurácia sem rótulo por **ponderação por importância** sobre baldes de atributos de entrada (p. 4); amostragem por reservatório em fluxos de previsões e rótulos (p. 4); *logging* e proveniência por componente, com anotações (decoradores) e busca em profundidade nos registros para montar o rastro (p. 5); **restrições de integridade geradas e ajustadas automaticamente** para maximizar precisão e revocação das violações (p. 5); deriva natural por **classificador adversarial** que separa amostra de treino e amostra de dado vivo (p. 6); reparo assistido com **pontuação de erro por coluna** e propagação no grafo de fluxo de dados (Equação 1 e Algoritmo 1, p. 7). `[V]`
- **Arquitetura** em três camadas (interface, execução, armazenamento; Figura 6, p. 8) e o protótipo `mltrace`, com as abstrações *Component*, *ComponentRun* e *IOPointer* (pp. 8-9). Segundo o texto, o protótipo tem versões preliminares do registro automático e da consulta *post hoc*, e a biblioteca de verificações ainda está em construção (p. 8). `[V]`
- **Ilustrações empíricas** (a única evidência de dados):
  1. **Corridas de táxi de Nova York** (*Yellow Trips*, 17 atributos; tarefa: prever se a gorjeta passa de 20% da corrida; floresta aleatória do scikit-learn; avaliação por acurácia) (p. 3). A Figura 4 (p. 6) mostra os valores-p do teste de Kolmogorov-Smirnov (K-S) entre o treino (janeiro de 2020) e janelas semanais de inferência (de fevereiro de 2020 em diante); a Figura 5 mostra a AUC (área sob a curva ROC, medida de quão bem um classificador separa duas classes) e a perda do classificador adversarial. `[V]`
  2. **Estudo de caso de um aplicativo de recomendação**: cerca de 20 tarefas de previsão; detalhes modificados ou omitidos por acordo de sigilo (*NDA*); a organização ainda implementa o quadro (pp. 7-8). Dois casos descritos: obsolescência (o pipeline de atributos de usuário parou por semanas) e corrupção (uma versão do aplicativo sem áudio). `[V]`
- **Não há** tabela de resultados, medida de precisão ou revocação das técnicas, comparação com outro método, nem número de execuções. `[V]` (ausência no texto integral)

## 3. Os números e o que cada um mede

Quase nenhum número é **resultado**: são parâmetros de exemplo, contagens de contexto ou valores de terceiros. A coluna "O que mede" diz isso em cada linha.

| Número | O que mede | Condição | Onde (página, tabela) |
|---|---|---|---|
| 25 + 2 | Tipos de restrição **de coluna única** específicas de ML e **de pares de colunas** que Schelter *et al.* (ref. [22]) definem; os autores citam para dizer que cada limiar precisa ser ajustado à mão por coluna. É contagem de terceiros, não medida aqui | Deequ (ref. [22]) | p. 5 `[V]` |
| sem número ("recall is low") | Afirmação de que restrições automáticas básicas (tipo, pertencimento a conjunto categórico) têm precisão razoável e revocação baixa; o texto cita o TFX (ref. [13]) e **não dá taxa** | afirmação sobre soluções existentes | p. 5 `[D]` |
| precisão e revocação (definição) | **Precisão** = toda violação corresponde a um erro real; **revocação** = todo erro é pego por alguma violação | definição dos autores para restrições automáticas | p. 5 `[V]` |
| valores-p < 0,05 em todo o período | Resultado do teste K-S entre o treino (jan/2020) e janelas semanais de inferência (fev/2020 em diante), por atributo e para a predição: o teste aponta diferença significativa em todas as janelas, em dado com muitas tuplas | exemplo com corridas de táxi, uma série | p. 6, Figura 4 `[V]` |
| 50% (AUC) | Valor para o qual o classificador adversarial converge quando treino e teste vêm da mesma distribuição (método de validação adversarial, refs. [72-74]); é descrição do método, não resultado | validação adversarial | p. 6 `[V]` |
| fim de março de 2020 | Quando o classificador adversarial passa a separar treino e dado vivo; o texto diz que coincide com o início da queda de acurácia do modelo, **sem número** de AUC, perda ou acurácia | exemplo com corridas de táxi | p. 6, Figura 5 `[V]` |
| 55% | **Exemplo de conta** de estimativa de acurácia sem rótulo por ponderação por importância: 80% e 50% de acurácia de treino em dois bairros, com 100 e 500 previsões vivas; o texto escreve "0,8 × 100 + 0,5 × 500 = 55%", sem a divisão pelo total (ver seção 8) | ilustração numérica | p. 4 `[V]` |
| O(n!) | Número de estratégias de balde possíveis, com n atributos de entrada | argumento de custo | p. 4 `[D]` |
| cerca de 20 tarefas; O(10.000) atributos por modelo | Tamanho do sistema de recomendação do estudo de caso | detalhes alterados por sigilo | p. 8 `[D]` |
| semanas | Tempo em que o pipeline de atributos de usuário ficou sem rodar com sucesso (obsolescência), detectado por queda de acurácia do modelo | estudo de caso | p. 8 `[D]` |
| nenhuma restrição dura violada; K-S sinalizou todas as colunas | No caso de corrupção (versão sem áudio), as verificações de esquema e de não negatividade não dispararam e o teste K-S alarmou em cada coluna, o que não ajudou o diagnóstico; a pontuação de erro mais alta ficou nos atributos ligados a som | estudo de caso | p. 8 `[D]` |
| mais de 400 estrelas | Interesse de praticantes no repositório do `mltrace`; **não mede** uso nem eficácia | texto dos autores | p. 2 `[D]` |
| Equação 1 | **Pontuação z de corrupção** da coluna X na janela t: a agregação da densidade Pr[X] na janela, menos a média das mesmas agregações nas w janelas anteriores, dividida pelo desvio padrão delas (w = janela de sazonalidade, por exemplo uma semana) | proposta, sem teste | p. 7 `[V]` |

## 4. O que é comparado

- **Nenhuma comparação com medida.** Não há condições, linha de base nem métrica de comparação. `[V]` (ausência)
- **Comparações conceituais** do texto: (a) monitorar métricas predefinidas contra permitir perguntas novas sobre o histórico (p. 1); (b) estruturas de ponta a ponta, que exigem reescrever o código na linguagem do arcabouço, contra a abordagem *bolt-on* (p. 2); (c) restrições escritas à mão contra restrições geradas e ajustadas automaticamente (p. 5); (d) teste K-S por atributo contra o classificador adversarial (pp. 5-6); (e) **erros de pipeline** (duros e moles, corrigidos por mudança de engenharia) contra **deriva natural** (corrigida por retreino) (p. 5). `[V]`
- **Hierarquia de erros** (pp. 4-5): duros (por exemplo, uma fonte que falha e deixa valores ausentes; exigem atenção imediata) → moles (por exemplo, médias anômalas; exigem investigação manual por causa de falsos positivos) → deriva. `[V]`

## 5. Limites declarados pelos autores

- O artigo é uma **chamada à comunidade de bancos de dados**: lista desafios e ideias preliminares (resumo, p. 1; conclusão, p. 9). `[V]`
- O protótipo `mltrace` tem funções parciais: a biblioteca de verificações e disparos ainda está sendo preenchida (p. 8); o `IOPointer` guarda só um identificador e o dado serializado, e o acesso a entradas e saídas históricas nas verificações antes e depois da execução é apenas planejado (p. 9). `[V]`
- Estudo de caso com detalhes modificados e omitidos por sigilo, de uma organização que **ainda implementa** o quadro (pp. 7-8). `[V]`
- Desafios técnicos em aberto, admitidos no texto: manter o reservatório com garantias de amostragem quando chegam muitos rótulos de uma vez (p. 4); modelo autorregressivo que não escala além de poucas colunas sem máscara (p. 5); treinar um classificador adversarial novo a cada AUC registrado é caro em fluxo contínuo (p. 6); o registro de entradas e saídas brutas fica caro (uma anedota de *startup* em que os registros do MLflow exigiam limpeza a cada poucos meses, p. 5). `[V]`
- **Escopo:** bugs que surgem **depois da implantação**, por descompasso entre treino e serviço (p. 4); fora do foco ficam os erros de pré-processamento antes do *deploy* (ferramentas citadas na p. 2). `[V]`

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
