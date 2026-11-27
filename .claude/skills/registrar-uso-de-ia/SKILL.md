---
name: registrar-uso-de-ia
description: "Use ao fim de uma rodada de trabalho com inteligência artificial (subagentes, pesquisa na web, modelo local, geração de texto, imagem ou código) para registrar data, ferramenta, modelo, tarefa, entradas, saídas, revisão e custo no índice de recursos de IA."
---

# Registrar o uso de inteligência artificial

O índice fica em [`05-pesquisa/recursos-de-ia/`](../../../05-pesquisa/recursos-de-ia/README.md): `recursos.json` é a fonte única, e as tabelas das páginas são geradas. Tudo roda de dentro de `inf2790-knowledge-discovery-research/`, com `python3 -I`. Nunca faça commit.

## Quando

- Depois de uma rodada com subagentes, de uma pesquisa ampla na web, do uso de um modelo local ou da geração de texto, figura ou código que entre no projeto.
- Ao fechar uma sessão em que a inteligência artificial (IA) contribuiu para um documento, uma rotina ou uma decisão.

## Passos

1. **Colete só o que é observável**: data; ferramenta e versão; modelo e esforço, como o programa mostra (sem registro, escreva "não registrado"); quantidade de subagentes; tarefa em uma frase; entradas (arquivos, fontes); saídas (arquivos, commits); revisão (quem conferiu, o que e por amostra de que tamanho); o que foi recusado ou corrigido; tokens ou custo **só se exibidos**.
2. **Buscas bibliográficas** vão também para o registro de buscas (skill `revisao-de-escopo`).
3. **Grave** um item em `momentos` de `recursos.json`, com `evidencia` apontando o arquivo ou commit e a etiqueta `[V]` quando dá para conferir no repositório ou `[D]` quando só há registro fora dele. Ferramenta, rotina ou skill nova entra em `recursos`.
4. **Gere e confira**: `python3 -I _rotinas/indexar_recursos_ia.py` e depois `python3 -I _rotinas/indexar_recursos_ia.py --verificar`.
5. Se o resultado entrou em texto do projeto, atualize o rascunho de declaração em [`uso-de-ia.md`](../../../05-pesquisa/recursos-de-ia/uso-de-ia.md).

## O que NÃO fazer

- Não invente modelo, quantidade, custo ou revisão.
- Não registre dado pessoal, credencial, nome de integrante de grupo nem identificador de pasta compartilhada; não copie conteúdo de registros privados.
- Não marque como revisão humana o que só um agente conferiu.

## Origem e referências

Nada foi copiado; cada fonte inspirou campos do registro. Endereços conferidos em 2026-11-27; nenhuma passou ainda por `novo-estudo`.

| Fonte | O que veio dela |
|---|---|
| [GAIDeT](https://doi.org/10.1080/08989621.2025.2544331), declaração de tarefas delegadas à IA | registrar a tarefa delegada e quem respondeu por ela |
| [Diretrizes para estudos com modelos de linguagem](https://llm-guidelines.org) | modelo, versão, configuração e entradas |
| [RAISE](https://pmc.ncbi.nlm.nih.gov/articles/PMC12594113/) | destacar quando a IA faz ou sugere julgamento |
| [Notícia do CNPq sobre a Portaria 2.664](https://www.gov.br/cnpq/pt-br/assuntos/noticias/cnpq-em-acao/cnpq-publica-portaria-que-institui-politica-de-integridade-na-atividade-cientifica) | declarar ferramenta e finalidade; o texto oficial não foi aberto `[NV]` |
