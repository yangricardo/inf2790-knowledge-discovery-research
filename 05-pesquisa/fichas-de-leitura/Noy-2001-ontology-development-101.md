---
titulo: "Ficha de leitura: Noy e McGuinness (2001), Ontology Development 101"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Noy e McGuinness (2001), Ontology Development 101"
description: "Tutorial de 25 páginas (relatório técnico de Stanford) que propõe um processo iterativo de sete passos para construir uma primeira ontologia, com o exemplo de vinhos e comida no Protégé-2000;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://protege.stanford.edu/publications/ontology_development/ontology101.pdf"
  - resource: ../referencias-md/Noy-2001-ontology-development-101.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Noy e McGuinness (2001), Ontology Development 101

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://protege.stanford.edu/publications/ontology_development/ontology101.pdf](https://protege.stanford.edu/publications/ontology_development/ontology101.pdf)
>
> **Texto extraído:** [`referencias-md/Noy-2001-ontology-development-101.md`](../referencias-md/Noy-2001-ontology-development-101.md) (marker-fast; 25 páginas, 8 tabelas, 11 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Noy-2001-ontology-development-101.pdf`, SHA-256 `f7b4ecf125ca…`
<!-- estudo:fim -->

Tutorial de 25 páginas (relatório técnico de Stanford) que propõe um processo iterativo de sete passos para construir uma primeira ontologia, com o exemplo de vinhos e comida no Protégé-2000; é a referência clássica, citada por Alharbi et al. e por Hogan et al., para o passo de definir escopo por questões de competência e para o vocabulário classes, propriedades e facetas.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | Natalya F. Noy e Deborah L. McGuinness (Stanford University). *Ontology Development 101: A Guide to Creating Your First Ontology*. Stanford Knowledge Systems Laboratory, relatório técnico KSL-01-05, 2001 | `[V]` PDF p. 1; relatório citado em Alharbi et al., PDF p. 18 |
| Link (DOI, arXiv ou página oficial) | [PDF no site do Protégé](https://protege.stanford.edu/publications/ontology_development/ontology101.pdf). Sem DOI | `[V]` INDEX |
| PDF local | `../referencias-pdf/Noy-2001-ontology-development-101.pdf` (sha256 no INDEX) | `[V]` |
| Estado da evidência | literatura cinzenta (relatório técnico/tutorial); licença não consultada `[NV]` | `[V]` PDF p. 1 |

## 2. O que foi avaliado

**Nada foi avaliado empiricamente.** O guia é um tutorial: usa uma ontologia de vinhos e comida, adaptada de uma base de conhecimento do sistema CLASSIC, para ilustrar decisões de modelagem no Protégé-2000 (PDF pp. 2, 4-12) `[V]`. As próprias autoras dizem que não existe uma metodologia única e correta de projeto de ontologias e que não tentaram definir uma; as ideias são as que acharam úteis na própria experiência (PDF p. 3) `[V]`.

O que o guia descreve:

- **Regras fundamentais (PDF p. 4):** (1) não há um único modo correto de modelar um domínio; a melhor solução depende da aplicação e das extensões previstas; (2) o desenvolvimento é necessariamente iterativo; (3) os conceitos devem ficar próximos dos objetos e relações do domínio (substantivos e verbos) `[V]`.
- **Os sete passos (PDF pp. 5-12):** 1) determinar domínio e escopo; 2) considerar o reúso de ontologias existentes; 3) enumerar os termos importantes; 4) definir as classes e a hierarquia; 5) definir as propriedades das classes (*slots*); 6) definir as facetas dos *slots* (cardinalidade, tipo de valor, domínio e alcance); 7) criar instâncias `[V]`.
- **Passo 1 e questões de competência (PDF p. 5):** responder quatro perguntas (qual o domínio; para que se usará; que tipos de pergunta a informação deve responder; quem usará e quem manterá). Uma forma de determinar o escopo é esboçar uma lista de questões que uma base de conhecimento baseada na ontologia deve poder responder, as *competency questions* (de Gruninger e Fox, 1995). Servem como *litmus test* mais adiante (a ontologia tem informação suficiente? pede nível de detalhe ou área específica?); são um esboço, não precisam ser exaustivas. O guia dá sete CQs de exemplo no domínio de vinhos `[V]`.
- **Uso posterior das CQs:** o Passo 5 lembra que só as classes não bastam para responder às CQs do Passo 1 (PDF p. 8), e o guia usa as CQs para decidir o que é instância: os conceitos mais específicos que constituem respostas às CQs são bons candidatos a indivíduos (PDF p. 18) `[V]`.
- **Reúso (PDF pp. 5-6):** quase sempre vale ver o que outros fizeram; o reúso pode ser requisito quando o sistema interage com outras aplicações que já adotaram ontologias ou vocabulários controlados; o formalismo pouco importa porque a tradução costuma ser simples; bibliotecas de ontologias reutilizáveis existem. O exemplo, porém, assume que não há ontologia relevante e começa do zero `[V]`.
- **Orientações de modelagem (PDF pp. 12-19):** hierarquia como relação *é-um*, transitividade, sinônimos não são classes distintas, evitar ciclos, irmãos no mesmo nível de generalidade, de dois a uma dúzia de subclasses diretas por classe como regra prática, decisão classe × instância (PDF pp. 12-18); mais detalhes de propriedades (PDF p. 20) e convenções de nomes (PDF pp. 21-23) `[V]`.
- **Avaliação (PDF pp. 4, 23):** depois de uma versão inicial, a ontologia é avaliada e depurada **usando-a em aplicações ou métodos de solução de problemas, ou discutindo-a com especialistas**; o projeto iterativo continua por todo o ciclo de vida. A seção 7 menciona o Chimaera, que verifica a correção lógica e diagnostica erros comuns de projeto. A conclusão afirma que a qualidade só se avalia usando a ontologia nas aplicações para as quais foi feita `[V]`.
- **Ontologia e base de conhecimento (PDF p. 3):** uma ontologia somada a um conjunto de instâncias de suas classes constitui uma **base de conhecimento**; a fronteira é tênue `[V]`.

## 3. Os números e o que cada um mede

O guia não tem resultados numéricos. As únicas contagens são as do próprio método e uma regra prática.

| Número | O que mede (definição) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 7 passos | passos do processo proposto | guia | PDF pp. 5-12 |
| 3 regras fundamentais | regras de projeto citadas ao longo do guia | guia | PDF p. 4 |
| 4 perguntas de escopo | domínio, uso, tipos de pergunta, quem usa e mantém | Passo 1 | PDF p. 5 |
| 7 CQs de exemplo | questões que a base de vinhos deveria responder | exemplo | PDF p. 5 |
| entre 2 e uma dúzia | quantidade usual de subclasses diretas em ontologias bem estruturadas; menos de 2 ou mais de 12 sugere problema ou categorias intermediárias | regra prática das autoras, sem evidência apresentada | PDF p. 14 |
| 3 abordagens de hierarquia | descendente, ascendente e combinada (nenhuma é intrinsecamente melhor; a combinada costuma ser a mais fácil) | Passo 4 | PDF pp. 6-7 |

## 4. O que é comparado

Nada é comparado empiricamente. Há duas comparações conceituais:

- **Três modos de montar a hierarquia** (descendente, ascendente e combinado); a escolha depende da visão pessoal do domínio (PDF pp. 6-7) `[V]`.
- **Projeto de ontologia × projeto de classes em programação orientada a objetos:** a programação gira em torno de métodos e decisões operacionais; o projetista de ontologia decide por propriedades estruturais (PDF p. 2) `[V]`.

## 5. Limites declarados pelos autores

- Não há metodologia única e correta; o guia é um ponto de partida, não cobre todas as questões, e indica outros métodos nas referências (PDF pp. 2-3, 23) `[V]`.
- Foi escrito para sistemas declarativos baseados em *frames* (PDF p. 23) `[V]`.
- Não existe ontologia única e correta para um domínio; duas pessoas projetariam ontologias diferentes (PDF p. 23) `[V]`.
- A afirmação central sobre avaliação: a prova está no uso. Em palavras das autoras, "the proof is in the pudding" (PDF p. 23) `[V]`.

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
