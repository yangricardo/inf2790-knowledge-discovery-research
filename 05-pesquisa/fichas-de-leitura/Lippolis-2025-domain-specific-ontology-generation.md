---
titulo: "Ficha de leitura: Lippolis et al. (2025), Assessing the Capability of LLMs for Domain-Specific Ontology Generation"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Lippolis et al. (2025), Assessing the Capability of LLMs for Domain-Specific Ontology Generation"
description: "Estudo curto (10 páginas) que repete a geração de ontologia por CQ, agora com dois LLMs de raciocínio (o1-preview e DeepSeek) e seis domínios, para ver se o desempenho se mantém fora de um domínio…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2504.17402"
  - resource: ../referencias-md/Lippolis-2025-domain-specific-ontology-generation.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Lippolis et al. (2025), Assessing the Capability of LLMs for Domain-Specific Ontology Generation

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2504.17402](https://arxiv.org/pdf/2504.17402) · **Página do artigo:** [https://arxiv.org/abs/2504.17402](https://arxiv.org/abs/2504.17402)
>
> **Texto extraído:** [`referencias-md/Lippolis-2025-domain-specific-ontology-generation.md`](../referencias-md/Lippolis-2025-domain-specific-ontology-generation.md) (marker-fast; 10 páginas, 2 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Lippolis-2025-domain-specific-ontology-generation.pdf`, SHA-256 `8cef253a6735…`
>
> **Palavras-chave** declaradas pelo artigo: Ontology Engineering; Large Language Models; Ontology conceptualization; arXiv cs.AI
<!-- estudo:fim -->

Estudo curto (10 páginas) que repete a geração de ontologia por CQ, agora com dois LLMs de raciocínio (o1-preview e DeepSeek) e seis domínios, para ver se o desempenho se mantém fora de um domínio só. Está na proposta como o argumento de que a geração guiada por CQs (G2) não depende do domínio, e como segundo exemplo de protocolo de contagem de erros por CQ.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | Lippolis, Saeedizade, Keskisärkkä, Gangemi, Blomqvist, Nuzzolese. *Assessing the Capability of Large Language Models for Domain-Specific Ontology Generation*. arXiv v1, 24/04/2025. Registro do arXiv: *Joint Proc. ESWC 2025 Workshops and Tutorials*, CEUR-WS vol. 3977 | `[V]` PDF p. 1; API do arXiv |
| Link (DOI, arXiv ou página oficial) | [arXiv 2504.17402](https://arxiv.org/abs/2504.17402) (a Crossref não retornou DOI); material: [dersuchendee/Domain-OntoGen](https://github.com/dersuchendee/Domain-OntoGen) (nota 1, p. 2) | `[V]` |
| PDF local | `../referencias-pdf/Lippolis-2025-domain-specific-ontology-generation.pdf` (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | Artigo de workshop (revisão leve `[NV]`), preprint; resultados dos próprios autores; sem replicação independente conhecida | `[V]` / `[NV]` |

## 2. O que foi avaliado

**Ficha técnica.**

| Aspecto | Conteúdo | Evidência |
|---|---|---|
| Entrada | Uma CQ e a história de usuário correspondente, **uma CQ por chamada** (geração independente). Prompt de poucos exemplos (*few-shot*): instrução, um exemplo em Turtle e o campo de entrada | `[V]` p. 4-5 |
| Saída | Arquivo Turtle com a ontologia (módulo) para a CQ | `[V]` p. 5 |
| LLM | o1-preview, via API do Microsoft Azure, e DeepSeek, via API oficial da DeepSeek; hiperparâmetros padrão | `[V]` p. 5-6 |
| O que sai da máquina | A história e a CQ vão ao Azure e à DeepSeek; são textos de requisitos, não dado de instância. O artigo não discute privacidade | `[V]` p. 5-6; `[I]` |
| Quem avaliou | Dois engenheiros de ontologia classificaram cada saída como modelada, não modelada ou com problema menor (critérios do artigo anterior); a etiqueta de dificuldade da CQ foi atribuída pelo o1-preview e **conferida por um engenheiro de ontologia** | `[V]` p. 4 |

**Base.** 95 CQs em 12 histórias de seis domínios, extraídas de quatro fontes: Onto-DESIDE (economia circular), Polifonia (música e eventos), WHOW (água e saúde) e AquaDiva (habitat microbiano e ciclos de carbono e nitrogênio; fonte semiautomaticamente anotada). Cada registro tem CQ, história, rótulo de dificuldade (fácil ou difícil) e domínio. "Fácil" = a CQ precisa de no máximo 2 classes e 1 propriedade; o resto é "difícil" (p. 4). Antes dos experimentos principais testaram com e sem exemplo e variaram a complexidade do exemplo; **os resultados dessas variações não foram reportados** (p. 6).

## 3. Os números e o que cada um mede

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| 95 CQs: 42 fáceis, 53 difíceis | Tamanho da base. Por domínio (total, fáceis, difíceis): economia circular 16, 5, 11; música 16, 10, 6; eventos 18, 8, 10; habitat microbiano 15, 8, 7; carbono e nitrogênio 15, 4, 11; água e saúde 15, 7, 8 | Base inteira | Tabela 1, p. 5 |
| **9 (o1-preview) e 10 (DeepSeek) de 95** | CQs "não modeladas" inicialmente, segundo o texto (a Tabela 2 mostra que o conjunto inclui as que têm problema menor; ver seção 8) | Geração independente, uma execução | p. 6 (texto) |
| 8 (o1-preview) e 5 (DeepSeek) | CQs não modeladas quando os problemas menores são excluídos, segundo o texto | idem | p. 6 (texto) |
| Tabela 2 | Contagem de erros por domínio e dificuldade, separando "não modelada" e "com problema menor", para cada modelo. Total por domínio (o1-preview e DeepSeek): economia circular 2 e 0; música 2 e 2; eventos 2 e 5; habitat microbiano 0 e 1; carbono e nitrogênio 1 e 1; água e saúde 2 e 1 | idem | p. 6 |

O texto (p. 7) diz que o o1-preview comete mais erros menores e o DeepSeek mais modelagens incompletas, e que, tratando os menores como modelados, os dois são parecidos.

## 4. O que é comparado

- **o1-preview contra DeepSeek**, no mesmo prompt, nas mesmas 95 CQs.
- **Entre domínios** (seis) e **entre dificuldades** (fácil e difícil). O texto conclui que o desempenho é bastante consistente entre domínios e que dificuldade não altera muito o resultado (p. 7).
- **Não muda**: o prompt, o método de geração (independente), a definição de "modelada", os avaliadores. **Não há** comparação com humanos, com a Ontogenia nem com o CQbyCQ nesta base; a continuidade com o [artigo anterior](Lippolis-2025-ontology-generation-llm.md) é só de definições.

## 5. Limites declarados pelos autores

- **Vazamento**: partes da base podem ter estado no pré-treino de alguns domínios; os autores acreditam que CQs e módulos não estavam juntos em um único conjunto público (p. 7-8).
- Só **modelos de raciocínio** (caros, menos disponíveis) e só **dois** LLMs, o que limita a generalização (p. 8).
- A conclusão de que a dificuldade não pesa vale para **um só critério de avaliação** (p. 7).
- A falta de padronização dos requisitos (CQs curtas com várias histórias, no domínio de eventos) afeta técnicas automáticas (p. 7).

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
