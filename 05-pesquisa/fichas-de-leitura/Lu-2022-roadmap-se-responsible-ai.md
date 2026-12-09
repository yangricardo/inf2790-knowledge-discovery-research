---
titulo: "Ficha de leitura: Lu et al. (2022), Roteiro de engenharia de software para IA responsável"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Lu et al. (2022), Roteiro de engenharia de software para IA responsável"
description: "Roteiro de pesquisa, baseado em revisão sistemática de 159 estudos, que organiza a engenharia de software para IA responsável em três perspectivas (governança, processo e sistema);"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2203.08594"
  - resource: "https://doi.org/10.1145/3522664.3528607"
  - resource: ../referencias-md/Lu-2022-roadmap-se-responsible-ai.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Lu et al. (2022), Roteiro de engenharia de software para IA responsável

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2203.08594](https://arxiv.org/pdf/2203.08594) (endereço deduzido do número arXiv; o PDF de lá pode ser outra versão) · **DOI:** [https://doi.org/10.1145/3522664.3528607](https://doi.org/10.1145/3522664.3528607) · **Página do artigo:** [https://arxiv.org/abs/2203.08594](https://arxiv.org/abs/2203.08594)
>
> **Texto extraído:** [`referencias-md/Lu-2022-roadmap-se-responsible-ai.md`](../referencias-md/Lu-2022-roadmap-se-responsible-ai.md) (marker-fast; 17 páginas, 5 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Lu-2022-roadmap-se-responsible-ai.pdf`, SHA-256 `5581fcff1878…`
>
> **Palavras-chave** declaradas pelo artigo: AI; machine learning; responsible AI; ethics; software engineering; software architecture; MLOps; DevOps; requirement engineering; arXiv cs.SE
<!-- estudo:fim -->

Roteiro de pesquisa, baseado em revisão sistemática de 159 estudos, que organiza a engenharia de software para IA responsável em três perspectivas (governança, processo e sistema); é a referência "R2" do método de elicitação da proposta, de onde vêm a visão do ciclo de desenvolvimento e a tabela de padrões arquiteturais. **Não é** o catálogo de padrões de 2024 ([ficha própria](Lu-2024-rai-pattern-catalogue.md)).

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Towards a Roadmap on Software Engineering for Responsible AI*. Qinghua Lu, Liming Zhu, Xiwei Xu, Jon Whittle e Zhenchang Xing (Data61, CSIRO). Versão publicada: *Proceedings of the 1st International Conference on AI Engineering: Software Engineering for AI* (CAIN 2022), 16/05/2022. Cópia local: arXiv v1, 09/03/2022 (data do PDF: 17/03/2022), 17 páginas | `[V]` PDF p. 1; Crossref (10.1145/3522664.3528607); arXiv |
| Link (DOI, arXiv ou página oficial) | [DOI 10.1145/3522664.3528607](https://doi.org/10.1145/3522664.3528607); [arXiv 2203.08594](https://arxiv.org/abs/2203.08594) | `[V]` Crossref e arXiv (consulta de 2026-11-13) |
| PDF local | [PDF original](https://arxiv.org/pdf/2203.08594) (cópia local, fora do git: `05-pesquisa/referencias-pdf/Lu-2022-roadmap-se-responsible-ai.pdf`) (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | Versão publicada em anais de conferência revisada por pares; cópia lida é **preprint v1**. Diferenças em relação à versão de CAIN: `[NV]` | `[V]` / `[NV]` |

## 2. O que foi avaliado

Uma **revisão sistemática da literatura** (SLR, guia de Kitchenham) com duas perguntas: quais princípios de IA responsável cada estudo trata e quais soluções podem ser identificadas (p. 2) `[V]`. Fontes: ACM Digital Library, IEEE Xplore, ScienceDirect, SpringerLink e Google Scholar; só entram estudos com solução concreta, não os que discutem estruturas de alto nível (p. 2) `[V]`. Os princípios usados vêm do mapeamento de Harvard (Fjeld e colegas), adaptados para sete (responsabilidade fundida em *accountability*; Fig. 3, p. 3) `[V]`.

O resultado é um **roteiro** de desafios, não uma avaliação: para cada perspectiva (governança, p. 3-5; processo, pp. 5-10; sistema, pp. 10-13), o texto descreve o estado atual e os desafios de pesquisa (seções 3.2, 4.2 e 5.2) `[V]`. Não há modelo, métrica de desempenho, execução repetida nem estudo com pessoas.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 1904 | Artigos recuperados pela busca por palavras-chave | Antes da triagem | Fig. 2, p. 2 `[V]` |
| 246 | Estudos primários tentativos após triagem por título, resumo ou leitura estendida | Antes do *snowballing* | Fig. 2, p. 2 `[V]` |
| 32 | Artigos do conjunto-semente do *snowballing* (para frente e para trás) | | Fig. 2, p. 2 `[V]` |
| 159 | **Estudos primários finais** da SLR | Base do roteiro | texto p. 2 e Fig. 2 `[V]` |
| 7 | Princípios de IA responsável usados para classificar os estudos | Adaptação do mapeamento de Harvard | Fig. 3, p. 3 `[V]` |
| 8 | Padrões arquiteturais descritos na figura-resumo: *AI mode switcher*, *ethical sandbox*, *multi-model predictor*, *federated learner*, *ethical black box*, *cross-system auditor*, *co-versioning registry* e *continuous validator* | Cada um com objetivo, usuários-alvo, fase do ciclo, princípios atendidos, mecanismo, "aplicabilidade" (alta, média ou baixa), benefícios, desvantagens e usos conhecidos | Fig. 6, p. 11 `[V]` (lida na imagem) |

A "aplicabilidade" da Fig. 6 é uma classificação qualitativa dos autores (por exemplo, alta para o *AI mode switcher*, o *co-versioning registry* e o *ethical black box*; baixa para o *cross-system auditor*); o trecho lido não explica o critério `[V]` quanto ao rótulo, `[NV]` quanto ao critério. O texto extraído do PDF embaralha as colunas da tabela; a atribuição acima foi conferida na imagem.

## 4. O que é comparado

Nada é comparado empiricamente. A Fig. 5 (p. 6) organiza **práticas por etapa do ciclo** (requisitos, projeto, implementação, verificação e validação, operação) sem testar nenhuma `[V]`. A Fig. 6 compara padrões arquiteturais **qualitativamente**, linha a linha (benefício, desvantagem, uso conhecido), sem medida `[V]`.

## 5. Limites declarados pelos autores

- Os autores dizem que as principais soluções de indústria (por exemplo, *model cards*) foram achadas pelo Google Scholar e pelo *snowballing*, e que **planejam um levantamento de indústria** que cubra o estado completo da prática (conclusão, p. 13) `[V]`.
- Não há seção de ameaças à validade `[V]` (busca por "threat" no texto extraído não encontra nada).
- Os desafios de pesquisa listados (pp. 5, 10 e 12-13) dizem, em essência, o que está faltando: por exemplo, orientação concreta de engenharia de requisitos para IA responsável (p. 10) e um catálogo de padrões para negociar conflitos entre princípios (p. 13) `[V]`. O segundo é o que o trabalho de 2024 tenta preencher `[I]`.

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
