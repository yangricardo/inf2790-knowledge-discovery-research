---
titulo: Ficha de leitura: Alfrink, Keller, Kortuem e Doorn (2023), IA contestável por projeto
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Alfrink, Keller, Kortuem e Doorn (2023), IA contestável por projeto"
description: "Revisão sistemática de 19 trabalhos que resulta num quadro de projeto com cinco características e seis práticas para IA contestável."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://link.springer.com/content/pdf/10.1007/s11023-022-09611-z.pdf"
  - resource: "https://doi.org/10.1007/s11023-022-09611-z"
  - resource: ../referencias-md/Alfrink-2023-contestable-ai.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Alfrink, Keller, Kortuem e Doorn (2023), IA contestável por projeto

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://link.springer.com/content/pdf/10.1007/s11023-022-09611-z.pdf](https://link.springer.com/content/pdf/10.1007/s11023-022-09611-z.pdf) · **DOI:** [https://doi.org/10.1007/s11023-022-09611-z](https://doi.org/10.1007/s11023-022-09611-z)
>
> **Texto extraído:** [`referencias-md/Alfrink-2023-contestable-ai.md`](../referencias-md/Alfrink-2023-contestable-ai.md) (marker-fast; 27 páginas, 7 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Alfrink-2023-contestable-ai.pdf`, SHA-256 `2d9f5424f022…`
>
> **Palavras-chave** declaradas pelo artigo: Artificial intelligence; Automated decision-making; Contestability; Design; Human–computer interaction; Machine learning; Sociotechnical systems
<!-- estudo:fim -->

Revisão sistemática de 19 trabalhos que resulta num quadro de projeto com cinco características e seis práticas para IA contestável. A proposta o usa como base do botão de resposta incorreta e da exigência de registro reproduzível.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Contestable AI by Design: Towards a Framework*. Kars Alfrink, Ianus Keller, Gerd Kortuem, Neelke Doorn (TU Delft). *Minds and Machines* 33(4):613-639, 2023 (online em 13/08/2022) | `[V]` PDF p. 1; Crossref |
| Link (DOI, arXiv ou página oficial) | [DOI 10.1007/s11023-022-09611-z](https://doi.org/10.1007/s11023-022-09611-z) | `[V]` Crossref, 2026-11-13 |
| PDF local | `../referencias-pdf/Alfrink-2023-contestable-ai.pdf` (sha256 no INDEX): versão do periódico, 27 páginas. **Paginação:** PDF p. N = impressa N + 612; abaixo cito a página do PDF e, entre parênteses, a impressa (o documento 09 usa a impressa) | `[V]` |
| Estado da evidência | Artigo revisado por pares (acesso aberto, CC BY 4.0 segundo o Crossref). Quadro derivado de literatura, sem validação empírica | `[V]` |

## 2. O que foi avaliado

- **Tarefa:** extrair da literatura propriedades sociotécnicas acionáveis que contribuem para a contestabilidade de IA e sintetizá-las num quadro de projeto (resumo, p. 1). Definição de trabalho: sistemas contestáveis estão abertos e responsivos à intervenção humana durante todo o ciclo de vida, inclusive no projeto e desenvolvimento (PDF p. 2, impr. 614). `[V]`
- **Coleta:** busca no Scopus por artigos e trabalhos de conferência de 2016 a 2021 com termos de contestação, IA e projeto (Tab. 1, p. 6; busca, p. 7), mais *snowballing* para trás e para frente (p. 7). Fluxo (Fig. 1, p. 8): 1.600 registros do Scopus; 1.128 por *snowballing*; 21 duplicatas removidas; 2.707 triados; 2.581 excluídos; 126 textos completos avaliados; 107 excluídos; **19 incluídos**. `[V]`
- **Análise:** análise temática reflexiva (Braun e Clarke) no Atlas.ti e mapeamento visual (p. 7). O texto não relata mais de um codificador nem medida de concordância. `[V]`
- **Resultado:** cinco características do sistema (salvaguardas embutidas contra comportamento danoso; controle interativo sobre decisões automatizadas; explicações do comportamento do sistema; pedidos de revisão e intervenção humana; ferramentas de escrutínio por sujeitos ou terceiros) e seis práticas de desenvolvimento (salvaguardas *ex ante*; abordagens agonísticas ao desenvolvimento de ML; garantia de qualidade durante o desenvolvimento; garantia de qualidade após a implantação; estratégias de mitigação de risco; supervisão por terceiros) (pp. 9-16; sínteses nas Figs. 2 e 3, pp. 17-18). `[V]`

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 1.600; 1.128; 21; 2.707 | Registros do Scopus; registros por *snowballing*; duplicatas; total triado | Busca 2016-2021 | Fig. 1, PDF p. 8 (impr. 620) |
| 2.581; 126; 107; 19 | Excluídos na triagem de título e resumo; textos completos avaliados; excluídos na leitura completa; incluídos na revisão | Critério: o texto discute propriedades sociotécnicas acionáveis que contribuem para contestabilidade | Fig. 1, PDF p. 8; critério, p. 7 |
| 5 características, 6 práticas | Elementos do quadro: o que o sistema deve ter e o que se deve fazer ao longo do ciclo de vida | Síntese qualitativa | resumo, p. 1; pp. 9-18 |
| 19 linhas | Fontes listadas na Tab. 2 (confere com o 19 da Fig. 1) | Apêndice | Tab. 2, PDF p. 21 (impr. 633) |

O artigo não apresenta métrica de desempenho nem de eficácia da contestabilidade. `[V]`

## 4. O que é comparado

Nada é comparado empiricamente. O quadro reorganiza o que 19 fontes dizem e liga cada característica aos atores (desenvolvedores, controladores humanos, sujeitos da decisão, terceiros; Fig. 2) e cada prática às etapas do ciclo de vida da auditoria do ICO (Fig. 3). `[V]` Os autores recomendam comparar o desempenho de procedimentos humanos e automatizados onde a decisão é totalmente automática (PDF pp. 11-12), mas o artigo não o faz.

## 5. Limites declarados pelos autores

- O quadro vem de uma pequena amostra de artigos acadêmicos, com possíveis lacunas de cobertura; muitos não se baseiam em intervenções validadas empiricamente; a maioria não é situada em contexto de uso; a validação não faz parte do artigo (PDF p. 19, impr. 631). `[V]`
- Usabilidade limitada: oferece diagramas, não instruções de uso (PDF p. 19). `[V]`
- Pressupõe decisão automatizada de impacto significativo sobre indivíduos ou grupos, em contexto genérico, com pouca urgência temporal; provavelmente não cobre contextos de altíssimo risco ou de decisão em tempo real, tratados no campo do controle humano significativo, que o texto cita junto com Santoni de Sio e van den Hoven (PDF p. 19). `[V]`
- Risco de que o procedimento adversarial sirva de cobertura para negligência dos projetistas; mitigação: obrigação de prestar contas das decisões que levaram à disputa (PDF p. 20, impr. 632). `[V]`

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
