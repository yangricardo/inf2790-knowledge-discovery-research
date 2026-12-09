---
titulo: "Ficha de leitura: Lu et al. (2024), Responsible AI Pattern Catalogue (revisão multivocal)"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Lu et al. (2024), Responsible AI Pattern Catalogue (revisão multivocal)"
description: "Catálogo de padrões de IA responsável (governança, processo e produto) extraído de uma revisão multivocal da literatura acadêmica e cinzenta;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2209.04963"
  - resource: "https://doi.org/10.1145/3626234"
  - resource: ../referencias-md/Lu-2024-rai-pattern-catalogue.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Lu et al. (2024), Responsible AI Pattern Catalogue (revisão multivocal)

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2209.04963](https://arxiv.org/pdf/2209.04963) · **DOI:** [https://doi.org/10.1145/3626234](https://doi.org/10.1145/3626234) · **Página do artigo:** [https://arxiv.org/abs/2209.04963](https://arxiv.org/abs/2209.04963)
>
> **Texto extraído:** [`referencias-md/Lu-2024-rai-pattern-catalogue.md`](../referencias-md/Lu-2024-rai-pattern-catalogue.md) (marker-fast; 32 páginas, 8 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Lu-2024-rai-pattern-catalogue.pdf`, SHA-256 `22d11ed3ce5e…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.AI
<!-- estudo:fim -->

Catálogo de padrões de IA responsável (governança, processo e produto) extraído de uma revisão multivocal da literatura acadêmica e cinzenta; está na proposta como fonte de padrões de projeto (modo de IA, registro de decisões, coversionamento) e, no slide de engenharia de software para IA responsável, como o trabalho que cobre o ciclo inteiro mas sem validação industrial e sem padrões específicos de LLM ou RAG. A cópia local é o **preprint v4 (2023)**; não confundir com o roteiro de 2022 ([ficha própria](Lu-2022-roadmap-se-responsible-ai.md)).

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Responsible AI Pattern Catalogue: A Collection of Best Practices for AI Governance and Engineering*. Qinghua Lu, Liming Zhu, Xiwei Xu, Jon Whittle, Didar Zowghi e Aurelie Jacquet (Data61, CSIRO). *ACM Computing Surveys* 56(7), pp. 1-35, 2024. A cópia local traz `arXiv:2209.04963v4`, 28/09/2023, e a data de 29/09/2023 no cabeçalho | `[V]` PDF p. 1; Crossref (10.1145/3626234, publicado em 09/04/2024) |
| Link (DOI, arXiv ou página oficial) | [DOI 10.1145/3626234](https://doi.org/10.1145/3626234); [arXiv 2209.04963](https://arxiv.org/abs/2209.04963). O catálogo completo está numa página da CSIRO citada no PDF (p. 2, nota 4); não acessei | `[V]` Crossref e arXiv (título e data da v4 conferidos em 2026-11-13); página CSIRO `[NV]` |
| PDF local | [PDF original](https://arxiv.org/pdf/2209.04963) (cópia local, fora do git: `05-pesquisa/referencias-pdf/Lu-2024-rai-pattern-catalogue.pdf`) (32 páginas; sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | Versão publicada: revisada por pares (periódico). Cópia lida: **preprint v4**. Se a versão do periódico difere da v4 (número de padrões, seções, conclusão), não verifiquei | `[V]` para a v4; diferença com a versão publicada `[NV]` |

## 2. O que foi avaliado

Não há experimento nem estudo de caso. O trabalho é uma **revisão multivocal** (academia mais literatura cinzenta) para responder a uma só pergunta, sobre quais soluções de IA responsável podem ser identificadas (p. 2) `[V]`. Segue o guia de Kitchenham para a parte acadêmica e o de Garousi e colegas para a cinzenta (p. 3) `[V]`.

- **Fontes:** ACM Digital Library, IEEE Xplore, ScienceDirect, SpringerLink e Google Scholar para a academia; Google para a literatura cinzenta; busca até 31/07/2022 (p. 4) `[V]`. Os termos de busca combinam "AI", "responsible" (e sinônimos derivados dos oito princípios éticos australianos) e "solution" (Tabela 1, p. 4) `[V]`.
- **Critérios:** entram artigos ou materiais que apresentam solução de governança, processo ou projeto, ou ferramenta; saem os que só discutem princípios de alto nível, só técnicas de algoritmo, textos fora do inglês, versões de conferência com extensão em periódico e teses, tutoriais, editoriais e livros (p. 4) `[V]`.
- **Seleção:** um pesquisador fez a triagem de título, resumo e texto completo; outro avaliou uma amostra aleatória dos selecionados para checar a consistência (p. 26) `[V]`.
- **Síntese:** cada padrão é descrito em contexto, problema, solução, benefícios, desvantagens, padrões relacionados e usos conhecidos; os usos conhecidos vêm da extração e de busca manual adicional (p. 4) `[V]`. Os padrões são agrupados em três categorias: governança, processo e produto (p. 4 e Fig. 1, p. 2) `[V]`.
- **Sem métrica, sem modelos, sem execuções.** Não há medida de eficácia do catálogo.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 4470 e 2595 | Itens **acadêmicos** (4470) e **cinzentos** (2595) recuperados pela busca por palavras-chave | Antes de qualquer triagem. O texto extraído do PDF troca os dois números; li a Fig. 2 na imagem | Fig. 2, p. 3 `[V]` |
| 308 e 95 | Itens acadêmicos e cinzentos que passaram na triagem por título e resumo | Candidatos à leitura estendida | Fig. 2, p. 3 `[V]` |
| 205 e 69 | Itens acadêmicos e cinzentos **finalmente selecionados** (após leitura estendida, avaliação de qualidade e *snowballing*) | Base do catálogo | p. 4 (texto) e Fig. 2, p. 3 `[V]` |
| 13 ferramentas contadas como 1 item | Na literatura cinzenta, as 13 soluções da Microsoft entram como **um** item, de modo que os 69 não são 69 documentos distintos | Regra de contagem | p. 4 `[V]` |
| 3 grupos | Governança (indústria, organização e equipe), processo (requisitos, projeto, implementação, teste e operação) e produto (cadeia de suprimentos, sistema e infraestrutura de operação) | Estrutura do catálogo | Fig. 1, p. 2; Fig. 4, p. 6; Fig. 5, p. 14; Fig. 6, p. 19 `[V]` |
| 25 e 21 cartas | Tamanho de dois kits de terceiros citados na seção de requisitos: o guia de elicitação de requisitos éticos (25 cartas) e o ECCOLA (21 cartas em 8 temas) | Exemplos de ferramenta, não resultado do artigo | p. 15 `[V]` |

O artigo **não declara o total de padrões** nem mede qualquer desempenho `[V]` (a contagem de seções está em 8, como `[I]`).

## 4. O que é comparado

Nada é comparado empiricamente: não há condição, linha de base nem *ablation*. O catálogo apresenta, por padrão, benefícios e desvantagens em texto (por exemplo, as cartas de histórias de usuário éticas dão rastreabilidade, mas são difíceis de escalar em projetos grandes, pp. 14-15) `[V]`. O que "não muda" (o domínio de aplicação) não se aplica: os exemplos citados são de veículos autônomos, visão computacional e ferramentas de nuvem, não de perguntas e respostas sobre dados `[I]`, pela leitura dos exemplos nas pp. 16-25.

## 5. Limites declarados pelos autores

- Validade externa: "IA responsável" tem definição frouxa e muitos termos intercambiáveis; mitigado incluindo todos os sinônimos e os oito princípios na busca (p. 26) `[V]`.
- Validade interna: busca com palavras-chave definidas, *snowballing* e dupla checagem por amostra da triagem (p. 26) `[V]`.
- **Validação futura:** a conclusão diz que estão construindo um banco de perguntas e uma ferramenta de avaliação de risco que usarão o catálogo como fonte de conhecimento, e que **planejam validar utilidade, usabilidade e eficácia do catálogo em projetos industriais** (p. 26) `[V]`. Ou seja, a validação ainda não foi feita no texto lido.
- As iniciativas existentes de orientação (guias, perguntas, listas de conferência, modelos de documentação) são descritas pelos autores como conjuntos ad hoc de lembretes (p. 2) `[V]`; o catálogo se propõe a ser mais estruturado, sem comparar as duas coisas.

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
