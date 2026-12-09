---
titulo: "Ficha de leitura: Ni et al. (2026), RAG confiável: levantamento da literatura"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Ni et al. (2026), RAG confiável: levantamento da literatura"
description: "Levantamento (survey) que organiza a literatura de RAG em seis dimensões de confiabilidade: robustez e incerteza, privacidade, segurança, justiça, explicabilidade e responsabilização."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2502.06872"
  - resource: "https://doi.org/10.1145/3837074"
  - resource: ../referencias-md/Ni-2026-trustworthy-rag-survey.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Ni et al. (2026), RAG confiável: levantamento da literatura

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2502.06872](https://arxiv.org/pdf/2502.06872) · **DOI:** [https://doi.org/10.1145/3837074](https://doi.org/10.1145/3837074) · **Página do artigo:** [https://arxiv.org/abs/2502.06872](https://arxiv.org/abs/2502.06872)
>
> **Texto extraído:** [`referencias-md/Ni-2026-trustworthy-rag-survey.md`](../referencias-md/Ni-2026-trustworthy-rag-survey.md) (marker-fast; 49 páginas, 9 tabelas, 1 imagem) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Ni-2026-trustworthy-rag-survey.pdf`, SHA-256 `c41245ec8edc…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.CL
<!-- estudo:fim -->

Levantamento (*survey*) que organiza a literatura de RAG em seis dimensões de confiabilidade: robustez e incerteza, privacidade, segurança, justiça, explicabilidade e responsabilização. Está na proposta como mapa de vocabulário e de lacunas para os requisitos de um chat sobre dados públicos. **Não produz resultados novos**, e as suas "aplicações" são saúde, direito e educação, não orçamento público.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Towards Trustworthy Retrieval Augmented Generation for Large Language Models: A Survey*. Bo Ni, Zheyuan Liu, Leyao Wang, Yongjia Lei, Yuying Zhao, Xueqi Cheng, Qingkai Zeng, Luna Dong, Yinglong Xia, Krishnaram Kenthapadi, Ryan Rossi, Franck Dernoncourt, Md Mehrab Tanjim, Nesreen Ahmed, Xiaorui Liu, Wenqi Fan, Erik Blasch, Yu Wang, Meng Jiang, Tyler Derr (Vanderbilt, Notre Dame, Oregon, Meta, Oracle, Adobe, Cisco e outras). Versão publicada: *ACM Computing Surveys* 58(15), 2026 (Crossref: 20 autores, publicado em 04/09/2026, pp. 1-36, CC BY 4.0). Preprint arXiv 2502.06872 v1 (08/02/2025, cs.CL) | `[V]` PDF p. 1; API do arXiv; Crossref; OpenAlex |
| Link (DOI, arXiv ou página oficial) | [DOI 10.1145/3837074](https://doi.org/10.1145/3837074); [arXiv 2502.06872](https://arxiv.org/abs/2502.06872); repositório de artigos indicado na p. 1: [Awesome-Trustworthy-Retrieval-Augmented-Generation](https://github.com/Arstanley/Awesome-Trustworthy-Retrieval-Augmented-Generation) | `[V]` identificadores |
| PDF local | `../referencias-pdf/Ni-2026-trustworthy-rag-survey.pdf` (49 páginas; sha256 no [INDEX](../referencias-pdf/INDEX.md)). É a **v1 do arXiv** ("Preprint. Under review."), **não** a versão da *ACM Computing Surveys* (36 páginas, 20 autores); a organização e o texto da versão publicada podem diferir `[NV]` | `[V]` |
| Estado da evidência | Levantamento revisado por pares na versão final; **esta ficha lê a v1**. O levantamento descreve literatura (até outubro de 2024) e não valida nada por conta própria | `[V]` |

## 2. O que foi avaliado

Não há experimento. É uma revisão narrativa com busca por palavras-chave no Google Scholar, na ACM Digital Library e no arXiv, e **corte em outubro de 2024**; o texto não informa quantos trabalhos foram identificados, filtrados ou incluídos, nem critérios de exclusão além de discutir aspectos de confiabilidade do RAG `[V]` p. 8.

**Estrutura** `[V]` p. 2, 8: seis perspectivas, cada uma com taxonomia, métodos, avaliação e direções futuras.

| Perspectiva | Seções e páginas | O que cobre (resumo) |
|---|---|---|
| Confiabilidade (*reliability*) | 3; p. 8-11 | Quantificação de incerteza (por exemplo, previsão conformal) e generalização robusta (contexto irrelevante, contexto corrompido, mudança de distribuição do banco) |
| Privacidade | 4; p. 12-14 | Extração de documentos do banco de recuperação, inferência de pertencimento, vazamento de dados de treino; defesas (resumir os documentos recuperados, limiar de distância, dados sintéticos) |
| Segurança | 5; p. 15-18 | Ataques adversariais, envenenamento do banco e *jailbreak*; defesas |
| Justiça | 6; p. 18-20 | Viés na recuperação e na geração |
| Explicabilidade | 7; p. 20-23 | Explicação da recuperação e da geração (por exemplo, o RAGE e o RoG) |
| Responsabilização | 8; p. 24-29 | Dedicada a **marca d'água** em texto e em dados para identificar propriedade e origem |
| Aplicações | 9; p. 29-32 | Saúde, direito e educação |

## 3. Os números e o que cada um mede

O levantamento não traz medidas próprias. O que há de quantitativo:

| Número | O que é | Onde |
|---|---|---|
| Seis perspectivas (cinco, segundo o resumo) | O resumo anuncia cinco perspectivas mas lista seis (confiabilidade, privacidade, segurança, justiça, explicabilidade, responsabilização); o corpo e a conclusão tratam de **seis**. Erro de redação do preprint | p. 1 (resumo); p. 8, 33 |
| Corte de outubro de 2024 | Data de corte da literatura | p. 8 |
| 58% dos adultos nos EUA já buscaram informação médica na internet | Estatística **citada** do CDC, contexto de saúde, sem relação com o nosso tema | p. 29 |
| Tabela 1 | Comparação com 5 levantamentos anteriores (2 de LLM confiável e 3 de RAG), por pilar | p. 7 |
| Tabelas 2 a 8 | Taxonomias de trabalhos por perspectiva (módulo, referência, técnica, tipo, ano) e, na Tabela 8, conjuntos de dados e métricas de marca d'água; são **classificações**, não resultados | p. 9, 12, 15, 19, 21, 24, 28 |

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Leitura da imagem em tamanho cheio. `[V]` é o que está impresso na imagem; `[I]` é leitura nossa. A imagem não traz número.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Fig. 1, visão geral das dimensões do RAG confiável](../referencias-md/imagens/ae0d4ecf4a66f0c4.png)](../referencias-md/imagens/ae0d4ecf4a66f0c4.png) | 4 (`ae0d4ecf`) | Fig. 1, visão geral das dimensões do RAG confiável | Uma caixa central com o fluxo do RAG, ligada por seis setas a seis caixas coloridas, três de cada lado, cada uma com dois subtemas e um ícone | `[V]` Centro "Trustworthy Retrieval Augmented LLM": "User Query" leva a "Retrieval", depois a "Augmentation" e a "Generation"; "Database" leva a "Indexing", que alimenta "Retrieval" (seta para cima) e "Generation". Caixas e subtemas: Reliability (Uncertainty Quantification, Generalization); Safety (Adversarial Attacks, Adversarial Defense); Privacy (Database Leakage, LLM Leakage); Fairness (Group/Individual, Verification); Explainability (Post-hoc Explanations, Self Explanations); Accountability (Post-hoc Watermarking, Traceability). `[I]` São seis caixas, como no corpo do texto e não como "cinco" do resumo (seção 3). Em Accountability, "Traceability" aparece ao lado de "Post-hoc Watermarking"; no texto, a rastreabilidade é tratada por marca d'água (seção 7), então o rótulo da figura, sozinho, não deve ser lido como linhagem de dado | Legenda "An overview of the key components and dimensions of Trustworthy Retrieval Augmented Generation (RAG) for Large Language Models (LLMs) that are covered in this survey"; o texto extraído da figura saiu como tabela com poucos rótulos (por exemplo "Verification") |

## 4. O que é comparado

Compara **levantamentos** (Tabela 1: este cobre as seis perspectivas; os anteriores, só parte) e classifica trabalhos por módulo (recuperação, geração, ambos) `[V]` p. 7. Não compara métodos entre si nem reanalisa resultados.

## 5. Limites declarados pelos autores

- A pesquisa de privacidade em RAG está na infância; **não há conjuntos de dados nem linhas de base estabelecidos** para avaliar privacidade em RAG (usam-se o Enron e o HealthcareMagic-101) `[V]` p. 13-14.
- Faltam protocolos de avaliação padronizados, sobretudo de robustez, generalização e comportamento sob ataque `[V]` p. 18.
- A pesquisa de ataque e defesa concentra-se em bancos de **texto vetorizado**; grafos de conhecimento e bancos de dados são citados como representações emergentes que exigem métodos próprios `[V]` p. 18.
- Os autores reconhecem que a avaliação padronizada de *chatbots* não existe `[V]` p. 6.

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
