---
name: registrar-buscas
description: "Use em toda busca exploratória que traga fonte, termo ou questão nova (web, base bibliográfica, pesquisa ampla de agente), fora de uma revisão com protocolo: registrar a busca na hora, guardar o bruto e levar o achado à lista de candidatos."
---

# Registrar buscas

Vale para a pesquisa exploratória. Revisão de escopo ou sistemática segue a skill `revisao-de-escopo`, com protocolo antes. Coleta com as fórmulas de `formulas.toml` segue a skill `rodar-buscas-estruturadas`, em que a rotina escreve o registro. Tudo de dentro de `inf2790-knowledge-discovery-research/`. Nunca faça commit.

## Passos

1. **Registro.** `05-pesquisa/buscas/registro-de-buscas.md`; se não existir, crie a partir de `_modelos/registro-de-buscas.md`, com a coluna de protocolo preenchida como `exploratória`, e ligue-o ao índice da pasta.
2. **Na hora da busca**, uma linha: data, fonte, string exata, filtros, quantidade devolvida (`não reportado` se a ferramenta não diz), arquivo bruto, quem rodou, ferramenta e modelo.
3. **Pesquisa ampla de agente:** uma linha por pergunta, com o relatório guardado como saiu. O que ele afirma entra como `[NV]` até ser conferido na fonte.
4. **Termos novos:** procure no [vocabulário](../../../05-pesquisa/vocabulario/README.md). O que não estiver lá entra como candidato; sinônimo proposto não é aprovado.
5. **Fonte, termo ou questão nova:** acrescente em `05-pesquisa/candidatos.toml`, com estado `candidata`, e confira com `python3 -I _rotinas/candidatos.py`. Uma fonte que vá ser usada passa por `novo-estudo` (baixar exige autorização).
6. **Fechar:** `python3 -I _rotinas/coerencia.py --so links,frontmatter`; se houve agente ou modelo, `registrar-uso-de-ia`. Mostre ao autor o que entrou.

## O que NÃO fazer

- Nunca registre depois, de memória: sem a string exata, a linha diz `não reportado`.
- Nunca apague nem reescreva linha: busca refeita é linha nova.
- Nunca chame de revisão sistemática uma busca exploratória.
- Nunca ponha dado pessoal em consulta a serviço externo.

## Origem e referências

Nada foi copiado. Endereço conferido em 2026-11-27; a diretriz não passou por `novo-estudo`.

| Fonte | O que veio dela |
|---|---|
| [PRISMA-S](https://www.prisma-statement.org/prisma-search), extensão para relato das buscas | campos de cada linha |
