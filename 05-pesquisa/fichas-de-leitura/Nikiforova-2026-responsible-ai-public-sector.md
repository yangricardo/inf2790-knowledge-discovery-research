---
titulo: Ficha de leitura: Nikiforova et al. (2026), adoção responsável de IA no setor público e governança de dados
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Nikiforova et al. (2026), adoção responsável de IA no setor público e governança de dados"
description: "Taxonomia de desafios de dados para a adoção responsável de IA em governos, construída com revisão sistemática de 43 estudos e avaliação por 21 especialistas."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2510.09634"
  - resource: "https://doi.org/10.24251/hicss.2026.289"
  - resource: ../referencias-md/Nikiforova-2026-responsible-ai-public-sector.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Nikiforova et al. (2026), adoção responsável de IA no setor público e governança de dados

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2510.09634](https://arxiv.org/pdf/2510.09634) · **DOI:** [https://doi.org/10.24251/hicss.2026.289](https://doi.org/10.24251/hicss.2026.289) · **Página do artigo:** [https://arxiv.org/abs/2510.09634](https://arxiv.org/abs/2510.09634)
>
> **Texto extraído:** [`referencias-md/Nikiforova-2026-responsible-ai-public-sector.md`](../referencias-md/Nikiforova-2026-responsible-ai-public-sector.md) (marker-fast; 12 páginas, 4 tabelas, 1 imagem) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Nikiforova-2026-responsible-ai-public-sector.pdf`, SHA-256 `6edcdff6eabb…`
>
> **Palavras-chave** declaradas pelo artigo: Artificial Intelligence; Data governance; Public Sector; Responsible AI; Technology Adoption
<!-- estudo:fim -->

Taxonomia de desafios de dados para a adoção responsável de IA em governos, construída com revisão sistemática de 43 estudos e avaliação por 21 especialistas. A proposta a usa para dizer que, no setor público, dados prontos para IA e governança de dados são pré-condições da adoção responsável.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Responsible AI Adoption in the Public Sector: A Data-Centric Taxonomy of AI Adoption Challenges*. Anastasija Nikiforova, Martin Lnenicka, Ulf Melin, David Valle-Cruz, Asif Gill, Cesar Casiano Flores, Emyana Sirait, Mariusz Luterek, Richard Michael Dreyling, Barbora Tesarova. *Proceedings of the 59th Hawaii International Conference on System Sciences* (HICSS 2026) | `[V]` PDF p. 1; Crossref |
| Link (DOI, arXiv ou página oficial) | [DOI 10.24251/hicss.2026.289](https://doi.org/10.24251/hicss.2026.289); [arXiv 2510.09634](https://arxiv.org/abs/2510.09634) | `[V]` Crossref e API do arXiv, 2026-11-13 |
| PDF local | `../referencias-pdf/Nikiforova-2026-responsible-ai-public-sector.pdf` (sha256 no INDEX): 12 páginas, versão de autor ("pre-print ... accepted for publication", p. 1); arXiv v1 de 29/09/2025 | `[V]` |
| Estado da evidência | Artigo de conferência aceito (HICSS 2026); a cópia local é preprint de autor. Revisão sistemática de 43 estudos e avaliação **qualitativa** por 21 especialistas; não há teste do papel das pré-condições | `[V]` |

## 2. O que foi avaliado

- **Tarefa:** construir uma taxonomia de desafios de dados à adoção responsável de IA no setor público, pelo método de Nickerson *et al.* (2013) (empírico-para-conceitual), estruturada com o quadro Tecnologia-Organização-Ambiente (TOE) e com a teoria institucional (pressões coercitivas, normativas e miméticas) (pp. 3-5, 8-9). `[V]`
- **Revisão sistemática:** consulta ao Scopus e à Web of Science, mais *snowballing* no Google Acadêmico, para trabalhos de 2010 a 2024 em inglês, com a busca de setembro de 2024 (p. 4). Fluxo PRISMA (Fig. 1, p. 5): 272 (Scopus) + 46 (Web of Science) + 2 (snowballing) identificados; 107 duplicatas removidas; 213 triados; 164 excluídos; 49 textos buscados e avaliados; 6 excluídos por estarem fora do escopo; **43 incluídos**. `[V]`
- **Especialistas:** 21 aceitaram, de mais de 30 abordados, com pelo menos mestrado e cinco anos de experiência, da Europa e das Américas (inclusive Brasil), todos pedidos a avaliar a lista **qualitativamente**, com comentários sobre reformulação, fusão, omissões e itens menos relevantes (pp. 5-6). Não há escala nem contagem de votos. `[V]`
- **Resultado:** 18 desafios extraídos (texto, p. 6), reduzidos a 13 após a revisão por especialistas (Tab. 2, p. 8), cada um anotado com a pressão institucional dominante. `[V]`

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 43 | Estudos incluídos na revisão sistemática | Busca de set./2024, 2010-2024, inglês | Fig. 1, p. 5; p. 4 |
| 320 → 213 → 49 → 43 | Registros identificados (272 + 46 + 2), triados após 107 duplicatas, textos avaliados e incluídos | Fluxo PRISMA | Fig. 1, p. 5 |
| 21 | Especialistas que avaliaram qualitativamente a lista de desafios | De mais de 30 abordados; amostra proposital | p. 5-6 |
| 18 (texto) × 16 (Tab. 1) | Desafios iniciais: o texto diz 18, a tabela lista 16 | Inconsistência interna | p. 6; Tab. 1, p. 7 |
| 13 | Desafios da taxonomia final (Tab. 2), com dimensão TOE e pressão institucional | Depois da avaliação | p. 7; Tab. 2, p. 8; anotação institucional, p. 9 |

## 4. O que é comparado

Nada é comparado empiricamente. A taxonomia agrupa desafios por dimensão (tecnologia, organização, ambiente) e os anota com a pressão institucional que mais os explica. Ela é, nas palavras dos autores, agnóstica quanto à intenção de adotar (p. 9): não mede se um órgão está pronto, nem testa que a presença das condições leve à adoção responsável. `[V]`

## 5. Limites declarados pelos autores

- A revisão depende da qualidade e do escopo da literatura acadêmica, pode superrepresentar contribuições conceituais, perde literatura cinzenta e estudos fora do inglês (p. 10). `[V]`
- A taxonomia pode não captar nuances de domínios e países; precisa de teste empírico para generalizar (p. 10). `[V]`
- Por tratar a adoção responsável como abordagem de governança e não como atributo do modelo, tem pouca ligação com os compromissos de responsabilidade usuais (privacidade, justiça etc.), o que limita o uso imediato como diagnóstico (p. 10); a ligação fica para uma camada de responsabilidade (*responsibility overlay*) futura (p. 10). `[V]`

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
