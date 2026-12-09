---
titulo: Ficha de leitura: Mittelstadt (2019), princípios sozinhos não garantem IA ética
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Mittelstadt (2019), princípios sozinhos não garantem IA ética"
description: "Ensaio analítico que compara o desenvolvimento de IA com a medicina (o \"principialismo\") para argumentar que princípios compartilhados, sozinhos, não bastam."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/1906.06668"
  - resource: "https://doi.org/10.1038/s42256-019-0114-4"
  - resource: ../referencias-md/Mittelstadt-2019-principles-alone.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Mittelstadt (2019), princípios sozinhos não garantem IA ética

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/1906.06668](https://arxiv.org/pdf/1906.06668) · **DOI:** [https://doi.org/10.1038/s42256-019-0114-4](https://doi.org/10.1038/s42256-019-0114-4) · **Página do artigo:** [https://arxiv.org/abs/1906.06668](https://arxiv.org/abs/1906.06668)
>
> **Texto extraído:** [`referencias-md/Mittelstadt-2019-principles-alone.md`](../referencias-md/Mittelstadt-2019-principles-alone.md) (marker-fast; 19 páginas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Mittelstadt-2019-principles-alone.pdf`, SHA-256 `07c758f77493…`
<!-- estudo:fim -->

Ensaio analítico que compara o desenvolvimento de IA com a medicina (o "principialismo") para argumentar que princípios compartilhados, sozinhos, não bastam. A proposta o usa no degrau "princípios → práticas".

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Principles alone cannot guarantee ethical AI*. Brent Mittelstadt (Oxford Internet Institute; Alan Turing Institute). *Nature Machine Intelligence* 1(11):501-507, 2019 (online em 04/11/2019) | `[V]` PDF p. 1; Crossref |
| Link (DOI, arXiv ou página oficial) | [DOI 10.1038/s42256-019-0114-4](https://doi.org/10.1038/s42256-019-0114-4); [arXiv 1906.06668](https://arxiv.org/abs/1906.06668) | `[V]` Crossref e API do arXiv, 2026-11-13 |
| PDF local | `../referencias-pdf/Mittelstadt-2019-principles-alone.pdf` (sha256 no INDEX): arXiv v2, 19 páginas, paginação própria | `[V]` |
| Estado da evidência | Artigo revisado por pares; cópia local é o arXiv v2. É argumento analítico, sem dados novos | `[V]` |

## 2. O que foi avaliado

- **Tipo:** ensaio conceitual. Não há experimento, base de dados ou modelo. O texto diz ter revisado os produtos das iniciativas de ética em IA para ver a estratégia que propõem para inserir ética no desenvolvimento e na governança (p. 2), e usa a literatura sobre o principialismo na medicina para avaliar o provável impacto (p. 2). `[V]`
- **Corpus de partida:** pelo menos 84 iniciativas, número que o texto atribui à referência 3, isto é, a Jobin *et al.* (p. 1 e lista de referências, p. 11). Não é contagem própria. `[V]`
- **Tese:** quatro diferenças entre a medicina e o desenvolvimento de IA: ausência de (1) objetivos comuns e deveres fiduciários, (2) história e normas profissionais, (3) métodos comprovados para traduzir princípios em prática e (4) mecanismos robustos de responsabilização legal e profissional (p. 2). `[V]`

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| pelo menos 84 | Iniciativas que publicaram princípios de ética em IA, **tomado de Jobin *et al.*** | Não é medido no artigo | p. 1, ref. 3 (p. 11) |
| 4 | Diferenças estruturais entre medicina e IA | Argumento analítico | p. 2; seções 2.1 a 2.4, pp. 2-8 |
| 5 | Recomendações do autor: caminhos de impacto, ética "de baixo para cima", licenciar desenvolvedores de IA de alto risco, passar da ética profissional à organizacional, ética como processo | Argumento normativo | pp. 9-10 |
| 8 perguntas | Lista para avaliar declarações de princípios (quem escreveu, para quem, por que seguir, como implementar, como resolver interpretações conflitantes, como saberão que sigo, o que acontece se eu falhar, como levanto discordâncias) | Quadro | Tab. 2, p. 19 |
| 5 características | O que define uma profissão formal (formação, serviço público, padrão de cuidado superior, autogovernança, licenciamento) | Quadro | Tab. 1, p. 19 |

Resultados empíricos citados de outros trabalhos (por exemplo, o estudo sobre o código de ética da ACM e a meta-análise do efeito de códigos de conduta) não são do autor e estão em p. 8 (refs. 29, 65, 69 e 70). `[V]`

## 4. O que é comparado

Compara-se **por analogia** a medicina (com o principialismo e seus mecanismos institucionais) e o desenvolvimento de IA. Não há comparação de resultados entre abordagens baseadas em princípios e outras. O que **não** muda: o argumento não testa nenhuma intervenção. `[V]`

## 5. Limites declarados pelos autores

- Não há seção de limitações `[V]` (ausência). O autor reconhece que o principialismo da medicina também teve limites (p. 8) e que licenciamento e sanções profissionais para a computação são improváveis a curto prazo (p. 8).
- Conflito de interesses declarado: reembolso de viagens financiado pela DeepMind (p. 11). `[V]`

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
