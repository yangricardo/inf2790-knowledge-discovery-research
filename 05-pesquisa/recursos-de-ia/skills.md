---
titulo: 'Skills por etapa da pesquisa'
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-11-27
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Skills por etapa da pesquisa"
description: "Uma skill é um arquivo de instruções que o assistente carrega quando a tarefa pede; uma rotina é um programa que qualquer pessoa pode rodar. Aqui as duas aparecem pela etapa em que servem."
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-11-27
x-kdr-primeiro-commit: 17dd569
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Skills por etapa da pesquisa

Uma skill é um arquivo de instruções que o assistente carrega quando a tarefa pede; uma rotina é um programa que qualquer pessoa pode rodar. Aqui as duas aparecem pela etapa em que servem.

![Skills e rotinas ao longo das etapas da pesquisa, com os pontos em que o autor decide](../../diagramas/img/pm-26-skills-por-etapa.svg)
Fonte: [pm-26-skills-por-etapa.puml](../../diagramas/pm-26-skills-por-etapa.puml)

## Quadro por etapa

<!-- ia:inicio skills-por-etapa -->

| Etapa                               | Skills                                                                                                                                                                                                                                                                         | Rotinas de apoio                                                                                                                                                                                                                                                                          |
| ----------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Planejar e buscar**               | [revisao-de-escopo](../../.claude/skills/revisao-de-escopo/SKILL.md)                                                                                                                                                                                                           | nenhuma                                                                                                                                                                                                                                                                                   |
| **Registrar e ler estudos**         | [novo-estudo](../../.claude/skills/novo-estudo/SKILL.md), [anotar-estudo](../../.claude/skills/anotar-estudo/SKILL.md), [auditar-referencias](../../.claude/skills/auditar-referencias/SKILL.md)                                                                               | [indexar_estudos.py](../../_rotinas/indexar_estudos.py), [fontes_pdf.py](../../_rotinas/fontes_pdf.py), [pdf_para_markdown.py](../../_rotinas/pdf_para_markdown.py), [avaliar_imagens.py](../../_rotinas/avaliar_imagens.py), [anotar_com_ollama.py](../../_rotinas/anotar_com_ollama.py) |
| **Analisar e sintetizar**           | [avaliar-lacuna-e-oportunidade](../../.claude/skills/avaliar-lacuna-e-oportunidade/SKILL.md), [contrastar-estudo-e-relatorio](../../.claude/skills/contrastar-estudo-e-relatorio/SKILL.md)                                                                                     | [atualizar_grafo.sh](../../_rotinas/atualizar_grafo.sh)                                                                                                                                                                                                                                   |
| **Observar e registrar o processo** | [registrar-verificacao](../../.claude/skills/registrar-verificacao/SKILL.md), [registrar-uso-de-ia](../../.claude/skills/registrar-uso-de-ia/SKILL.md)                                                                                                                         | [indexar_recursos_ia.py](../../_rotinas/indexar_recursos_ia.py)                                                                                                                                                                                                                           |

<!-- ia:fim skills-por-etapa -->

## Padrão das skills próprias

Seguem a [especificação Agent Skills](https://agentskills.io/specification) e quatro regras do projeto:

- nome igual ao da pasta, descrição entre aspas com até 1.024 caracteres e menos de 500 linhas;
- passos curtos que param antes de toda decisão do autor;
- uma seção "O que NÃO fazer";
- nas skills criadas a partir de 27/11/2026, uma seção "Origem e referências", com link e o que veio de cada fonte. As anteriores não registram origem externa; a seção entra na próxima revisão de cada uma.

## Referências originais

| Skill                 | O que veio de fora                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Detalhe                                                                   |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| `revisao-de-escopo`   | diretrizes de condução e relato de revisões ([PRISMA-ScR](https://www.prisma-statement.org/scoping), [manual do JBI](https://doi.org/10.46658/JBIMES-24-09), [PRISMA-S](https://www.prisma-statement.org/prisma-search), [SEGRESS](https://ebse.webspace.durham.ac.uk/reporting/)) e de uso de IA em revisões ([RAISE](https://pmc.ncbi.nlm.nih.gov/articles/PMC12594113/), [PRISMA-trAIce](https://pmc.ncbi.nlm.nih.gov/articles/PMC12694947/), que é uma proposta) | [Origem e referências](../../.claude/skills/revisao-de-escopo/SKILL.md)   |
| `registrar-uso-de-ia` | campos de declaração e relato ([GAIDeT](https://doi.org/10.1080/08989621.2025.2544331), [diretrizes para estudos com modelos de linguagem](https://llm-guidelines.org))                                                                                                                                                                                                                                                                                              | [Origem e referências](../../.claude/skills/registrar-uso-de-ia/SKILL.md) |

Nenhuma dessas diretrizes foi lida como estudo do projeto: antes de citá-las num texto de pesquisa, elas precisam passar por `novo-estudo`, e baixar os arquivos depende de autorização.

## Skills planejadas

| Skill                         | Quando criar                                | Ideias de partida                                                                                                                                                                                                                                                      |
| ----------------------------- | ------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |

## Fontes externas avaliadas

Lidas em páginas públicas em 27/11/2026. **Nenhuma foi instalada nem executada**; o que está na coluna de rede é o que a leitura mostrou, não uma auditoria.

<!-- ia:inicio externos -->

| Fonte externa                                                                                            | Licença                      | Rede e credenciais                                                                     | Decisão                                                                                 |
| -------------------------------------------------------------------------------------------------------- | ---------------------------- | -------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| [Especificação Agent Skills](https://agentskills.io/specification)                                       | Apache-2.0 (repositório)     | não se aplica                                                                          | padrão seguido pelas skills próprias                                                    |
| [llm-guidelines-skill](https://github.com/se-uhd/llm-guidelines-skill)                                   | CC BY 4.0                    | no modo revisão baixa endereços citados no texto                                       | referência para o relato da avaliação                                                   |
| [ASReview LAB](https://github.com/asreview/asreview)                                                     | Apache-2.0                   | aplicação local                                                                        | ideia para a triagem; não instalado                                                     |
| [prisma-systematic-review](https://github.com/prabhakar349/prisma-systematic-review)                     | MIT                          | NCBI e Unpaywall com parâmetro de e-mail                                               | ideia de registro só acrescentado; não instalar                                         |
| [evals-skills](https://github.com/ai-evals-course/evals-skills)                                          | Apache-2.0                   | instalação por npx                                                                     | ideia para a avaliação; não instalado                                                   |
| [Ragas](https://github.com/vibrantlabsai/ragas)                                                          | Apache-2.0                   | telemetria que pode ser desligada; juiz com modelo pede chave                          | ideia para a avaliação; não instalado                                                   |
| [sqlglot](https://github.com/tobymao/sqlglot)                                                            | MIT                          | biblioteca local                                                                       | já usada no verificador de SQL da protótipo                                     |
| [Zotero MCP](https://github.com/54yyyu/zotero-mcp)                                                       | MIT                          | escrita pela API web pede chave; a busca semântica pode enviar texto a serviço externo | avaliar quando a revisão começar                                                        |
| [skill-creator (Anthropic)](https://github.com/anthropics/skills/tree/main/skills/skill-creator)         | Apache-2.0                   | usa a sessão do assistente                                                             | opção para testar skills próprias                                                       |
| [obsidian-skills](https://github.com/obsidianmd/obsidian-skills)                                         | MIT                          | algumas pedem instalação global por npm                                                | não adotar: só serve ao Obsidian                                                        |
| [scientific-agent-skills (K-Dense)](https://github.com/K-Dense-AI/scientific-agent-skills)               | MIT                          | parte usa rede e chaves; uma procura .env em pastas acima                              | não instalar: chaves, rede e pedido de citar a empresa                                  |
| [OpenResearch (alphaXiv)](https://github.com/alphaXiv/OpenResearch)                                      | MIT                          | telemetria por padrão; instalação por curl e sh                                        | não instalar                                                                            |
| [Auto-Empirical-Research-Skills](https://github.com/brycewang-stanford/Auto-Empirical-Research-Skills)   | mista (CC BY-SA 4.0 na raiz) | varia por skill                                                                        | não instalar                                                                            |
| [personal_knowledge_base_bootstrap](https://github.com/PUC-Behring-AI/personal_knowledge_base_bootstrap) | sem licença visível          | o preparo pede nome e e-mail e clona outro repositório                                 | não copiar                                                                              |
| [PEEL3](https://github.com/PUC-Behring-AI/PEEL3)                                                         | GPL-3.0                      | referencia um servidor Voyant                                                          | não adotar; um peel-local citado em outro material não foi encontrado nessa organização |

<!-- ia:fim externos -->

## Veja também

- [Harness da pesquisa](harness.md): onde cada skill está e quem a aciona.
- [Adoção](adocao.md): critério para aceitar uma skill de terceiros.
- [Revisão de escopo](../../.claude/skills/revisao-de-escopo/SKILL.md): a skill mais nova, ainda sem uso.
