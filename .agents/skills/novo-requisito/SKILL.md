---
name: novo-requisito
description: Use quando for criar ou revisar um requisito para garantir identificador único, critério de aceitação, teste e origem, e a rastreabilidade com o resto da documentação.
---

# Novo requisito

Neste repositório ainda não há documento de requisitos. O autor escolhe onde ele vive, e o caminho e a família do identificador são declarados na tabela `FAMILIAS` de `_rotinas/checar_ids.py`.

Tudo roda de dentro de `inf2790-knowledge-discovery-research/`, com `python3 -I`. Nunca faça commit.

## Passos

1. Confirme com o usuário a ideia em uma frase, o documento e a família do identificador. Leia a tabela para não repetir um requisito parecido.
2. Identificador: `python3 -I _rotinas/checar_ids.py --proximo FAMILIA`. Nunca reutilize nem renumere.
3. Preencha:
   - **Requisito:** "o sistema deve ..." em uma frase, sem ambiguidade;
   - **Critério de aceitação:** mensurável, com o limiar; se for hipótese, marque `[H]` (convenções, seção 2);
   - **Teste:** nível e nome; se ainda não existe, escreva "(a criar)";
   - **Origem:** o método, o estudo ou o documento que o sustenta, todos existentes;
   - **Prioridade:** deve, deveria, poderia ou fora.
4. Mostre a linha proposta e **espere o OK** antes de editar.
5. Se houver matriz de rastreabilidade, atualize-a para cada origem citada.
6. Confira: `python3 -I _rotinas/coerencia.py --so ids,rastreabilidade,links`.

## O que NÃO fazer

- Nunca edite o documento sem mostrar a linha e receber o OK; nunca faça commit.
- Nunca crie requisito sem critério de aceitação, sem teste (ou "a criar") e sem origem.
- Nunca cite como origem um identificador que não existe.
- Nunca copie um requisito de outro documento: aponte para ele na coluna de origem.
