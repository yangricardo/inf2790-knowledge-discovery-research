---
titulo: 'Revisão dos cabeçalhos: DOI e link de acesso dos estudos'
trilha: PESQ
onda: 1
status: rascunho
atualizado: 2026-12-08
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Revisão dos cabeçalhos: DOI e link de acesso dos estudos"
description: "Revisão pedida em 08/12/2026 sobre o cabeçalho das fichas de leitura e dos textos extraídos: ele aponta para o DOI e para o link principal de acesso ao estudo? Cobre os 118 estudos do índice."
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: 0c98421
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Revisão dos cabeçalhos: DOI e link de acesso dos estudos

Revisão pedida em 08/12/2026 sobre o cabeçalho das fichas de leitura e dos textos extraídos: ele aponta para o DOI e para o link principal de acesso ao estudo? Cobre os 118 estudos do índice. As tabelas abaixo descrevem o estado **antes** da correção.

## Situação em 08/12/2026, depois da correção

A correção proposta no fim foi aplicada a pedido do autor `[V]`:

- 83 estudos têm DOI gravado (os 61 que já tinham e os 22 publicados), e os 83 o mostram no alto da ficha e do texto extraído `[V]`.
- Almentero e Cormack ganharam o endereço público do PDF, de mesma soma SHA-256 da cópia lida `[V]`.
- Nenhum link leva a um PDF fora do git, e os 117 PDFs locais conferem com o registro `[V]`.
- A tese de Medeiros ganhou ficha, e segue sem endereço público.
- Continuam sem DOI os estudos que não o têm; a versão publicada, quando o texto lido é o do arXiv, não foi comparada com ele `[NV]`.

## Resultado

| Situação | Estudos | Veredito |
|---|--:|---|
| DOI gravado e visível no cabeçalho | 30 | certo |
| DOI gravado, mas fora do cabeçalho | 29 | corrigir |
| Cabeçalho quebrado | 4 | corrigir |
| DOI publicado existe e não está gravado | 22 | completar |
| Só no arXiv, sem DOI publicado achado | 24 | certo: o acesso é a página do arXiv |
| Sem DOI nem arXiv | 9 | certo em 8; sem endereço no cabeçalho em 1 |
| Total | 118 | |

- **Nenhum DOI ou número do arXiv errado:** os 61 DOIs e os 73 números do arXiv estão registrados, e o título de cada registro confere com o do PDF; a exceção é o DOI do OSF, que é o do projeto RAISE e serve aos três documentos dele. Nenhum DOI aparece como retratado no OpenAlex, que não tem quatro deles `[V]`.
- Responderam os links fora do arXiv, do DOI e do Drive `[V]`. Não conferi se o arquivo de lá é igual à cópia lida `[NV]`; os links do Drive são de acesso restrito e não foram testados `[NV]`.

## Por que o DOI some

1. Quando o estudo tem arXiv e DOI, a "Página do artigo" é só a do arXiv (`_rotinas/fontes_pdf.py:88`) `[V]`.
2. Nas fichas, o DOI continua na tabela de identificação, no corpo; falta no bloco do alto `[V]`.

## DOI fora do cabeçalho

Falta no texto extraído de 29 estudos e na ficha de 28 `[V]`. Quando o texto lido é o do arXiv, o DOI é o da versão publicada, que pode diferir do que lemos: o cabeçalho deve dizer qual é qual.

| Estudo | DOI gravado, que falta no cabeçalho | Falta em | Texto lido |
|---|---|---|---|
| [Allemang-2024-ontologies-to-the-rescue](fichas-de-leitura/Allemang-2024-ontologies-to-the-rescue.md) | [10.1007/978-3-031-77847-6_18](https://doi.org/10.1007/978-3-031-77847-6_18) | texto e ficha | [arXiv](https://arxiv.org/abs/2405.11706) |
| [Baldassarre-2024-polaris](fichas-de-leitura/Baldassarre-2024-polaris.md) | [10.1145/3644815.3644947](https://doi.org/10.1145/3644815.3644947) | texto e ficha | [arXiv](https://arxiv.org/abs/2402.05340) |
| [Baldassarre-2024-trustworthy-ai-practitioners](fichas-de-leitura/Baldassarre-2024-trustworthy-ai-practitioners.md) | [10.1145/3661167.3661214](https://doi.org/10.1145/3661167.3661214) | texto e ficha | [arXiv](https://arxiv.org/abs/2407.12135) |
| [BarredoArrieta-2020-xai-responsible-ai](fichas-de-leitura/BarredoArrieta-2020-xai-responsible-ai.md) | [10.1016/j.inffus.2019.12.012](https://doi.org/10.1016/j.inffus.2019.12.012) | texto e ficha | [arXiv](https://arxiv.org/abs/1910.10045) |
| [DiazRodriguez-2023-trustworthy-ai](fichas-de-leitura/DiazRodriguez-2023-trustworthy-ai.md) | [10.1016/j.inffus.2023.101896](https://doi.org/10.1016/j.inffus.2023.101896) | texto e ficha | [arXiv](https://arxiv.org/abs/2305.02231) |
| [Garijo-2020-fair-vocabularios](fichas-de-leitura/Garijo-2020-fair-vocabularios.md) | [10.48550/arXiv.2003.13084](https://doi.org/10.48550/arXiv.2003.13084) (é o DOI do próprio arXiv) | texto e ficha | [arXiv](https://arxiv.org/abs/2003.13084) |
| [Gebru-2021-datasheets](fichas-de-leitura/Gebru-2021-datasheets.md) | [10.1145/3458723](https://doi.org/10.1145/3458723) | texto e ficha | [arXiv](https://arxiv.org/abs/1803.09010) |
| [Green-2022-supervisao-humana](fichas-de-leitura/Green-2022-supervisao-humana.md) | [10.1016/j.clsr.2022.105681](https://doi.org/10.1016/j.clsr.2022.105681) | texto e ficha | [arXiv](https://arxiv.org/abs/2109.05067) |
| [Hogan-2021-knowledge-graphs](fichas-de-leitura/Hogan-2021-knowledge-graphs.md) | [10.1145/3447772](https://doi.org/10.1145/3447772) | texto e ficha | [arXiv](https://arxiv.org/abs/2003.02320) |
| [Ji-2023-alucinacao](fichas-de-leitura/Ji-2023-alucinacao.md) | [10.1145/3571730](https://doi.org/10.1145/3571730) | texto e ficha | [arXiv](https://arxiv.org/abs/2202.03629) |
| [Jobin-2019-ai-ethics-guidelines](fichas-de-leitura/Jobin-2019-ai-ethics-guidelines.md) | [10.1038/s42256-019-0088-2](https://doi.org/10.1038/s42256-019-0088-2) | texto e ficha | [arXiv](https://arxiv.org/abs/1906.11668) |
| [Khraisha-2024-llm-revisao](fichas-de-leitura/Khraisha-2024-llm-revisao.md) | [10.1002/jrsm.1715](https://doi.org/10.1002/jrsm.1715) | texto e ficha | [arXiv](https://arxiv.org/abs/2310.17526) |
| [Kim-2025-flex](fichas-de-leitura/Kim-2025-flex.md) | [10.18653/v1/2025.naacl-long.228](https://doi.org/10.18653/v1/2025.naacl-long.228) | texto e ficha | [arXiv](https://arxiv.org/abs/2409.19014) |
| [Kitchenham-2022-segress](fichas-de-leitura/Kitchenham-2022-segress.md) | [10.1109/TSE.2022.3174092](https://doi.org/10.1109/TSE.2022.3174092) | texto | PDF da editora |
| [Lee-2025-rai-question-bank-v2](fichas-de-leitura/Lee-2025-rai-question-bank-v2.md) | [10.1145/3790096](https://doi.org/10.1145/3790096) | texto e ficha | [arXiv](https://arxiv.org/abs/2408.11820) |
| [Lu-2024-rai-pattern-catalogue](fichas-de-leitura/Lu-2024-rai-pattern-catalogue.md) | [10.1145/3626234](https://doi.org/10.1145/3626234) | texto e ficha | [arXiv](https://arxiv.org/abs/2209.04963) |
| [Mittelstadt-2019-principles-alone](fichas-de-leitura/Mittelstadt-2019-principles-alone.md) | [10.1038/s42256-019-0114-4](https://doi.org/10.1038/s42256-019-0114-4) | texto e ficha | [arXiv](https://arxiv.org/abs/1906.06668) |
| [Narayan-2022-modelos-fundacao-dados](fichas-de-leitura/Narayan-2022-modelos-fundacao-dados.md) | [10.14778/3574245.3574258](https://doi.org/10.14778/3574245.3574258) | texto e ficha | [arXiv](https://arxiv.org/abs/2205.09911) |
| [Ni-2026-trustworthy-rag-survey](fichas-de-leitura/Ni-2026-trustworthy-rag-survey.md) | [10.1145/3837074](https://doi.org/10.1145/3837074) | texto e ficha | [arXiv](https://arxiv.org/abs/2502.06872) |
| [Nikiforova-2026-responsible-ai-public-sector](fichas-de-leitura/Nikiforova-2026-responsible-ai-public-sector.md) | [10.24251/hicss.2026.289](https://doi.org/10.24251/hicss.2026.289) | texto e ficha | [arXiv](https://arxiv.org/abs/2510.09634) |
| [Pan-2024-llm-grafos](fichas-de-leitura/Pan-2024-llm-grafos.md) | [10.1109/TKDE.2024.3352100](https://doi.org/10.1109/TKDE.2024.3352100) | texto e ficha | [arXiv](https://arxiv.org/abs/2306.08302) |
| [Pillai-2026-ground](fichas-de-leitura/Pillai-2026-ground.md) | [10.48550/arXiv.2608.26157](https://doi.org/10.48550/arXiv.2608.26157) (é o DOI do próprio arXiv) | texto e ficha | [arXiv](https://arxiv.org/abs/2608.26157) |
| [Raji-2020-internal-audit](fichas-de-leitura/Raji-2020-internal-audit.md) | [10.1145/3351095.3372873](https://doi.org/10.1145/3351095.3372873) | texto e ficha | [arXiv](https://arxiv.org/abs/2001.00973) |
| [Sequeda-2023-kg-enterprise-sql](fichas-de-leitura/Sequeda-2023-kg-enterprise-sql.md) | [10.1145/3661304.3661901](https://doi.org/10.1145/3661304.3661901) | texto e ficha | [arXiv](https://arxiv.org/abs/2311.07509) |
| [Shankar-2022-observabilidade-ml](fichas-de-leitura/Shankar-2022-observabilidade-ml.md) | [10.14778/3565838.3565853](https://doi.org/10.14778/3565838.3565853) | texto e ficha | [arXiv](https://arxiv.org/abs/2108.13557) |
| [Villamizar-2025-trustworthy-ai-requirements](fichas-de-leitura/Villamizar-2025-trustworthy-ai-requirements.md) | [10.1109/REW66121.2025.00079](https://doi.org/10.1109/REW66121.2025.00079) | texto e ficha | [arXiv](https://arxiv.org/abs/2507.10228) |
| [Wang-2026-agentspec](fichas-de-leitura/Wang-2026-agentspec.md) | [10.1145/3744916.3764546](https://doi.org/10.1145/3744916.3764546) | texto e ficha | [arXiv](https://arxiv.org/abs/2503.18666) |
| [Zha-2025-ia-centrada-dados](fichas-de-leitura/Zha-2025-ia-centrada-dados.md) | [10.1145/3711118](https://doi.org/10.1145/3711118) | texto e ficha | [arXiv](https://arxiv.org/abs/2303.10158) |
| [Zhang-2025-cocoon-limpeza-llm](fichas-de-leitura/Zhang-2025-cocoon-limpeza-llm.md) | [10.1109/ICDEW67478.2025.00008](https://doi.org/10.1109/ICDEW67478.2025.00008) | texto e ficha | [arXiv](https://arxiv.org/abs/2410.15547) |

## Cabeçalhos quebrados

Estes quatro PDFs não têm endereço de download e nunca entraram no git, mas as rotinas supõem que um PDF assim está versionado: o link para ele já saía quebrado antes de hoje `[V]`. Hoje marquei os quatro como fora do git, e três fichas perderam a linha de fonte, que apontava para o mesmo link quebrado `[V]`.

| Estudo | O que está errado | Para onde o cabeçalho deve apontar |
|---|---|---|
| [Almentero-2026-eu-ai-act-transparency-specs](fichas-de-leitura/Almentero-2026-eu-ai-act-transparency-specs.md) | o texto diz "PDF no repositório" e liga para um arquivo que não está no git; a ficha ficou sem linha de fonte | DOI [10.29327/1884517.29-18](https://doi.org/10.29327/1884517.29-18) |
| [Cormack-2009-rrf](fichas-de-leitura/Cormack-2009-rrf.md) | o mesmo; o corpo da ficha ainda diz "versionado" | DOI [10.1145/1571941.1572114](https://doi.org/10.1145/1571941.1572114) e a [página do autor](https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf) |
| [Interno-2026-curadoria-de-dados-moderna](fichas-de-leitura/Interno-2026-curadoria-de-dados-moderna.md) | o mesmo; o corpo da ficha ainda diz "versionado" | nenhum endereço público registrado: dizer que é documento interno |
| [Medeiros-2026-tese-construcao-exploracao-conhecimento](referencias-md/Medeiros-2026-tese-construcao-exploracao-conhecimento.md) | o texto liga para um PDF que não está no git; não há ficha | nenhum endereço público registrado `[NV]` |

## DOI publicado que ainda não está gravado

Achados no Crossref ou no OpenAlex por título idêntico e primeiro autor; o conteúdo das versões não foi comparado `[NV]`. Nenhum dos 22 aparece na bibliografia do artigo, nem pelo número do arXiv nem pelo título: a entrega não muda `[V]`.

| Estudo | DOI publicado, ainda não gravado | Onde saiu, pelo registro |
|---|---|---|
| [Ahmad-2023-re-for-ai-mapeamento](fichas-de-leitura/Ahmad-2023-re-for-ai-mapeamento.md) | [10.1016/j.infsof.2023.107176](https://doi.org/10.1016/j.infsof.2023.107176) | Information and Software Technology, 2023 |
| [Alharbi-2025-competency-question-elicitation](fichas-de-leitura/Alharbi-2025-competency-question-elicitation.md) | [10.1007/978-3-032-25156-5_4](https://doi.org/10.1007/978-3-032-25156-5_4) | Lecture Notes in Computer Science, 2026 |
| [BabaeiGiglou-2023-llms4ol](fichas-de-leitura/BabaeiGiglou-2023-llms4ol.md) | [10.1007/978-3-031-47240-4_22](https://doi.org/10.1007/978-3-031-47240-4_22) | The Semantic Web, ISWC 2023 (LNCS) |
| [Barnett-2024-seven-failure-points-rag](fichas-de-leitura/Barnett-2024-seven-failure-points-rag.md) | [10.1145/3644815.3644945](https://doi.org/10.1145/3644815.3644945) | Proceedings of the IEEE/ACM 3rd International Conference on AI Engineering - Software Engineering for AI, 2024 |
| [Caufield-2023-spires](fichas-de-leitura/Caufield-2023-spires.md) | [10.1093/bioinformatics/btae104](https://doi.org/10.1093/bioinformatics/btae104) | Bioinformatics, 2024 |
| [Chan-2024-cag](fichas-de-leitura/Chan-2024-cag.md) | [10.1145/3701716.3715490](https://doi.org/10.1145/3701716.3715490) | Companion Proceedings of the ACM on Web Conference 2025, 2025 |
| [Es-2024-ragas](fichas-de-leitura/Es-2024-ragas.md) | [10.18653/v1/2024.eacl-demo.16](https://doi.org/10.18653/v1/2024.eacl-demo.16) | Proceedings of the 18th Conference of the European Chapter of the Association for Computational Linguistics: System Demonstrations, 2024 |
| [Gao-2023-alce-citations](fichas-de-leitura/Gao-2023-alce-citations.md) | [10.18653/v1/2023.emnlp-main.398](https://doi.org/10.18653/v1/2023.emnlp-main.398) | Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, 2023 |
| [Gomes-2024-serafim-embeddings-pt](fichas-de-leitura/Gomes-2024-serafim-embeddings-pt.md) | [10.1007/978-3-031-73503-5_22](https://doi.org/10.1007/978-3-031-73503-5_22) | Lecture Notes in Computer Science, 2024 |
| [Gutierrez-2024-hipporag](fichas-de-leitura/Gutierrez-2024-hipporag.md) | [10.52202/079017-1902](https://doi.org/10.52202/079017-1902) | Advances in Neural Information Processing Systems 37, 2024 |
| [Li-2023-bird-text2sql](fichas-de-leitura/Li-2023-bird-text2sql.md) | [10.52202/075280-1835](https://doi.org/10.52202/075280-1835) | Advances in Neural Information Processing Systems 36, 2023 |
| [Liang-2024-kag](fichas-de-leitura/Liang-2024-kag.md) | [10.1145/3701716.3715240](https://doi.org/10.1145/3701716.3715240) | Companion Proceedings of the ACM on Web Conference 2025, 2025 |
| [Lippolis-2025-bench4ke](fichas-de-leitura/Lippolis-2025-bench4ke.md) | [10.1007/978-3-032-25159-6_12](https://doi.org/10.1007/978-3-032-25159-6_12) | Lecture Notes in Computer Science, 2026 |
| [Lippolis-2025-ontology-generation-llm](fichas-de-leitura/Lippolis-2025-ontology-generation-llm.md) | [10.1007/978-3-031-94575-5_18](https://doi.org/10.1007/978-3-031-94575-5_18) | The Semantic Web, 2025 (LNCS) |
| [Lu-2022-roadmap-se-responsible-ai](fichas-de-leitura/Lu-2022-roadmap-se-responsible-ai.md) | [10.1145/3522664.3528607](https://doi.org/10.1145/3522664.3528607) | Proceedings of the 1st International Conference on AI Engineering: Software Engineering for AI, 2022 |
| [Mo-2025-kggen](fichas-de-leitura/Mo-2025-kggen.md) | [10.52202/085713-1010](https://doi.org/10.52202/085713-1010) | Advances in Neural Information Processing Systems 38, 2025 |
| [Rauber-2016-citacao-dados-dinamicos](fichas-de-leitura/Rauber-2016-citacao-dados-dinamicos.md) | [10.5281/zenodo.4048303](https://doi.org/10.5281/zenodo.4048303) | depósito no Zenodo, 2016 |
| [SaadFalcon-2024-ares](fichas-de-leitura/SaadFalcon-2024-ares.md) | [10.18653/v1/2024.naacl-long.20](https://doi.org/10.18653/v1/2024.naacl-long.20) | Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers), 2024 |
| [Sharma-2024-og-rag](fichas-de-leitura/Sharma-2024-og-rag.md) | [10.18653/v1/2025.emnlp-main.1674](https://doi.org/10.18653/v1/2025.emnlp-main.1674) | Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, 2025 |
| [Vogelsang-2019-re-for-ml](fichas-de-leitura/Vogelsang-2019-re-for-ml.md) | [10.1109/rew.2019.00050](https://doi.org/10.1109/rew.2019.00050) | 2019 IEEE 27th International Requirements Engineering Conference Workshops (REW), 2019 |
| [Yu-2025-tablerag](fichas-de-leitura/Yu-2025-tablerag.md) | [10.18653/v1/2025.emnlp-main.710](https://doi.org/10.18653/v1/2025.emnlp-main.710) | Proceedings of the 2025 Conference on Empirical Methods in Natural Language Processing, 2025 |
| [Zheng-2023-llm-as-judge](fichas-de-leitura/Zheng-2023-llm-as-judge.md) | [10.52202/075280-2020](https://doi.org/10.52202/075280-2020) | Advances in Neural Information Processing Systems 36, 2023 |

## Sem DOI

| Estudo | Link de acesso que há hoje |
|---|---|
| [Aguiar-2024-sabiox-guia](fichas-de-leitura/Aguiar-2024-sabiox-guia.md) | [PDF na fonte](https://nemo.inf.ufes.br/wp-content/uploads/sabiox-guide2024-09.pdf) |
| [Breck-2019-data-validation-ml](fichas-de-leitura/Breck-2019-data-validation-ml.md) | [PDF na fonte](https://mlsys.org/Conferences/2019/doc/2019/167.pdf) |
| [Celebi-2026-can-is-not-may](fichas-de-leitura/Celebi-2026-can-is-not-may.md) | [PDF na fonte](https://veto.so/paper.pdf) |
| [Falbo-2014-sabio](fichas-de-leitura/Falbo-2014-sabio.md) | [PDF na fonte](https://ceur-ws.org/Vol-1301/ontocomodise2014_2.pdf) |
| [Fayyad-1996-kdd](fichas-de-leitura/Fayyad-1996-kdd.md) | [PDF na fonte](https://ojs.aaai.org/aimagazine/index.php/aimagazine/article/download/1230/1131) |
| [NVIDIA-2026-auto-ontology](fichas-de-leitura/NVIDIA-2026-auto-ontology.md) | nenhum no cabeçalho; o endereço do repositório está na seção 1 da ficha |
| [Noy-2001-ontology-development-101](fichas-de-leitura/Noy-2001-ontology-development-101.md) | [PDF na fonte](https://protege.stanford.edu/publications/ontology_development/ontology101.pdf) |
| [RahmDo-2000-data-cleaning](fichas-de-leitura/RahmDo-2000-data-cleaning.md) | [PDF na fonte](https://dbs.uni-leipzig.de/files/research/publications/2000-1/pdf/TBDE2000.pdf) |
| [Sculley-2015-divida-tecnica-ml](fichas-de-leitura/Sculley-2015-divida-tecnica-ml.md) | [PDF na fonte](https://proceedings.neurips.cc/paper_files/paper/2015/file/86df7dcfd896fcaf2674f757a2463eba-Paper.pdf) |

Não achei DOI para o artigo de Fayyad e colegas nesta busca, e não o completo de memória `[NV]`.

**Só no arXiv** (24): [BabaeiGiglou-2026-ontolearner](fichas-de-leitura/BabaeiGiglou-2026-ontolearner.md), [Barbaste-2026-harness](fichas-de-leitura/Barbaste-2026-harness.md), [Biswal-2024-tag](fichas-de-leitura/Biswal-2024-tag.md), [Cruz-2025-ontology-learning-kg-rag](fichas-de-leitura/Cruz-2025-ontology-learning-kg-rag.md), [Edge-2024-graphrag](fichas-de-leitura/Edge-2024-graphrag.md), [Feng-2024-kgc-ontologia-wikidata](fichas-de-leitura/Feng-2024-kgc-ontologia-wikidata.md), [Finardi-2024-chronicles-of-rag](fichas-de-leitura/Finardi-2024-chronicles-of-rag.md), [Gao-2023-rag-levantamento](fichas-de-leitura/Gao-2023-rag-levantamento.md), [Glock-2026-ledqer-regras-llm](fichas-de-leitura/Glock-2026-ledqer-regras-llm.md), [Kinney-2023-semantic-scholar](fichas-de-leitura/Kinney-2023-semantic-scholar.md), [Lammel-2026-coater](fichas-de-leitura/Lammel-2026-coater.md), [Li-2024-long-context-vs-rag](fichas-de-leitura/Li-2024-long-context-vs-rag.md), [Li-2026-skillsbench](fichas-de-leitura/Li-2026-skillsbench.md), [Lippolis-2025-domain-specific-ontology-generation](fichas-de-leitura/Lippolis-2025-domain-specific-ontology-generation.md), [Liu-2026-seguranca-skills](fichas-de-leitura/Liu-2026-seguranca-skills.md), [Liu-2026-skills-na-pratica](fichas-de-leitura/Liu-2026-skills-na-pratica.md), [Muller-2025-data-quality-rag](fichas-de-leitura/Muller-2025-data-quality-rag.md), [Priem-2022-openalex](fichas-de-leitura/Priem-2022-openalex.md), [Ralph-2020-empirical-standards](fichas-de-leitura/Ralph-2020-empirical-standards.md), [Seck-2026-governed-reasoning](fichas-de-leitura/Seck-2026-governed-reasoning.md), [Skarlinski-2024-paperqa2](fichas-de-leitura/Skarlinski-2024-paperqa2.md), [Wang-2025-governable-ai](fichas-de-leitura/Wang-2025-governable-ai.md), [Xu-2025-ragops](fichas-de-leitura/Xu-2025-ragops.md), [YangH-2026-oa-rag](referencias-md/YangH-2026-oa-rag.md).

Dois deles têm DOI apenas de outra pré-publicação (OntoLearner, no Research Square; RAGOps, no SSRN), e dois constam no arXiv como publicados no CEUR-WS, sem DOI `[V]`.

## Correção proposta

Formato do alto de cada ficha e texto: **DOI** (quando há) e **Acesso** (a página ou o PDF do texto que lemos), com a indicação "versão publicada" quando as duas coisas não são o mesmo texto.

| Arquivo | Linha | Mudança |
|---|--:|---|
| `_rotinas/indexar_estudos.py` | 447 | o bloco da ficha mostra o DOI à parte e sempre escreve a linha de fonte |
| `_rotinas/pdf_para_markdown.py` | 160 | só chama de versionado o PDF que o manifesto marca para o git; o DOI entra no bloco e em `sources` |
| `_rotinas/gerar_cabecalhos.py` | 200 | `sources` da ficha passa a incluir o DOI e a página |
| `05-pesquisa/referencias-pdf/fontes.json` | por estudo | chave `manual.doi_publicado` para os 22 da tabela |
| `05-pesquisa/fichas-de-leitura/` (Almentero, Cormack e Interno) | 39, 37 e 36 | linha do PDF local: sem link para o arquivo que não está no git e sem "versionado" |

Depois: `pdf_para_markdown.py --so-enderecos` (troca só os endereços, sem converter de novo), `indexar_estudos.py` e os derivados. A bibliografia do artigo e o PDF da entrega não mudam.

## Veja também

- [Pesquisa](README.md)
- [Fluxo de estudos](fluxo-de-estudos.md)
