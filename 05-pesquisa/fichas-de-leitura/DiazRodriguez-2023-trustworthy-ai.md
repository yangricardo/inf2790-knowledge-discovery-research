---
titulo: Ficha de leitura: Díaz-Rodríguez et al. (2023), IA confiável e sistemas de IA responsáveis
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Díaz-Rodríguez et al. (2023), IA confiável e sistemas de IA responsáveis"
description: "Visão geral de IA confiável (três pilares, sete requisitos) que propõe a noção de \"sistema de IA responsável\": aquele em que auditabilidade e accountability estão asseguradas."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2305.02231"
  - resource: "https://doi.org/10.1016/j.inffus.2023.101896"
  - resource: ../referencias-md/DiazRodriguez-2023-trustworthy-ai.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Díaz-Rodríguez et al. (2023), IA confiável e sistemas de IA responsáveis

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2305.02231](https://arxiv.org/pdf/2305.02231) · **DOI:** [https://doi.org/10.1016/j.inffus.2023.101896](https://doi.org/10.1016/j.inffus.2023.101896) · **Página do artigo:** [https://arxiv.org/abs/2305.02231](https://arxiv.org/abs/2305.02231)
>
> **Texto extraído:** [`referencias-md/DiazRodriguez-2023-trustworthy-ai.md`](../referencias-md/DiazRodriguez-2023-trustworthy-ai.md) (marker-fast; 30 páginas, 8 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/DiazRodriguez-2023-trustworthy-ai.pdf`, SHA-256 `4d1c8e2f845a…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.CY
<!-- estudo:fim -->

Visão geral de IA confiável (três pilares, sete requisitos) que propõe a noção de "sistema de IA responsável": aquele em que auditabilidade e *accountability* estão asseguradas. A proposta usa essa distinção entre confiável e responsável.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Connecting the dots in trustworthy Artificial Intelligence: From AI principles, ethics, and key requirements to responsible AI systems and regulation*. Natalia Díaz-Rodríguez, Javier Del Ser, Mark Coeckelbergh, Marcos López de Prado, Enrique Herrera-Viedma, Francisco Herrera. *Information Fusion* 99:101896, nov. 2023 | `[V]` PDF p. 1; Crossref |
| Link (DOI, arXiv ou página oficial) | [DOI 10.1016/j.inffus.2023.101896](https://doi.org/10.1016/j.inffus.2023.101896); [arXiv 2305.02231](https://arxiv.org/abs/2305.02231) | `[V]` Crossref e API do arXiv, 2026-11-13 |
| PDF local | `../referencias-pdf/DiazRodriguez-2023-trustworthy-ai.pdf` (sha256 no INDEX): arXiv v2 de 12/06/2023, "Preprint submitted to Elsevier", 30 páginas, numeradas "Page n of 30" | `[V]` |
| Estado da evidência | Artigo de periódico revisado por pares; cópia local é preprint. Proposta conceitual dos autores, sem validação empírica | `[V]` |

## 2. O que foi avaliado

- **Tipo:** panorama e posição. Quatro eixos: princípios éticos, uma visão filosófica, regulação baseada em risco (Lei de IA da UE) e os requisitos de IA confiável (p. 2, Fig. 1). `[V]`
- **Requisitos:** sete (agência e supervisão humanas; robustez e segurança; privacidade e governança de dados; transparência; diversidade, não discriminação e justiça; bem-estar social e ambiental; *accountability*), cada um analisado como "o que é, por que importa, como implementar" (resumo, p. 1). `[V]`
- **Parte que interessa à proposta:** Seção 6.1, "sistemas de IA responsáveis" (pp. 18-19), apoiada na 5.8 (*accountability*, auditabilidade, reparação; pp. 17-18), nas obrigações da Lei de IA para alto risco (p. 19) e em pontos de 5.3.3, 5.4.2 e 5.5.1 (reprodutibilidade, governança de dados, rastreabilidade; pp. 11-13). `[V]`
- **Sem experimento:** o texto é uma revisão com proposta; escrito em abril de 2023, com a Lei de IA ainda em projeto (p. 21).

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 3 pilares, 7 requisitos, 4 eixos | Estrutura conceitual do artigo (legal, ético, robusto; sete requisitos; quatro eixos de análise) | Proposta dos autores, com base nas diretrizes da Comissão Europeia | resumo, p. 1; Fig. 1, p. 2 |
| 7 | Obrigações da Lei de IA para sistemas de alto risco (gestão de risco, qualidade dos dados, registros, documentação, informação ao usuário, supervisão humana, robustez) | Texto da proposta da Lei em 2023 | p. 19 |
| 5 | Princípios de "IA responsável por projeto" da Telefónica, citados de Benjamins *et al.* | Exemplo da indústria | p. 4 (§2.2) |

O artigo não traz métrica de desempenho nem comparação empírica.

## 4. O que é comparado

Compara-se conceitualmente **IA confiável** e **IA responsável**: a segunda enfatiza uso ético, auditabilidade, *accountability* e responsabilização; a primeira é um guarda-chuva mais amplo que inclui outros requisitos, como robustez e sustentabilidade (p. 18). `[V]` Definição dos autores: um sistema de IA responsável exige garantir auditabilidade e *accountability* no projeto, desenvolvimento e uso, segundo as especificações e a regulação aplicável ao domínio (pp. 18-19); a auditabilidade verifica conformidade, e a *accountability* estabelece a responsabilização pelas decisões após a auditoria (p. 19). `[V]`

## 5. Limites declarados pelos autores

- O texto se descreve como cobertura não exaustiva, de caráter técnico (p. 2). `[V]`
- Aponta que converter confiança em aceitabilidade de risco turva a distinção entre julgamento de especialistas e confiabilidade (pp. 25-26) e que a Lei de IA ainda mudava (p. 21). `[V]`
- Não há seção de limitações e nenhuma operacionalização da definição de IA responsável `[V]` (ausência).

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
