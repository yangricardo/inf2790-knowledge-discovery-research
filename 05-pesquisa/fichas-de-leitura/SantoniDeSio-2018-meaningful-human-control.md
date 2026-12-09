---
titulo: Ficha de leitura: Santoni de Sio e van den Hoven (2018), controle humano significativo
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Santoni de Sio e van den Hoven (2018), controle humano significativo"
description: "Teoria filosófica do \"controle humano significativo\" (condições de tracking e tracing), nascida do debate sobre armas autônomas e estendida a veículos autônomos."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2018.00015/pdf"
  - resource: "https://doi.org/10.3389/frobt.2018.00015"
  - resource: ../referencias-md/SantoniDeSio-2018-meaningful-human-control.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Santoni de Sio e van den Hoven (2018), controle humano significativo

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2018.00015/pdf](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2018.00015/pdf) · **DOI:** [https://doi.org/10.3389/frobt.2018.00015](https://doi.org/10.3389/frobt.2018.00015)
>
> **Texto extraído:** [`referencias-md/SantoniDeSio-2018-meaningful-human-control.md`](../referencias-md/SantoniDeSio-2018-meaningful-human-control.md) (marker-fast; 14 páginas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/SantoniDeSio-2018-meaningful-human-control.pdf`, SHA-256 `74561ba48ca5…`
>
> **Palavras-chave** declaradas pelo artigo: meaningful human control; autonomous weapon systems; responsibility gap; ethics of robotics; responsible innovation in robotics; value-sensitive design in robotics; AI ethics; ethics of autonomous systems
<!-- estudo:fim -->

Teoria filosófica do "controle humano significativo" (condições de *tracking* e *tracing*), nascida do debate sobre armas autônomas e estendida a veículos autônomos. A proposta a usa para fundamentar a decisão humana por pessoa nomeada e a responsabilidade rastreável.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Meaningful Human Control over Autonomous Systems: A Philosophical Account*. Filippo Santoni de Sio, Jeroen van den Hoven (TU Delft). *Frontiers in Robotics and AI* 5:15, 28/02/2018 | `[V]` PDF p. 1; Crossref |
| Link (DOI, arXiv ou página oficial) | [DOI 10.3389/frobt.2018.00015](https://doi.org/10.3389/frobt.2018.00015) | `[V]` Crossref, 2026-11-13 |
| PDF local | `../referencias-pdf/SantoniDeSio-2018-meaningful-human-control.pdf` (sha256 no INDEX): PDF do periódico, 14 páginas; a página do PDF coincide com a impressa nas pp. 1-12 | `[V]` |
| Estado da evidência | Artigo revisado por pares (revisores Giovanni Sartor e Thomas Burri, p. 1; recebido em 24/10/2017, aceito em 01/02/2018). Teoria filosófica, sem dados | `[V]` |

## 2. O que foi avaliado

- **Tipo:** análise conceitual. Parte do princípio político de controle humano significativo sobre armas autônomas, constata que falta uma teoria detalhada do que isso significa e propõe uma, baseada no controle por orientação (*guidance control*) de Fischer e Ravizza (resumo, pp. 1-3). Formula o resultado como **requisitos de projeto** (Responsible Innovation e Design for Values; p. 3). `[V]`
- **Duas condições necessárias** (resumo, p. 1):
  - *tracking* (rastreio): o sistema deve responder às razões morais relevantes dos humanos que o projetam e implantam e aos fatos relevantes do ambiente (pp. 6-7);
  - *tracing* (atribuição): o resultado deve ser atribuível a pelo menos um humano da cadeia de projeto e operação que entenda ou possa entender as capacidades do sistema e os efeitos de seu uso, e saiba que outros podem reagir moralmente a ele (pp. 8-9). `[V]`
- **Aplicação:** armas autônomas (pp. 9-11) e, em esboço, direção automatizada (pp. 11-12).

## 3. Os números e o que cada um mede

O artigo não tem números empíricos. Contagens estruturais:

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 2 | Condições necessárias do controle humano significativo (*tracking*, *tracing*) | Argumento filosófico | resumo, p. 1; pp. 6-9 |
| 3 | Ideias que o conceito pretende capturar: estar "no loop" não basta; ter contribuição causal intencional também não basta; formas de responsabilidade jurídica exigem controle mais estrito | Argumento | p. 4 |
| 2 | Diretrizes de projeto: sensibilidade do sistema às razões relevantes (e projeto do ambiente) e projeto das práticas sociais e institucionais | Esboço fora do campo militar | pp. 11-12 |

O limiar de quanta confiabilidade conta como *tracking* fica indefinido: o texto diz só que, na prática, é preciso fixar um limiar razoável por finalidade (p. 7). `[V]`

## 4. O que é comparado

Compara posições do debate (por exemplo, a de Roorda, para quem um bom procedimento de alvo basta, e a de Asaro e outros, para quem uma decisão humana por ataque é necessária; pp. 4 e 10). O texto concorda parcialmente com Roorda: controle não exige proximidade no tempo e no espaço, mas exige condições de *tracing* que os procedimentos oficiais não garantem sozinhos (p. 10). Nada é medido. `[V]`

## 5. Limites declarados pelos autores

- Controle humano significativo é **necessário, mas não suficiente** para um sistema ser moralmente bom: um sistema pode estar sob controle e perseguir fins errados (nota 13, p. 8; p. 11). `[V]`
- Não protege contra controladores humanos mal-intencionados (nota 10, p. 7). `[V]`
- A extensão a sistemas civis é apenas um primeiro esboço, com trabalho futuro (p. 11); o ponto de partida é militar (p. 1). `[V]`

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
