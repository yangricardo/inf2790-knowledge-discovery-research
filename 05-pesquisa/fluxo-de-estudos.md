---
titulo: Fluxo dos estudos de referência: scripts e skills de apoio
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-11-30
responsavel: referencias
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Fluxo dos estudos de referência: scripts e skills de apoio"
description: "Esta página define como um estudo (artigo, tese, documento oficial) entra na pesquisa e quais scripts e skills de apoio existem para cada passo."
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-11-18
x-kdr-primeiro-commit: fedad79
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Fluxo dos estudos de referência: scripts e skills de apoio

Esta página define como um estudo (artigo, tese, documento oficial) entra na pesquisa e **quais scripts e skills de apoio existem** para cada passo. Regra de fundo: **os documentos do projeto citam a ficha de leitura do estudo**, não o PDF nem o texto extraído. O PDF de terceiros fica só na máquina do autor, fora do git; o repositório guarda o link original, o SHA-256, o texto extraído, as imagens que agregam conhecimento e a ficha.

## Visão geral, da busca ao uso

![Seis etapas empilhadas, com ícones: onde achar (arXiv, OpenAlex, Semantic Scholar, Scopus, fontes candidatas e a web); coletar os dados de cada publicação, pela API ou por arquivo, com registro; juntar sem repetidos e escolher, com a triagem ainda por construir; obter o PDF com autorização, registrar o link e extrair o texto; ler, anotar e indexar; usar nos documentos, nas lacunas e no site. Uma linha destacada mostra que os estudos atuais vieram de busca exploratória direto para a obtenção do texto](../diagramas/img/pm-38-pesquisa-fluxo-completo.svg)

Fonte: [pm-38-pesquisa-fluxo-completo.puml](../diagramas/pm-38-pesquisa-fluxo-completo.puml)

As etapas 1 a 3 estão em [como funcionam as rotinas de busca](buscas/rotinas.md). No arXiv, a coleta traz os dados de cada publicação, como título e resumo; o PDF é baixado depois, um a um e com autorização `[V]`. Entre as duas coisas falta a triagem dos achados novos, que ainda não existe `[V]`.

## O detalhe das etapas 4 e 5

![Fluxo de um estudo de referência](../diagramas/img/pm-19-fluxo-de-estudos.svg)

Fonte: [pm-19-fluxo-de-estudos.puml](../diagramas/pm-19-fluxo-de-estudos.puml)

## 1. Onde cada coisa mora

| Artefato | Onde | Quem escreve | No git |
|---|---|---|---|
| PDF do estudo | `referencias-pdf/NOME.pdf` | `fontes_pdf.py --adicionar` | não (só os 10 sem link para baixar de novo) |
| Link original, SHA-256, tamanho | [`referencias-pdf/fontes.json`](referencias-pdf/fontes.json) | `fontes_pdf.py --gerar` | sim |
| Texto extraído (tabelas em HTML, marcas de página) | `referencias-md/NOME.md` | `pdf_para_markdown.py` (Marker) | sim |
| Imagens e a avaliação do valor delas | `referencias-md/imagens/`, `imagens/avaliacao.json` | `pdf_para_markdown.py`, `avaliar_imagens.py` | sim |
| Palavras-chave inferidas e contribuição (único arquivo curado do índice) | `referencias-md/anotacoes.json` | skill `anotar-estudo` | sim |
| Lacunas identificadas (`LAC-nn`, as fraquezas das referências-âncora) e oportunidades de estudo (`OPO-nn`, dentro ou fora do escopo) | [`referencias-md/lacunas.json`](referencias-md/lacunas.json) | o autor e a skill `avaliar-lacuna-e-oportunidade` | sim |
| Índice de tudo, por estudo, com a pontuação de contribuição e o índice invertido por palavra-chave | `referencias-md/indice.json` | `indexar_estudos.py` (gerado) | sim |
| Ranking, lacunas, oportunidades e palavras-chave em tabelas | [`mapa-de-estudos.md`](mapa-de-estudos.md) | `indexar_estudos.py` (gerado) | sim |
| Itens fora do escopo e a reflexão do autor | [`lacunas-fora-do-escopo.md`](lacunas-fora-do-escopo.md) | lista gerada; reflexão do autor | sim |
| Ficha de leitura (a nota que os documentos citam) | `fichas-de-leitura/NOME.md` | skill `novo-estudo` e o autor | sim |

As palavras-chave **oficiais** (as que o artigo declara, mais a categoria arXiv) são extraídas do texto por `indexar_estudos.py`; as **inferidas** vêm da leitura e são rotuladas como `[I]`.

## 2. Scripts de apoio (`_rotinas/`)

| Script | O que faz |
|---|---|
| [`gerar_proveniencia.py`](../_rotinas/gerar_proveniencia.py) | gera a página [PROVENIENCIA](referencias-pdf/PROVENIENCIA.md): link de origem de cada PDF e permalink no commit de cada arquivo de repositório aberto copiado |
| [`fontes_pdf.py`](../_rotinas/fontes_pdf.py) | `--adicionar URL --nome N` baixa um PDF novo (só com autorização), confere `%PDF`, registra no `INDEX.md`, no manifesto e no `.gitignore`; `--verificar`, `--baixar`, `--gerar`, `--gitignore` |
| [`pdf_para_markdown.py`](../_rotinas/pdf_para_markdown.py) | PDF em Markdown com Marker (`~/.venvs/marker`; `pdftotext` como reserva), imagens deduplicadas por SHA-256, links ao endereço original |
| [`avaliar_imagens.py`](../_rotinas/avaliar_imagens.py) | folhas de contato para olhar as imagens, veredito por imagem (`alto`, `medio`, `baixo`, `descartar`), remoção das descartadas. O veredito por miniatura é só a triagem: as imagens `alto` (e as `medio` com dado) são lidas em tamanho cheio e o que está impresso entra na ficha, na subseção "Figuras e tabelas em imagem" da seção 3 |
| [`indexar_estudos.py`](../_rotinas/indexar_estudos.py) | gera `indice.json`, o README de `referencias-md/` e o bloco de cada ficha; `--anotar`, `--citacoes STEM`, `--pendentes`, `--religar-pdfs`, `--verificar`; `--revisar STEM...` é o comando do **autor** para marcar que releu a ficha e a anotação (seção 5) |
| [`graphify_estudos.py`](../_rotinas/graphify_estudos.py) | camada dos estudos no grafo cruzado (seção 4); `--fora` lista as páginas que as fichas citam e que não existem no PDF |
| [`checar_estudos.py`](../_rotinas/checar_estudos.py) | rotina `estudos` de `coerencia.py`: índice em dia, links para a ficha e não para o PDF, anotações, imagens |
| [`preparar_lotes.py`](../_rotinas/preparar_lotes.py) | prepara lotes para subagentes: `--modo anotar` (padrão; **Haiku**, primeira passada de `anotar-estudo` e `avaliar-lacuna-e-oportunidade`, com revisão das relações `contrapoe` e `parcial` pela sessão principal antes de aplicar), `--modo ficha` (**Sonnet**, fichas que faltam, com `_rotinas/modelos/tarefa-ficha.txt`) e `--modo imagens` (**Sonnet**, leitura das imagens, com `_rotinas/modelos/tarefa-imagens.txt`); `indexar_estudos.py --conferir` valida a ancoragem dos rascunhos |
| [`achar_pagina.py`](../_rotinas/achar_pagina.py) | página de um trecho ou de um número no texto extraído (ou no PDF local, com `--pdf`): `achar_pagina.py Exemplo --numero 0,951`; confira a página aqui antes de escrever `[V]` |
| [`checar_fichas.py`](../_rotinas/checar_fichas.py) | rotina `fichas` de `coerencia.py`: confere por programa os números `[V]` com página contra o texto do estudo e o PDF, as páginas citadas, as imagens `alto` e as 10 seções; `--tabela` mostra a fila de releitura. Só AVISO e INFO: pista para o autor, não prova |
| [`carimbar_atualizado.py`](../_rotinas/carimbar_atualizado.py) | acerta o `atualizado` das fichas e notas editadas (`FM-DATA-DEFASADA`) |
| [`anotar_com_ollama.py`](../_rotinas/anotar_com_ollama.py) | primeira passada **local** (Ollama, `gemma3:12b` por padrão) de `anotar-estudo`: rascunho de palavras-chave inferidas, contribuição e rótulos, com a evidência localizada por programa e o estudo classificado em `revisar`, `auditoria` ou `direto`; alternativa ao Haiku e conferência dele; ver a seção 8 |
| [`atualizar_derivados.sh`](../_rotinas/atualizar_derivados.sh) | recalcula (ou, com `--verificar`, só confere) tudo que é gerado: índice, fichas, mapa, cabeçalhos, `Home.md` e a cópia dos índices para o site |
| [`site/scripts/copiar-indices.mts`](../site/scripts/copiar-indices.mts) | copia `indice.json` e `lacunas.json` para `site/static/estudos/` antes de `npm start` e `npm run build` |
| `gerar_cabecalhos.py`, `atualizar_home.py`, `atualizar_grafo.sh` | cabeçalho OKF das fichas, sumário do `Home.md` e grafo cruzado (graphify) |

## 3. Skills de apoio (`.agents/skills/`)

| Skill | Quando usar |
|---|---|
| [`novo-estudo`](../.agents/skills/novo-estudo/SKILL.md) | estudo novo: baixar ou registrar, extrair, avaliar imagens, escrever a ficha, anotar, indexar |
| [`anotar-estudo`](../.agents/skills/anotar-estudo/SKILL.md) | palavras-chave inferidas e reflexão de contribuição para a pesquisa, em um estudo ou em lote |
| [`avaliar-lacuna-e-oportunidade`](../.agents/skills/avaliar-lacuna-e-oportunidade/SKILL.md) | ver se o estudo contrapõe, em parte contrapõe ou reforça uma lacuna já identificada, ou revela uma oportunidade de estudo (dentro do escopo, ligada a um pilar ou diferencial; fora do escopo, para a página de reflexão) |
| [`contrastar-estudo-e-relatorio`](../.agents/skills/contrastar-estudo-e-relatorio/SKILL.md) | conferir o que o relatório e os artigos LaTeX afirmam contra o texto extraído e a ficha, e atualizar a ficha |
| [`auditar-referencias`](../.agents/skills/auditar-referencias/SKILL.md) | conferir se a obra existe e se o título bate com o DOI |
| [`propagar-mudanca`](../.agents/skills/propagar-mudanca/SKILL.md), [`coerencia-artefatos`](../.agents/skills/coerencia-artefatos/SKILL.md) | achar o que acompanhar uma mudança e rodar as rotinas de coerência |

## 4. Papel do grafo (graphify)

O grafo cruzado é **índice, não prova**: `graphify explain "NOME"` mostra o que toca um estudo, `graphify path` liga o estudo a uma seção ou conceito, e `graphify query` acha estudos vizinhos. As skills `anotar-estudo` e `contrastar-estudo-e-relatorio` o usam para listar candidatos, e cada um é confirmado no arquivo. Depois de editar fichas, rode `sh _rotinas/atualizar_grafo.sh`.

Desde 2026-11-19 o grafo tem uma **camada determinística dos estudos** (sem LLM), lida do `indice.json`: cada estudo se liga às lacunas `LAC-nn` (com a relação, a evidência e as páginas), às oportunidades `OPO-nn`, aos pilares e diferenciais, às palavras-chave compartilhadas, às páginas do PDF e aos `.tex` que o citam. `graphify explain "OPO-119"` mostra o estudo que a levanta e as páginas da evidência; `graphify path "LAC-06" "Autor-2000-estudo-27 p. 6"` leva da lacuna à página. A relação com a lacuna continua sendo a da avaliação por IA (sem revisão humana); a camada só a torna navegável. Detalhes, medidas e limites em [`_rotinas/GRAFO.md`](../_rotinas/GRAFO.md).

## 5. Navegar pelos índices no site

O Docusaurus não traz navegação facetada por dados; a busca em texto do site (`@easyops-cn/docusaurus-search-local`, já instalado) acha as páginas geradas. Uma busca por plugin específico para tabelas filtráveis a partir de JSON não achou nenhum plugin do Docusaurus `[NV]` (só bibliotecas React genéricas), então a navegação é uma **página complementar** em `site/src/pages/estudos.tsx`, sem dependência nova: o item **Estudos** do menu abre `/estudos`, que lê `indice.json` e filtra por texto, palavra-chave (clicando no termo), lacuna, oportunidade e **revisão humana**, mostra a pontuação, as relações com as lacunas e o link para a ficha e para o original, e ordena por pontos, ano, citações ou revisão.

**Revisão humana.** `revisao_humana` (em `anotacoes.json`, repetido no `indice.json`) diz se o **autor** releu a ficha e a anotação do estudo (palavras-chave, contribuição, relações com lacunas e oportunidades). Todos os estudos começam `false`; subagentes e a sessão principal nunca marcam. Para marcar, o autor roda `python3 -I _rotinas/indexar_estudos.py --revisar STEM [STEM ...]` (grava `revisado_em`, regenera o índice e o bloco da ficha, e o `[I]` (sem revisão humana) sai da contribuição); `--desfazer` volta a `false`. Uma anotação nova (`--anotar`) volta a `false`, porque o que o autor releu foi a versão anterior. No site, o filtro **Revisão humana** de `/estudos` separa os a reler dos já revisados, mostra a contagem no resumo e uma coluna com o selo; o filtro vai para o endereço (`/estudos?revisao=pendente` ou `?revisao=revisada`), então a lista de releitura pode ser guardada como favorito. A pontuação soma 1 ponto ao estudo revisado. As mesmas informações, em tabelas estáticas pesquisáveis, estão no [mapa dos estudos](mapa-de-estudos.md).

**Pontuação de contribuição** (provisória `[I]`): soma ponderada, com teto por componente, de citações no LaTeX, links de documentos para a ficha, ser âncora de uma lacuna, contrapor ou reforçar lacunas, oportunidades e rótulos de contribuição; pesos e tetos estão em `PESOS` no `indexar_estudos.py` e no `indice.json`.

## 6. Recálculo automático

`sh _rotinas/atualizar_derivados.sh` recalcula tudo na ordem certa. O **hook de pre-commit** (`.githooks/pre-commit`, ativado com `git config core.hooksPath .githooks`) roda a verificação rápida quando o commit toca a pesquisa, os scripts ou as skills e bloqueia com o comando de correção; o **workflow** `.github/workflows/derivados.yml` confere a mesma coisa (mais os cabeçalhos) e o build do site a cada push. Nenhum dos dois faz commit.

## 8. Alternativa local: primeira passada com Ollama

O [`anotar_com_ollama.py`](../_rotinas/anotar_com_ollama.py) é a **alternativa que não gasta token de API e não tira o texto da máquina**: serve para estudos novos (`novo-estudo`) e para **conferir** o que já está gravado (`--todos --limite N`, comparando com `anotacoes.json`). Ele escreve só rascunhos fora do repositório; quem grava é o `indexar_estudos.py --anotar` (sempre com `--simular` antes), e o `anotado_por` sai como `ollama:MODELO` com `revisao_humana: false`.

**Modelo recomendado: `gemma3:12b` (8,2 GB em disco, 7,5 GB carregado com `num_ctx` 12288), só a fase `anotar`.** O `qwen3:14b` (9,3 GB; 9,9 GB com `num_ctx` 8192) fica como segunda opinião. Medido em 18/11/2026 nos 5 estudos do piloto, em um Apple M4 de 24 GB com Ollama 0.40.16:

| Configuração (tempo médio por estudo) | `qwen3:14b` | `gemma3:12b` |
|---|---:|---:|
| script original: anotação e lacunas, cerca de 6 mil tokens de entrada | 198 s | 148 s |
| anotação e lacunas, com as checagens novas | 184 s | 122 s |
| só anotação, material longo | não medido | 108 s |
| **só anotação, material e contexto curtos (padrão)** | **81 s** | **73 s** |

`[V]` Em 90 estudos isso dá cerca de 2 h 01 min no `qwen3` e 1 h 48 min no `gemma3` (`--estimar` calcula antes de rodar). A leitura da entrada (52 a 109 s antes, 28 a 68 s agora) pesa mais que a geração de 200 tokens (22 a 38 s); por isso o ganho veio de **ler menos**: material curto (ficha até 3 mil caracteres, início do estudo 3,5 mil, seções finais 4 mil) e, na fase `anotar`, um contexto sem a lista de lacunas (1,3 mil caracteres em vez de 3,1 mil). O `qwen3` guarda em cache o prefixo fixo (sistema e contexto) entre estudos; o `gemma3` (atenção de janela deslizante) **não reaproveita o prefixo entre estudos** e relê tudo (`forcing full prompt re-processing` no log do Ollama), mas reaproveita quando a segunda chamada é sobre o mesmo estudo logo em seguida. Em `--fase completa` com uma chamada a tarefa vai antes do material, para entrar no prefixo. O tempo oscila cerca de 20% de uma rodada para outra: a máquina estava com 19% de memória livre e 20 GB de swap em uso (navegador e outros aplicativos abertos); feche o que puder antes de um lote.

| Resultado nos 5 estudos, configuração padrão | `qwen3:14b` | `gemma3:12b` |
|---|---:|---:|
| tokens de entrada, saída, geração | 3,7 mil, 175, 6,4 tok/s | 3,5 mil, 218, 8,0 tok/s |
| JSON válido (47 execuções da calibração) | 100%, sem retentativa | 100%, sem retentativa |
| números da contribuição sem apoio no estudo nem na ficha | 0 | 0 |
| alertas por estudo (média) | 1,4 (palavras-chave que eram medida) | 0,2 |
| palavras em comum com as palavras-chave do piloto do Claude (Jaccard) | 0,21 | 0,28 |
| códigos `contribui_para` em comum com o piloto (Jaccard) | 0,60 | 0,45 |

**O que o script verifica por programa** (porque modelo pequeno inventa número, página e citação):

- todo número da contribuição precisa existir no texto extraído (tabelas inclusas) ou na ficha, senão o estudo vai para `revisar`;
- toda palavra-chave precisa ter apoio no texto, não pode repetir as declaradas pelo artigo nem ser medida ou contagem; as que falham são removidas e listadas;
- a contribuição é cortada em frase inteira abaixo de 600 caracteres (o `--anotar` recusa mais) e, sem ficha, ganha o prefixo "A partir de trechos do texto extraído (sem ficha)";
- `contribui_para` sai de uma lista fechada de códigos (P1 a P5, D1 a D5, B1), expandida com o nome do documento 09; o código citado no papel do estudo no `INDEX.md` entra sempre;
- relação com lacuna: o modelo **copia um trecho do estudo, e o script o localiza** (tolera palavra trocada e PDF antigo com sílaba quebrada) e escreve `p. N: «trecho»`; sem trecho localizável, a relação é descartada (`REJEITADO`); `contrapoe`, `parcial` e oportunidade `dentro` do escopo viram `REVISAR`; `reforca` vira `CONFERIR`, porque um trecho que existe não prova que toca a lacuna.

**Lacunas e oportunidades pelo modelo local: não recomendado** (`--fase completa` ou `lacunas` existem para conferência). `[V]` Em 4 rodadas (5 + 3 + 5 + 3 estudos, dois modelos, uma chamada e duas) os modelos propuseram 22 relações; em 17 (77%) o "trecho" não está no estudo (era o texto da lacuna, da ficha ou reescrito) e o script as descartou; as 5 que passaram citavam frase que não mostra a fraqueza. Acharam o `LAC-05` do Autor A e o `LAC-10` do Autor B, mas sem evidência válida, e deram `reforca` onde o gabarito pedia `parcial`; nenhum `contrapoe` falso. Separar em duas chamadas (`--duas-chamadas`) não melhorou a qualidade: a segunda lê a entrada quase toda pelo cache, mas a geração das lacunas domina o tempo (Autor A, `gemma3`: 133 s em duas chamadas, 150 s em uma, com 8 s de carga do modelo; dentro da oscilação). Essa parte fica com o Haiku e a revisão.

**Protocolo híbrido** (o modelo local faz a primeira passada, quem revisa decide):

1. `python3 -I _rotinas/anotar_com_ollama.py --estimar --so STEM ...` mostra a entrada e o tempo. Rode lotes de cerca de 10 em segundo plano, com `--saida` fora do repositório (`--retomar` continua um lote interrompido; a saída é regravada a cada estudo).
2. A saída traz `PREFIXO-tabela.md` (uma linha por estudo) e `PREFIXO-revisao.md` (rascunho, alertas e trecho de cada evidência). Cada estudo cai em um grupo: **`revisar`** (algum `REVISAR`: um humano ou o Claude lê o estudo antes de aplicar), **`auditoria`** (alerta `CONFERIR` ou `REJEITADO`, mais 20% dos demais sorteados de forma fixa por `--auditoria`: servem para medir a taxa de erro do modelo) ou **`direto`**.
3. Se a amostra de auditoria achar erro em mais de 1 de cada 5, pare e revise o lote inteiro. Corrija o JSON e rode `--separar PREFIXO-relatorio.json`.
4. `indexar_estudos.py --conferir ARQ` (checagem independente), `--anotar ARQ --simular` e só então `--anotar ARQ`; depois `sh _rotinas/atualizar_derivados.sh`.

Comandos de partida (de dentro de `inf2790-knowledge-discovery-research/`, sempre com `python3 -I`):

```bash
python3 -I _rotinas/anotar_com_ollama.py --estimar --so Autor-2000-estudo-17
python3 -I _rotinas/anotar_com_ollama.py --so Autor-2000-estudo-17 --saida /pasta/fora/do/repo/teste
python3 -I _rotinas/anotar_com_ollama.py --comparar A-relatorio.json B-relatorio.json --referencia ref.json --gabarito gabarito.json
```

Memória (`ollama ps`): o `gemma3:12b` ocupa 7,5 GB com `num_ctx` 12288; o `qwen3:14b`, 11 GB com 16384 e 9,9 GB com 8192. `--num-ctx 8192` basta para a fase `anotar` (entrada de 2,4 a 4,5 mil tokens) e alivia a memória. Um modelo de mistura de especialistas (`qwen3:30b-a3b`, cerca de 18 GB) não cabe com folga nesta máquina e não foi baixado.

## Veja também

- [Índice dos PDFs de referência](referencias-pdf/INDEX.md): origem, licença e papel de cada PDF.
- [Fichas de leitura](fichas-de-leitura/README.md): o modelo da ficha e a lista temática.
- [Ferramentas de verificação](../_rotinas/README.md): as rotinas de coerência.
