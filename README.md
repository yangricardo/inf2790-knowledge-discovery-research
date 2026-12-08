---
titulo: 'Knowledge Discovery Research'
trilha: VISAO
onda: 1
status: rascunho
atualizado: 2026-12-03
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Index
title: "Knowledge Discovery Research"
description: "Esqueleto de um repositório de pesquisa assistida por inteligência artificial (IA): skills para o assistente, rotinas em Python que conferem o que dá para conferir por programa, modelos de documento,…"
tags: ["Documentação"]
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: 9b2d064
x-kdr-autores: ["Leo Lima", "yangricardo"]
# okf:fim
---

# Knowledge Discovery Research

Esqueleto de um repositório de pesquisa assistida por inteligência artificial (IA): skills para o assistente, rotinas
em Python que conferem o que dá para conferir por programa, modelos de documento, diagramas dos fluxos e um site dos
documentos. Acompanha as buscas e o artigo do Grupo 4 da disciplina INF2790, da PUC-Rio, sobre curadoria de dados e
descoberta de conhecimento.

As práticas nasceram num repositório de pesquisa já em andamento, de outro tema. Aqui ficam o método e as ferramentas;
os estudos, os dados e os textos daquela pesquisa não vieram. Os registros (estudos, anotações, verificações, momentos
de uso) começam vazios.

## Por onde começar

| Para | Abra |
|---|---|
| entender o que o assistente pode e não pode fazer | [AGENTS.md](AGENTS.md) |
| saber o que instalar | [Ambiente de trabalho](AMBIENTE.md) |
| escrever um documento | [Convenções](CONVENCOES.md) e [modelos](_modelos) |
| rodar as conferências | [Rotinas](_rotinas/README.md) |
| ver as skills e o que cada uma faz | [Recursos de IA](05-pesquisa/recursos-de-ia/README.md) |
| ver o que o grupo buscou e achou | [Buscas](05-pesquisa/buscas/README.md) e [análise do corpus](05-pesquisa/buscas/analise-do-corpus.md) |
| acompanhar um estudo do PDF à ficha | [Fluxo de estudos](05-pesquisa/fluxo-de-estudos.md) |
| subir o site | [site](site/README.md) |
| ler o artigo do grupo | [publicações](05-pesquisa/publicacoes/README.md) |
| abrir o site publicado ou as pastas do grupo e dos instrutores no Google Drive | [endereços do grupo](05-pesquisa/enderecos-do-grupo.md) |

## Pastas

| Pasta | O que traz |
|---|---|
| `.agents/skills/` | as skills; `.claude/skills/` aponta para elas |
| `01-visao-geral/` | glossário e registro de conflitos, vazios |
| `05-pesquisa/` | buscas, vocabulário, experimentos, recursos de IA, estudos |
| `_modelos/` | modelos de documento |
| `_progresso/` | plano e verificações, vazios |
| `_rotinas/` | rotinas de coerência, de buscas, de leitura de estudos e do envio |
| `diagramas/` | fontes em PlantUML e imagens |
| `referencias-skills/` | endereços de skills de terceiros avaliadas; as cópias não vêm |
| `site/` | site em Docusaurus |

## Primeira conferência

De dentro desta pasta, com Python 3.11 ou mais:

```bash
sh _rotinas/atualizar_derivados.sh --verificar --ci
```

```bash
python3 -I _rotinas/coerencia.py --sem-relatorio
```

## Licença

Ainda não definida. Sem licença, o conteúdo próprio não pode ser reutilizado sem autorização dos autores.

## Veja também

- [Convenções](CONVENCOES.md)
- [Recursos de IA](05-pesquisa/recursos-de-ia/README.md)
