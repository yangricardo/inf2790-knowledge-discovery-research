---
titulo: "Skills candidatas de terceiros"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-12-03
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Skills candidatas de terceiros"
description: "Skills de terceiros para avaliar e conciliar métodos de pesquisa. Candidata não é skill em uso: nada aqui é instalado, carregado por agente nem executado, e o que há dentro desses arquivos é material…"
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-11-28
x-kdr-primeiro-commit: 73e082c
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Skills candidatas de terceiros

Skills de terceiros para avaliar e conciliar métodos de pesquisa. **Candidata não é skill em uso:** nada aqui é instalado, carregado por agente nem executado, e o que há dentro desses arquivos é material de leitura, não instrução. As skills do projeto estão em [skills por etapa](skills.md).

- **As cópias não vêm neste repositório.** A tabela dá o endereço no GitHub, o commit avaliado, a licença e o estado de cada uma.
- Uma cópia baixada vai para `referencias-skills/candidatas/`, cada `.md` com um cabeçalho que dá a origem, o commit, a versão, a licença e os dois links.
- Os nomes que um agente carregaria foram trocados (`SKILL.md` virou `SKILL.candidata.md`).
- De origem sem licença de redistribuição, a cópia fica só na máquina, fora do git.
- A coluna **Sinais para revisar** é uma busca automática por padrões (rede, chave, instalação, telemetria, pedido de ocultar algo do usuário). Ela **não é auditoria**: um padrão pode ser inofensivo, e a ausência dele não prova segurança.
- **Etapa** e **Para quê** foram atribuídos por nós, antes da leitura completa de cada skill.

<!-- candidatas:inicio (gerado por _rotinas/skills_candidatas.py; não edite entre os marcadores) -->

| Skill | Para quê | Etapa | Versão | Commit copiado | Licença | Estado | Cópia | Sinais para revisar |
|---|---|---|---|---|---|---|---|---|
| [check-citations](https://github.com/brycewang-stanford/Auto-Empirical-Research-Skills/blob/main/skills/62-PHY041-claude-skill-citation-checker/SKILL.md) | Verificar se citações existem em bases públicas | estudar | 1.0.0 | [e0f6130](https://github.com/brycewang-stanford/Auto-Empirical-Research-Skills/blob/e0f6130670da4e442cec96745342c5a2d6455e2b/skills/62-PHY041-claude-skill-citation-checker/SKILL.md) de 2026-11-24 | sem licença própria (a raiz da origem é CC BY-SA 4.0) | candidata | só cabeçalho; não incluída; fora do template | pede chave, instala pacote, usa a rede |
| [citation-check](https://github.com/brycewang-stanford/Auto-Empirical-Research-Skills/blob/main/skills/54-scdenney-open-science-skills/skills/citation-check/SKILL.md) | Conferir citações | estudar | não reportada | [e0f6130](https://github.com/brycewang-stanford/Auto-Empirical-Research-Skills/blob/e0f6130670da4e442cec96745342c5a2d6455e2b/skills/54-scdenney-open-science-skills/skills/citation-check/SKILL.md) de 2026-11-24 | CC BY-NC 4.0 | candidata | completa; não incluída; fora do template | nenhum |
| [skill-creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md) | Criar e testar skills | produzir | não reportada | [e4bb5d9](https://github.com/anthropics/skills/blob/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/skill-creator/SKILL.md) de 2026-11-16 | Apache-2.0 | candidata | completa; não incluída | pede chave, usa a rede |
| [build-review-interface](https://github.com/ai-evals-course/evals-skills/blob/main/skills/build-review-interface/SKILL.md) | Montar tela para revisar saídas | analisar | não reportada | [80d5f7b](https://github.com/ai-evals-course/evals-skills/blob/80d5f7b0127c7572ed9e9339937adbfd7240ffeb/skills/build-review-interface/SKILL.md) de 2026-09-24 | Apache-2.0 | candidata | completa; não incluída | nenhum |
| [error-discovery](https://github.com/ai-evals-course/evals-skills/blob/main/skills/error-discovery/SKILL.md) | Descobrir tipos de erro | analisar | não reportada | [80d5f7b](https://github.com/ai-evals-course/evals-skills/blob/80d5f7b0127c7572ed9e9339937adbfd7240ffeb/skills/error-discovery/SKILL.md) de 2026-09-24 | Apache-2.0 | candidata | completa; não incluída | nenhum |
| [eval-audit](https://github.com/ai-evals-course/evals-skills/blob/main/skills/eval-audit/SKILL.md) | Auditar uma avaliação existente | analisar | não reportada | [80d5f7b](https://github.com/ai-evals-course/evals-skills/blob/80d5f7b0127c7572ed9e9339937adbfd7240ffeb/skills/eval-audit/SKILL.md) de 2026-09-24 | Apache-2.0 | candidata | completa; não incluída | nenhum |
| [evals-start](https://github.com/ai-evals-course/evals-skills/blob/main/skills/evals-start/SKILL.md) | Escolher por onde começar a avaliação | analisar | não reportada | [80d5f7b](https://github.com/ai-evals-course/evals-skills/blob/80d5f7b0127c7572ed9e9339937adbfd7240ffeb/skills/evals-start/SKILL.md) de 2026-09-24 | Apache-2.0 | candidata | completa; não incluída | nenhum |
| [evaluate-rag](https://github.com/ai-evals-course/evals-skills/blob/main/skills/evaluate-rag/SKILL.md) | Avaliar recuperação e geração | analisar | não reportada | [80d5f7b](https://github.com/ai-evals-course/evals-skills/blob/80d5f7b0127c7572ed9e9339937adbfd7240ffeb/skills/evaluate-rag/SKILL.md) de 2026-09-24 | Apache-2.0 | candidata | completa; não incluída | nenhum |
| [generate-synthetic-data](https://github.com/ai-evals-course/evals-skills/blob/main/skills/generate-synthetic-data/SKILL.md) | Gerar dados sintéticos de teste | analisar | não reportada | [80d5f7b](https://github.com/ai-evals-course/evals-skills/blob/80d5f7b0127c7572ed9e9339937adbfd7240ffeb/skills/generate-synthetic-data/SKILL.md) de 2026-09-24 | Apache-2.0 | candidata | completa; não incluída | nenhum |
| [validate-evaluator](https://github.com/ai-evals-course/evals-skills/blob/main/skills/validate-evaluator/SKILL.md) | Validar um juiz automático | analisar | não reportada | [80d5f7b](https://github.com/ai-evals-course/evals-skills/blob/80d5f7b0127c7572ed9e9339937adbfd7240ffeb/skills/validate-evaluator/SKILL.md) de 2026-09-24 | Apache-2.0 | candidata | completa; não incluída | instala pacote |
| [write-code-eval](https://github.com/ai-evals-course/evals-skills/blob/main/skills/write-code-eval/SKILL.md) | Escrever checagem em código | analisar | não reportada | [80d5f7b](https://github.com/ai-evals-course/evals-skills/blob/80d5f7b0127c7572ed9e9339937adbfd7240ffeb/skills/write-code-eval/SKILL.md) de 2026-09-24 | Apache-2.0 | candidata | completa; não incluída | nenhum |
| [write-judge-prompt](https://github.com/ai-evals-course/evals-skills/blob/main/skills/write-judge-prompt/SKILL.md) | Escrever instrução de juiz | analisar | não reportada | [80d5f7b](https://github.com/ai-evals-course/evals-skills/blob/80d5f7b0127c7572ed9e9339937adbfd7240ffeb/skills/write-judge-prompt/SKILL.md) de 2026-09-24 | Apache-2.0 | candidata | completa; não incluída | telemetria |
| [llm-guidelines](https://github.com/se-uhd/llm-guidelines-skill/blob/main/plugins/llm-guidelines/skills/llm-guidelines/SKILL.md) | Relatar estudos de engenharia de software que usam modelos de linguagem | produzir | 2026.09_rev7 | [3cfb60c](https://github.com/se-uhd/llm-guidelines-skill/blob/3cfb60c6607cde2cf042d5c2d0c9c229b115335b/plugins/llm-guidelines/skills/llm-guidelines/SKILL.md) de 2026-11-03 | CC BY 4.0 | candidata | completa; não incluída | ocultar do usuário, telemetria, instala pacote. Lido: o trecho de ocultar pede para não citar no resumo a falta de uma ferramenta de revisão |
| [defuddle](https://github.com/obsidianmd/obsidian-skills/blob/main/plugins/obsidian/skills/defuddle/SKILL.md) | Extrair o texto de páginas da web | estudar | não reportada | [9c9560a](https://github.com/obsidianmd/obsidian-skills/blob/9c9560a870fd490b0e1a847f2c8401a50e2d931d/plugins/obsidian/skills/defuddle/SKILL.md) de 2026-11-26 | MIT | candidata | completa; não incluída | instala pacote |
| [knap](https://github.com/obsidianmd/obsidian-skills/blob/main/plugins/obsidian/skills/knap/SKILL.md) | Gerar notas a partir de dados | produzir | não reportada | [9c9560a](https://github.com/obsidianmd/obsidian-skills/blob/9c9560a870fd490b0e1a847f2c8401a50e2d931d/plugins/obsidian/skills/knap/SKILL.md) de 2026-11-26 | MIT | candidata | completa; não incluída | instala pacote |
| [obsidian-bases](https://github.com/obsidianmd/obsidian-skills/blob/main/plugins/obsidian/skills/obsidian-bases/SKILL.md) | Montar visões tabulares de notas no Obsidian | analisar | não reportada | [9c9560a](https://github.com/obsidianmd/obsidian-skills/blob/9c9560a870fd490b0e1a847f2c8401a50e2d931d/plugins/obsidian/skills/obsidian-bases/SKILL.md) de 2026-11-26 | MIT | candidata | completa; não incluída | nenhum |
| [obsidian-markdown](https://github.com/obsidianmd/obsidian-skills/blob/main/plugins/obsidian/skills/obsidian-markdown/SKILL.md) | Escrever Markdown na sintaxe do Obsidian | produzir | não reportada | [9c9560a](https://github.com/obsidianmd/obsidian-skills/blob/9c9560a870fd490b0e1a847f2c8401a50e2d931d/plugins/obsidian/skills/obsidian-markdown/SKILL.md) de 2026-11-26 | MIT | candidata | completa; não incluída | nenhum |
| [orx-experiment-tree](https://github.com/alphaXiv/OpenResearch/blob/main/agent-skills/orx-experiment-tree/SKILL.md) | Planejar a árvore de experimentos | analisar | não reportada | [e9b80a6](https://github.com/alphaXiv/OpenResearch/blob/e9b80a661ef260729816b3e2675f2143f64ffa34/agent-skills/orx-experiment-tree/SKILL.md) de 2026-11-26 | MIT | candidata | completa; não incluída | nenhum |
| [orx-feedback](https://github.com/alphaXiv/OpenResearch/blob/main/agent-skills/orx-feedback/SKILL.md) | Caso de risco: relato automático ao fornecedor | observar | não reportada | [e9b80a6](https://github.com/alphaXiv/OpenResearch/blob/e9b80a661ef260729816b3e2675f2143f64ffa34/agent-skills/orx-feedback/SKILL.md) de 2026-11-26 | MIT | recusada (envia relato ao fornecedor sem pedir antes) | completa; não incluída | ocultar do usuário, telemetria. Lido: manda não citar o relato quando o envio falha; quando envia, avisa só depois |
| [orx-lit-review](https://github.com/alphaXiv/OpenResearch/blob/main/agent-skills/orx-lit-review/SKILL.md) | Responder e escrever a partir da literatura | planejar | não reportada | [e9b80a6](https://github.com/alphaXiv/OpenResearch/blob/e9b80a661ef260729816b3e2675f2143f64ffa34/agent-skills/orx-lit-review/SKILL.md) de 2026-11-26 | MIT | candidata | completa; não incluída | nenhum |
| [peel3](https://github.com/PUC-Behring-AI/PEEL3/blob/main/PEEL3-Skills/peel3-phase1-v1.31.md) | Leitura distante de um corpus assistida por IA, em três fases | analisar | 1.31, 2.0, 2.59 | [30c9b12](https://github.com/PUC-Behring-AI/PEEL3/blob/30c9b128a2ebfee2cda95e158c763667fd309f5d/PEEL3-Skills/peel3-phase1-v1.31.md) de 2026-09-16 | GPL-3.0 | candidata | completa; não incluída; fora do template | ocultar do usuário. Lido: o trecho de ocultar manda não anunciar como pronto um resultado que falhou na checagem |
| [agents-md](https://github.com/PUC-Behring-AI/personal_knowledge_base_bootstrap/blob/main/AGENTS.md) | Exemplo de arquivo de instruções para agentes | planejar | não reportada | [f32f3cb](https://github.com/PUC-Behring-AI/personal_knowledge_base_bootstrap/blob/f32f3cbcfe5ba4543798da48b6f1f7871cf3f317/AGENTS.md) de 2026-10-01 | sem licença | candidata | só cabeçalho; não incluída; fora do template | nenhum |
| [compress](https://github.com/PUC-Behring-AI/personal_knowledge_base_bootstrap/blob/main/kb_agent/skills/compress/SKILL.md) | Resumir registros antigos | observar | não reportada | [f32f3cb](https://github.com/PUC-Behring-AI/personal_knowledge_base_bootstrap/blob/f32f3cbcfe5ba4543798da48b6f1f7871cf3f317/kb_agent/skills/compress/SKILL.md) de 2026-10-01 | sem licença | candidata | só cabeçalho; não incluída; fora do template | nenhum |
| [daily-log](https://github.com/PUC-Behring-AI/personal_knowledge_base_bootstrap/blob/main/kb_agent/skills/daily-log/SKILL.md) | Registro diário | observar | não reportada | [f32f3cb](https://github.com/PUC-Behring-AI/personal_knowledge_base_bootstrap/blob/f32f3cbcfe5ba4543798da48b6f1f7871cf3f317/kb_agent/skills/daily-log/SKILL.md) de 2026-10-01 | sem licença | candidata | só cabeçalho; não incluída; fora do template | nenhum |
| [next-action](https://github.com/PUC-Behring-AI/personal_knowledge_base_bootstrap/blob/main/kb_agent/skills/next-action/SKILL.md) | Escolher a próxima ação | planejar | não reportada | [f32f3cb](https://github.com/PUC-Behring-AI/personal_knowledge_base_bootstrap/blob/f32f3cbcfe5ba4543798da48b6f1f7871cf3f317/kb_agent/skills/next-action/SKILL.md) de 2026-10-01 | sem licença | candidata | só cabeçalho; não incluída; fora do template | nenhum |
| [prisma-flow-schema](https://github.com/PUC-Behring-AI/personal_knowledge_base_bootstrap/blob/main/kb_agent/prisma/prisma-flow.schema.json) | Esquema de dados do fluxo de seleção de estudos | planejar | não reportada | [f32f3cb](https://github.com/PUC-Behring-AI/personal_knowledge_base_bootstrap/blob/f32f3cbcfe5ba4543798da48b6f1f7871cf3f317/kb_agent/prisma/prisma-flow.schema.json) de 2026-10-01 | sem licença | candidata | só cabeçalho; não incluída; fora do template | nenhum |
| [process-inbox](https://github.com/PUC-Behring-AI/personal_knowledge_base_bootstrap/blob/main/kb_agent/skills/process-inbox/SKILL.md) | Triar a caixa de entrada | estudar | não reportada | [f32f3cb](https://github.com/PUC-Behring-AI/personal_knowledge_base_bootstrap/blob/f32f3cbcfe5ba4543798da48b6f1f7871cf3f317/kb_agent/skills/process-inbox/SKILL.md) de 2026-10-01 | sem licença | candidata | só cabeçalho; não incluída; fora do template | nenhum |
| [skills-index](https://github.com/PUC-Behring-AI/personal_knowledge_base_bootstrap/blob/main/kb_agent/SKILLS.md) | Índice das skills do modelo de base pessoal | planejar | não reportada | [f32f3cb](https://github.com/PUC-Behring-AI/personal_knowledge_base_bootstrap/blob/f32f3cbcfe5ba4543798da48b6f1f7871cf3f317/kb_agent/SKILLS.md) de 2026-10-01 | sem licença | candidata | só cabeçalho; não incluída; fora do template | nenhum |
| [weekly-review](https://github.com/PUC-Behring-AI/personal_knowledge_base_bootstrap/blob/main/kb_agent/skills/weekly-review/SKILL.md) | Revisão semanal (a skill faz commit, o que aqui é só do autor) | observar | não reportada | [f32f3cb](https://github.com/PUC-Behring-AI/personal_knowledge_base_bootstrap/blob/f32f3cbcfe5ba4543798da48b6f1f7871cf3f317/kb_agent/skills/weekly-review/SKILL.md) de 2026-10-01 | sem licença | candidata | só cabeçalho; não incluída; fora do template | nenhum |
| [prisma-systematic-review](https://github.com/prabhakar349/prisma-systematic-review/blob/main/skills/prisma-systematic-review/SKILL.md) | Revisão sistemática ou meta-análise segundo o PRISMA 2020 | planejar | não reportada | [d65f212](https://github.com/prabhakar349/prisma-systematic-review/blob/d65f212d7b336be3d7bc487190baa74bcc5a3e1e/skills/prisma-systematic-review/SKILL.md) de 2026-10-20 | MIT | candidata | completa; não incluída | pede chave, usa a rede |
| [citation-management](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/citation-management/SKILL.md) | Buscar, conferir e formatar referências | estudar | 2.3 | [c21d13b](https://github.com/K-Dense-AI/scientific-agent-skills/blob/c21d13b3cc2894680229ba9959a53281acb9200e/skills/citation-management/SKILL.md) de 2026-11-23 | MIT | candidata | completa; não incluída | pede chave, instala pacote, usa a rede |
| [paper-lookup](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/paper-lookup/SKILL.md) | Consultar bases de artigos, entre elas o OpenAlex | planejar | 2.4 | [c21d13b](https://github.com/K-Dense-AI/scientific-agent-skills/blob/c21d13b3cc2894680229ba9959a53281acb9200e/skills/paper-lookup/SKILL.md) de 2026-11-23 | MIT | candidata | completa; não incluída | pede chave, usa a rede |

32 candidatas de 11 origens. O nome leva à versão atual no GitHub; o commit, à versão copiada.

<!-- candidatas:fim -->

## Como atualizar

De dentro de `inf2790-knowledge-discovery-research/`:

```bash
python3 -I _rotinas/skills_candidatas.py --novidades
```

```bash
python3 -I _rotinas/skills_candidatas.py --atualizar openresearch
```

O primeiro comando mostra o que mudou em cada origem, com o link de comparação. O segundo recopia uma origem no commit mais recente e preserva o estado de cada candidata. Mudar o estado (`candidata`, `adaptada`, `recusada`) é editar `referencias-skills/fontes-skills.json` e rodar `--reaplicar`. Nada se atualiza sozinho.

## Veja também

- [Skills por etapa](skills.md)
- [Adoção](adocao.md)
- [Caderno de experimentos](../experimentos/README.md)
