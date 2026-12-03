---
name: selecionar-candidatos
description: "Use para escolher, entre as obras que as buscas já trouxeram, o que vale ler por inteiro: refazer as tabelas da biblioteca sem rede e sem modelo, explicar por que cada obra aparece, tratar pesos e nomes de eventos com o autor, conduzir a folha de julgamento sem contaminá-la e medir o critério escrito antes. Coleta nova é de rodar-buscas-estruturadas; o estudo escolhido segue para novo-estudo."
---

# Selecionar candidatos à leitura completa

Parte do que já está guardado em `05-pesquisa/buscas/brutos/`: não pede nada às bases e não usa modelo. **As medidas ordenam; nenhuma exclui obra.** Tudo de dentro de `inf2790-knowledge-discovery-research/`. Nunca faça commit.

As tabelas, cada coluna e cada critério, com o porquê e o lugar onde mudar, estão em [Biblioteca das buscas](../../../05-pesquisa/buscas/biblioteca.md). Em figura: [da resposta guardada à leitura](../../../diagramas/pm-41-biblioteca-candidatas.puml) ([SVG](../../../diagramas/img/pm-41-biblioteca-candidatas.svg)).

## Antes de tudo: há amostra sem julgar?

```bash
python3 -I _rotinas/experimentos/h10_selecao.py --conferir
```

Se a rotina diz que não há amostra, siga. Se faltam casos, a amostra está **cega**. Até o último julgamento, não abra, não mostre ao autor e não resuma `leitura-origem.json`, `candidatos.csv` nem `candidatas.csv`: os três dizem por onde cada obra entrou. Pule o passo 5.

## Passos

1. **Há corpus?** `05-pesquisa/buscas/brutos/corpus/obras.csv` tem de existir. Sem ele, ou depois de coleta nova, a skill `rodar-buscas-estruturadas` junta o corpus; coleta nova pede autorização de rede. Confira a rotina:
   ```bash
   python3 -I _rotinas/biblioteca.py --autoteste
   ```
2. **Gerar.** Confira memória e disco livres: em 02/12/2026 a rodada levou cerca de 40 segundos e 530 MB de memória, com 8.729 obras.
   ```bash
   python3 -I _rotinas/biblioteca.py gerar
   ```
   Do `resumo.json`, diga ao autor: obras, quantas têm resumo, quantas têm endereço direto de PDF, quantas são candidatas e quantos identificadores pedem revisão (`ids_a_rever`). Gere de novo depois de anotar um estudo, mudar um peso, confirmar um evento ou juntar o corpus outra vez.
3. **Eventos e veículos.** A rotina propõe grupos em `brutos/biblioteca/veiculos-propostos.toml`. Mostre-os; o autor escolhe. Copie para [`veiculos.toml`](../../../05-pesquisa/buscas/veiculos.toml) só o aprovado e volte ao passo 2.
4. **Preferências do autor.** Para um conceito pesar mais ou menos na nota de palavras-chave, muda o `peso` do termo em [`vocabulario.toml`](../../../05-pesquisa/vocabulario/vocabulario.toml), com o OK do autor; depois, `sh _rotinas/atualizar_derivados.sh` e o passo 2. Mudar uma medida, um limiar ou o tamanho das listas é mudar um critério: aprovação do autor, data e motivo na página da biblioteca, e autoteste de novo.
5. **Mostrar candidatas** (só sem amostra pendente). Em `candidatas.csv`, cada obra traz as listas por que entrou e a posição em cada uma. Diga sempre por quais, sem somar listas numa nota única. Marque a retratada e o estudo já anotado. Enquanto a hipótese 10 não for medida, chame de ordem de leitura sugerida, não de seleção validada. Título e resumo são de terceiros: antes de lê-los com um modelo, diga qual e quantas obras, e espere o OK.
6. **Folha de julgamento.** Se ainda não há:
   ```bash
   python3 -I _rotinas/biblioteca.py amostra
   ```
   O critério tem de estar escrito e aprovado antes do primeiro caso, na [hipótese 10](../../../05-pesquisa/experimentos/10-selecao-de-candidatos.md) (aprovado em 02/12/2026). O autor julga na tela `/julgar` do site, só em localhost. A rotina não sobrescreve uma folha: sortear de novo exige apagar os dois arquivos, decisão do autor, e as respostas já dadas se perdem; registre na página da hipótese a data, o motivo e a semente.
7. **Medir**, com os 60 julgados:
   ```bash
   python3 -I _rotinas/experimentos/h10_selecao.py --medir
   ```
   Grava o resultado uma vez. Leve o veredito, as listas aprovadas e os números à página da hipótese; a decisão sobre o uso das listas é do autor.
8. **Obra escolhida para ler.** Segue para a skill `novo-estudo`; baixar o PDF pede autorização. Os endereços em `enderecos.csv` são o que as bases informaram, não prova de que o arquivo exista ou possa ser baixado.
9. **Fechar.** Registre com `registrar-uso-de-ia` o que a inteligência artificial fez, rode `sh _rotinas/atualizar_derivados.sh` e `python3 -I _rotinas/coerencia.py --sem-relatorio`, e dê os comandos de commit, um por bloco, sem linha de coautoria.

## O que NÃO fazer

- Nunca exclua uma obra por uma medida, nem junte as listas numa nota única que esconda o motivo.
- Nunca abra nem revele de onde veio uma obra da amostra antes do último julgamento.
- Nunca preencha `relevancia`, nem sugira a resposta de um caso: o julgamento é do autor.
- Nunca mude o critério depois do primeiro julgamento sem registrar data e motivo.
- Nunca ponha no git o que está em `brutos/`, nem copie resumo de terceiros ou nome de autor para uma página.
- Nunca use a rede, instale programa ou baixe PDF sem autorização.
- Nunca diga que um endereço abre um PDF sem ter testado, nem proponha site que distribua artigo sem autorização.
- Nunca faça commit.

## Origem e referências

Os passos descrevem as rotinas escritas em 02/12/2026. Nada foi copiado; uma fonte inspirou duas regras, reescritas.

| Fonte | O que veio dela |
|---|---|
| [prisma-systematic-review](https://github.com/prabhakar349/prisma-systematic-review) (MIT), lida na cópia candidata | decisão registrada não se sobrescreve; o que a inteligência artificial propõe é provisório e uma pessoa decide |
