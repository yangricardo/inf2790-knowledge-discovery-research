---
titulo: Diagramas
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-12-03
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Index
title: "Diagramas"
description: "Diagramas em PlantUML: o texto fica aqui e a imagem gerada, em img/. Para refazer, de dentro da raiz do repositório:"
tags: ["Diagramas"]
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: 9b2d064
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Diagramas

Diagramas em PlantUML: o texto fica aqui e a imagem gerada, em `img/`. Para refazer, de dentro da raiz do repositório:

```bash
plantuml -tsvg -nometadata -o img diagramas/*.puml
```

A opção `-nometadata` evita que o SVG leve embutido o texto do diagrama.

| Diagrama | Imagem | Texto |
|---|---|---|
| Fluxo de um estudo de referência: do PDF baixado à ficha de leitura citada pelos documentos | [imagem](img/pm-19-fluxo-de-estudos.svg) | [pm-19-fluxo-de-estudos.puml](pm-19-fluxo-de-estudos.puml) |
| Harness de produção da pesquisa | [imagem](img/pm-25-harness-de-pesquisa.svg) | [pm-25-harness-de-pesquisa.puml](pm-25-harness-de-pesquisa.puml) |
| Skills e rotinas por etapa da pesquisa | [imagem](img/pm-26-skills-por-etapa.svg) | [pm-26-skills-por-etapa.puml](pm-26-skills-por-etapa.puml) |
| Uma norma para todos os agentes: arquivos, skills e comportamentos esperados | [imagem](img/pm-27-padrao-para-agentes.svg) | [pm-27-padrao-para-agentes.puml](pm-27-padrao-para-agentes.puml) |
| Skills do projeto e como uma chama a outra | [imagem](img/pm-28-skills-correlacao.svg) | [pm-28-skills-correlacao.puml](pm-28-skills-correlacao.puml) |
| Comportamentos esperados: começo de sessão, edição pelo GitHub e conflitos | [imagem](img/pm-29-skills-sessao-e-conflitos.svg) | [pm-29-skills-sessao-e-conflitos.puml](pm-29-skills-sessao-e-conflitos.puml) |
| Comportamentos esperados: do estudo novo ao contraste com o relatório | [imagem](img/pm-30-skills-estudos.svg) | [pm-30-skills-estudos.puml](pm-30-skills-estudos.puml) |
| Comportamentos esperados: manter documentos, números e requisitos coerentes | [imagem](img/pm-31-skills-manutencao.svg) | [pm-31-skills-manutencao.puml](pm-31-skills-manutencao.puml) |
| Comportamentos esperados: revisão da literatura e registro do uso de inteligência artificial | [imagem](img/pm-32-skills-registros-de-pesquisa.svg) | [pm-32-skills-registros-de-pesquisa.puml](pm-32-skills-registros-de-pesquisa.puml) |
| Comportamentos esperados: buscas, triagem, resumo e auditoria | [imagem](img/pm-33-skills-metodo.svg) | [pm-33-skills-metodo.puml](pm-33-skills-metodo.puml) |
| Estratégias para saber se dois termos são o mesmo conceito (até 30/11/2026) | [imagem](img/pm-34-equivalencia-estrategias.svg) | [pm-34-equivalencia-estrategias.puml](pm-34-equivalencia-estrategias.puml) |
| Equivalência de termos: a IA sugere e justifica, o autor decide | [imagem](img/pm-35-equivalencia-fluxo.svg) | [pm-35-equivalencia-fluxo.puml](pm-35-equivalencia-fluxo.puml) |
| Buscas estruturadas: das fórmulas ao corpus sem repetidos | [imagem](img/pm-36-buscas-fluxo.svg) | [pm-36-buscas-fluxo.puml](pm-36-buscas-fluxo.puml) |
| Uma coleta pela API: espera, guarda da resposta e retomada | [imagem](img/pm-37-buscas-coleta.svg) | [pm-37-buscas-coleta.puml](pm-37-buscas-coleta.puml) |
| Da busca ao uso: o caminho de um estudo na pesquisa | [imagem](img/pm-38-pesquisa-fluxo-completo.svg) | [pm-38-pesquisa-fluxo-completo.puml](pm-38-pesquisa-fluxo-completo.puml) |
| Uma rodada de buscas: das fórmulas ao envio | [imagem](img/pm-39-buscas-rodada.svg) | [pm-39-buscas-rodada.puml](pm-39-buscas-rodada.puml) |
| Dos registros das bases aos gráficos | [imagem](img/pm-40-buscas-corpus.svg) | [pm-40-buscas-corpus.puml](pm-40-buscas-corpus.puml) |
| Das respostas guardadas à escolha do que ler | [imagem](img/pm-41-biblioteca-candidatas.svg) | [pm-41-biblioteca-candidatas.puml](pm-41-biblioteca-candidatas.puml) |

## Veja também

- [Início](../README.md)
- [Convenções](../CONVENCOES.md)
