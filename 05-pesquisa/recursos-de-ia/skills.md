---
titulo: 'Skills por etapa da pesquisa'
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-02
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

| Etapa | Skills | Rotinas de apoio |
|---|---|---|
| **Planejar e buscar** | [revisao-de-escopo](../../.agents/skills/revisao-de-escopo/SKILL.md), [registrar-buscas](../../.agents/skills/registrar-buscas/SKILL.md), [rodar-buscas-estruturadas](../../.agents/skills/rodar-buscas-estruturadas/SKILL.md), [selecionar-candidatos](../../.agents/skills/selecionar-candidatos/SKILL.md), [triar-em-dupla](../../.agents/skills/triar-em-dupla/SKILL.md) | [candidatos.py](../../_rotinas/candidatos.py), [formulas.py](../../_rotinas/formulas.py), [coletar.py](../../_rotinas/coletar.py), [biblioteca.py](../../_rotinas/biblioteca.py), [expressoes.py](../../_rotinas/expressoes.py) |
| **Registrar e ler estudos** | [novo-estudo](../../.agents/skills/novo-estudo/SKILL.md), [anotar-estudo](../../.agents/skills/anotar-estudo/SKILL.md), [auditar-referencias](../../.agents/skills/auditar-referencias/SKILL.md), [condensar-com-aprovacao](../../.agents/skills/condensar-com-aprovacao/SKILL.md) | [indexar_estudos.py](../../_rotinas/indexar_estudos.py), [fontes_pdf.py](../../_rotinas/fontes_pdf.py), [pdf_para_markdown.py](../../_rotinas/pdf_para_markdown.py), [avaliar_imagens.py](../../_rotinas/avaliar_imagens.py), [anotar_com_ollama.py](../../_rotinas/anotar_com_ollama.py), [skills_candidatas.py](../../_rotinas/skills_candidatas.py), [vocabulario.py](../../_rotinas/vocabulario.py), [propor_sinonimos.py](../../_rotinas/propor_sinonimos.py), [condensacao.py](../../_rotinas/condensacao.py), [termo.py](../../_rotinas/termo.py) |
| **Analisar e sintetizar** | [avaliar-lacuna-e-oportunidade](../../.agents/skills/avaliar-lacuna-e-oportunidade/SKILL.md), [contrastar-estudo-e-relatorio](../../.agents/skills/contrastar-estudo-e-relatorio/SKILL.md), [auditar-adversarialmente](../../.agents/skills/auditar-adversarialmente/SKILL.md) | [atualizar_grafo.sh](../../_rotinas/atualizar_grafo.sh), [concordancia.py](../../_rotinas/concordancia.py), [julgamentos.py e tela /julgar](../../_rotinas/julgamentos.py), [embeddings_pares.py](../../_rotinas/experimentos/embeddings_pares.py), [sugerir_equivalencias.py](../../_rotinas/sugerir_equivalencias.py), [h5_decisao.py](../../_rotinas/experimentos/h5_decisao.py), [h9_segunda.py](../../_rotinas/experimentos/h9_segunda.py), [h10_selecao.py](../../_rotinas/experimentos/h10_selecao.py) |
| **Observar e registrar o processo** | [registrar-verificacao](../../.agents/skills/registrar-verificacao/SKILL.md), [registrar-uso-de-ia](../../.agents/skills/registrar-uso-de-ia/SKILL.md), [iniciar-sessao](../../.agents/skills/iniciar-sessao/SKILL.md) | [indexar_recursos_ia.py](../../_rotinas/indexar_recursos_ia.py), [estado_da_sessao.py](../../_rotinas/estado_da_sessao.py) |

<!-- ia:fim skills-por-etapa -->

## Padrão das skills próprias

Seguem a [especificação Agent Skills](https://agentskills.io/specification) e quatro regras do projeto:

- nome igual ao da pasta, descrição entre aspas com até 1.024 caracteres e menos de 500 linhas;
- passos curtos que param antes de toda decisão do autor;
- uma seção "O que NÃO fazer";
- nas skills criadas a partir de 27/11/2026, uma seção "Origem e referências", com link e o que veio de cada fonte. As anteriores não registram origem externa; a seção entra na próxima revisão de cada uma.

**Criar ou ligar uma skill** é escrever arquivos à mão; nenhuma rotina gera o texto dela. Além da pasta com o `SKILL.md`, entram `[V]`:

- o link em `.claude/skills/`;
- a entrada em [`recursos.json`](recursos.json), de onde [`indexar_recursos_ia.py`](../../_rotinas/indexar_recursos_ia.py) monta o quadro por etapa;
- o nó e uma seta para cada skill citada, no [mapa de correlação](../../diagramas/pm-28-skills-correlacao.puml);
- o bloco "Deve" e "Não deve" num [diagrama de comportamentos](comportamentos-das-skills.md).

Quem confere se tudo bate é [`checar_agentes.py`](../../_rotinas/checar_agentes.py), rodado com os arquivos derivados.

## Referências originais

| Skill                 | O que veio de fora                                                                                                                                                                                                                                                                                                                                                                                                                                                   | Detalhe                                                                   |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| `revisao-de-escopo`   | diretrizes de condução e relato de revisões ([PRISMA-ScR](https://www.prisma-statement.org/scoping), [manual do JBI](https://doi.org/10.46658/JBIMES-24-09), [PRISMA-S](https://www.prisma-statement.org/prisma-search), [SEGRESS](https://ebse.webspace.durham.ac.uk/reporting/)) e de uso de IA em revisões ([RAISE](https://pmc.ncbi.nlm.nih.gov/articles/PMC12594113/), [PRISMA-trAIce](https://pmc.ncbi.nlm.nih.gov/articles/PMC12694947/), que é uma proposta) | [Origem e referências](../../.agents/skills/revisao-de-escopo/SKILL.md)   |
| `registrar-uso-de-ia` | campos de declaração e relato ([GAIDeT](https://doi.org/10.1080/08989621.2025.2544331), [diretrizes para estudos com modelos de linguagem](https://llm-guidelines.org))                                                                                                                                                                                                                                                                                              | [Origem e referências](../../.agents/skills/registrar-uso-de-ia/SKILL.md) |
| `selecionar-candidatos` | duas regras, reescritas, de [prisma-systematic-review](https://github.com/prabhakar349/prisma-systematic-review) (MIT): decisão registrada não se sobrescreve, e o que a IA propõe é provisório | [Origem e referências](../../.agents/skills/selecionar-candidatos/SKILL.md) |

Nenhuma dessas diretrizes foi lida como estudo do projeto: antes de citá-las num texto de pesquisa, elas precisam passar por `novo-estudo`, e baixar os arquivos depende de autorização.

## Skills planejadas

| Skill                         | Quando criar                                | Ideias de partida                                                                                                                                                                                                                                                      |
| ----------------------------- | ------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `obter-pdfs-abertos` | depois de 09/12, com autorização para baixar | os degraus de endereço da [biblioteca das buscas](../buscas/biblioteca.md#critérios-adotados); PDF numa pasta privada do Drive e só o Markdown na máquina |
| `triar-titulo-e-resumo` | depois de medida a [hipótese 10](../experimentos/10-selecao-de-candidatos.md) | sugestão da IA em coluna separada da decisão do autor; skill [`triar-em-dupla`](../../.agents/skills/triar-em-dupla/SKILL.md) |
| `bola-de-neve` e `extrair-dados-do-estudo` | quando houver estudos escolhidos para ler por inteiro | as referências já guardadas nas respostas das buscas; campos de extração do [protocolo de revisão](../../_modelos/protocolo-de-revisao.md) |

## Ajustes pendentes nas skills atuais

Achados em 02/12/2026 e ainda não feitos `[V]`:

| Skill | O que está errado | Ajuste proposto |
|---|---|---|
| [`auditar-referencias`](../../.agents/skills/auditar-referencias/SKILL.md) | o passo 2 aponta para um `.bib` num caminho que não existe | apontar para `05-pesquisa/publicacoes/latex/refs.bib` |
| [`contrastar-estudo-e-relatorio`](../../.agents/skills/contrastar-estudo-e-relatorio/SKILL.md) | deixa editar o relatório com a tabela aprovada, e a [norma](../../AGENTS.md) proíbe alterar os relatórios entregues | excluir os entregues do passo de aplicar |

## Fontes externas avaliadas

Lidas em páginas públicas em 27/11/2026. **Nenhuma foi instalada nem executada**; o que está na coluna de rede é o que a leitura mostrou, não uma auditoria.

<!-- ia:inicio externos -->

| Fonte externa | Licença | Rede e credenciais | Decisão |
|---|---|---|---|
| [Especificação Agent Skills](https://agentskills.io/specification) | Apache-2.0 (repositório) | não se aplica | padrão seguido pelas skills próprias |
| [llm-guidelines-skill](https://github.com/se-uhd/llm-guidelines-skill) | CC BY 4.0 | no modo revisão baixa endereços citados no texto | copiada como candidata, sem o código de terceiros embutido; referência para o relato da avaliação |
| [ASReview LAB](https://github.com/asreview/asreview) | Apache-2.0 | aplicação local | ideia para a triagem; não instalado |
| [prisma-systematic-review](https://github.com/prabhakar349/prisma-systematic-review) | MIT | NCBI e Unpaywall com parâmetro de e-mail | copiada como candidata; ideia de registro só acrescentado; não instalada |
| [evals-skills](https://github.com/ai-evals-course/evals-skills) | Apache-2.0 | instalação por npx | copiadas como candidatas; ideia para a avaliação; não instaladas |
| [Ragas](https://github.com/vibrantlabsai/ragas) | Apache-2.0 | telemetria que pode ser desligada; juiz com modelo pede chave | ideia para a avaliação; não instalado |
| [sqlglot](https://github.com/tobymao/sqlglot) | MIT | biblioteca local | já usada no verificador de SQL da protótipo |
| [Zotero MCP](https://github.com/54yyyu/zotero-mcp) | MIT | escrita pela API web pede chave; a busca semântica pode enviar texto a serviço externo | avaliar quando a revisão começar |
| [skill-creator (Anthropic)](https://github.com/anthropics/skills/tree/main/skills/skill-creator) | Apache-2.0 | usa a sessão do assistente | copiada como candidata; opção para testar skills próprias |
| [obsidian-skills](https://github.com/obsidianmd/obsidian-skills) | MIT | algumas pedem instalação global por npm | quatro copiadas como candidatas: duas sobre a sintaxe do Obsidian, duas sobre extrair e gerar notas; não instaladas |
| [scientific-agent-skills (K-Dense)](https://github.com/K-Dense-AI/scientific-agent-skills) | MIT | parte usa rede e chaves; uma procura .env em pastas acima | duas copiadas como candidatas; não instaladas: chaves, rede e pedido de citar a empresa |
| [OpenResearch (alphaXiv)](https://github.com/alphaXiv/OpenResearch) | MIT | telemetria por padrão; instalação por curl e sh | três copiadas como candidatas, a de relatos marcada como recusada; nada instalado |
| [Auto-Empirical-Research-Skills](https://github.com/brycewang-stanford/Auto-Empirical-Research-Skills) | mista (CC BY-SA 4.0 na raiz) | varia por skill | duas skills de citação como candidatas, uma só com cabeçalho; não instaladas |
| [personal_knowledge_base_bootstrap](https://github.com/PUC-Behring-AI/personal_knowledge_base_bootstrap) | sem licença visível | o preparo pede nome e e-mail e clona outro repositório | sem licença: no repositório só cabeçalho e link; conteúdo local para avaliação |
| [PEEL3](https://github.com/PUC-Behring-AI/PEEL3) | GPL-3.0 | referencia um servidor Voyant | instruções das três fases como candidatas, fora do template (GPL-3.0); não instaladas; um peel-local citado em outro material não foi encontrado nessa organização |

<!-- ia:fim externos -->

## Veja também

- [Relações e comportamentos das skills](comportamentos-das-skills.md): diagramas com o que se espera em cada uma.
- [Harness da pesquisa](harness.md): onde cada skill está e quem a aciona.
- [Adoção](adocao.md): critério para aceitar uma skill de terceiros.
- [Revisão de escopo](../../.agents/skills/revisao-de-escopo/SKILL.md): skill ainda sem uso.
