---
titulo: Fluxo dos estudos de referência: scripts e skills de apoio
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-11-18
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
| [`avaliar_imagens.py`](../_rotinas/avaliar_imagens.py) | folhas de contato para olhar as imagens, veredito por imagem (`alto`, `medio`, `baixo`, `descartar`), remoção das descartadas |
| [`indexar_estudos.py`](../_rotinas/indexar_estudos.py) | gera `indice.json`, o README de `referencias-md/` e o bloco de cada ficha; `--anotar`, `--citacoes STEM`, `--pendentes`, `--religar-pdfs`, `--verificar` |
| [`checar_estudos.py`](../_rotinas/checar_estudos.py) | rotina `estudos` de `coerencia.py`: índice em dia, links para a ficha e não para o PDF, anotações, imagens |
| [`preparar_lotes.py`](../_rotinas/preparar_lotes.py) | prepara a anotação em lote por subagentes **Haiku** (primeira passada de `anotar-estudo` e `avaliar-lacuna-e-oportunidade`, com revisão das relações `contrapoe` e `parcial` pela sessão principal antes de aplicar); `indexar_estudos.py --conferir` valida a ancoragem dos rascunhos |
| [`atualizar_derivados.sh`](../_rotinas/atualizar_derivados.sh) | recalcula (ou, com `--verificar`, só confere) tudo que é gerado: índice, fichas, mapa, cabeçalhos, `Home.md` e a cópia dos índices para o site |
| [`site/scripts/copiar-indices.mjs`](../site/scripts/copiar-indices.mjs) | copia `indice.json` e `lacunas.json` para `site/static/estudos/` antes de `npm start` e `npm run build` |
| `gerar_cabecalhos.py`, `atualizar_home.py`, `atualizar_grafo.sh` | cabeçalho OKF das fichas, sumário do `Home.md` e grafo cruzado (graphify) |

## 3. Skills de apoio (`.claude/skills/`)

| Skill | Quando usar |
|---|---|
| [`novo-estudo`](../.claude/skills/novo-estudo/SKILL.md) | estudo novo: baixar ou registrar, extrair, avaliar imagens, escrever a ficha, anotar, indexar |
| [`anotar-estudo`](../.claude/skills/anotar-estudo/SKILL.md) | palavras-chave inferidas e reflexão de contribuição para a pesquisa, em um estudo ou em lote |
| [`avaliar-lacuna-e-oportunidade`](../.claude/skills/avaliar-lacuna-e-oportunidade/SKILL.md) | ver se o estudo contrapõe, em parte contrapõe ou reforça uma lacuna já identificada, ou revela uma oportunidade de estudo (dentro do escopo, ligada a um pilar ou diferencial; fora do escopo, para a página de reflexão) |
| [`contrastar-estudo-e-relatorio`](../.claude/skills/contrastar-estudo-e-relatorio/SKILL.md) | conferir o que o relatório e os artigos LaTeX afirmam contra o texto extraído e a ficha, e atualizar a ficha |
| [`auditar-referencias`](../.claude/skills/auditar-referencias/SKILL.md) | conferir se a obra existe e se o título bate com o DOI |
| [`propagar-mudanca`](../.claude/skills/propagar-mudanca/SKILL.md), [`coerencia-artefatos`](../.claude/skills/coerencia-artefatos/SKILL.md) | achar o que acompanhar uma mudança e rodar as rotinas de coerência |

## 4. Papel do grafo (graphify)

O grafo cruzado é **índice, não prova**: `graphify explain "NOME"` mostra o que toca um estudo, `graphify path` liga o estudo a uma seção ou conceito, e `graphify query` acha estudos vizinhos. As skills `anotar-estudo` e `contrastar-estudo-e-relatorio` o usam para listar candidatos, e cada um é confirmado no arquivo. Depois de editar fichas, rode `sh _rotinas/atualizar_grafo.sh`.

## 5. Navegar pelos índices no site

O Docusaurus não traz navegação facetada por dados; a busca em texto do site (`@easyops-cn/docusaurus-search-local`, já instalado) acha as páginas geradas. Uma busca por plugin específico para tabelas filtráveis a partir de JSON não achou nenhum plugin do Docusaurus `[NV]` (só bibliotecas React genéricas), então a navegação é uma **página complementar** em `site/src/pages/estudos.js`, sem dependência nova: o item **Estudos** do menu abre `/estudos`, que lê `indice.json` e filtra por texto, palavra-chave (clicando no termo), lacuna e oportunidade, mostra a pontuação, as relações com as lacunas e o link para a ficha e para o original, e ordena por pontos, ano ou citações. As mesmas informações, em tabelas estáticas pesquisáveis, estão no [mapa dos estudos](mapa-de-estudos.md).

**Pontuação de contribuição** (provisória `[I]`): soma ponderada, com teto por componente, de citações no LaTeX, links de documentos para a ficha, ser âncora de uma lacuna, contrapor ou reforçar lacunas, oportunidades e rótulos de contribuição; pesos e tetos estão em `PESOS` no `indexar_estudos.py` e no `indice.json`.

## 6. Recálculo automático

`sh _rotinas/atualizar_derivados.sh` recalcula tudo na ordem certa. O **hook de pre-commit** (`.githooks/pre-commit`, ativado com `git config core.hooksPath .githooks`) roda a verificação rápida quando o commit toca a pesquisa, os scripts ou as skills e bloqueia com o comando de correção; o **workflow** `.github/workflows/derivados.yml` confere a mesma coisa (mais os cabeçalhos) e o build do site a cada push. Nenhum dos dois faz commit.

## Veja também

- [Índice dos PDFs de referência](referencias-pdf/INDEX.md): origem, licença e papel de cada PDF.
- [Fichas de leitura](fichas-de-leitura/README.md): o modelo da ficha e a lista temática.
- [Ferramentas de verificação](../_rotinas/README.md): as rotinas de coerência.
