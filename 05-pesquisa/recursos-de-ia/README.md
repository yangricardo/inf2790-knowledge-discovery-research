---
titulo: 'Recursos de IA na pesquisa'
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-11-29
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Index
title: "Recursos de IA na pesquisa"
description: "Índice e referência cruzada do que usamos de inteligência artificial (IA) e das ferramentas que a cercam nesta pesquisa: o que é cada peça, onde está, quando foi usada e o que ainda falta registrar."
tags: ["Pesquisa"]
x-kdr-criado: 2026-11-27
x-kdr-primeiro-commit: 17dd569
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Recursos de IA na pesquisa

Índice e referência cruzada do que usamos de inteligência artificial (IA) e das ferramentas que a cercam nesta pesquisa: o que é cada peça, onde está, quando foi usada e o que ainda falta registrar. Descreve o processo de produção da pesquisa, não o sistema que ela propõe.

**O que não fizemos.** Até 27/11/2026 **não aplicamos o PRISMA** (diretriz para relatar revisões sistemáticas e suas variantes) **nem fizemos revisão sistemática ou de escopo**. Houve buscas pontuais, descritas em [momentos](momentos.md), e antes dessa data o PRISMA só aparecia em fichas de estudos de terceiros. A skill [`revisao-de-escopo`](../../.agents/skills/revisao-de-escopo/SKILL.md) foi criada para quando uma revisão começar e ainda não foi aplicada.

## Páginas

| Página                                  | Responde a                                                                                      |
| --------------------------------------- | ----------------------------------------------------------------------------------------------- |
| [Harness da pesquisa](harness.md)       | Que skills, rotinas, ferramentas, modelos, conectores e hábitos existem, e quem aciona cada um? |
| [Momentos de uso](momentos.md)          | Quando buscamos, observamos, usamos agentes, o grafo e o RTK, e o que ficou sem registro?       |
| [Skills por etapa](skills.md)           | Qual skill ou rotina serve a cada etapa, e o que há de fora que avaliamos?                      |
| [Relações e comportamentos das skills](comportamentos-das-skills.md) | Como as skills se chamam e o que se espera do agente em cada uma? |
| [Conciliação de métodos](conciliacao-de-metodos.md) | Em cada etapa, o que é nosso, o que há de fora e o que foi aproveitado? |
| [Adoção](adocao.md)                     | O que fazemos bem, o que adotar e quando, o que recusar e por quê?                              |
| [Declaração de uso de IA](uso-de-ia.md) | Rascunho para o próximo artefato escrito                                                        |
| [Skills candidatas](skills-candidatas.md) | Que skills de terceiros foram copiadas para avaliação, de onde, em que versão e sob que licença? |
| [Equivalência de termos](equivalencia-de-termos.md) | Como modelos locais podem sugerir que dois termos são o mesmo conceito, e o que já foi tentado? |
| [Caderno de experimentos](../experimentos/README.md) | Que ideias estão sendo testadas antes de virar prática, e com que critério?              |

A página filtrável do site (`/recursos-ia`) lê o mesmo índice.

## Mapa

![Fontes, skills, rotinas, ferramentas e saídas da produção da pesquisa](../../diagramas/img/pm-25-harness-de-pesquisa.svg)
Fonte: [pm-25-harness-de-pesquisa.puml](../../diagramas/pm-25-harness-de-pesquisa.puml)

## Como ler as etiquetas

| Etiqueta | Nesta área quer dizer                                                                                                                    |
| -------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| `[V]`    | dá para conferir em arquivo, comando ou histórico do repositório                                                                         |
| `[D]`    | consta só em registro fora do repositório (conversa com o assistente, configuração local, serviço externo) e não pode ser conferido aqui |
| `[NV]`   | não verificado                                                                                                                           |

As demais etiquetas seguem as [convenções](../../CONVENCOES.md). Uma linha `[V]` prova que o registro existe, não que o resultado está certo.

## Como atualizar

A fonte única é [`recursos.json`](recursos.json). As tabelas entre marcadores são geradas: edite o JSON e rode, de dentro de `inf2790-knowledge-discovery-research/`:

```bash
python3 -I _rotinas/indexar_recursos_ia.py
```

A mesma rotina com `--verificar` não grava e acusa página desatualizada, caminho inexistente ou recurso citado que não existe. O passo a passo está na skill [`registrar-uso-de-ia`](../../.agents/skills/registrar-uso-de-ia/SKILL.md).

## Veja também

- [Fluxo de estudos](../fluxo-de-estudos.md): do PDF à ficha, com os agentes e modelos de cada rodada.
- [Rotinas do repositório](../../_rotinas/README.md): as checagens de coerência.
- [Grafo de conhecimento](../../_rotinas/GRAFO.md): o que o grafo cobre, o que custa e os limites.
- [Log de verificações](../../_progresso/verificacoes.md): comando e resultado das medições.
