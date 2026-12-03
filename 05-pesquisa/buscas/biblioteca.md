---
titulo: "Biblioteca das buscas e candidatas à leitura"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-12-02
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Biblioteca das buscas e candidatas à leitura"
description: "A rotina biblioteca.py refaz, do que já está guardado em brutos/, as tabelas para escolher o que ler por inteiro."
tags: ["Pesquisa", "Documento de pesquisa"]
# okf:fim
---

# Biblioteca das buscas e candidatas à leitura

A rotina [`biblioteca.py`](../../_rotinas/biblioteca.py) refaz, do que já está guardado em `brutos/`, as tabelas para escolher o que ler por inteiro. Não usa a rede nem modelo, só a biblioteca padrão do Python, e não pede nada de novo às bases. **As medidas ordenam; nenhuma exclui obra.** Quanto elas prestam ainda será testado na [hipótese 10](../experimentos/10-selecao-de-candidatos.md).

## Como usar

De dentro de `inf2790-knowledge-discovery-research/`, depois do [corpus](README.md#corpus-mestre):

```bash
python3 -I _rotinas/biblioteca.py gerar
```

Mais obras por lista de candidatas (o padrão é 20):

```bash
python3 -I _rotinas/biblioteca.py gerar --n 30
```

Sortear a folha de julgamento (não sobrescreve uma folha que já existe):

```bash
python3 -I _rotinas/biblioteca.py amostra
```

Conferir a rotina, com dados inventados:

```bash
python3 -I _rotinas/biblioteca.py --autoteste
```

As tabelas saem em `brutos/biblioteca/`, fora do git, porque trazem resumos de terceiros. Rodar de novo reescreve todas; os identificadores se mantêm. Numa rodada sobre o corpus de 02/12/2026 a rotina levou cerca de 40 segundos e chegou a 530 MB de memória `[V]`.

## O que saiu em 02/12/2026

Números do arquivo `resumo.json` daquela rodada `[V]`.

| Medida | Valor |
|---|--:|
| Obras | 8.729 |
| Com resumo | 8.066 |
| Com frase de contribuição | 5.177 |
| Com um conceito nosso nessa frase | 3.973 |
| Conceitos procurados / que aparecem | 304 / 222 |
| Com endereço direto de PDF | 3.736 |
| Só com página do artigo | 280 |
| Só com redirecionador (por exemplo, o endereço do DOI) | 1.787 |
| Sem endereço | 2.926 |
| Retratadas | 3 |
| Citadas por 5 ou mais obras do conjunto | 188 |
| Obras de fora citadas por 20 ou mais obras do conjunto | 500 |
| Nomes de veículo / grupos de grafias propostos | 2.991 / 44 |
| Obras que são versão de um estudo anotado (11 estudos) | 13 |
| Obras em alguma lista de candidatas | 234 |

O endereço direto está no arXiv em 1.298 obras, num repositório em 857, numa editora com licença aberta em 1.238 e em outro lugar aberto em 343 (vale o melhor de cada obra) `[V]`. Que o endereço abre e entrega um PDF não foi testado: nada foi baixado `[NV]`.

DOI (identificador digital de objeto) é o identificador público de um artigo; FWCI é a razão entre as citações de uma obra e a média das obras de mesma área, tipo e ano, calculada pelo OpenAlex `[D]`.

## Tabelas

| Arquivo | Uma linha por | Colunas principais |
|---|---|---|
| `obras.csv` | obra | `obra_id`, título, ano, tipo, veículo (original, canônico, sigla), onde saiu, resumo, palavras-chave declaradas, `frases` de contribuição, bases, fórmulas, DOI e outros identificadores, `estudo_anotado`, `degrau_pdf`, faixa de citação, `retratada` |
| `enderecos.csv` | endereço de uma obra | degrau, tipo (`pdf`, `página`, `redirecionador`), endereço, servidor, versão, licença, de que base veio |
| `termos_por_obra.csv` | conceito presente numa obra | conceito, grupos de busca, campos em que aparece, vezes, pontos, se está na frase de contribuição, estado no vocabulário |
| `notas.csv` | obra | nota de palavras-chave (total e por grupo) e, por eixo da proposta, a semelhança e os três estudos mais próximos (`vizinhos_…`) |
| `citacoes.csv` | obra | contagem, FWCI, percentil, topo de 10%, por ano, `citada_no_corpus`, referências, referências em comum com estudos anotados, faixa |
| `externas.csv` | obra de fora do conjunto | identificador no OpenAlex e por quantas obras do conjunto é citada |
| `veiculos.csv` | nome de veículo | nome canônico, sigla, onde saiu, obras, se a equivalência foi confirmada |
| `candidatos.csv` | obra em uma lista | porta, recorte, posição, valor |
| `candidatas.csv` | obra candidata | por quais portas entrou, título, ano, veículo, tipo, faixa, degrau do PDF, DOI |
| `identificadores.csv` | identificador | chaves conhecidas, apelidos (identificadores absorvidos numa junção), data de criação, situação |
| `veiculos-propostos.toml` | grupo de grafias | proposta da rotina, para você confirmar |

## Como cada medida é calculada

- **Identificador da obra (`obra_id`).** Sai da chave mais forte do grupo: DOI da publicação, número do arXiv, registro no Scopus, no OpenAlex ou no Semantic Scholar; sem nenhum, título, primeiro autor e ano. Rodar de novo mantém o identificador; numa junção fica o mais antigo, e numa separação a parte nova é marcada `rever`. O `work_id` do corpus continua nas tabelas, mas se repete em 33 casos `[V]`.
- **Palavras-chave.** Os conceitos são os do [vocabulário](../vocabulario/README.md) (sem os recusados) e os termos dos grupos de busca. A nota segue a fórmula BM25 com peso por campo (título 3, palavras-chave 2, resumo 1), em que o conceito raro vale mais, multiplicada pelo `peso` do conceito no vocabulário. Para mudar a sua preferência, edite o `peso` e rode de novo.
- **Frase de contribuição.** Até duas frases do resumo do tipo "we propose" ou "this paper presents", em inglês, achadas por texto, sem modelo. Resumo em outra língua fica sem frase.
- **Semelhança.** Compara as palavras do título, das palavras-chave e do resumo da obra com o título, as palavras-chave e o começo do texto extraído de cada estudo anotado, pesando mais a palavra rara (a medida TF-IDF, com o cosseno entre os dois). Para cada eixo vale o estudo mais próximo; os eixos vêm do campo `contribui_para` do índice. A obra que é um estudo anotado não se compara consigo mesma.
- **Faixa de citação.** Obra do ano da coleta ou do anterior: **em ascensão** (topo de 10% da área ou 5 citações por ano) ou **recente**, e zero citação não conta contra. Mais antiga: **consolidada** (topo de 10% ou 50 citações) ou **sem destaque**. Sem contagem: **sem dado**.
- **Listas de candidatas.** 17 listas, cada uma por uma medida só: semelhança (os sete eixos e "todos os estudos"), palavras-chave (os seis grupos de busca) e citação (consolidadas, em ascensão e centrais no conjunto). Não há soma de pesos. Volumes de anais ficam nas tabelas e fora das listas.
- **Eventos e veículos.** Só se juntam grafias confirmadas em [`veiculos.toml`](veiculos.toml). A rotina propõe grupos por sigla e por nome sem ano e ordinal.
- **Endereço de texto completo.** Quatro degraus, do mais seguro ao menos: arXiv (pelo servidor próprio para programas), repositório, editora com licença aberta, outro endereço aberto. Só entram endereços que a base marca como de acesso aberto, e o redirecionador não conta como PDF.

## Escolhas e limites

- Os pesos, os limiares das faixas, o número de obras por lista e o tamanho do texto de cada estudo são **escolhas, não calibração** `[I]`.
- **Palavra-chave sozinha não seleciona** neste conjunto: serve para explicar e filtrar. Entre as 13 obras que são versões de estudos anotados, a posição mediana pela nota de palavras-chave foi 3.017, e pela semelhança, 509 `[V]`. São poucos casos, quase todos de ontologia `[I]`.
- Estudo em português puxa para cima a semelhança de obras em português, porque as palavras da língua pesam `[I]`.
- O mesmo trabalho publicado em anos diferentes, com o mesmo título, pode continuar como duas obras `[I]`.
- "Referências em comum" só enxerga os estudos anotados que estão no conjunto.
- O reconhecimento dos estudos anotados depende do índice. A entrada `Autor-2000-estudo-11` tem o número do arXiv de um artigo e o título e o DOI de outro; por isso uma obra que não foi anotada conta como anotada e fica fora da amostra. Falta o autor decidir a correção `[V]`.
- O conjunto é o das fórmulas rodadas: o que elas não acharam não está aqui. As obras de fora mais citadas (`externas.csv`) são uma pista, não um complemento já feito.
- Os vocabulários bilíngues em volta dos termos dos grupos foram propostos por modelo local e estão como candidatos, com peso 1 `[V]`.

## O que não foi feito

A leitura das tabelas no site (painel local, com gráficos) e o download dos PDFs são fases seguintes do plano e pedem nova autorização. Nada foi instalado nem baixado.

## Veja também

- [Buscas da pesquisa](README.md)
- [Como funcionam as rotinas de busca](rotinas.md)
- [Análise do corpus](analise-do-corpus.md)
- [Hipótese 10](../experimentos/10-selecao-de-candidatos.md)
