---
titulo: Ficha de leitura: Barredo Arrieta et al. (2020), XAI e o caminho para uma IA responsável
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Barredo Arrieta et al. (2020), XAI e o caminho para uma IA responsável"
description: "Grande revisão sobre IA explicável (XAI) cuja última seção propõe \"IA responsável\" como metodologia organizacional. A proposta usa só essa definição curta, não o corpo do artigo."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/1910.10045"
  - resource: "https://doi.org/10.1016/j.inffus.2019.12.012"
  - resource: ../referencias-md/BarredoArrieta-2020-xai-responsible-ai.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Barredo Arrieta et al. (2020), XAI e o caminho para uma IA responsável

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/1910.10045](https://arxiv.org/pdf/1910.10045) · **DOI:** [https://doi.org/10.1016/j.inffus.2019.12.012](https://doi.org/10.1016/j.inffus.2019.12.012) · **Página do artigo:** [https://arxiv.org/abs/1910.10045](https://arxiv.org/abs/1910.10045)
>
> **Texto extraído:** [`referencias-md/BarredoArrieta-2020-xai-responsible-ai.md`](../referencias-md/BarredoArrieta-2020-xai-responsible-ai.md) (marker-fast; 72 páginas, 12 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/BarredoArrieta-2020-xai-responsible-ai.pdf`, SHA-256 `02482b1fd966…`
>
> **Palavras-chave** declaradas pelo artigo: Explainable Artificial Intelligence; Machine Learning; Deep Learning; Data Fusion; Interpretability; Comprehensibility; Transparency; Privacy; Fairness; Accountability; Responsible Artificial Intelligence; arXiv cs.AI
<!-- estudo:fim -->

Grande revisão sobre IA explicável (XAI) cuja última seção propõe "IA responsável" como metodologia organizacional. A proposta usa **só** essa definição curta, não o corpo do artigo.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Explainable Artificial Intelligence (XAI): Concepts, taxonomies, opportunities and challenges toward responsible AI*. Alejandro Barredo Arrieta, Natalia Díaz-Rodríguez, Javier Del Ser, Adrien Bennetot, Siham Tabik, Alberto Barbado, Salvador Garcia, Sergio Gil-Lopez, Daniel Molina, Richard Benjamins, Raja Chatila, Francisco Herrera. *Information Fusion* 58:82-115, jun. 2020 | `[V]` PDF p. 1; Crossref |
| Link (DOI, arXiv ou página oficial) | [DOI 10.1016/j.inffus.2019.12.012](https://doi.org/10.1016/j.inffus.2019.12.012); [arXiv 1910.10045](https://arxiv.org/abs/1910.10045) | `[V]` Crossref e API do arXiv, 2026-11-13 |
| PDF local | `../referencias-pdf/BarredoArrieta-2020-xai-responsible-ai.pdf` (sha256 no INDEX): arXiv v2 de 26/12/2019, 72 páginas ("Preprint submitted to Information Fusion"); a paginação do periódico pode diferir | `[V]` |
| Estado da evidência | Artigo de periódico revisado por pares; cópia local é preprint. Revisão de literatura, sem experimento | `[V]` |

## 2. O que foi avaliado

- **Tarefa:** esclarecer conceitos de explicabilidade e organizar a literatura em duas taxonomias: modelos de ML transparentes ou com explicação posterior, e métodos para aprendizado profundo (pp. 3-4). Cerca de 400 contribuições (p. 3). `[V]`
- **Parte que interessa à proposta:** a Seção 6, "Toward Responsible AI" (pp. 36-46): princípios de IA (6.1), justiça e *accountability* (6.2), privacidade e fusão de dados (6.3) e implementação de princípios numa organização (6.4, p. 45). Ocupa 11 de 72 páginas. `[V]`
- **Sem experimento:** o artigo é uma revisão e um ponto de vista; não há base de dados, modelo avaliado nem métrica de IA responsável.
- **Pré-LLM:** texto de 2019.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| cerca de 400 | Contribuições da literatura de XAI analisadas e organizadas nas duas taxonomias | Revisão feita até dez. de 2019 | p. 3 |
| 28 de 32; 26 de 28 | Guias de princípios de IA que citam XAI; entre esses 28, os que citam também justiça. **Não são resultado dos autores:** vêm do mapa de princípios de Fjeld *et al.* (2019) | Terceiros | pp. 37 e 39 |
| 5 | Princípios de uma empresa (Telefónica) usados como exemplo: IA justa; transparente e explicável; centrada no humano; privacidade e segurança por projeto; extensão a terceiros | Exemplo de uma organização | pp. 36-37 |
| 6 | Princípios da Comissão Europeia para IA confiável | Exemplo | p. 37 |
| 5 ingredientes | Metodologia de implantação organizacional: princípios, treinamento, questionário de impacto, ferramentas, modelo de governança | Proposta dos autores, baseada no trabalho de Benjamins *et al.* | p. 45 |

## 4. O que é comparado

Nada é comparado empiricamente em IA responsável. Na Seção 6.4 os autores distinguem dois modelos de governança: comitês que revisam e aprovam, e autorresponsabilidade dos funcionários; e dizem que, por causa da agilidade, parece mais sensato concentrar-se em conscientização e responsabilidade individual e usar comitês só em questões específicas e importantes (p. 45). `[V]` É opinião dos autores, não resultado.

## 5. Limites declarados pelos autores

- Reconhecem que há muito menos experiência sobre **como** implementar os princípios do que sobre declará-los (p. 45) `[V]`.
- Dizem que a XAI sozinha não basta para uma IA responsável e que privacidade e justiça precisam ser tratadas junto (p. 36) `[V]`. Não há seção de limites para a Seção 6.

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
