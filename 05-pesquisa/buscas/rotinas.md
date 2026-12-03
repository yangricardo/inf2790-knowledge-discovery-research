---
titulo: "Como funcionam as rotinas de busca"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-12-02
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Como funcionam as rotinas de busca"
description: "O que cada rotina das buscas estruturadas faz por dentro: tradução das fórmulas, pedidos às bases, guarda das respostas, importação, corpus sem repetidos e análise."
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-11-30
x-kdr-primeiro-commit: 5bcc9f4
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Como funcionam as rotinas de busca

O que cada rotina das buscas estruturadas faz por dentro: tradução das fórmulas, pedidos às bases, guarda das respostas, importação, corpus sem repetidos e análise. Os comandos de uso estão em [Buscas da pesquisa](README.md).

Esta página descreve o código como estava em 30/11/2026, e o corpus e a análise como estavam em 02/12/2026 `[V]`. O que depende do comportamento de um serviço e ainda não foi visto está em [o que falta confirmar](README.md#o-que-a-primeira-contagem-mostrou-e-o-que-falta-confirmar).

## Visão geral

O caminho inteiro, da busca ao uso e com ícones, está em [Fluxo dos estudos](../fluxo-de-estudos.md#visão-geral-da-busca-ao-uso). Abaixo, só a parte das buscas.

![Fluxo em três raias, autor, rotinas na máquina e bases pela rede: o autor aprova uma versão de fórmula; as rotinas a conferem, geram as consultas e as folhas de relevância; o autor marca a relevância; a coleta segue pela API, com autorização, ou por arquivo exportado e importado; as respostas e a linha do registro são guardadas; o corpus junta os repetidos; o autor decide os casos ambíguos e a versão seguinte](../../diagramas/img/pm-36-buscas-fluxo.svg)

Fonte: [pm-36-buscas-fluxo.puml](../../diagramas/pm-36-buscas-fluxo.puml)

## Uma rodada, passo a passo

Uma rodada vai das fórmulas ao envio da documentação. A ordem está na skill [`rodar-buscas-estruturadas`](../../.agents/skills/rodar-buscas-estruturadas/SKILL.md), que um assistente segue quando o autor pede a rodada; os números do diagrama são os dos passos dela. A skill foi escrita em 02/12/2026, depois das coletas, e ainda não conduziu uma rodada `[V]`.

![Atividade em três raias, autor, assistente e rotinas na máquina, e bases e GitHub pela rede: o autor aprova as fórmulas; o assistente confere sem rede e pede autorização; coleta pela API ou importa o arquivo exportado pelo autor; junta o corpus e analisa; com autorização, lê uma amostra dos resumos de cada termo novo e escreve o sentido e uma proposta, que o autor decide; atualiza o texto, os derivados e o site; o autor faz o commit; o assistente confere a árvore limpa e os gerados numa cópia do último commit; só então o autor envia](../../diagramas/img/pm-39-buscas-rodada.svg)

Fonte: [pm-39-buscas-rodada.puml](../../diagramas/pm-39-buscas-rodada.puml)

Param a rodada, à espera do autor:

| Antes de | O que o autor faz | Por quê |
|---|---|---|
| usar a rede | autoriza bases, fórmulas e custo, e informa as chaves por variável de ambiente | envia dado a um serviço de fora e consome cota |
| ler resumos com um modelo | autoriza o modelo, os termos e quantas obras | títulos e resumos são de terceiros e vão para o modelo; os termos de uso das bases para isso não foram conferidos `[NV]` |
| commit | confere o que mudou e faz o commit | commits são dele ([norma](../../AGENTS.md)) |
| envio | envia a `master` | o envio publica o site |

A relevância dos estudos, os pares ambíguos, as propostas sobre os termos novos, o objetivo de cada fórmula, as buscas sugeridas e a versão seguinte das fórmulas também são decisões dele, e não travam a rodada.

A conferência antes do envio existe porque as outras checagens leem os arquivos do disco: passam mesmo com arquivo fora do commit. [`avaliar_envio.py`](../../_rotinas/avaliar_envio.py) clona o último commit numa pasta descartável e confere ali os arquivos gerados `[V]`. Um caso que só ela mostra: um documento novo ganha os campos de histórico do cabeçalho depois do primeiro commit, e é preciso um segundo commit. Foi o que ocorreu com a página de análise em 02/12/2026 `[V]`.

## As peças

| Arquivo | O que faz | Usa a rede |
|---|---|---|
| [`formulas.py`](../../_rotinas/formulas.py) | lê e confere [`formulas.toml`](formulas.toml), traduz para o OpenAlex, gera as [consultas](consultas.md), mede o vocabulário fora das fórmulas e cria as folhas de relevância | não |
| [`coletar.py`](../../_rotinas/coletar.py) | os comandos `consulta`, `contar`, `coletar`, `retomar`, `importar`, `corpus` e `analisar` | só `contar`, `coletar` e `retomar` |
| [`coleta/consultas.py`](../../_rotinas/coleta/consultas.py) | de uma fórmula, a consulta de cada base | não |
| [`coleta/fontes.py`](../../_rotinas/coleta/fontes.py) | para cada base, como pedir uma página e ler a resposta; o registro comum a todas | não: monta os pedidos |
| [`coleta/rede.py`](../../_rotinas/coleta/rede.py) | envia os pedidos, com intervalo, novas tentativas e proteção das chaves | sim |
| [`coleta/execucao.py`](../../_rotinas/coleta/execucao.py) | a pasta de cada execução, o manifesto e a linha do registro | não |
| [`coleta/importar.py`](../../_rotinas/coleta/importar.py) | lê arquivos CSV, RIS e BibTeX | não |
| [`coleta/corpus.py`](../../_rotinas/coleta/corpus.py) | junta as execuções, agrupa repetidos e confere que estudos foram achados | não |
| [`coleta/analise.py`](../../_rotinas/coleta/analise.py) | conta as obras do corpus e reescreve o trecho gerado da [página de análise](analise-do-corpus.md) | não |
| [`coleta/termos.py`](../../_rotinas/coleta/termos.py) | conta, por texto, os termos das fórmulas nos resultados e os termos dos grupos fora delas | não |
| [`coleta/graficos.py`](../../_rotinas/coleta/graficos.py) | desenha os gráficos em SVG, um formato vetorial | não |
| [`coleta/teste.py`](../../_rotinas/coleta/teste.py) | os casos do `--autoteste` da coleta, com respostas de mentira | não |
| [`julgamentos.py`](../../_rotinas/julgamentos.py) | grava nas folhas as respostas da tela `/julgar` | não |
| [`biblioteca.py`](../../_rotinas/biblioteca.py), com `coleta/identidade.py`, `campos.py`, `selecao.py` e `veiculos.py` | das respostas guardadas, as tabelas para escolher o que ler por inteiro ([biblioteca](biblioteca.md)) | não |
| [`expressoes.py`](../../_rotinas/expressoes.py) | dos títulos e resumos do corpus, [expressões que podem ser termo novo](#expressões-dos-resumos) | não |

## Da fórmula à consulta

### O que o leitor de fórmulas aceita

- Termos soltos ou entre aspas, ligados por `AND` e `OR`, com parênteses. Uma expressão de várias palavras vai entre aspas `[V]`.
- São recusados `NOT`, parêntese ou aspas sem fechamento, curinga com menos de três caracteres antes dele, e `AND` com `OR` no mesmo nível sem parênteses `[V]`. O motivo do último: o Scopus resolve `OR` antes de `AND`, e o OpenAlex, o contrário `[D]`.
- De cada identificador vale a versão de número mais alto. Uma fórmula já usada não se reescreve: acrescenta-se outra versão `[D]` (comentário do arquivo de fórmulas).

### Tradução por base

| Base | Que fórmulas aceita | Como traduz | Período e filtros |
|---|---|---|---|
| Scopus | só as escritas para o Scopus | o corpo vai dentro de `TITLE-ABS-KEY(...)`; cada `LIMIT-TO`, que é do site, vira o campo, como `SUBJAREA(COMP)`, com o idioma em minúsculas | os filtros da fórmula e, com `--bloco`, o de revisões ou o de estudos primários |
| OpenAlex | todas | na linguagem de consulta OQL: palavra solta busca flexões, expressão de várias palavras vira `stemmed "..."`, expressão com curinga vai entre aspas | desde o ano inicial, até o final quando há, em título e resumo; `--com-filtros` acrescenta área e idioma; `--como-escrita` mantém o texto e o filtro de tipo da fórmula feita para ele |
| arXiv | todas | cada termo é procurado no título e no resumo; o curinga vira a lista das formas escritas | datas de envio do ano inicial a 2026; `--com-filtros` restringe às categorias de computação |
| Semantic Scholar | todas | `AND` vira `+`; `OR` vira uma barra vertical; palavra solta com curinga segue como prefixo; em expressão, o curinga vira as formas escritas | intervalo de anos; `--com-filtros` restringe a computação |

A tabela descreve o código `[V]`. Como o arXiv não documenta curinga, e o Semantic Scholar só o aplica a palavra solta `[D]`, cada radical tem a lista de formas escrita em `consultas.py`: `curat*` vira `curation`, `curator`, `curators`, `curating` e `curated`. No Semantic Scholar, uma palavra inteira com curinga dentro de expressão segue só no singular, porque a busca reduz as palavras ao radical. Um radical fora da lista é recusado, para a tradução não sair errada em silêncio `[V]`.

O comando `consulta` mostra o texto que seria enviado, sem usar a rede `[V]`.

## Uma execução de coleta

![Sequência de uma coleta: a rotina traduz a fórmula e confere o pedido antes de criar a pasta; a cada página, o cliente espera o intervalo da base, envia, repete em caso de limite ou falha, e a resposta é guardada como chegou antes de ser lida; ao fim vem a linha no registro; uma coleta incompleta pode ser retomada da posição guardada](../../diagramas/img/pm-37-buscas-coleta.svg)

Fonte: [pm-37-buscas-coleta.puml](../../diagramas/pm-37-buscas-coleta.puml)

### Contar, coletar e retomar

- `contar` faz um pedido de um registro por fórmula, só para saber o total; no Scopus, usa a visão simples. A execução fica marcada como contagem e não entra no corpus `[V]`.
- `coletar` exige `--limite` ou `--tudo`. Para em 40 pedidos (`--max-pedidos`) e mostra o comando que retoma. Com `--limite`, o último pedido encolhe para o que falta; o Semantic Scholar não recebe esse tamanho e pode passar do limite `[V]`.
- Antes de criar a pasta, a rotina monta um pedido sem enviá-lo: falta de chave obrigatória ou fórmula sem tradução param ali `[V]`.
- Cada resposta é guardada antes de ser lida. Se não puder ser lida, fica para exame. Nenhuma é sobrescrita `[V]`.
- A linha no [registro](registro-de-buscas.md) é escrita ao fim, mesmo com erro ou interrupção, desde que alguma resposta tenha chegado. `--quem sem-registro` não grava linha `[V]`.
- `retomar` vale só para coleta pela API ainda incompleta. Continua da posição guardada no manifesto, com as mesmas opções, e acrescenta uma linha de retomada se chegar página nova `[V]`.

### Intervalo e tamanho dos pedidos

| Base | Intervalo mínimo entre pedidos | Registros por pedido | Até onde vai uma consulta |
|---|---|---|---|
| OpenAlex | 1,2 s sem chave; 0,6 s com chave | até 100 | até o fim das páginas |
| arXiv | 3,2 s | até 2.000 | 30.000 registros |
| Scopus | 0,25 s | 25 na visão completa; 200 na simples | 5.000 sem cursor |
| Semantic Scholar | 3 s sem chave; 1,2 s com chave | até 1.000, sem escolha | até o fim das páginas |

São os valores do código `[V]`. Na coleta de 02/12, o OpenAlex aceitou 100 registros por página em consulta OQL `[V]`.

- O intervalo vale também entre fórmulas e entre comandos, porque a hora do último pedido de cada base fica em `brutos/`. Não há trava entre processos: rode uma coleta por vez `[V]`.
- Os códigos 429, 500, 502, 503 e 504 e a falha de conexão são repetidos, até cinco tentativas. A espera é a que o serviço pedir no cabeçalho `Retry-After` ou, sem ele, dobra a cada vez, sempre até 120 s. A cota esgotada do Scopus não é repetida `[V]`.
- No arXiv, uma página vazia no meio do resultado é tratada como erro, não como fim, e a coleta pode ser retomada. Passado o teto de uma consulta, no arXiv ou no Scopus sem cursor, a rotina avisa para dividir por ano ou exportar pelo site `[V]`.
- Se o Scopus não devolver o cursor da página seguinte, a rotina para e pede `--paginacao inicio` `[V]`.

### Chaves e cuidados

- As chaves vêm só de variável de ambiente (`SCOPUS_API_KEY`, `SCOPUS_INSTTOKEN`, `OPENALEX_API_KEY` e `S2_API_KEY`), seguem em cabeçalho e, se aparecerem numa resposta ou mensagem de erro, são trocadas por `OCULTO` `[V]`.
- Só se aceitam endereços `https`; um desvio para outro servidor é recusado, e também uma resposta XML com declaração de entidades `[V]`.

## A pasta de cada execução

```text
05-pesquisa/buscas/
├── brutos/                            fora do git
│   ├── coletas/
│   │   └── <data-hora>-<base>-<fórmula>-v<versão>/
│   │       ├── manifesto.json         consulta, opções, páginas, total e próxima posição
│   │       ├── pagina-0001.json       a resposta como chegou, ou o arquivo importado
│   │       └── registros.jsonl        um registro por linha, no formato comum
│   └── corpus/                        saídas do comando corpus
├── executadas/<execução>.txt          a consulta exata, no git
└── registro-de-buscas.md              uma linha por busca, no git
```

O manifesto guarda, de cada página, o arquivo, o resumo criptográfico SHA-256, o tamanho, o pedido e a hora. O registro comum traz fonte, identificadores (DOI, arXiv, OpenAlex, Scopus e Semantic Scholar), título, autores, ano, data, veículo, resumo, palavras-chave, tipo, idioma e endereço; o DOI é posto em minúsculas, sem o prefixo de endereço, e o número do arXiv, sem a versão `[V]`.

## Importar um arquivo

- Aceita CSV com os nomes de coluna do Scopus e do IEEE Xplore, com o título obrigatório, RIS e BibTeX; um RIS ou BibTeX com outra extensão é reconhecido pelo conteúdo. O texto pode estar em UTF-8 ou Windows-1252 `[V]`.
- Cada arquivo vem de uma só fórmula. A consulta registrada é a de `--consulta-arquivo`; sem ele, presume-se a da fórmula, e o registro diz isso `[V]`.
- Com `--total`, a importação só conta como completa se os registros lidos o alcançarem; sem ele, conta como completa `[V]`.
- O arquivo original é copiado para a pasta da execução `[V]`.

## O corpus sem repetidos

![Caminho dos dados: os registros das coletas e importações são juntados em três critérios, nesta ordem; saem o corpus, com uma linha por obra, e a lista de casos ambíguos para o autor; a análise lê o corpus, as respostas guardadas do OpenAlex, as equivalências de palavras e as fórmulas, e grava os gráficos e as tabelas da página; a rotina de expressões lê o corpus e os termos que temos e grava, fora do git, uma lista que o autor julga](../../diagramas/img/pm-40-buscas-corpus.svg)

Fonte: [pm-40-buscas-corpus.puml](../../diagramas/pm-40-buscas-corpus.puml)

Entram as coletas e importações que trouxeram registros; as contagens ficam de fora `[V]`. A junção segue esta ordem, sem apagar nenhum registro `[V]`:

1. mesmo DOI, número do arXiv ou identificador do Scopus, do OpenAlex ou do Semantic Scholar;
2. mesmo item da mesma base, trazido por duas buscas: identificador, ano e primeiro autor iguais;
3. mesmo título, com pelo menos 20 caracteres e sem contar acentos e pontuação, mesmo sobrenome do primeiro autor e anos com diferença de até um.

Vão para revisão manual os de mesmo título com autor ou ano diferente, ou faltando, e duas versões publicadas com DOIs diferentes `[V]`.

Entre versões de uma obra, a preferida é escolhida nesta ordem: publicada antes de pré-publicação, com DOI, com resumo, da base mais bem colocada (Scopus, OpenAlex, Semantic Scholar, outras e arXiv) e importada antes. A linha da obra completa os campos vazios com os das outras versões `[V]`.

Um estudo do projeto conta como achado quando alguma obra tem o seu DOI, o seu número do arXiv ou o seu título, se tiver pelo menos 20 caracteres, como estão no [índice](../referencias-md/indice.json). As [saídas](README.md#corpus-mestre) trazem a relevância já marcada, e contam como relevantes os estudos centrais e de apoio `[V]`. Nas planilhas geradas, uma célula que começaria uma fórmula ganha um apóstrofo, para não ser executada `[V]`.

## A análise do corpus

[`analise.py`](../../_rotinas/coleta/analise.py) lê os CSV do corpus, as fórmulas, os [grupos de busca](../vocabulario/grupos-de-busca.toml) e as respostas guardadas: do Scopus e do OpenAlex para o veículo, e do OpenAlex para países, instituições, citações, acesso aberto e retratação. Grava os gráficos, desenhados por [`graficos.py`](../../_rotinas/coleta/graficos.py), e o trecho entre os marcadores da [página de análise](analise-do-corpus.md). Nenhum nome de autor entra no resultado `[V]`. Como o corpus fica fora do git, só quem tem as coletas consegue gerar de novo, e a rotina de derivados não a roda `[V]`.

As palavras-chave de autor vêm apenas dos registros do Scopus. As do OpenAlex são atribuídas pela base `[D]`, e as do arXiv são categorias; por isso aparecem em gráficos separados.

"Onde saiu" é decidido pelo veículo, e o tipo de documento só vale quando o veículo não resolve; a regra está em `veiculo_de` e resumida na página de análise `[V]`.

A rotina só conta. O que um termo novo quer dizer é lido depois, nos títulos e resumos, e escrito pelo assistente numa seção da página fora dos marcadores, que a rotina não reescreve `[V]`. Os critérios estão no passo 7 da [skill](../../.agents/skills/rodar-buscas-estruturadas/SKILL.md); a leitura ainda não foi feita nenhuma vez `[V]`.

A sugestão de buscas complementares usa as contagens de [`termos.py`](../../_rotinas/coleta/termos.py) e o [objetivo de cada fórmula](objetivos.toml), escrito pelo autor, no passo 8 da mesma skill. Os objetivos estão vazios e nenhuma sugestão foi feita `[V]`.

## Expressões dos resumos

[`expressoes.py`](../../_rotinas/expressoes.py) procura nos títulos e resumos do corpus expressões de duas ou três palavras que ainda não temos. Não usa rede nem modelo, e a rotina de derivados não a roda `[V]`.

```bash
python3 -I _rotinas/expressoes.py
```

Os arquivos saem em `brutos/expressoes/`, fora do git: um texto com as primeiras de cada grupo, a lista inteira em CSV (valores separados por vírgula) e o resumo em números `[V]`. O texto é `.txt`, e não Markdown, porque as rotinas de derivados leem todo arquivo `.md` do repositório, também o que o git ignora: na primeira rodada, o texto em `.md` entrou no sumário e no índice de termos `[V]`. Há três grupos: expressões novas que autores também declaram como palavra-chave, expressões que contêm um termo que temos e expressões novas pouco ou não declaradas `[V]`.

**A rotina não aprova termo.** Como ela reescreve os arquivos a cada rodada, a decisão do autor vai para o [vocabulário](../vocabulario/README.md), e o que entra lá, aceito ou recusado, deixa de aparecer; ou para a [lista de candidatos](../candidatos.toml), com o tipo `termo` e a própria expressão como título, e então a lista mostra o estado ao lado `[V]`.

Os critérios são escolhas do assistente, sem calibração, que o autor ainda não revisou `[V]`:

| Critério | Adotado | Por quê | Onde mudar |
|---|---|---|---|
| O que se lê | título e resumo, sem os volumes de anais e sem as frases de direitos autorais | volume de anais não é um trabalho, e a frase de direitos não é do assunto | `calcular`, `RODAPE` |
| Tamanho | duas ou três palavras, sem atravessar pontuação | recorte do ensaio que deu origem à rotina | `expressoes` |
| Grafia | sem acento, hífen como espaço, singular, inclusive "-ies" | contar juntas as grafias da mesma expressão | `palavras` |
| Pontas e meio | sem palavra de ligação nem de redação de artigo nas pontas; no meio, "of" e "based" podem ficar | tirar "proposed method" sem perder "knowledge based system" | `FUNCIONAIS`, `DE_BORDA`, `VERBOS` |
| Mínimo | 25 obras | tamanho de lista que ainda se percorre `[I]` | `--minimo` |
| Pedaço | sai o par que, em 80% ou mais das obras, é parte de um mesmo trio | o par e o trio contariam o mesmo conceito duas vezes `[I]` | `PEDACO` |
| Já temos | saem os termos do vocabulário (também os recusados), dos grupos e das fórmulas, e os pedaços deles | só interessa o que falta | `termos_conhecidos` |
| Extensão | contém termo nosso de duas palavras ou mais, ou palavra dos grupos ou das fórmulas | uma palavra solta só do vocabulário, como "term", não diz nada | `relacao_com` |
| Declarada | três obras ou mais a trazem como palavra-chave de autor, que só o Scopus informa | separar termo de qualificador genérico `[I]` | `--declaram` |

Em 03/12/2026, sobre 8.438 obras, saíram 154 expressões novas declaradas, 181 que estendem termo nosso e 1.269 pouco ou não declaradas, 1.014 delas por nenhuma obra `[V]`. Dos 88 termos nossos de duas ou três palavras que passam do mínimo, o filtro manteve 87; perde PROV-O, por causa da letra solta depois do hífen `[V]`. Essa conferência foi usada para ajustar as palavras bloqueadas (a primeira versão perdia seis termos), então não é uma prova independente; e ela não diz se as expressões novas são úteis, o que ninguém julgou ainda `[V]`.

**Limites.** A rotina não junta sinônimos, siglas nem variantes: "generative artificial intelligence" aparece como nova embora "generative AI" já seja termo nosso `[V]`. Palavra única, sigla e expressão de quatro palavras ficam de fora `[V]`. Frequência não é relevância, e o corpus é o que as fórmulas trouxeram, então a lista reflete a busca, não a área `[I]`. Nenhuma skill chama a rotina ainda `[V]`.

## Como a relevância fecha o ciclo

[`formulas.py`](../../_rotinas/formulas.py) com `--preparar-sementes` cria uma folha para o estudo dos slides e outra para a segunda pergunta, com uma entrada por estudo, e depois só acrescenta estudos novos, sem mudar respostas `[V]`. O autor responde na [tela de julgamento](README.md#marcar-a-relevância), e o corpus lê as respostas. Propor a versão seguinte das fórmulas, a partir dos relevantes que escapam, é um passo manual, ainda não feito `[V]`.

## Como conferir

Os três testes rodam sem rede, de dentro de `inf2790-knowledge-discovery-research/`:

```bash
python3 -I _rotinas/formulas.py --autoteste
```

```bash
python3 -I _rotinas/coletar.py --autoteste
```

```bash
python3 -I _rotinas/expressoes.py --autoteste
```

Em 02/12/2026, os dois primeiros terminaram sem falhas, o segundo com 109 casos; em 03/12/2026, o terceiro, com 29 casos `[V]`. A rotina de derivados confere as fórmulas e a página de consultas, mas não roda a coleta `[V]`.

O que se faz com o corpus depois, para escolher o que ler, tem rotina e teste próprios em [biblioteca das buscas](biblioteca.md).

## Veja também

- [Skill `rodar-buscas-estruturadas`](../../.agents/skills/rodar-buscas-estruturadas/SKILL.md)
- [Análise do corpus](analise-do-corpus.md)
- [Buscas da pesquisa](README.md)
- [Consultas prontas para copiar](consultas.md)
- [Registro de buscas](registro-de-buscas.md)
- [Rotinas de coerência](../../_rotinas/README.md#coleta-nas-bases)
