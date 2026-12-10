---
titulo: 'Momentos de uso dos recursos de IA'
trilha: PESQ
onda: 1
status: completo
atualizado: 2026-12-10
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Momentos de uso dos recursos de IA"
description: "Linha do tempo do que aconteceu, organizada por data. Reúne o que tem registro, no repositório [V] ou fora dele [D]. Neste repositório ela começa vazia: cada momento é uma entrada em recursos.json."
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: 9b2d064
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Momentos de uso dos recursos de IA

Linha do tempo do que aconteceu, organizada por data. Reúne o que tem registro, no repositório `[V]` ou fora dele
`[D]`. Neste repositório ela começa vazia: cada momento é uma entrada em [`recursos.json`](recursos.json).

## Linha do tempo

<!-- ia:inicio momentos -->

| Data | Categoria | O que aconteceu | Recursos | Registro |
|---|---|---|---|---|
| 2026-12-08 | leitura e síntese | Extração de 68 estudos por 41 subagentes Claude Haiku (piloto e 39 lotes, 9,3 milhões de tokens exibidos) e síntese preliminar, seção do artigo e bibliografia redigidas pela sessão principal (Claude Sonnet 5.5), sem revisão humana | [conferir_extracao.py](harness.md) | [sintese-preliminar.md](../sintese-preliminar.md) `[D]` |
| 2026-12-08 | leitura e síntese | Reavaliação da nota interna de curadoria contra as fontes pela sessão principal (Claude Sonnet 5.5) e extração dos 26 trabalhos baixados por 20 subagentes Claude Haiku (cerca de 4,5 milhões de tokens exibidos), sem revisão humana | [conferir_extracao.py](harness.md) | [Interno-2026-curadoria-de-dados-moderna.md](../fichas-de-leitura/Interno-2026-curadoria-de-dados-moderna.md) `[D]` |
| 2026-12-08 | leitura e síntese | Classificação de 362 imagens por miniatura pela sessão principal (Claude Sonnet 5.5) e leitura de 103 em tamanho cheio por 4 subagentes Claude Sonnet (cerca de 1,07 milhão de tokens exibidos), sem revisão humana | [avaliar_imagens.py](harness.md) | [figuras-das-fontes-da-nota.md](../figuras-das-fontes-da-nota.md) `[D]` |
| 2026-12-08 | leitura e síntese | Releitura de 38 figuras de fichas sobre arquivos com a transparência reposta, pela sessão principal (Claude Sonnet 5.5), com descarte de 205 imagens e restauração de 5 aprovados pelo autor | [avaliar_imagens.py](harness.md) | [avaliacao.json](../referencias-md/imagens/avaliacao.json) `[V]` |
| 2026-12-08 | leitura e síntese | Extração de 49 estudos que faltavam por subagentes Claude Haiku, acréscimo da extração a 116 fichas e comparação de fichas com extrações e de frases citadas com as fontes | [Claude Haiku](harness.md), [Claude Sonnet](harness.md), [conferir_extracao.py](harness.md), [completar_fichas.py](harness.md) | [coerencia-citacoes-v2.md](../publicacoes/coerencia-citacoes-v2.md) `[V]` |
| 2026-12-08 | leitura e síntese | Revisão da segunda versão do artigo pela sessão principal (Claude Sonnet 5.5): tipos de revisão, triagem e revisão superficial, expressões do corpus, glossário, perfil das referências e apêndice sobre o site | [Claude Sonnet](harness.md), [expressoes_periodo.py](harness.md), [gerar_glossario.py](harness.md), [perfil_referencias.py](harness.md), [preparar_lotes.py](harness.md), [gerar_anexo_ferramentas.py](harness.md) | [README.md](../publicacoes/README.md) `[V]` |
| 2026-12-08 | leitura e síntese | Palavras-chave: as declaradas extraídas por programa e as inferidas propostas por subagentes Claude Haiku para os 112 estudos que não as tinham | [indexar_estudos.py](harness.md), [Claude Haiku](harness.md), [preparar_lotes.py](harness.md) | [anotacoes.json](../referencias-md/anotacoes.json) `[V]` |
| 2026-12-09 | leitura e síntese | Agenda do artigo: termos a acrescentar e a retirar, quatro fórmulas propostas, tópicos em estudo, lacunas, trabalhos futuros, conclusão e título, redigidos com o assistente | [termos_latentes.py](harness.md), [Claude Sonnet](harness.md), [formulas.py](harness.md), [Subagentes do assistente](harness.md) | [futuro.tex](../publicacoes/latex/artigo-outlook-v2/sections/futuro.tex) `[V]` |
| 2026-12-09 | produção e entrega | Padrão visual da PUC-Rio nos dois decks do seminário (30 e 10 min) e versão em Google Slides com animações, gerada por rotina e enviada à pasta do grupo, pela sessão principal (Claude Sonnet 5.5) | [Claude Sonnet](harness.md), [exportar_slides.py](harness.md) | [exportar_slides.py](../publicacoes/apresentacao/seminario-v2/exportar_slides.py) `[V]` |
| 2026-12-09 | produção e entrega | Revisão de clareza e de gráficos candidatos do artigo, em relatório, e quatro slides sobre skills nos dois decks do seminário, com as cópias do Google Slides regeradas, pela sessão principal (Claude Sonnet 5.5) com três subagentes de leitura | [Claude Sonnet](harness.md), [Subagentes do assistente](harness.md), [exportar_slides.py](harness.md) | [revisao-de-clareza-e-graficos-v2.md](../publicacoes/revisao-de-clareza-e-graficos-v2.md) `[V]` |
| 2026-12-09 | produção e entrega | Aplicação dos 19 itens do relatório de clareza e gráficos numa cópia nova do artigo (artigo-outlook-v3), com dois gráficos em TikZ e a correção de um diagrama de skills, pela sessão principal (Claude Sonnet 5.5) | [Claude Sonnet](harness.md), [PlantUML](harness.md) | [revisao-de-clareza-e-graficos-v2.md](../publicacoes/revisao-de-clareza-e-graficos-v2.md) `[V]` |
| 2026-12-09 | produção e entrega | Descrição dos recursos de apoio e da navegação do site na cópia do artigo (artigo-outlook-v3), com uma figura em TikZ, e renomeação dos 74 arquivos .tex pela ordem de aparição, pela sessão principal (Claude Sonnet 5.5) | [Claude Sonnet](harness.md) | [revisao-de-clareza-e-graficos-v2.md](../publicacoes/revisao-de-clareza-e-graficos-v2.md) `[V]` |
| 2026-12-09 | produção e entrega | Segunda rodada de revisão da cópia do artigo (artigo-outlook-v3): datas e período, menções a documentos internos, cinco trechos reescritos, ferramentas do harness com links, testes de hipóteses, 14 capturas novas do site e links das apresentações, pela sessão principal (Claude Sonnet 5.5) | [Claude Sonnet](harness.md), [Subagentes do assistente](harness.md), [Pesquisa ampla com verificação por votos](harness.md), [Docusaurus](harness.md), [PlantUML](harness.md) | [revisao-de-clareza-e-graficos-v2.md](../publicacoes/revisao-de-clareza-e-graficos-v2.md) `[V]` |
| 2026-12-09 | produção e entrega | Revisão de coerência entre números e seções do artigo v3 e das duas apresentações do seminário, pela sessão principal (Claude Sonnet 5.5), sem alterar o artigo nem os decks | [Claude Sonnet](harness.md), [coerencia-artefatos](harness.md) | [revisao-de-coerencia-artigo-v3-e-apresentacoes.md](../publicacoes/revisao-de-coerencia-artigo-v3-e-apresentacoes.md) `[V]` |
| 2026-12-10 | produção e entrega | Aplicação das edições de coerência aprovadas pelo autor: slides do seminário (perfil, skill de anotação, datas, revisão superficial), três trechos do artigo v3 e a rotina do perfil das referências parametrizada, pela sessão principal (Claude Sonnet 5.5) | [Claude Sonnet](harness.md), [coerencia-artefatos](harness.md) | [revisao-de-coerencia-artigo-v3-e-apresentacoes.md](../publicacoes/revisao-de-coerencia-artigo-v3-e-apresentacoes.md) `[V]` |
| 2026-12-10 | produção e entrega | Releitura da afirmação "A ontologia garante?" contra a tese de Medeiros (slide 36) e reescrita do cartão, de uma frase do artigo v3 e de uma linha da síntese preliminar, pela sessão principal (Claude Sonnet 5.5) | [Claude Sonnet](harness.md), [coerencia-artefatos](harness.md) | [revisao-de-coerencia-artigo-v3-e-apresentacoes.md](../publicacoes/revisao-de-coerencia-artigo-v3-e-apresentacoes.md) `[V]` |
| 2026-12-10 | produção e entrega | Slide de disponibilidade com print do site e três códigos QR, nos dois decks, pela sessão principal (Claude Sonnet 5.5) | [Claude Sonnet](harness.md), [gerar_qr.py](harness.md), [exportar_slides.py](harness.md) | [revisao-de-coerencia-artigo-v3-e-apresentacoes.md](../publicacoes/revisao-de-coerencia-artigo-v3-e-apresentacoes.md) `[V]` |
| 2026-12-10 | produção e entrega | Entrada pública do site com o seminário embutido, PDF do artigo no Drive e cartão do PDF no slide, pela sessão principal (Claude Sonnet 5.5) | [Claude Sonnet](harness.md), [Docusaurus](harness.md), [exportar_slides.py](harness.md), [gerar_qr.py](harness.md) | [revisao-de-coerencia-artigo-v3-e-apresentacoes.md](../publicacoes/revisao-de-coerencia-artigo-v3-e-apresentacoes.md) `[V]` |
| 2026-12-10 | produção e entrega | Entregas de 9 para 10 de dezembro: capa dos dois decks, controle e janelas do plano, pela sessão principal (Claude Sonnet 5.5) | [Claude Sonnet](harness.md), [exportar_slides.py](harness.md) | [revisao-de-coerencia-artigo-v3-e-apresentacoes.md](../publicacoes/revisao-de-coerencia-artigo-v3-e-apresentacoes.md) `[V]` |

<!-- ia:fim momentos -->

## Veja também

- [Harness](harness.md)
- [Visão geral dos recursos de IA](README.md)
