---
name: novo-requisito
description: Use quando for criar ou revisar um requisito da proposta de pesquisa (RQ-CONS-nn da consulta ou RQ-protótipo-nn da protótipo) para garantir ID único, critério de aceitação, teste e origem (R1 a R4, RQ-DSH, REQ-*), e a rastreabilidade com o resto da documentação.
---

# Novo requisito (RQ-CONS e RQ-protótipo)

## Passos

1. Confirme com o usuário a ideia em uma frase e a que família pertence: `RQ-CONS` (a consulta ao banco) ou `RQ-protótipo` (o resto da protótipo). Verifique se já não existe um requisito parecido (leia a tabela).
2. ID: `python3 -I _rotinas/checar_ids.py --proximo RQ-CONS` (ou `RQ-protótipo`) de dentro de `inf2790-knowledge-discovery-research/`. Nunca reutilize nem renumere um ID.
3. Preencha cada coluna:
   - **Requisito**: "o sistema deve ..." em uma frase, sem ambiguidade;
   - **Critério de aceitação**: mensurável, com o limiar; se for hipótese, marque `[H]` (CONVENCOES.md, seção 2);
   - **Origem**: pelo menos uma referência do método (PerSpecML `O/U/I/M/D nn`, `RAI-x`, `OBn`, `Lu-x`) e os artefatos do projeto que o sustentam (`RQ-DSH-nn`, `REQ-*`, `VAL-nn`, `CQ-*`), todos existentes;
   - **Prio.** (Deve, Deveria, Poderia, Fora) e **Dia** do plano de 10 dias.
4. Mostre a linha proposta e a linha correspondente da matriz 8.5 ("resumo por origem") e **espere o OK** antes de editar.
5. Atualize a matriz 8.5 para cada origem citada (`CONS-nn` ou `protótipo-nn`).
6. Confira: `python3 -I _rotinas/coerencia.py --so ids,rastreabilidade,links`. Não podem restar `RQ-SEM-CRITERIO`, `RQ-SEM-ORIGEM`, `RQ-ORIGEM-INEXISTENTE` nem `MATRIZ-RQ-INEXISTENTE` para o ID novo.

## O que NÃO fazer

- Nunca edite o documento sem mostrar a linha e receber o OK; nunca faça commit.
- Nunca crie requisito sem critério de aceitação, sem teste (ou "a criar") e sem origem.
- Nunca cite como origem um ID que não existe (a rotina acusa `RQ-ORIGEM-INEXISTENTE`).
- Nunca copie um requisito do registro `REQ-*` (01-visao-geral/requisitos) para cá: aponte para ele na coluna Origem.
