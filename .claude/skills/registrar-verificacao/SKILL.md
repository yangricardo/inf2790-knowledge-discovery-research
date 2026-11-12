---
name: registrar-verificacao
description: Use quando uma medição, consulta ou leitura nova virar evidência `[V]` e precisar entrar como a próxima linha L-nn de `_progresso/verificacoes.md`, com a consulta guardada em `testes-locais/` e `fatos.yaml` atualizado.
---

# Registrar uma verificação (L-nn)

Toda afirmação `[V]` de medição precisa de comando reproduzível em `_progresso/verificacoes.md`. Esta skill acrescenta a linha no formato do projeto e mantém `fatos.yaml` e os documentos coerentes.

## Passos

1. Descubra o próximo ID: `python3 -I _rotinas/checar_ids.py --proximo L` (de dentro de `inf2790-knowledge-discovery-research/`). Não renumere linhas existentes.
2. Monte a linha com as quatro colunas da tabela "Execução local" (`| ID | Quando (UTC) | Comando | Resultado |`):
   - **ID**: `Lnn` (duas casas, sem hífen, como as demais);
   - **Quando**: data ISO (`2026-11-12`), com hora UTC quando importar;
   - **Comando**: o que foi rodado, em crases, sem senha, token nem dado pessoal; consultas ao banco só de contagem ou agregadas;
   - **Resultado**: números exatos com separador de milhar brasileiro, as ressalvas e as etiquetas `[V]`, `[I]`, `[NV]` (CONVENCOES.md, seção 2). Diga o que **não** foi testado.
3. Se a consulta ou o script for longo, salve-o em `_progresso/testes-locais/<nome>.sql|.py` e linke na linha: `[nome.sql](testes-locais/nome.sql)`.
4. Mostre a linha proposta ao usuário e **espere o OK**; só então acrescente-a ao fim da tabela (depois da última linha `L..`, antes do texto que a segue).
5. Se o resultado traz um número central, acrescente ou ajuste o item em `_rotinas/fatos.yaml` (nome, valor, data, `fonte: Lnn`, consulta, documentos): ver a skill `atualizar-fatos`.
6. Confira: `python3 -I _rotinas/coerencia.py --so ids,links,fatos,privacidade`. O ID novo deve aparecer como definido e sem salto.

## O que NÃO fazer

- Nunca edite o arquivo sem mostrar a linha e receber o OK; nunca faça commit.
- Nunca reescreva o resultado de uma linha antiga: se estava errado, acrescente uma linha nova e, só com autorização do usuário, anote na antiga "Correção (Lnn)" (como a L59 faz com a L60).
- Nunca registre um número que você não mediu: o que veio de ata, wiki ou memória é `[D]` e não entra aqui.
- Nunca cole nomes de pessoas, CPF/CNPJ, tokens ou strings de conexão.
