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
x-kdr-criado: 2026-12-02
x-kdr-primeiro-commit: 0f95654
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Biblioteca das buscas e candidatas à leitura

A rotina [`biblioteca.py`](../../_rotinas/biblioteca.py) refaz, do que já está guardado em `brutos/`, as tabelas para escolher o que ler por inteiro. Não usa a rede nem modelo, só a biblioteca padrão do Python, e não pede nada de novo às bases. **As medidas ordenam; nenhuma exclui obra.** Quanto elas prestam ainda será testado na [hipótese 10](../experimentos/10-selecao-de-candidatos.md). A skill [`selecionar-candidatos`](../../.agents/skills/selecionar-candidatos/SKILL.md) conduz o uso.

![Das respostas guardadas e dos arquivos do projeto, a biblioteca monta as tabelas fora do git; delas sai a amostra de 60 obras, que o autor julga na tela local sem saber por que cada uma entrou; uma rotina mede o critério escrito antes, e a obra escolhida segue para a skill de estudo novo](../../diagramas/img/pm-41-biblioteca-candidatas.svg)

Fonte: [pm-41-biblioteca-candidatas.puml](../../diagramas/pm-41-biblioteca-candidatas.puml)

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

Ver quantos casos faltam julgar, sem mostrar as respostas:

```bash
python3 -I _rotinas/experimentos/h10_selecao.py --conferir
```

**Enquanto a amostra não estiver julgada**, não abra `leitura-origem.json`, `candidatos.csv` nem `candidatas.csv`: os três dizem por onde cada obra entrou.

As variáveis de ambiente `BIBLIOTECA_DIR` e `JULGAMENTOS_DIR` trocam a pasta das tabelas e a das folhas, para ensaios.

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

## Rotinas novas e alteradas

Escritas em 02/12/2026, sem revisão do código por outra pessoa. Tudo em Python usa só a biblioteca padrão.

| Rotina nova | O que faz | Lê | Grava |
|---|---|---|---|
| [`biblioteca.py`](../../_rotinas/biblioteca.py) | comandos `gerar`, `amostra` e `--autoteste`; junta as peças abaixo | corpus e respostas em `brutos/`; índice e textos dos estudos; vocabulário, grupos de busca e `veiculos.toml` | `brutos/biblioteca/`; a folha e a origem, em `experimentos/julgamentos/` |
| [`coleta/identidade.py`](../../_rotinas/coleta/identidade.py) | dá a cada obra um identificador que se mantém entre rodadas | registros e o identificador da rodada anterior | nada por conta própria |
| [`coleta/campos.py`](../../_rotinas/coleta/campos.py) | tira das respostas o que o corpus não guarda: citações, referências, endereços, licença e retratação | `brutos/coletas/*/pagina-*.json` | nada |
| [`coleta/selecao.py`](../../_rotinas/coleta/selecao.py) | palavras-chave, frase de contribuição, semelhança e faixa de citação | o que a biblioteca passa | nada |
| [`coleta/veiculos.py`](../../_rotinas/coleta/veiculos.py) | aplica os nomes de evento confirmados e propõe os outros | `veiculos.toml` | nada por conta própria |
| [`coleta/teste_biblioteca.py`](../../_rotinas/coleta/teste_biblioteca.py) | 44 casos do `--autoteste`, com dados inventados | nada | nada |
| [`experimentos/h10_selecao.py`](../../_rotinas/experimentos/h10_selecao.py) | mede a [hipótese 10](../experimentos/10-selecao-de-candidatos.md), só com os 60 casos julgados | a folha e a origem | `experimentos/resultados/10-resultado.json`, uma vez |

| Arquivo alterado | O que mudou |
|---|---|
| [`julgamentos.py`](../../_rotinas/julgamentos.py) | folha nova, de leitura: título, resumo e endereços `https` montados dos identificadores, sem dizer por que a obra entrou |
| [`coleta/corpus.py`](../../_rotinas/coleta/corpus.py) | `recuperados` devolve também todas as obras que correspondem a um estudo |
| [`Julgar.tsx`](../../site/src/julgar/Julgar.tsx) e [o teste](../../site/scripts/testar-julgamentos.test.mts) | a tela mostra uma obra que ainda não é estudo do projeto; um caso de teste a mais |

Em 02/12/2026 os autotestes passaram em Python 3.12 e 3.13, e o site, nos 73 testes `[V]`.

## Skills que conduzem as rotinas

**Nenhuma rotina cria ou altera skill.** A skill é um arquivo de instruções, escrito à mão, que diz ao agente quando rodar cada rotina e onde parar para o autor decidir. O que mudou junto com as rotinas `[V]`:

| Skill | O que mudou em 02/12/2026 | O que ela faz com a biblioteca |
|---|---|---|
| [`selecionar-candidatos`](../../.agents/skills/selecionar-candidatos/SKILL.md) | **criada** | confere se há amostra sem julgar, gera as tabelas, trata eventos e pesos com o autor, mostra candidatas (só sem amostra pendente), conduz o julgamento, mede e passa a obra escolhida adiante |
| [`rodar-buscas-estruturadas`](../../.agents/skills/rodar-buscas-estruturadas/SKILL.md) | **alterada**: o passo 6 avisa que, se o corpus mudou, as tabelas ficam velhas, e manda para a skill nova | entrega o corpus que a biblioteca lê |
| [`novo-estudo`](../../.agents/skills/novo-estudo/SKILL.md) | sem mudança | recebe a obra escolhida para leitura |
| [`registrar-uso-de-ia`](../../.agents/skills/registrar-uso-de-ia/SKILL.md) | sem mudança | registra o que a inteligência artificial fez, no fecho |

A forma de criar e ligar uma skill, as planejadas e os ajustes ainda pendentes estão em [Skills por etapa da pesquisa](../recursos-de-ia/skills.md#padrão-das-skills-próprias).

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

## Critérios adotados

A forma geral (duas notas separadas, listas sem soma, faixas de citação, eventos confirmados à mão e uma amostra julgada antes de usar) estava no plano que o autor aprovou em 02/12/2026 `[D]`. **Os valores são escolhas do assistente, sem calibração e ainda não revistas pelo autor**, fora o critério da [hipótese 10](../experimentos/10-selecao-de-candidatos.md), aprovado em 02/12/2026.

Mudar um valor pede o OK do autor, a data e o motivo nesta página, e o `--autoteste` de novo. A amostra já sorteada continua sendo a das listas antigas: para a hipótese 10 avaliar uma medida nova, é preciso sortear outra vez.

### Identificação das obras

| Adotado | Por quê | Onde mudar |
|---|---|---|
| `obra_id` sai da chave mais forte, nesta ordem: DOI, arXiv, Scopus, OpenAlex, Semantic Scholar; sem nenhuma, título, primeiro autor e ano. DOI de depósito (arXiv, SSRN) vale menos que o da publicação | o `work_id` do corpus se repete em 33 casos `[V]` | `CHAVES` e `DEPOSITOS` em [`identidade.py`](../../_rotinas/coleta/identidade.py) |
| O registro `identificadores.csv` mantém o identificador entre rodadas: numa junção fica o mais antigo; numa separação a parte nova é marcada `rever`; a obra que some, `ausente` | um julgamento não pode trocar de obra | `atribuir`, no mesmo arquivo |
| Estudo já anotado: mesmo DOI, mesmo número do arXiv ou mesmo título de 20 caracteres ou mais; ou título de 30 caracteres e 5 palavras ou mais nos primeiros 1.500 caracteres do texto do estudo | título curto juntaria obras diferentes; a segunda regra pega o estudo que o índice guarda com título traduzido | `TITULO_MINIMO` em [`corpus.py`](../../_rotinas/coleta/corpus.py); `versoes_pelo_texto` e `COMECO_DO_TEXTO` em [`biblioteca.py`](../../_rotinas/biblioteca.py) |

### Palavras-chave e frase de contribuição

| Adotado | Por quê | Onde mudar |
|---|---|---|
| Conceitos: os termos do [vocabulário](../vocabulario/README.md) não recusados (termo em inglês e sinônimos, com 3 letras ou mais) e os termos dos grupos de busca que faltem nele | usar o que o projeto já declarou procurar | [`vocabulario.toml`](../vocabulario/vocabulario.toml) e os grupos de busca |
| Fórmula BM25 (conceito raro vale mais) com título valendo 3, palavras-chave 2 e resumo 1; constantes `k1` 1,2 e `b` 0,75 | são os valores usuais da fórmula; o título diz mais que o resumo `[I]` | `CAMPOS_DE_TEXTO`, `K1` e `B` em [`selecao.py`](../../_rotinas/coleta/selecao.py) |
| Os pontos são multiplicados pelo `peso` do conceito; em 02/12 todos valiam 1 `[V]` | é por onde entra a preferência do autor | `peso` em [`vocabulario.toml`](../vocabulario/vocabulario.toml) |
| Frase de contribuição: as duas primeiras frases do resumo com expressões como "we propose" ou "this paper presents", só em inglês, sem modelo | dá para conferir a olho e não custa nada | `PISTAS` em [`selecao.py`](../../_rotinas/coleta/selecao.py) |

### Semelhança com os estudos anotados

| Adotado | Por quê | Onde mudar |
|---|---|---|
| Da obra: título (contado duas vezes), palavras-chave e resumo. Do estudo: título, palavras-chave oficiais e os primeiros 6.000 caracteres do texto extraído; estudo sem texto não entra | o começo traz título, resumo e introdução; o resto traz referências e tabelas `[I]` | `montar` em [`biblioteca.py`](../../_rotinas/biblioteca.py); `INICIO_DO_ESTUDO` em [`selecao.py`](../../_rotinas/coleta/selecao.py) |
| TF-IDF (a palavra rara pesa mais) e cosseno; palavra presente numa obra só é ignorada, assim como as muito comuns | sem modelo e sem instalação | `vetores` e `PARAR` em [`selecao.py`](../../_rotinas/coleta/selecao.py) |
| Por eixo da proposta vale o estudo mais próximo, e ficam guardados os três; há também "todos os estudos". A obra não se compara com as suas próprias versões | diz o que puxou a obra | `EIXOS` e `semelhancas` em [`selecao.py`](../../_rotinas/coleta/selecao.py); o campo `contribui_para` do índice |

### Citações e listas de candidatas

| Adotado | Por quê | Onde mudar |
|---|---|---|
| Faixa. Obra do ano da coleta ou do anterior: **em ascensão** (topo de 10% da área ou 5 citações por ano) ou **recente**. Mais antiga: **consolidada** (topo de 10% ou 50 citações) ou **sem destaque**. Sem contagem: **sem dado** | obra recente sem citação não é rebaixada | `faixa` em [`selecao.py`](../../_rotinas/coleta/selecao.py) |
| Quando as bases divergem na contagem, no FWCI ou no percentil, vale o maior | cada base enxerga um conjunto diferente de citações `[I]` | `juntar` em [`campos.py`](../../_rotinas/coleta/campos.py) |
| 17 listas, cada uma por uma medida só: 8 de semelhança, 6 de palavras-chave (uma por grupo de busca) e 3 de citação (consolidadas pelo percentil, em ascensão pelas citações por ano, centrais pelas citações dentro do conjunto). 20 obras por lista; valor zero não entra | uma soma de pesos esconderia o motivo e pediria pesos que ninguém mediu | `candidatos` em [`biblioteca.py`](../../_rotinas/biblioteca.py); opção `--n` |
| Volume de anais fica fora das listas. Estudo anotado e obra retratada ficam, marcados | volume não é um trabalho; o resto precisa ser visto | `candidatos`, no mesmo arquivo |

### Eventos e endereços de texto completo

| Adotado | Por quê | Onde mudar |
|---|---|---|
| Só se juntam grafias confirmadas pelo autor; em 02/12 não havia nenhuma `[V]`. A rotina propõe grupos de duas ou mais grafias de nomes de evento, pela sigla ou pelo nome sem ano e ordinal | juntar sozinho erraria sem ninguém ver | [`veiculos.toml`](veiculos.toml); `EVENTO`, `SIGLA` e `RUIDO` em [`veiculos.py`](../../_rotinas/coleta/veiculos.py) |
| Quatro degraus, do mais seguro ao menos: arXiv (reescrito para o servidor próprio para programas), repositório, outro servidor com licença aberta (nas tabelas, "editora"), outro endereço aberto | ordem de tentativa para a fase dos PDFs | `DEGRAUS`, `REPOSITORIO` e `endereco` em [`campos.py`](../../_rotinas/coleta/campos.py) |
| Só entra o que a base marca como de acesso aberto; redirecionador (o endereço do DOI, por exemplo) não conta como PDF | não há prova de que o redirecionador leve ao arquivo | `REDIRECIONADORES` em [`campos.py`](../../_rotinas/coleta/campos.py) |

### Amostra e julgamento

| Adotado | Por quê | Onde mudar |
|---|---|---|
| Pode entrar na amostra a obra com resumo, que não é volume de anais nem estudo anotado | só se julga o que dá para ler e ainda não foi lido | `amostrar` em [`biblioteca.py`](../../_rotinas/biblioteca.py) |
| 15 obras do topo de cada porta (semelhança, palavras-chave e citação), uma de cada lista por vez, e 15 sorteadas do restante; ordem embaralhada, semente 20261202. A sorteada conta só como sorteio, mesmo que apareça numa lista | comparar cada porta com o acaso | opções `--por-porta` e `--semente` |
| Útil é **central** ou **apoio**. Porta aprovada: metade ou mais de úteis e 25 pontos acima do sorteio. Atendida com uma porta aprovada; inconclusiva se o sorteio tiver metade ou mais de úteis ou houver 15 dúvidas ou mais. Medida uma vez, com os 60 julgados | escrito antes do primeiro caso | [hipótese 10](../experimentos/10-selecao-de-candidatos.md) e [`h10_selecao.py`](../../_rotinas/experimentos/h10_selecao.py) |

## Escolhas e limites

- Os pesos, os limiares das faixas, o número de obras por lista e o tamanho do texto de cada estudo são **escolhas, não calibração** `[I]`.
- **Palavra-chave sozinha não seleciona** neste conjunto: serve para explicar e filtrar. Entre as 13 obras que são versões de estudos anotados, a posição mediana pela nota de palavras-chave foi 3.017, e pela semelhança, 509 `[V]`. São poucos casos, quase todos de ontologia `[I]`.
- **Defeito conhecido na semelhança, não corrigido:** a rotina só reconhece letras de a a z e corta as palavras nas acentuadas ("planejamento" vira "amento", "público" vira "blico"). Numa medição avulsa de 02/12/2026, sem rotina no projeto, tirar os acentos antes mudaria de 0 a 3 obras em cada lista de semelhança de 20, levaria as candidatas de 234 para 237 (saem 4, entram 7) e a posição mediana das 13 versões conhecidas, de 509 para 515; 322 obras têm letra acentuada no texto comparado `[V]`. Corrigir muda as listas e pede sortear a amostra de novo, o que custa menos antes do primeiro julgamento `[I]`.
- Estudo em português puxa para cima a semelhança de obras em português, porque as palavras da língua pesam `[I]`.
- O mesmo trabalho publicado em anos diferentes, com o mesmo título, pode continuar como duas obras `[I]`.
- A tela de julgamento acha cada caso só pelo `obra_id`; as chaves guardadas na folha ainda não são usadas `[V]`. Se o corpus mudar e uma junção trocar um identificador, o caso pode não ser achado `[I]`.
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
- [Skills por etapa da pesquisa](../recursos-de-ia/skills.md)
