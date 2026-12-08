---
titulo: "Caderno de experimentos"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-12-03
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Index
title: "Caderno de experimentos"
description: "Cada ideia sobre agentes, vocabulário e edição é testada neste repositório antes de virar prática. O que for validado segue para um repositório template à parte."
tags: ["Pesquisa"]
x-kdr-criado: 2026-11-28
x-kdr-primeiro-commit: 1065e93
x-kdr-autores: ["Leonardo Lima", "yangricardo"]
# okf:fim
---

# Caderno de experimentos

Cada ideia sobre agentes, vocabulário e edição é testada neste repositório antes de virar prática. O que for validado segue para um repositório template à parte.

Os experimentos foram feitos no repositório de origem. Os arquivos de resultados e as folhas de julgamento que as páginas citam ficaram lá e não vêm aqui.

## Processo

1. **Pergunta e critério antes do teste.** A página da hipótese registra os dois, com a data, antes de qualquer execução.
2. **Script.** Python em `_rotinas/experimentos/`, TypeScript em `site/scripts/experimentos/`. O comando para repetir fica na página.
3. **Resultado.** Medida registrada na página, com os dados em `resultados/` (JSON) e, quando for um número central, no [log de verificações](../../_progresso/verificacoes.md). Resultado negativo também fica.
4. **Decisão do autor:** validada, ajustar ou descartada. A IA sugere; sem resposta, nada é aprovado.
5. **Template.** Só a peça validada é generalizada e copiada, com a origem anotada no template.

Mudar um critério depois de ver o resultado exige registrar a mudança e o motivo na própria página.

## Hipóteses

| Nº | Hipótese | Estado | Fase prevista |
|---|---|---|---|
| 1 | [O mesmo TOML é lido igual por Python e TypeScript e aparece no site](01-toml-python-typescript-site.md) | executada em 28/11: critérios 1 e 3 atendidos, 2 não; decisão: ajustar para um só leitor (Python), a testar por inteiro na fase do vocabulário | 30/11 |
| 2 | [Uma skill serve a várias ferramentas sem duplicar](02-skill-em-varias-ferramentas.md) | executada em 28/11: Claude Code atendido; VS Code com o autor; aguarda decisão | 01 e 02/12 |
| 3 | [Vocabulário bilíngue cruza mais palavras-chave](03-vocabulario-bilingue.md) | executada em 28 e 29/11: primeira rodada: critério 1 atendido (307 contra 157), 2 não (26 de 30, 87%); segunda rodada, com relações e critério estrito: 2 não (4 de 30 o mesmo conceito, 25 relacionados); **encerrada como não validada** em 29/11 | 10 a 16/12 |
| 4 | [Modelo local recupera as palavras declaradas pelo artigo](04-modelo-local-palavras-declaradas.md) | executada em 29/11 com 2 de 3 modelos: `qwen2.5-coder:7b` atende (+11,8 e +15,2 pontos), `gemma3:12b` não (+6,6 e +8,4); o terceiro parou por custo; aguarda decisão | 10 a 16/12 |
| 5 | [Modelo de decisão ajuda a aplicar termos e juntar sinônimos](05-modelo-de-decisao.md) | executada em 29/11: atendida nos sinônimos (`d3:2b`, 27 de 30) e não na aplicação de termo a estudo; confirmação nos sinônimos, com o limiar fixado em 30/11, **suspensa** no mesmo dia com a segunda rodada da 9, sem rótulos; falta a decisão | 10 a 16/12 |
| 6 | [Edição pela web sem surpresa](06-edicao-pela-web.md) | executada em 28/11 em cópias: três critérios atendidos; falta a edição real pela web; aguarda decisão | 03/12 |
| 7 | [Condensação e concordância são checáveis](07-condensacao-e-concordancia.md) | executada em 29/11: os dois critérios atendidos; aguarda decisão | 17 a 19/12 |
| 8 | [Fichas de termo com a contribuição de cada estudo](08-fichas-de-termo.md) | piloto lido e julgado em 29/11: três critérios atendidos, o de fidelidade (28 de 30) com julgamento assistido por IA; ficha proposta, decisão do autor pendente | depois das entregas |
| 9 | [Proximidade de embeddings e pares do mesmo conceito](09-embeddings-mesmo-conceito.md) | executada em 29/11, com o critério aprovado antes dos rótulos: **inconclusiva** (8 pares `sim` em 30, menos que os 10 exigidos; no modelo principal, 5 entre os 10 mais próximos e área 0,73); segunda rodada aprovada em 29/11, com 60 pares novos sorteados e o `d3:2b`, e **suspensa** em 30/11, sem rótulos: o sinônimo não ocorre nos estudos na maior parte dos pares; falta a decisão | 10 a 16/12 |
| 10 | [Listas de candidatas trazem mais obras úteis que o sorteio](10-selecao-de-candidatos.md) | amostra de 60 obras sorteada e critério aprovado pelo autor em 02/12; nenhum caso julgado | depois das entregas |
| 11 | [Novos agrupamentos no espaço latente dos quatro clusters temáticos](11-embeddings-clusters-espaco-latente.md) | executada em 06/12, com o Scopus exportado pelo site: os três critérios atendidos (41 grupos, ruído 20,2%, estabilidade 0,84, independência das bases 0,06; sem o Scopus, também atendidos); os grupos seguem domínios de aplicação mais que os quatro clusters do slide 6; falta a nomeação pelo Grupo 4 e a decisão | 06/12 |

De 04 a 09/12 nada é enviado ao ramo publicado; experimentos podem rodar na máquina.

## Modelos locais

- Ollama 0.40.18, com `gemma3:12b`, `qwen3:14b` e `qwen2.5-coder:7b` instalados em 28/11/2026 e `tev1:0.8b` baixado no mesmo dia `[V]`.
- Modelos de embeddings, que transformam texto em vetor: `qwen3-embedding:0.6b` e `bge-m3`, baixados em 29/11/2026 `[V]`.
- Essa versão também roda modelos de decisão, que respondem sim ou não, escolha ou nota com probabilidade, sem gerar texto `[D]` (notas de versão do Ollama).
- O Ollaya, servidor dedicado a modelos de decisão, não está instalado `[V]`.
- **Só execução local.** Nada com o sufixo `:cloud`, que envia o texto para fora da máquina.
- Cada rodada registra modelo, versão, parâmetros e data (skill `registrar-uso-de-ia`).

## Linha de base

Medida em 28/11/2026 no commit `1914648`, antes de qualquer mudança deste plano `[V]`:

| Checagem | Comando | Resultado |
|---|---|---|
| Arquivos gerados | `sh _rotinas/atualizar_derivados.sh --verificar` | em dia |
| Coerência (modo rápido) | `python3 -I _rotinas/coerencia.py --sem-relatorio` | 0 erros, 120 avisos, 284 informações |
| Testes do site | `npm test`, em `site/` | 39 de 39 |
| Compilação do site | `npm run build`, em `site/` | concluída, 524 páginas |

## Veja também

- [Recursos de IA](../recursos-de-ia/README.md)
- [Skills candidatas](../recursos-de-ia/skills-candidatas.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
