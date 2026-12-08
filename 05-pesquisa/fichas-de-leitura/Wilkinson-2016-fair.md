---
titulo: "Ficha de leitura: Wilkinson et al. (2016), princípios FAIR"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Wilkinson et al. (2016), princípios FAIR"
description: "Artigo curto (tipo Comment, 9 páginas) que enuncia os princípios FAIR de localizável, acessível, interoperável e reutilizável para dados e metadados, com ênfase em máquinas, e dá exemplos de…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://www.nature.com/articles/sdata201618.pdf"
  - resource: ../referencias-md/Wilkinson-2016-fair.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Wilkinson et al. (2016), princípios FAIR

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://www.nature.com/articles/sdata201618.pdf](https://www.nature.com/articles/sdata201618.pdf) · **Página do artigo:** [https://doi.org/10.1038/sdata.2016.18](https://doi.org/10.1038/sdata.2016.18)
>
> **Texto extraído:** [`referencias-md/Wilkinson-2016-fair.md`](../referencias-md/Wilkinson-2016-fair.md) (marker-fast; 9 páginas, 1 tabela) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Wilkinson-2016-fair.pdf`, SHA-256 `cdddd9f4808f…`
<!-- estudo:fim -->

Artigo curto (tipo *Comment*, 9 páginas) que enuncia os princípios FAIR de localizável, acessível, interoperável e reutilizável para dados e metadados, com ênfase em máquinas, e dá exemplos de implementação em repositórios; está na proposta como referência de **publicação**, de **proveniência detalhada** e do sentido de *stewardship* como cuidado de longo prazo, e não como definição de governança nem como medida de qualidade dos valores.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | Mark D. Wilkinson, Michel Dumontier, Barend Mons e outros (53 autores, segundo a Crossref). *The FAIR Guiding Principles for scientific data management and stewardship*. *Scientific Data* 3, artigo 160018, 2016; recebido em 10/12/2015, aceito em 12/02/2016, publicado em 15/03/2016 | `[V]` PDF p. 1; Crossref |
| Link (DOI, arXiv ou página oficial) | [DOI 10.1038/sdata.2016.18](https://doi.org/10.1038/sdata.2016.18) | `[V]` Crossref |
| PDF local | `../referencias-pdf/Wilkinson-2016-fair.pdf` (sha256 no INDEX); 9 páginas; o cabeçalho da p. 1 traz a marca *Amended: Addendum*, e o **texto do adendo não está no arquivo** `[NV]` | `[V]` PDF p. 1 |
| Estado da evidência | artigo do tipo *Comment* em periódico de acesso aberto (CC BY 4.0); o texto se declara a primeira publicação formal dos princípios (PDF p. 1); o PDF não detalha o processo de revisão `[NV]` | `[V]` PDF p. 1; Crossref |

## 2. O que foi avaliado

**Nada foi avaliado.** O artigo propõe princípios, não mede a adesão a eles. O que contém:

- **Motivação (PDF pp. 1-3):** a gestão de dados boa não é um fim, mas o canal para descoberta, integração e reúso depois da publicação; financiadores já exigem planos de gestão e *stewardship*, e o que seria boa gestão está em grande parte indefinido. **Stewardship** inclui, além de coleta, anotação e arquivamento, o **cuidado de longo prazo** de ativos digitais valiosos, para que sejam descobertos e reutilizados (PDF p. 1). Os princípios valem para dados e também para **algoritmos, ferramentas e fluxos de trabalho** que geraram os dados (PDF p. 1) `[V]`.
- **Origem (PDF p. 3):** oficina em Leiden em 2014 (*Jointly Designing a Data Fairport*) e um grupo de trabalho do FORCE11 que refinou os princípios `[V]`.
- **Máquinas como interessadas (PDF pp. 3-4):** *machine-actionable* é um contínuo em que o objeto digital dá a um agente autônomo informação para identificar o tipo do objeto, avaliar se é útil, avaliar se é utilizável (licença, consentimento) e agir; os agentes devem manter registro de **proveniência** para citar corretamente os dados `[V]`.
- **Os princípios (Quadro 2, PDF p. 4):** quatro grupos, com 15 itens (contagem nossa, `[I]`): F1 a F4, A1 (A1.1 e A1.2) e A2, I1 a I3, R1 (R1.1 a R1.3).
- **Exemplos de implementação (PDF pp. 5-6):** Dataverse, FAIRDOM, ISA, Open PHACTS, wwPDB e UniProt, descritos em prosa, com a letra FAIR que cada característica atende; Quadro 3 lista iniciativas (bioCADDIE, CEDAR) `[V]`.

## 3. Os números e o que cada um mede

O artigo não tem medidas de desempenho; os números são contagens descritivas.

| Número | O que mede (definição) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 4 princípios e 15 itens | grupos F, A, I, R e seus itens numerados | princípios | PDF p. 4, Quadro 2 (contagem de itens `[I]`) |
| mais de 60 mil conjuntos | tamanho do Harvard Dataverse, o maior repositório Dataverse | exemplo | PDF p. 5 |
| mais de 150 bancos | bancos de dados com que cada registro do UniProt se liga | exemplo | PDF p. 6 |
| mais de 600 padrões de conteúdo | padrões em ciências da vida, motivo para um registro de padrões (BioSharing) | exemplo | PDF p. 5 |
| 2014 | ano da oficina em Leiden | origem | PDF p. 3 |

## 4. O que é comparado

- **FAIR × iniciativas pares:** os princípios são de alto nível e independentes de domínio, em contraste com publicações focadas em melhorias específicas por domínio (PDF p. 4); distinguem-se de iniciativas centradas no estudioso humano ao enfatizar a **máquina** (PDF p. 1).
- **FAIR × Declaração Conjunta de Princípios de Citação de Dados (JDDCP) e *Data Seal of Approval* (DSA) (PDF pp. 6-7):** o DSA foca nas responsabilidades e na conduta de produtores e repositórios; o FAIR foca no próprio dado `[V]`.
- **Dado × metadado:** a distinção permite alto grau de adesão (*FAIRness*) mesmo sem publicar o dado, no caso de dado sensível (PDF p. 4).
- **Máquina-acionável por parser específico × por tecnologias gerais e abertas** (PDF p. 4): os autores consideram insustentável criar analisadores para cada tipo de dado.

## 5. Limites declarados pelos autores

- Os princípios **precedem as escolhas de implementação**; não sugerem tecnologia, padrão ou solução, e **não são, eles mesmos, um padrão ou especificação** (PDF p. 5) `[V]`.
- Os elementos são relacionados, mas independentes e separáveis; podem ser adotados em qualquer combinação e **de forma incremental**, e o limiar de entrada foi mantido baixo de propósito (PDF p. 4) `[V]`.
- O estado ótimo, em que máquinas operam de forma plenamente autônoma e correta sobre um objeto novo, **raramente será atingido**; os princípios dão passos ao longo de um caminho até esse estado (PDF p. 3) `[V]`.
- Pendências: vocabulários comunitários sem os atributos necessários (estender ou criar vocabulário novo seguindo FAIR) e identificação explícita do padrão escolhido (PDF p. 5); guias detalhados de implementação estão num documento vivo em construção (PDF p. 4) `[V]`.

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
