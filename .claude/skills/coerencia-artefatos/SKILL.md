---
name: coerencia-artefatos
description: Use quando o usuário pedir para checar, auditar ou "manter coerentes" os documentos de inf2790-knowledge-discovery-research (links, IDs, números, front-matter, diagramas, referências, LaTeX, privacidade), ou depois de uma rodada de edições e antes de dar o trabalho por pronto.
---

# Coerência dos artefatos

Roda as dez rotinas de `inf2790-knowledge-discovery-research/_rotinas/` (só leitura), interpreta os achados e propõe a menor correção possível. Explicação completa das rotinas: `_rotinas/README.md`.

## Passos

1. De dentro de `inf2790-knowledge-discovery-research/`, rode `python3 -I _rotinas/coerencia.py` (modo rápido). Use `--completo` só se precisar conferir o banco (`fatos.yaml`) ou compilar o LaTeX, e se o `docker compose` local estiver no ar. Para uma rotina: `--so links,ids`.
2. Leia o resumo do console e o relatório `_progresso/coerencia-relatorio.md` (gerado; contagem por rotina e por severidade, 30 primeiros achados de cada rotina). Para todos os achados de uma rotina: `python3 -I _rotinas/checar_<rotina>.py --tudo`.
3. Separe os achados **novos** (arquivos que você ou outro agente acabou de criar ou editar) das **divergências antigas** (documentos da primeira rodada). Corrija primeiro os ERROS novos; os antigos só se o usuário pedir.
4. Para cada ERRO, mostre ao usuário a correção mínima proposta (arquivo, linha, texto antes e depois) e **espere o OK** antes de editar.
5. Depois das edições aprovadas, rode de novo a rotina que acusou e, ao final, o modo rápido completo. Informe quantos ERROS restam e por quê.

## Correção típica por regra

| Regra | O que costuma resolver |
|---|---|
| `LINK-QUEBRADO`, `ANCORA-INEXISTENTE` | caminho com profundidade `../` errada, arquivo renomeado, título mudado; documento da proposta que ainda não existe |
| `FAIXA-FORA`, `SIMBOLO-FORA-DA-FAIXA` | conferir com `git -C ../projeto-fonte show 0000000:<arquivo> \| sed -n 'A,Bp'` e ajustar a faixa; linhas novas da branch `autor` não valem para o commit fixado |
| `ID-SEM-DEFINICAO`, `ID-DUPLICADO`, `ID-SALTO` | ID digitado errado; definição faltando no arquivo canônico; colisão de prefixo (`M-nn`) |
| `FATO-AUSENTE`, `FATO-DIVERGENTE`, `FATO-BANCO` | número desatualizado: use a skill `atualizar-fatos` |
| `FM-*` | campo faltando ou `atualizado` anterior à última edição (data é decisão do autor) |
| `SVG-DEFASADO`, `SVG-AUSENTE` | `plantuml -tsvg -o img diagramas/<nome>.puml` (de `inf2790-knowledge-discovery-research/`) |
| `PRIV-*` | remover ou mascarar o valor; **nunca** repetir o valor no chat nem em arquivo |
| `ARQUIVO-ALTERADO-CITADO` | o código mudou depois de `0000000`: revisar o documento (skill `propagar-mudanca`) |

## O que NÃO fazer

- Nunca edite um documento sem mostrar a correção e receber o OK do usuário.
- Nunca faça `git commit`, `git push` nem `git add`.
- Nunca edite `atas/`, `projeto-fonte/` ou `projeto-fonte.wiki/`.
- Nunca "resolva" um achado enfraquecendo a regra, apagando o trecho ou trocando ERRO por AVISO; se a regra estiver errada, diga isso ao usuário.
- Nunca imprima valores de segredos ou dados pessoais.
