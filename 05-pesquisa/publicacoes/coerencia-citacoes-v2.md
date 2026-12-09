---
titulo: 'Conferência das citações do artigo v2'
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-12-08
responsavel: assistente (inteligência artificial)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Publication
title: "Conferência das citações do artigo v2"
description: "Cada frase ou linha de tabela com citação, na versão do artigo anterior aos acréscimos de 08/12, foi comparada com o texto extraído da obra, a ficha e a extração."
tags: ["Pesquisa", "Publicações"]
x-kdr-criado: 2026-12-09
x-kdr-primeiro-commit: 36c9c71
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Conferência das citações do artigo v2

Cada frase ou linha de tabela com citação, na versão do artigo anterior aos acréscimos de 08/12, foi comparada com o texto extraído da obra, a ficha e a extração.
A comparação foi feita por seis subagentes; o assistente conferiu no texto da obra tudo o que não veio como "confere" e corrigiu o artigo e a síntese. Nenhuma pessoa conferiu na fonte `[I]`.

## Totais

- Frases com citação: 105.
- Obras citadas: 83; com texto na base: 64.
- Pares de frase e obra conferidos: 151.

| Veredito | Pares |
|---|--:|
| confere | 126 |
| em parte | 24 |
| não achei | 1 |
| contradiz | 0 |

## Por seção

| Seção | confere | em parte | não achei |
|---|--:|--:|--:|
| afirmacoes | 6 | 0 | 0 |
| anexos-base | 1 | 0 | 0 |
| anexos-literatura | 2 | 0 | 0 |
| anexos-processo | 2 | 0 | 0 |
| arquitetura | 1 | 0 | 0 |
| declaracoes | 1 | 0 | 0 |
| discussao | 3 | 0 | 0 |
| fundamentacao | 32 | 3 | 0 |
| grafo | 6 | 0 | 0 |
| grafos | 1 | 0 | 0 |
| introducao | 8 | 0 | 0 |
| metodologia | 0 | 0 | 1 |
| sintese | 63 | 21 | 0 |

## O que foi corrigido

| Obra | Seção | O que havia | O que ficou |
|---|---|---|---|
| `khraisha2024replace` | fundamentacao | dizia comparável "em algumas tarefas" | acurácia comparável na maioria das tarefas, numa única revisão |
| `barbaste2026harness` | fundamentacao | chamava os onze de agentes de programação | dez de programação e um assistente pessoal de contraste |
| `liu2026wild` | fundamentacao | "dois de três modelos" valia só para um dos testes | separados SkillsBench e Terminal-Bench 2.0 |
| `kinney2023s2` | metodologia | atribuía à obra a exigência de crédito, que é da licença da interface | licença citada em nota |
| `babaeigiglou2026ontolearner` | sintese | apresentava um teste diagnóstico pequeno como resultado geral, o inverso do experimento principal | experimento principal primeiro; o teste pequeno como ressalva |
| `khraisha2024replace` | sintese | "em revisões" | uma revisão sistemática |
| `edge2024graphrag` | sintese | atribuía a vantagem ao índice em grafo | vale para o resumo global, com ou sem grafo, em duas medidas e dois acervos |
| `allemang2024ontologies` | sintese | ganho de cerca de 30 pontos, contra um número que já era do próprio método | comparação com o mesmo pedido sem a checagem (cerca de 18 pontos) |
| `caufield2023spires` | sintese | "na extração" | associação de 100 termos a identificadores, com um modelo |
| `pillai2026ground` | sintese | não dizia que os sistemas comparados não receberam a regra | dito, com a base sintética |
| `li2026skillsbench` | sintese | generalizava para "agentes" | tarefas de terminal; 13 de 87 pioraram |
| `gebru2021datasheets` | sintese | generalizava para toda documentação de dados | só a criação da ficha do conjunto |
| `caufield2023spires` | sintese | apresentava uma recomendação como mudança observada | "os estudos pedem" |
| `lammel2026coater` | sintese | cortava a ressalva da própria obra | ressalva incluída |
| `muller2025data` | sintese | afirmava como fato | relato de entrevistados: "podem persistir" |
| `abedjan2016detecting` | sintese | generalizava uma comparação entre duas bases | maioria das ferramentas, estudo de 2016 |
| `ouzzani2016rayyan` | sintese | "por simulação" | validação cruzada em revisões concluídas |
| `gao2023rag` | sintese | "em 2023"; a versão lida é de março de 2024 | data e alcance corrigidos |
| `ehrlinger2022data` | sintese | "pouco exploradas"; a obra fala em falta de consenso | corrigido |
| `thomas2026raiseconstruir` | sintese | faltava a página que trata de línguas | páginas 12 e 15 |
| `feng2024kgc` | sintese | omitia a terceira base, em que o método perde | incluída, com a queda sem a restrição |
| `liu2026security` | sintese | atribuía o ganho só ao LLM e generalizava "falhas de código" | regras e LLM; cadeia de suprimentos; 100 skills |
| `thomas2026raise` | sintese | "diretrizes a exigem" | posicionamento e recomendações em minuta "a pedem" |
| `skarlinski2024paperqa2` | sintese | "respostas melhores que as de especialistas" | igual ou superior em tarefas específicas; precisão, não acurácia |
| `sequeda2023kg` | sintese | atribuía o ganho à ontologia isolada | grafo de conhecimento com ontologia, num teste |

## Fichas de leitura contra a extração

Três subagentes compararam a ficha de leitura de 115 estudos com a extração nova de cada um, procurando só contradições, e conferiram cada suspeita no texto do estudo `[I]`. Omissão, ênfase e arredondamento não contaram.

| Onde estava o erro | Pontos | Estudos | O que se fez |
|---|--:|---|---|
| ficha | 2 | Biswal 2024; Li 2023 | ficha corrigida |
| extração | 2 | Allemang 2024; Khraisha 2024 | extração corrigida ou anotada |
| o próprio estudo se contradiz | 4 | Chan 2024; Abedjan 2016; Glock 2026; Khraisha 2024 | anotado |

## Não conferidas

Sem texto na base (19): `agentskills2025spec`, `cohen1960kappa`, `fellegi1969linkage`, `gemininotebook`, `holst2025traice`, `leapspace`, `lopopolo2026harness`, `mcinnes2018umap`, `messeri2024illusions`, `openresearch`, `parasuraman1997automation`, `peel3`, `pkbbootstrap`, `sinclair_voyant`, `suchikova2025gaidet`, `vaneck2011textmining`, `w3c2013provo`, `young2025harnesses`, `zhang2025skills`.
São páginas da web, especificações, ferramentas e obras fechadas ou ainda não baixadas `[I]`.

## Veja também

- [Síntese preliminar](../sintese-preliminar.md)
