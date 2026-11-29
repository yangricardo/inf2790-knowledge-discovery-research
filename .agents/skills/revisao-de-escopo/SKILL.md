---
name: revisao-de-escopo
description: "Use quando for planejar ou conduzir uma revisão de escopo ou uma revisão sistemática da literatura (protocolo, busca, triagem, extração e relato), registrando cada etapa para que outra pessoa possa conferir e repetir."
---

# Revisão de escopo: do protocolo ao relato

**Situação em 2026-11-27: nunca aplicada neste projeto.** As buscas feitas até aqui foram pontuais e não são revisão sistemática (ver [a área de recursos de IA](../../../05-pesquisa/recursos-de-ia/momentos.md)).

Regra de fundo: cada decisão fica registrada com data, autor e motivo; a inteligência artificial (IA) propõe e **uma pessoa decide**; nada é apagado em silêncio. Tudo roda de dentro de `inf2790-knowledge-discovery-research/`, com `python3 -I`. Nunca faça commit.

## Passos

1. **Pergunta e tipo.** Escreva a pergunta e diga se é revisão de **escopo** (mapear o que existe) ou **sistemática** (responder uma pergunta específica avaliando a evidência). O autor confirma antes de seguir.
2. **Protocolo versionado antes de buscar.** Copie `_modelos/protocolo-de-revisao.md` para `05-pesquisa/revisoes/<nome-curto>/protocolo-v1.md` e preencha pergunta, critérios, fontes, strings, janela, obras-semente, triagem, regra de parada e campos de extração. Protocolo já executado **não se edita**: a mudança vira `protocolo-v2.md`, com justificativa e efeito sobre o que já foi feito. Registro público do protocolo é decisão do autor.
3. **Registro de buscas.** Cada busca é uma linha de `registro-de-buscas.md` (modelo em `_modelos/registro-de-buscas.md`): data, fonte, string exata, filtros, quantidade devolvida, arquivo bruto exportado, quem rodou, ferramenta e modelo quando houver IA. A exportação bruta é guardada sem alteração. Nenhum dado pessoal em consulta externa; não envie e-mail a serviço algum sem pedido do autor.
4. **Teste de recuperação.** As strings precisam devolver as obras-semente. As que faltarem são anotadas e a string é revista em nova versão do protocolo.
5. **Deduplicação.** Por DOI (identificador de objeto digital), depois título, depois título com autor e ano, depois revisão manual; ligue preprint e publicação e registre cada junção.
6. **Triagem em duas fases** (título e resumo; texto completo). A IA pode ordenar e sugerir, com justificativa; quem decide é uma pessoa, e **excluir exige motivo**. Com segundo avaliador, os votos são independentes antes da comparação e a concordância é relatada (skill `triar-em-dupla`); sem segundo avaliador, a limitação é declarada. Se a ordem da triagem for priorizada por aprendizado de máquina, a regra de parada está no protocolo.
7. **Incluídos.** Cada um passa pela skill `novo-estudo` (baixar PDF exige autorização do autor) e ganha ficha.
8. **Extração.** Uma tabela com os campos do protocolo e a página de cada valor. Escreva **"não reportado"** quando o estudo não diz; é diferente de `[NV]` (não conferido).
9. **Contagens por etapa**: identificados, após deduplicação, triados, excluídos por motivo, incluídos. Saem dos registros, nunca digitadas, e **nunca se somam etapas diferentes**. O fluxograma usa esses números.
10. **Relato.** Preencha a lista de conferência da diretriz escolhida (registrada como estudo antes de ser citada), registre o uso de IA com a skill `registrar-uso-de-ia` e rode `python3 -I _rotinas/coerencia.py`. Mostre ao autor o que mudou e dê os comandos de commit, um de cada vez.

## O que NÃO fazer

- Não chame de revisão sistemática, nem cite a diretriz PRISMA, o que não tem protocolo, buscas registradas e fluxo por etapa.
- Não edite um protocolo já executado nem apague registro de busca ou voto.
- Não deixe a IA excluir um estudo sozinha.
- Não cite diretriz ou guia sem conferir na fonte.

## Origem e referências

Nada foi copiado; cada fonte inspirou uma parte. Endereços conferidos em 2026-11-27; nenhuma diretriz passou ainda por `novo-estudo`, e nenhuma ferramenta externa foi instalada.

| Fonte | O que veio dela |
|---|---|
| [PRISMA-ScR](https://www.prisma-statement.org/scoping), extensão da diretriz para revisões de escopo | itens de relato (passo 10) |
| [Manual do JBI, revisões de escopo](https://doi.org/10.46658/JBIMES-24-09) | condução da revisão de escopo |
| [PRISMA-S](https://www.prisma-statement.org/prisma-search), extensão para relato das buscas | registro de buscas (passo 3) |
| [SEGRESS](https://ebse.webspace.durham.ac.uk/reporting/) | adaptação à engenharia de software |
| [RAISE](https://pmc.ncbi.nlm.nih.gov/articles/PMC12594113/), posição conjunta sobre IA em síntese de evidência | relato de IA que sugere julgamentos (passos 6 e 10) |
| [PRISMA-trAIce](https://pmc.ncbi.nlm.nih.gov/articles/PMC12694947/), proposta não endossada | itens candidatos sobre uso de IA |
| [ASReview LAB](https://github.com/asreview/asreview) | triagem priorizada com regra de parada (passo 6) |
| [prisma-systematic-review](https://github.com/prabhakar349/prisma-systematic-review) | decisões só acrescentadas e contagens derivadas do registro |
| Material de um grupo da disciplina INF2790 `[D]` (registro fora do repositório) | protocolo versionado, teste de recuperação, voto independente |
