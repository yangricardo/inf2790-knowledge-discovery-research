---
titulo: "O que adotar nos processos com IA"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-11-28
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "O que adotar nos processos com IA"
description: "Reflexão feita em 27/11/2026 sobre as skills, rotinas e hábitos do repositório, o material de um grupo da disciplina INF2790 e fontes externas. O material do grupo serve de origem de ideias [D];"
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-11-27
x-kdr-primeiro-commit: 17dd569
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# O que adotar nos processos com IA

Reflexão feita em 27/11/2026 sobre as skills, rotinas e hábitos do repositório, o material de um grupo da disciplina INF2790 e fontes externas. O material do grupo serve de origem de ideias `[D]`; o que ele afirma sem fonte não entra como evidência. Tudo aqui é proposta `[I]` até o autor decidir.

## O que já fazemos bem

- Cada afirmação leva [etiqueta de evidência](../../CONVENCOES.md), e cada medição tem comando no [log de verificações](../../_progresso/verificacoes.md) `[V]`.
- Mudança em lote, download e envio esperam o OK do autor.
- Checagens por programa apontam o que se desfaz sozinho: links, identificadores, números, diagramas, dado pessoal, arquivos gerados `[V]`.
- Os estudos têm origem e soma de verificação, e a extração do texto roda no próprio computador `[V]`.
- Resultado ruim também é registrado: afirmação refutada em pesquisa ampla, modelo local não recomendado para lacunas `[V]`.

## Práticas observadas e destino

| Prática | Já temos? | Destino |
|---|---|---|
| Proveniência de cada nota | em parte: origem do PDF e quem anotou | manter |
| Profundidade de leitura declarada | não há campo; algumas fichas avisam que só o resumo foi lido | próximas fichas |
| Peso da evidência de cada estudo | não | próximas fichas, se a revisão pedir |
| "Não reportado" na extração | só no modelo de protocolo | próximas fichas |
| Números em tabela, com página | sim, conferidos por rotina | manter |
| Separar planejado de executado | sim, nos relatórios | manter no novo artefato |
| Registro de decisões e lacunas | sim | manter |
| Versão dos critérios quando mudam | só no modelo de protocolo | início da revisão |
| Registro de buscas com string, data e contagem | modelo criado, sem uso | início da revisão |
| Teste de recuperação com obras conhecidas | modelo criado, sem uso | início da revisão |
| Critérios antes dos resultados | na skill de revisão, sem uso | início da revisão |
| IA propõe, pessoa decide | sim nas skills; revisão humana das anotações não marcada | marcar o que for relido |
| Verificação independente por votos | usada em pesquisas amplas | manter, sem tratar voto como prova |
| Skills pequenas que param na decisão | sim | manter |
| Auditar e fixar versão de script de terceiro | nada de terceiro instalado; regra não escrita | próxima rodada |

## O que adotar e quando

| O quê | Forma | Quando | Situação em 27/11 |
|---|---|---|---|
| Conferir arquivo gerado contra a fonte | modo `--verificar` dos geradores e regra na rotina de LaTeX | agora | feito |
| Proteger dado pessoal no texto extraído | omissões declaradas, varredura e passo na skill `novo-estudo` | agora | feito |
| PDFs de terceiros fora do git | aviso na rotina de referências e um comando de remoção | agora | aviso feito; a remoção é do autor |
| Coerência sem erro permanente | corrigir ou isentar com justificativa | agora | feito |
| Registro único de decisão em aberto, como a da licença | `propagar-mudanca` mais uma lista de questões abertas | próxima rodada | proposto |
| Cabeçalho padrão das skills, número único de diagrama e regra para skill de terceiro | convenção e checagem | próxima rodada | proposto |
| Confronto das citações da entrega, com quem conferiu | `contrastar-estudo-e-relatorio` | novo relatório | proposto |
| Números do LaTeX ligados a consultas | `atualizar-fatos` | novo relatório | proposto |
| Profundidade de leitura, autoria e "não reportado" nas fichas | modelo de ficha | próximas fichas | proposto |
| Protocolo e registro de buscas | `revisao-de-escopo` | início da revisão | modelos criados |

## O que recusar, e por quê

| Recusa | Motivo |
|---|---|
| Instalar coleções de skills de terceiros | rede, chaves, telemetria, pedidos de citação ou licença ausente, vistos nas [fontes avaliadas](skills.md#fontes-externas-avaliadas); uma instrução externa passa a agir dentro do repositório |
| Mandar texto de estudo ou dado pessoal a serviço externo sem necessidade | privacidade e licença |
| Ativar gancho ou automação sem pedido | efeito que o autor não vê |
| Tratar voto de agentes ou ligação do grafo como prova | são índice e triagem; a fonte precisa ser lida |
| Chamar de revisão sistemática uma busca pontual | não há protocolo, registro nem triagem |

## Preparação para uma revisão

O gatilho é a pesquisa da disciplina INF2790, que pode pedir uma revisão sistemática ou de escopo. Antes da primeira busca, a skill [`revisao-de-escopo`](../../.agents/skills/revisao-de-escopo/SKILL.md) pede decisões que hoje estão em aberto:

1. a pergunta e o tipo de revisão;
2. quem é a segunda pessoa na triagem, ou a declaração de que não há;
3. as obras conhecidas que a busca precisa recuperar;
4. a ferramenta de triagem (planilha ou [ASReview](https://github.com/asreview/asreview));
5. se o protocolo será registrado em repositório público.

As buscas já feitas podem entrar como levantamento preliminar, identificadas assim, sem contar como etapa da revisão `[I]`.

## Veja também

- [Momentos de uso](momentos.md): as lacunas de registro que motivam parte destas ações.
- [Skills por etapa](skills.md): o que existe e o que está planejado.
- [Declaração de uso de IA](uso-de-ia.md): o rascunho para o próximo artefato.
