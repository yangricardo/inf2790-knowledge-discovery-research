---
titulo: "Buscas da pesquisa"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-12-03
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Index
title: "Buscas da pesquisa"
description: "Buscas estruturadas a partir do vocabulário: as fórmulas, de onde se copia cada consulta, o registro do que já foi executado e os estudos que cada fórmula precisa achar. É trabalho exploratório;"
tags: ["Pesquisa"]
x-kdr-criado: 2026-11-30
x-kdr-primeiro-commit: 94e807c
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Buscas da pesquisa

Buscas estruturadas a partir do vocabulário: as fórmulas, de onde se copia cada consulta, o registro do que já foi executado e os estudos que cada fórmula precisa achar. É trabalho exploratório; não há protocolo aprovado nem revisão sistemática.

## Arquivos

| Arquivo | O que é |
|---|---|
| [`formulas.toml`](formulas.toml) | as fórmulas, por versão; a versão 1 é o texto dos slides da disciplina INF2790 `[D]` |
| [Consultas prontas para copiar](consultas.md) | gerada: Scopus, OpenAlex, consultas com os identificadores dos estudos e termos fora das fórmulas |
| [Registro de buscas](registro-de-buscas.md) | uma linha por busca executada |
| [Como funcionam as rotinas](rotinas.md) | o que cada rotina faz por dentro, com os diagramas de fluxo, de sequência e dos dados |
| [Biblioteca e candidatas à leitura](biblioteca.md) | tabelas refeitas das respostas guardadas: identificador estável, endereços de texto completo, palavras-chave, semelhança com os estudos anotados, citações, eventos e listas de candidatas |
| [`veiculos.toml`](veiculos.toml) | grafias de um mesmo evento, confirmadas pelo autor |
| [Skill `rodar-buscas-estruturadas`](../../.agents/skills/rodar-buscas-estruturadas/SKILL.md) | os passos de [uma rodada](rotinas.md#uma-rodada-passo-a-passo), da coleta à conferência antes do envio |
| [Análise do corpus](analise-do-corpus.md) | números e gráficos das obras: deduplicação, bases, anos, tipos, onde saíram, palavras-chave, termos das fórmulas nos resultados e instituições |
| [`objetivos.toml`](objetivos.toml) | o que cada fórmula quer achar, o que entra e o que fica de fora; é o autor que preenche, e a sugestão de buscas complementares depende dele |
| [`equivalencias-de-palavras.toml`](equivalencias-de-palavras.toml) | grafias que os gráficos contam como a mesma palavra-chave; é o autor que edita |
| `graficos/` | gerados: os gráficos da análise, em SVG, um formato vetorial |
| [Expressões do corpus](expressoes-do-corpus.md) | expressões de duas a quatro palavras por número de obras e período, contadas fora do Voyant |
| [Mapas de termos](mapas-de-termos/README.md) | imagens dos mapas do VOSviewer, exploratórios e anteriores à triagem |
| `executadas/` | o texto exato das consultas longas, ligado a cada linha do registro |
| `brutos/` | exportações e respostas das bases, fora do git |

## Ordem do trabalho

| Passo | Quem | Situação em 02/12/2026 |
|---|---|---|
| 1. Fórmulas em um arquivo, conferidas contra o vocabulário | assistente | feito |
| 2. Marcar a relevância dos estudos | autor | sem respostas; a folha não vem neste repositório |
| 3. [Coletar](#coletar) com a versão 1 | autor, ou assistente com a autorização dele | feito em 02/12 nas quatro bases: Scopus (três fórmulas), OpenAlex, arXiv e Semantic Scholar (quatro) |
| 4. [Juntar em um corpus](#corpus-mestre) sem repetidos e com a origem de cada registro | assistente | corpus das quatro bases montado em 02/12: 8.729 obras e 212 pares a revisar |
| 5. Versão 2 das fórmulas, a partir dos estudos relevantes que escapam | assistente propõe, autor aprova | espera o passo 2 |
| 6. Contar termos, classificar nas categorias e exportar para Voyant e VOSviewer | assistente, autor revisa | em 02/12, só a contagem de palavras-chave e dos termos das fórmulas e dos grupos, na [análise do corpus](analise-do-corpus.md); em 03/12, o corpus foi levado ao [Voyant da PUC-Rio](https://voyant.inf.puc-rio.br/?corpus=52616b31f8e03f5f559412c1d9aebac0&stopList=keywords-6f0e834c9d11a5cc0a8d31931078506f) como documento único, com a rotina `voyant.py` `[V]`; classificação nas categorias e VOSviewer não iniciados |

## Marcar a relevância

Na tela `/julgar` do site em localhost ([como abrir](../../_rotinas/README.md#julgamento-de-amostras)) há uma folha para o estudo dos slides, com uma entrada por estudo do índice. Neste repositório a folha ainda não existe: `--preparar-sementes`, em [Fórmulas](#fórmulas), a cria em [`julgamentos/`](../experimentos/julgamentos/README.md) quando o índice tiver estudos.

As respostas são `central` (responde à pergunta), `apoio` (sustenta método ou contexto), `periférico` (não entra na síntese), `fora` e `dúvida`. As três primeiras seguem a classificação dos slides. A tela não mostra quais fórmulas acham cada estudo, para a resposta não ser influenciada por isso. Os estudos centrais e de apoio são as sementes que cada fórmula precisa recuperar.

## Totais por base

As quatro bases foram coletadas por inteiro em 02/12/2026, com a autorização do autor ([registro](registro-de-buscas.md)) `[V]`. As contagens de 30/11, um pedido por fórmula, diferem desses totais em até 9 registros `[V]`.

| Fórmula | Scopus, relatado nos slides `[D]` | Scopus | OpenAlex | arXiv | Semantic Scholar |
|---|--:|--:|--:|--:|--:|
| `scopus-ciclo` | 538 | 548 | 1.094 | 79 | 485 |
| `scopus-arquiteturas` | 1.320 | 1.346 | 3.127 | 705 | 1.744 |
| `scopus-lacunas` | 1.058 | 1.080 | 2.092 | 328 | 1.270 |
| `openalex-serie` | não reportado | não se aplica | 1.584 | 204 | 1.062 |

As coletas somam 16.773 registros: 2.999 do Scopus, com a primeira página de 01/12, 7.897 do OpenAlex, 1.316 do arXiv e 4.561 do Semantic Scholar. O [corpus](#corpus-mestre) os reduz a 8.729 obras, com 212 pares para revisão manual `[V]`. Das obras, 4.334 vêm de uma só base e 663 não têm resumo em nenhuma `[V]`. Entre os 2.858 identificadores distintos do Scopus há 291 do tipo "Conference Review", todos sem autor, e 2 do tipo "Retracted" `[V]`. O primeiro tipo costuma ser o registro do volume de anais, e não de um estudo `[I]`. Excluí-los é decisão da triagem, ainda não feita.

As colunas não se comparam diretamente `[I]`: no OpenAlex, no arXiv e no Semantic Scholar não há filtro de área nem de idioma, os campos pesquisados são título e resumo, e cada base trata as flexões a seu modo. O ano final também difere: no Scopus e no OpenAlex, as três primeiras fórmulas não o fixam, e 110 obras do corpus são datadas de 2027; no arXiv e no Semantic Scholar, a tradução termina em 2026 `[V]`. As fórmulas se sobrepõem, então os totais não se somam.

Dados do [Semantic Scholar](https://www.semanticscholar.org/?utm_source=api), pela API. A [licença](https://www.semanticscholar.org/product/api/license) pede esse crédito e, em publicação científica com resultados obtidos assim, a citação de "The Semantic Scholar Open Data Platform" `[D]`.

## Outras fontes candidatas

Levantadas em 30/11/2026, a pedido do autor. São candidatas: nenhuma foi aprovada, testada nem coletada. O que se diz sobre acesso e limites vem do resumo devolvido pela busca na web, sem abrir as páginas; por isso leva `[I]`, de evidência indireta, ou `[NV]` quando o resumo não responde. Confira na página ligada antes de levar uma fonte ao protocolo.

### Para rodar as fórmulas

| Fonte | O que acrescenta | Como entraria | Acesso e limites |
|---|---|---|---|
| [ACM Digital Library](https://libraries.acm.org/subscriptions-access/academic/dl-pricing) | computação | exportar em BibTeX e importar | desde 2026 há níveis Básico e Premium, e um [guia](https://library-guides.ucl.ac.uk/ACM-Digital-Library/exporting-and-saving-results) descreve a exportação de todos os resultados `[I]`; limite no acesso atual `[NV]` |
| [IEEE Xplore](https://ieeexplore.ieee.org/Xplorehelp/searching-ieee-xplore/search-tips) | computação e engenharia | exportar em CSV e importar | até 10 curingas por busca; a [ajuda](https://ieeexplore.ieee.org/Xplorehelp/ieee-xplore-training/user-tips) cita 1.000 e também 2.000 registros por exportação `[I]` |
| [SOL](https://sol.sbc.org.br/index.php/indice/faq), biblioteca da SBC | anais brasileiros | a definir | acesso gratuito `[I]`; exportação em lote e coleta pelo OAI-PMH, protocolo de coleta de metadados, `[NV]` |
| [ACL Anthology](https://aclanthology.org/faq/data) | linguagem natural, geração aumentada por recuperação | baixar o BibTeX completo e filtrar na máquina, com rotina a criar | há um arquivo de todos os artigos com resumos; licença CC BY 4.0 de 2016 em diante e CC BY-NC-SA 3.0 antes `[I]` |
| [AIS eLibrary](https://aisel.aisnet.org/faq.html), da Association for Information Systems | sistemas de informação e apoio à decisão | a definir | tem busca avançada `[I]`; exportação `[NV]` |

### Complementos

| Fonte | Para quê | Acesso e limites |
|---|---|---|
| [OpenCitations](https://api.opencitations.net/index) | citações e referências por DOI, para partir dos estudos conhecidos (bola de neve); a rotina ainda não faz isso `[V]` | chave não obrigatória, token recomendado e 180 pedidos por minuto por endereço `[I]` |
| [DBLP](https://dblp.org/faq/How+to+use+the+dblp+search+API.html), bibliografia de computação | achar a versão publicada de uma pré-publicação e conferir veículos | API com até 1.000 registros por pedido; busca pelo título e por metadados, sem texto completo; [dados em domínio público](https://dblp.org/faq/1474589), pela licença CC0 `[I]` |
| [Lens](https://about.lens.org/lens-apis/) | patentes e artigos, para o estudo dos slides | conta acadêmica gratuita; exporta 1.000 registros sem cadastro e 50.000 com cadastro; API em teste ou por assinatura `[I]` |
| [Web of Science](https://developer.clarivate.com/apis/wos-starter) | segunda base indexada, com muita sobreposição esperada com o Scopus `[H]` | API gratuita com 50 pedidos por dia sem assinatura e 5.000 para membro de instituição assinante, em página antiga `[I]` |
| [CORE](https://core.ac.uk/services/api) | texto completo em acesso aberto | chave gratuita; as páginas do serviço divergem sobre os limites `[I]` |
| [BRAPCI](https://periodicos.ufpb.br/index.php/pbcib/article/view/6223), base de artigos de ciência da informação | curadoria de dados em português | um estudo relata coleta por API `[I]`; parâmetros `[NV]` |
| [Oasisbr](https://oasisbr.ibict.br/vufind/about/home?lng=en) e Biblioteca Digital Brasileira de Teses e Dissertações (BDTD), do Instituto Brasileiro de Informação em Ciência e Tecnologia (Ibict) | teses e publicações brasileiras em acesso aberto | coleta por OAI-PMH, e o Oasisbr anuncia exportação de grandes volumes, com resumos `[I]`; formato `[NV]` |

### Antes de coletar

- **Acesso:** ver no Portal de Periódicos da Coordenação de Aperfeiçoamento de Pessoal de Nível Superior (CAPES), pelo [login da instituição](https://www.periodicos.capes.gov.br/images/documents/Guia%20r%C3%A1pido%20do%20Acesso%20CAFe%202025.pdf), o que a instituição libera `[NV]`.
- **IEEE Xplore:** as três fórmulas do Scopus têm 11, 11 e 14 curingas, e a do OpenAlex, nenhum ([fórmulas](formulas.toml)) `[V]`. As três pedem versão nova ou busca dividida em partes `[I]`.
- **Português:** as fórmulas estão em inglês `[V]`. Para as fontes brasileiras, uma versão em português pode partir do [vocabulário](../vocabulario/README.md) `[H]`.
- **Importação:** o comando [`importar`](#coletar) lê CSV, RIS e BibTeX e aceita outro nome de base, como `ieee` ou `acm` (leitura do código) `[V]`; nenhum arquivo exportado por essas fontes foi testado `[NV]`. Passe o texto usado com `--consulta-arquivo`, senão o registro presume a consulta da fórmula.

## Coletar

[`coletar.py`](../../_rotinas/coletar.py) envia cada fórmula a uma base, guarda as respostas como chegaram em `brutos/coletas/`, uma pasta por execução, normaliza os registros e acrescenta a linha ao [registro de buscas](registro-de-buscas.md). Os comandos `contar`, `coletar` e `retomar` usam a rede: enviam a fórmula ao serviço e baixam a resposta. `consulta`, `importar`, `corpus` e `--autoteste` não usam.

| Base | Como entra | Credencial, em variável de ambiente | Cuidados |
|---|---|---|---|
| OpenAlex | API, consulta em OQL | `OPENALEX_API_KEY`, opcional | sem chave, o limite diário é menor, e cada consulta consome créditos `[D]` |
| arXiv | API | nenhuma | um pedido a cada três segundos `[D]`; cada curinga vira uma lista de palavras `[I]` |
| Semantic Scholar | API de busca em lote | `S2_API_KEY`, opcional | pesquisa título e resumo, com o radical em inglês `[D]`; cada resposta traz até mil registros; com chave, o limite é de 1 pedido por segundo, somados os serviços `[D]`; o uso pede [crédito e citação](#totais-por-base) |
| IEEE Xplore, ACM, Web of Science e outras | arquivo exportado pelo site, com `importar` | nenhuma | CSV, RIS ou BibTeX |

Na coleta completa de 02/12, uma base por vez com `--formula todas --tudo`, o OpenAlex fez 80 pedidos sem chave, ao custo informado de US$ 0,001 cada. Eles usaram 800 créditos, deixaram 200 na cota do dia, e as respostas ocupam 154 MB em disco `[V]`. O arXiv fez 4 pedidos e o Semantic Scholar, 7 `[V]`. Repetir a coleta do OpenAlex sem chave no mesmo dia não caberia na cota `[I]`.

**Credenciais.** A chave é criada por você no site de cada serviço. Digite-a no terminal, sem que apareça nem fique no histórico, e nunca a grave em arquivo do repositório nem a cole numa conversa. A rotina a envia só em cabeçalho e não a grava `[V]` (casos do `--autoteste`).

```bash
read -rs OPENALEX_API_KEY && export OPENALEX_API_KEY
```

Os comandos, de dentro de `inf2790-knowledge-discovery-research/`. Ver o que seria enviado, sem rede:

```bash
python3 -I _rotinas/coletar.py consulta --base arxiv --formula scopus-ciclo
```

Saber o total de cada fórmula, com um pedido por fórmula:

```bash
python3 -I _rotinas/coletar.py contar --base openalex --formula todas
```

Coletar tudo de uma fórmula. A rotina para em 40 pedidos (`--max-pedidos`) e diz como retomar:

```bash
python3 -I _rotinas/coletar.py coletar --base openalex --formula scopus-ciclo --tudo
```

Trazer um arquivo exportado pelo site, com o total que o site mostrou:

```bash
python3 -I _rotinas/coletar.py importar --base ieee --formula scopus-ciclo --arquivo exportado.csv --total 120
```

Se a consulta usada no site não for a da página de [consultas](consultas.md), passe o texto exato com `--consulta-arquivo`.

Para uma coleta completa, aumente o limite de pedidos quando a fórmula passar dos 40 por vez:

```bash
python3 -I _rotinas/coletar.py coletar --base openalex --formula todas --tudo --max-pedidos 90
```

## Corpus mestre

Junta todas as coletas e importações:

```bash
python3 -I _rotinas/coletar.py corpus
```

Os arquivos saem em `brutos/corpus/`, fora do git, porque trazem resumos de terceiros:

| Arquivo | O que traz |
|---|---|
| `corpus_mestre.csv` | uma linha por registro recebido; nada é apagado |
| `obras.csv` | uma linha por obra, com a versão preferida e todas as bases e buscas que a acharam |
| `ligacoes.csv` | que registros foram juntados e por qual critério |
| `revisar.csv` | casos ambíguos, para decisão manual |
| `sementes.csv` | quais estudos do projeto foram recuperados, com a relevância já marcada |
| `contagens.json` | registros, obras, repetidos e recuperados por base e por busca |

**Junção**, nesta ordem: mesmo DOI; mesmo número do arXiv ou identificador da base; mesmo título, primeiro autor e ano, com diferença de até um ano. Entre versões, vale a publicada sobre a pré-publicação. Mesmo título com autor ou ano diferente, ou com dois DOIs publicados, vai para revisão.

**Campos**, com os nomes dos slides:

| Campo | Conteúdo |
|---|---|
| `record_id`, `work_id` | o registro recebido e a obra a que pertence |
| `title`, `authors`, `year`, `doi`, `source_title` | identificação; listas separadas por ` \| ` |
| `abstract`, `keywords`, `document_type`, `language`, `url` | descrição, quando a base informa |
| `databases`, `query_ids`, `raw_file`, `imported_at` | de que base, busca e execução veio |
| `duplicate_group`, `preferred_version`, `related_versions` | repetidos e versões ligadas |
| `arxiv_id`, `openalex_id`, `scopus_eid`, `s2_id` | identificadores externos |
| `period` | até 2022 ou de 2023 em diante, pelo ano de publicação |

Os campos de agrupamento, triagem e decisão previstos nos slides ainda não são criados.

## Análise do corpus

Depois do corpus, esta rotina resume as obras em tabelas e gráficos na [página de análise](analise-do-corpus.md). Não usa a rede e grava só contagens:

```bash
python3 -I _rotinas/coletar.py analisar
```

Ela também grava `brutos/corpus/termos_por_formula.csv`: para cada termo de cada fórmula, em quantas obras aparece e quantas dependem só dele.

## O que a primeira contagem mostrou e o que falta confirmar

Em 30/11/2026 foram oito pedidos, quatro ao OpenAlex e quatro ao arXiv, e todos responderam `[V]`:

- o OpenAlex aceitou a consulta OQL e devolveu o cursor da página seguinte, ao custo de US$ 0,004;
- o arXiv devolveu a consulta inteira no cabeçalho da resposta, com o intervalo de datas entre aspas em vez de colchetes; os registros devolvidos são de 2013 em diante;
- um registro do arXiv tinha "governed" onde a fórmula pede "governance": a busca de lá também reduz as palavras ao radical `[I]`;
- **os quatro pedidos ao arXiv saíram em cerca de três segundos**, acima do limite de um a cada três dos termos de uso. Não houve erro. A rotina agora guarda a hora do último pedido de cada base e respeita o intervalo entre fórmulas e entre comandos `[V]` (casos do `--autoteste`). Rode uma coleta por vez.

No mesmo dia, um pedido sem chave ao Semantic Scholar, da fórmula `openalex-serie`, respondeu na primeira tentativa `[V]`:

- total aproximado de 1.059, com 1.000 registros e a marca para continuar;
- 817 com resumo, 887 com DOI, todos de 2012 a 2026;
- em 794 dos 817 com resumo, uma conferência por texto, com folga para flexões, acha a fórmula no título ou no resumo, o que indica que a tradução faz o pretendido `[I]`.

Na coleta de 02/12, o OpenAlex aceitou 100 registros por página em consulta OQL, e o Semantic Scholar entregou as quatro fórmulas até a última página. Mesmo com a chave e 1,2 s entre pedidos, ele recusou 11 pedidos por excesso de uso, e as novas tentativas completaram a coleta `[V]`.

Falta confirmar:

- se o intervalo de datas do arXiv filtrou de fato, além de não ter sido recusado: os registros de 02/12 vão de 2013 a 2026, o que também ocorreria sem trabalhos anteriores a 2012 `[NV]`;
- o filtro de área do arXiv, com `--com-filtros` `[NV]`.

## Fórmulas

De dentro de `inf2790-knowledge-discovery-research/`:

```bash
python3 -I _rotinas/formulas.py --gerar
```

```bash
python3 -I _rotinas/formulas.py --openalex scopus-ciclo --com-filtros
```

Depois de acrescentar estudos ao índice, para incluí-los nas folhas de relevância sem mudar as respostas já dadas:

```bash
python3 -I _rotinas/formulas.py --preparar-sementes
```

## Veja também

- [Como funcionam as rotinas de busca](rotinas.md)
- [Vocabulário](../vocabulario/README.md)
- [Recursos de IA na pesquisa](../recursos-de-ia/README.md)
