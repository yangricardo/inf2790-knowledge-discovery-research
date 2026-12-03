---
titulo: Rotinas de coerência da documentação
trilha: ROTINAS
onda: 3
status: completo
atualizado: 2026-11-27
responsavel: rotinas
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Index
title: "Rotinas de coerência da documentação"
description: "Onze scripts em Python 3 (somente biblioteca padrão) que mantêm coerentes os artefatos de inf2790-knowledge-discovery-research/: links, identificadores, números centrais, front-matter, diagramas, referências,…"
tags: ["Ferramentas"]
x-kdr-criado: 2026-11-12
x-kdr-primeiro-commit: 4857e00
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Rotinas de coerência da documentação

Onze scripts em Python 3 (**somente biblioteca padrão**) que mantêm coerentes os artefatos de `inf2790-knowledge-discovery-research/`: links, identificadores, números centrais, front-matter, diagramas, referências, rastreabilidade de requisitos, código x documentação, LaTeX e privacidade. Eles **só leem**: não editam documento, código nem wiki, não fazem commit. O único arquivo que escrevem é o [relatório gerado](../_progresso/coerencia-relatorio.md). Complementam, sem substituir, o [`qa.py`](../_progresso/ferramentas/README.md) das trilhas originais (que continua válido).

## Como usar

De dentro de `inf2790-knowledge-discovery-research/`, sempre com `python3 -I` (modo isolado):

```bash
python3 -I _rotinas/coerencia.py                 # --rapido (padrão): sem banco e sem LaTeX; grava o relatório
python3 -I _rotinas/coerencia.py --completo      # inclui as consultas de fatos.yaml (docker compose) e o latexmk
python3 -I _rotinas/coerencia.py --so links      # uma rotina (ou várias: --so links,ids)
python3 -I _rotinas/coerencia.py --so fatos --completo --tudo
python3 -I _rotinas/checar_ids.py --proximo L    # próximo ID livre de uma família (L63, F-28, RQ-CONS-31...)
make -C _rotinas coerencia                       # atalho; `make -C _rotinas` mostra a ajuda
```

O código de saída é **1 se houver algum ERRO** e 0 caso contrário. Uma execução parcial (`--so`) não sobrescreve o relatório completo, a menos que se passe `--escrever`.

## Sumário do wiki (`Home.md`)

[`atualizar_home.py`](atualizar_home.py) **escreve** (as rotinas de coerência só leem): recomputa o sumário de todos os `.md` e o grava no `Home.md`, a página inicial do wiki do GitHub. O bloco fica entre `<!-- sumario:inicio ... -->` e `<!-- sumario:fim -->`; o resto do `Home.md` não é tocado e rodar de novo não muda nada.

```bash
python3 -I _rotinas/atualizar_home.py               # recomputa e atualiza o Home.md (não commita)
python3 -I _rotinas/atualizar_home.py --dry-run     # mostra o resumo das mudanças e o diff, sem gravar
python3 -I _rotinas/atualizar_home.py --verificar    # sai com 1 se o Home.md estiver desatualizado
python3 -I _rotinas/atualizar_home.py --estilo repo  # links com .md (ler no repositório); padrão: wiki (sem .md)
python3 -I _rotinas/atualizar_home.py --excluir _progresso   # deixa uma pasta de fora (repetível)
make -C _rotinas home                               # atalhos: home e home-verificar
```

Fica de fora do sumário: `atas/`, `assets/`, `_modelos/`, as pastas de agente (`.agents/`, `.claude/`, `.clinerules/`, `.github/`), `site/` (o projeto Docusaurus que renderiza os documentos), `fontes-abertas/` (cópias de terceiros), as páginas especiais do wiki (`_Sidebar.md`, `_Footer.md`) e o relatório gerado `_progresso/coerencia-relatorio.md`. Títulos vêm do `titulo:` do front-matter (ou do primeiro `#`). Listas com mais de 12 documentos ficam recolhidas em `<details>`. Os links do `Home.md` seguem o estilo do wiki (sem `.md`), por isso `checar_links.py` aceita, nas páginas `Home.md`, `_Sidebar.md` e `_Footer.md`, um link sem extensão quando `<alvo>.md` existe. **Depois de mudar ou acrescentar documentos, rode o script e commite o `Home.md`**; o wiki do GitHub só mostra o que está na `master`.

| Variável | Para que serve |
|---|---|
| `KDR_PROJETO` | Raiz do projeto com `projeto-fonte/` e `projeto-fonte.wiki/`, quando a documentação roda numa cópia fora do projeto (usada nos testes com erro injetado). |
| `KDR_DC` | Atalho do `docker compose` com o override local (o mesmo que `--dc`); só importa com `--completo`. |

## O que cada rotina cobre

| # | Rotina | Cobre | Depende de |
|--:|---|---|---|
| 1 | [`checar_links.py`](checar_links.py) | Links relativos, âncoras e imagens; referências ao código (`../projeto-fonte/...`) com arquivo, faixa de linhas `(L48-77)` e símbolo conferidos **no commit fixado** `0000000` (wiki: `0000001`); diferença só de maiúsculas; link que passa por link simbólico, que o GitHub não segue | git |
| 1b | [`checar_links_codigo.py`](checar_links_codigo.py) | Links de código no formato duplo `[arquivo](local) ([github](url))`: par presente, commit do link igual ao da versão documentada do módulo ([`modulos_commits.json`](modulos_commits.json)), caminho e âncora `#L48-L77` iguais aos do local, arquivo existente no commit, ressalva "Base remota:" nos documentos que citam arquivo ajustado na branch `autor`, nomes de arquivo de código em crase sem link. O passe que escreve os pares é [`passe_links_codigo.py`](passe_links_codigo.py) | git |
| 2 | [`checar_ids.py`](checar_ids.py) | Registro de definições e usos de F, S, VAL, RQ-DSH, M, L, REQ-\*, RQ-CONS, RQ-protótipo, RQ-QUA (ERRO/AVISO) e de ADR, DDR, RDR, OQ, RSK, TD, PAT, ALG, CQ, ACH (INFO): uso sem definição, definição duplicada, saltos em sequências contíguas | nada |
| 3 | [`checar_fatos.py`](checar_fatos.py) | Números de [`fatos.yaml`](fatos.yaml) nos documentos listados, com formatos brasileiros ("12.345", "45,6%", "123,45 bi"); divergência por `padrao`; com `--completo`, reexecuta as consultas SELECT no banco | docker compose (só `--completo`) |
| 4 | [`checar_frontmatter.py`](checar_frontmatter.py) | Campos obrigatórios, `status`, `atualizado` x data de modificação, `commit-codigo`/`commit-wiki`, seção "Veja também", presença do documento em algum README, contagens do mapa de pastas | git |
| 5 | [`checar_diagramas.py`](checar_diagramas.py) | `plantuml -checkonly`, SVG ausente ou mais antigo que o `.puml`, SVG órfão, diagrama não citado, SVG citado inexistente, índice do README raiz | plantuml |
| 6 | [`checar_referencias.py`](checar_referencias.py) | `.bib` (chaves duplicadas, campos, formato de DOI e arXiv), `\cite` x `.bib`, `referencias.md` x `referencias.bib`, PDFs de `referencias-pdf/` com linha, tamanho e sha256 corretos no `INDEX.md`; PDF rastreado pelo git que o manifesto manda deixar fora (`PDF-RASTREADO-INDEVIDO`) | nada (sem rede) |
| 7 | [`checar_rastreabilidade.py`](checar_rastreabilidade.py) | `RQ-DSH`, `RQ-CONS`, `RQ-protótipo`, `RQ-QUA` e `REQ-*`: critério de aceitação, teste e origem; referência a requisito inexistente; testes x requisitos; registro x matriz | nada |
| 8 | [`checar_codigo_vs_docs.py`](checar_codigo_vs_docs.py) | `commit-codigo` dos documentos x HEAD de `projeto-fonte`; arquivos alterados desde `0000000` e os documentos que os citam; faixas de linhas citadas que caem em trechos alterados | git |
| 10 | [`checar_privacidade.py`](checar_privacidade.py) | Segredos, `ticket`, chave `?r=` de relatório externo, CPF/CNPJ, e-mail, rótulos `NOME-código` e nomes depois de "autor/autor" (regra de [CONVENCOES.md](../CONVENCOES.md), seção 7). No texto extraído de `referencias-md/` valem segredos, CPF e dados de protocolo de assinatura | nada |
| 11 | [`checar_estudos.py`](checar_estudos.py) | Estudos de referência: `indice.json`, README de `referencias-md/` e blocos das fichas em dia com as fontes; documentos que linkam o PDF em vez da ficha; `anotacoes.json` sem estudo órfão; imagens descartadas ainda presentes, imagens sem avaliação e referências a imagem ausente; fila de fichas e anotações pendentes (INFO) | nada |
| 12 | [`checar_fichas.py`](checar_fichas.py) | Fichas de leitura: números `[V]` com página conferidos no texto extraído e no PDF local (`FICHA-NUMERO-OUTRA-PAGINA`, `FICHA-NUMERO-NAO-ACHADO`), páginas citadas que o PDF não tem, imagens `alto` sem linha na tabela de figuras, tabela de figuras sem a imagem embutida, seções do modelo ausentes; `--tabela` mostra a fila de releitura por ficha. Só AVISO e INFO: é pista para o autor reler, não prova de erro | nada |

Ferramentas externas são **opcionais**: se `plantuml`, `latexmk`, `docker compose` ou `psql` faltarem, a rotina avisa e pula só aquela checagem. O módulo comum é [`_comum.py`](_comum.py) e o orquestrador é [`coerencia.py`](coerencia.py).

Tolerância a arquivos que ainda não existem: a pasta `publicacoes/latex/`, o `INDEX.md` de `referencias-pdf/`, as famílias `RQ-CONS`/`RQ-protótipo`/`RQ-QUA` e os diagramas `pm-*.puml` podem faltar sem erro. Falta ERRO só quando **um documento existente aponta** para o arquivo ausente.

## Recursos de IA e cópia dos PDFs

[`indexar_recursos_ia.py`](indexar_recursos_ia.py) **escreve**: gera, a partir de [`recursos.json`](../05-pesquisa/recursos-de-ia/recursos.json), as tabelas entre marcadores da área [Recursos de IA](../05-pesquisa/recursos-de-ia/README.md). Confere identificadores, etapas, recursos citados e caminhos.

```bash
python3 -I _rotinas/indexar_recursos_ia.py              # confere e grava
python3 -I _rotinas/indexar_recursos_ia.py --verificar  # não grava; sai com 1 se houver erro ou página desatualizada
```

## Índice de termos

[`indexar_termos.py`](indexar_termos.py) **escreve**: cruza o [vocabulário](../05-pesquisa/vocabulario/README.md) com as palavras-chave de cada estudo e com o título e os subtítulos das páginas, e grava `05-pesquisa/vocabulario/indice-termos.json`, lido pelo site. Entra na rotina de derivados: o arquivo muda quando mudam o vocabulário, o índice dos estudos ou um título.

```bash
python3 -I _rotinas/indexar_termos.py              # grava
python3 -I _rotinas/indexar_termos.py --verificar  # não grava; sai com 1 se estiver atrasado
```

## Levantamento de um termo

[`termo.py`](termo.py) levanta, sem modelo, o que os estudos dizem sobre um termo, para a leitura que monta a ficha dele ([hipótese 8](../05-pesquisa/experimentos/08-fichas-de-termo.md)). `levantar` conta as menções por estudo e página no texto extraído, fora das referências; junta as palavras vizinhas, sem as funcionais; separa frases com cara de definição ou de relação; e monta um pacote de leitura. `contagem` faz a contagem de todo o vocabulário. `conferir` verifica se cada trecho de um TOML de entradas está na página citada. As saídas vão para `05-pesquisa/fichas-de-termos/dossies/`, fora do git. No piloto, [`experimentos/h8_fichas.py`](experimentos/h8_fichas.py) guarda as entregas de dois leitores, confere cobertura e trechos, mede a concordância, sorteia a amostra e, depois do julgamento, calcula o acerto.

```bash
python3 -I _rotinas/termo.py levantar taxonomia --forma "taxonom*"
python3 -I _rotinas/termo.py contagem
python3 -I _rotinas/termo.py conferir ARQUIVO.toml
```

## Equivalência de termos

[`sugerir_equivalencias.py`](sugerir_equivalencias.py) sugere pares de expressões que podem ser o mesmo conceito, pela proximidade de embeddings no Ollama local. Só sugere depois de a [hipótese 9](../05-pesquisa/experimentos/09-embeddings-mesmo-conceito.md) estar atendida, grava candidatas sem aprovar nenhuma e não altera o vocabulário. O fluxo está em [equivalência de termos](../05-pesquisa/recursos-de-ia/equivalencia-de-termos.md). A medida da hipótese é de [`experimentos/embeddings_pares.py`](experimentos/embeddings_pares.py), e a da segunda rodada, de [`experimentos/h9_segunda.py`](experimentos/h9_segunda.py), que também sorteou os pares dela e confere neles a [hipótese 5](../05-pesquisa/experimentos/05-modelo-de-decisao.md#confirmação-em-amostra-nova).

```bash
python3 -I _rotinas/sugerir_equivalencias.py --autoteste
python3 -I _rotinas/sugerir_equivalencias.py --conferir
```

## Fórmulas de busca

[`formulas.py`](formulas.py) lê [`05-pesquisa/buscas/formulas.toml`](../05-pesquisa/buscas/formulas.toml), confere a estrutura de cada fórmula, traduz para o OpenAlex, monta as consultas com os identificadores dos estudos, mede o que do vocabulário fica fora e gera a página de [consultas](../05-pesquisa/buscas/consultas.md). Não consulta serviço nenhum. Entra na rotina de derivados. A opção `--preparar-sementes` cria ou completa as folhas de relevância, sem mudar respostas. Detalhes em [buscas da pesquisa](../05-pesquisa/buscas/README.md) e, por dentro, em [como funcionam as rotinas de busca](../05-pesquisa/buscas/rotinas.md#da-fórmula-à-consulta).

```bash
python3 -I _rotinas/formulas.py --autoteste
```

## Coleta nas bases

[`coletar.py`](coletar.py), com o pacote `coleta/`, envia as fórmulas ao OpenAlex, ao arXiv, ao Scopus e ao Semantic Scholar, importa arquivos exportados por outras bases, guarda as respostas como chegaram, registra cada busca, monta o corpus sem repetidos e o resume em tabelas e gráficos, com o veículo de cada obra e os termos das fórmulas nos resultados. `contar`, `coletar` e `retomar` usam a rede; o resto não. Não entra na rotina de derivados. Uso e limites em [buscas da pesquisa](../05-pesquisa/buscas/README.md#coletar); o funcionamento, em [como funcionam as rotinas de busca](../05-pesquisa/buscas/rotinas.md#uma-execução-de-coleta).

```bash
python3 -I _rotinas/coletar.py --autoteste
```

## Biblioteca das buscas

[`biblioteca.py`](biblioteca.py) refaz, das respostas já guardadas, as tabelas para escolher o que ler por inteiro (identificador estável, endereços de texto completo, palavras-chave, semelhança com os estudos anotados, citações, eventos e listas de candidatas) e sorteia a folha de julgamento. Não usa a rede nem modelo e não entra na rotina de derivados. Uso, colunas e limites em [biblioteca e candidatas à leitura](../05-pesquisa/buscas/biblioteca.md); a medida da folha julgada é de [`experimentos/h10_selecao.py`](experimentos/h10_selecao.py) ([hipótese 10](../05-pesquisa/experimentos/10-selecao-de-candidatos.md)). A skill [`selecionar-candidatos`](../.agents/skills/selecionar-candidatos/SKILL.md) conduz o uso. Os testes usam dados inventados:

```bash
python3 -I _rotinas/biblioteca.py --autoteste
```

## Expressões candidatas a termo

[`expressoes.py`](expressoes.py) tira dos títulos e resumos do corpus as expressões de duas ou três palavras que ainda não estão no vocabulário, nos grupos de busca nem nas fórmulas, e grava uma lista para o autor julgar. Não usa rede nem modelo, não aprova termo e não entra na rotina de derivados. Uso, critérios e limites em [como funcionam as rotinas de busca](../05-pesquisa/buscas/rotinas.md#expressões-dos-resumos). Os testes usam dados inventados:

```bash
python3 -I _rotinas/expressoes.py --autoteste
```

## Julgamento de amostras

[`julgamentos.py`](julgamentos.py) lê as amostras em TOML de [`05-pesquisa/experimentos/julgamentos/`](../05-pesquisa/experimentos/julgamentos/), junta a cada caso o caminho até o conteúdo original e grava só a resposta, a nota e a data. Além das amostras das hipóteses, há as folhas de [relevância dos estudos](../05-pesquisa/buscas/README.md#marcar-a-relevância) e a de [candidatas das buscas](../05-pesquisa/experimentos/10-selecao-de-candidatos.md), que mostra título, resumo e endereços de obras ainda não anotadas. Uma amostra com a chave `suspensa` no topo do arquivo, como a da [segunda rodada da hipótese 9](../05-pesquisa/experimentos/09-embeddings-mesmo-conceito.md#suspensão), abre só para leitura. É o que a tela `/julgar` do site usa, só em localhost: em `site/`, rode `npm start` (ou `npm run build` e `npm run serve`) e use o menu **Julgar (local)**; os detalhes estão no [README do site](../site/README.md). A variável de ambiente `JULGAMENTOS_DIR` aponta para cópias, nos ensaios.

```bash
python3 -I _rotinas/julgamentos.py folhas
```

## Agentes, edição pela web e conflitos

| Rotina | O que faz |
|---|---|
| [`checar_agentes.py`](checar_agentes.py) | Confere `AGENTS.md`, os arquivos que apontam para ele (Claude Code, GitHub Copilot, Cline, Gemini CLI), as skills (especificação, links), o registro e os [diagramas das skills](../05-pesquisa/recursos-de-ia/comportamentos-das-skills.md); entra na rotina de derivados |
| [`estado_da_sessao.py`](estado_da_sessao.py) | Resumo só de leitura para começar uma sessão: git, ferramentas, skills, pendências |
| [`avaliar_envio.py`](avaliar_envio.py) | Diz o que um envio atrasou e monta o patch, sem commit; é o que o fluxo `avaliar` do GitHub roda a cada envio a `master` |
| [`sincronizar.py`](sincronizar.py) | Traz o que chegou na origem, prevê conflitos, acompanha um merge em andamento e dá um comando por vez; só sugere envio no ramo que acompanha a origem; não faz commit |
| [`conflitos.py`](conflitos.py) | Lista conflitos conceituais visíveis por programa |
| [`candidatos.py`](candidatos.py) | Confere `05-pesquisa/candidatos.toml` (fontes, termos e questões com estado e decisão); entra na rotina de derivados |
| [`condensacao.py`](condensacao.py) | Separa, num resumo, o que é cópia da fonte do que precisa de aprovação |
| [`concordancia.py`](concordancia.py) | Acordo observado e kappa de Cohen entre dois avaliadores, com a lista de desacordos |
| [`vocabulario.py`](vocabulario.py) | Único leitor do vocabulário em TOML: gera o JSON |
| [`propor_sinonimos.py`](propor_sinonimos.py) | Propõe rótulos e sinônimos com modelo local, sem aprovar |

Para editar pelo GitHub: o link "Editar" de cada página abre o arquivo no ramo publicado (a tecla `.` na página do repositório abre o editor completo). **Salvar lá publica o site na hora**, ainda com os arquivos gerados atrasados; o resumo da execução `avaliar` diz o que atrasou e traz o patch. Depois, no computador, `python3 -I _rotinas/sincronizar.py`.

## Skills candidatas de terceiros

[`skills_candidatas.py`](skills_candidatas.py) copia skills de outras pessoas para [`referencias-skills/`](../referencias-skills/README.md), a partir de [`fontes-skills.json`](../referencias-skills/fontes-skills.json): cabeçalho com origem, commit, versão, licença e links, nomes trocados para nenhum agente carregá-las, hashes e o [catálogo](../05-pesquisa/recursos-de-ia/skills-candidatas.md). Não instala nem executa nada. Só `--baixar`, `--atualizar` e `--novidades` usam a rede; `--verificar` entra na rotina de derivados.

```bash
python3 -I _rotinas/skills_candidatas.py --novidades   # o que mudou na origem; não grava
python3 -I _rotinas/skills_candidatas.py --verificar   # confere cópias, cabeçalhos e catálogo
```

## Ferramentas dos links de código

Estas ferramentas escrevem ou preparam os links de código no formato `[arquivo](local) ([github](url))` (convenções, seção 3); só leem o git:

| Script | O que faz |
|---|---|
| [`repositorios.json`](repositorios.json) | Fonte única dos repositórios: remoto, commit do limite da versão documentada, regra de arquivo citável e padrões de URL |
| [`mapa_commits_modulos.py`](mapa_commits_modulos.py) | `--gerar` grava [`modulos_commits.json`](modulos_commits.json) (por arquivo: commit de introdução, commit da versão documentada, branches remotas) e [`ajustes_autor.json`](ajustes_autor.json) (os ajustes da branch `autor`); `--verificar` confere sem gravar |
| [`passe_links_codigo.py`](passe_links_codigo.py) | Acrescenta o par ` ([github](url))` aos links locais de código (e, com `--mencoes`, liga os nomes de arquivo entre crases); `--atualizar` corrige pares existentes; `--provar` prova por reversão que só os links mudaram |
| [`gerar_inventario_modulos.py`](gerar_inventario_modulos.py) | Gera a tabela de módulos entre marcadores em [`inventario-de-modulos.md`](../02-projeto-fonte/codigo/inventario-de-modulos.md) (pipeline) e no equivalente da protótipo |
| [`gerar_ressalvas_autor.py`](gerar_ressalvas_autor.py) | Escreve, depois do título de cada documento que cita arquivo ajustado na `autor`, a ressalva com a branch remota de base e o commit original |
| [`gerar_cabecalhos.py`](gerar_cabecalhos.py) | Escreve em cada documento o bloco do cabeçalho misto OKF e Docusaurus (`type`, `title`, `description`, `tags`, `sources` e as chaves `x-kdr-*` do git), entre `# okf:inicio` e `# okf:fim`; `--verificar` confere sem gravar e `--provar` prova que, sem o bloco, o texto é o da revisão. Não muda a data de modificação do arquivo |
| [`fontes_pdf.py`](fontes_pdf.py) | Mantém o manifesto [`fontes.json`](../05-pesquisa/referencias-pdf/fontes.json) dos PDFs de referência (link original, SHA-256, tamanho, se o PDF fica no git): `--gerar` o monta do índice e dos PDFs locais, `--verificar` confere o SHA-256 de cada PDF local, `--baixar` baixa de novo os que faltam (só quando você pede, conferindo o SHA-256) e `--gitignore` atualiza o bloco do `.gitignore` e mostra o `git rm --cached` dos PDFs que saem do índice do git |
| [`pdf_para_markdown.py`](pdf_para_markdown.py) | Converte os PDFs de `05-pesquisa/referencias-pdf/` em Markdown em `05-pesquisa/referencias-md/`, com marca de página ligada ao **endereço original** do PDF (`fontes.json`), imagens deduplicadas por SHA-256 em `imagens/` e tabelas; o backend `marker` (Marker 2.x em `~/.venvs/marker`, fora dos repositórios) extrai tabelas em HTML e figuras, o `pdftotext` (padrão, sem download) extrai texto, imagens raster e tabelas aproximadas, e o `pymupdf4llm` é opcional |

A conferência é a rotina `links_codigo`. Ordem de uso depois de mudar documentos: `passe_links_codigo.py --executar`, depois `--mencoes --executar`, depois `gerar_ressalvas_autor.py --executar` e `coerencia.py --so links_codigo`.

## Ferramentas dos estudos de referência

Definem o fluxo do PDF à ficha de leitura (descrito em [`fluxo-de-estudos.md`](../05-pesquisa/fluxo-de-estudos.md)); as skills correspondentes estão na seção seguinte:

| Script | O que faz |
|---|---|
| [`fontes_pdf.py`](fontes_pdf.py) | Mantém [`fontes.json`](../05-pesquisa/referencias-pdf/fontes.json) (link original, SHA-256, se o PDF fica no git): `--gerar`, `--verificar`, `--baixar`, `--gitignore` e `--adicionar URL --nome N` (PDF novo, só com autorização) |
| [`pdf_para_markdown.py`](pdf_para_markdown.py) | PDF em Markdown (Marker por padrão), com imagens deduplicadas, links ao endereço original e, no fim, a chamada ao indexador |
| [`avaliar_imagens.py`](avaliar_imagens.py) | Folhas de contato, veredito de valor por imagem (`alto`, `medio`, `baixo`, `descartar`), `--aplicar` remove as descartadas |
| [`indexar_estudos.py`](indexar_estudos.py) | Gera `indice.json` (com a pontuação de contribuição), o README de `referencias-md/`, o bloco de cada ficha, o [mapa de estudos](../05-pesquisa/mapa-de-estudos.md) e a lista de [itens fora do escopo](../05-pesquisa/lacunas-fora-do-escopo.md); `--anotar`, `--avaliar` (lacunas e oportunidades), `--contexto` (pacote de contexto para modelo ou subagente), `--conferir` (ancoragem dos rascunhos), `--citacoes STEM`, `--pendentes` (inclui os sem revisão humana), `--revisar STEM...` (o **autor** marca que releu a ficha e a anotação; `--desfazer` desmarca; alimenta o filtro "Revisão humana" de `/estudos` no site), `--religar-pdfs`, `--verificar` |
| [`graphify_estudos.py`](graphify_estudos.py) | Camada dos estudos no grafo cruzado, sem LLM: liga cada estudo às lacunas `LAC-nn`, oportunidades `OPO-nn`, pilares, páginas do PDF, palavras-chave e citações no LaTeX a partir do `indice.json`; é chamada por `graphify_pontes.py`; sozinha, `--fora` lista as páginas que as fichas citam e que não existem no PDF (ver [GRAFO](GRAFO.md)) |
| [`preparar_lotes.py`](preparar_lotes.py) | Prepara trabalho em lote por subagentes, fora do repositório, em três modos: `anotar` (padrão: Haiku, estudos pendentes, lotes de 6, `contexto.md` e `lote-NN.md`; ver a skill `anotar-estudo`), `ficha` (Sonnet: fichas que faltam, com `tarefa-ficha.md` e `--perguntas`) e `imagens` (Sonnet: leitura das imagens `alto` e `medio` cuja ficha ainda não tem a subseção de figuras, com `lote-NN-manifesto.json`); os modelos de tarefa (texto, para não entrarem no site) ficam em `modelos/` |
| [`achar_pagina.py`](achar_pagina.py) | Acha a página de um trecho ou de um número no texto extraído de um estudo (ou no PDF local com `--pdf`): `achar_pagina.py STEM 'trecho'` e `--numero 0,951` (acha `0.951`). É a biblioteca de página do `checar_fichas.py` e do `graphify_estudos.py`; use antes de escrever `[V]` com página |
| [`carimbar_atualizado.py`](carimbar_atualizado.py) | Põe no `atualizado` do front-matter a data da última alteração dos documentos defasados (`FM-DATA-DEFASADA`); só lista sem `--executar` |
| [`anotar_com_ollama.py`](anotar_com_ollama.py) | Primeira passada **local** (Ollama, `gemma3:12b` por padrão; só stdlib) de `anotar-estudo`, sem token de API e sem tirar o texto da máquina: rascunhos de palavras-chave inferidas, contribuição e rótulos fora do repositório, com número, palavra-chave e trecho de evidência conferidos contra o estudo e cada estudo classificado em `revisar`, `auditoria` ou `direto`; `--estimar`, `--retomar`, `--comparar`/`--referencia`/`--gabarito` (tabela de calibração), `--reprocessar`, `--separar`. Lacunas pelo modelo local (`--fase completa`) não são recomendadas. Seção 8 de [`fluxo-de-estudos.md`](../05-pesquisa/fluxo-de-estudos.md) |
| [`gerar_proveniencia.py`](gerar_proveniencia.py) | Gera [`PROVENIENCIA.md`](../05-pesquisa/referencias-pdf/PROVENIENCIA.md): de onde veio cada arquivo de terceiros (PDFs e cópias de repositórios abertos), com link para a origem e permalink no commit lido; lê `fontes.json` e o `INDEX.md`; `--verificar` confere |
| [`atualizar_derivados.sh`](atualizar_derivados.sh) | Recalcula, na ordem certa, tudo que é gerado dos estudos e dos documentos (índice, fichas, mapa, cabeçalhos OKF, `Home.md`, cópia dos índices para o site); com `--verificar` só confere (`--rapido` sem os cabeçalhos, `--ci` sem os PDFs locais) |

## Skills do projeto (`.agents/skills/`)

| Skill | Quando usar |
|---|---|
| [`iniciar-sessao`](../.agents/skills/iniciar-sessao/SKILL.md) | Começo de sessão em qualquer ferramenta: regras, estado e pendências, só leitura |
| [`resolver-conflito`](../.agents/skills/resolver-conflito/SKILL.md) | Conflito de merge ou de conteúdo: dois lados, precedência e decisão do autor |
| [`registrar-uso-de-ia`](../.agents/skills/registrar-uso-de-ia/SKILL.md) | Registrar cada rodada de inteligência artificial no índice de recursos |
| [`revisao-de-escopo`](../.agents/skills/revisao-de-escopo/SKILL.md) | Planejar ou conduzir uma revisão de escopo ou sistemática |
| [`registrar-buscas`](../.agents/skills/registrar-buscas/SKILL.md) | Registrar buscas exploratórias na hora e levar achados aos candidatos |
| [`rodar-buscas-estruturadas`](../.agents/skills/rodar-buscas-estruturadas/SKILL.md) | Rodada das buscas com fórmulas: coletar, juntar, analisar, ler o sentido dos termos novos, sugerir buscas complementares e conferir antes do envio |
| [`condensar-com-aprovacao`](../.agents/skills/condensar-com-aprovacao/SKILL.md) | Resumir só levando adiante o que o autor aprovar |
| [`auditar-adversarialmente`](../.agents/skills/auditar-adversarialmente/SKILL.md) | Revisão que tenta refutar o trabalho, com achados conferidos |
| [`triar-em-dupla`](../.agents/skills/triar-em-dupla/SKILL.md) | Triagem com dois avaliadores, concordância e desacordos com motivo |
| [`coerencia-artefatos`](../.agents/skills/coerencia-artefatos/SKILL.md) | Checar ou manter coerentes os documentos (links, IDs, números, front-matter, diagramas, referências, LaTeX, privacidade) |
| [`propagar-mudanca`](../.agents/skills/propagar-mudanca/SKILL.md) | Listar e aplicar, com confirmação, tudo o que acompanha uma mudança de conceito, ID, tabela ou número |
| [`atualizar-fatos`](../.agents/skills/atualizar-fatos/SKILL.md) | Reexecutar `fatos.yaml` depois de uma carga nova ou quando um número divergir |
| [`registrar-verificacao`](../.agents/skills/registrar-verificacao/SKILL.md) | Transformar uma medição em evidência `[V]` (próxima linha `L-nn`) |
| [`novo-requisito`](../.agents/skills/novo-requisito/SKILL.md) | Criar ou revisar um requisito `RQ-CONS` ou `RQ-protótipo` com critério, teste e origem |
| [`auditar-referencias`](../.agents/skills/auditar-referencias/SKILL.md) | Conferir se a obra existe e se o título bate com o DOI (precisa de rede) |
| [`avaliar-lacuna-e-oportunidade`](../.agents/skills/avaliar-lacuna-e-oportunidade/SKILL.md) | Ver se um estudo contrapõe ou reforça uma lacuna já identificada (`LAC-nn`) ou revela uma oportunidade de estudo, dentro ou fora do escopo |
| [`novo-estudo`](../.agents/skills/novo-estudo/SKILL.md) | Estudo novo: registrar o PDF, extrair, avaliar imagens, escrever a ficha, anotar e indexar |
| [`anotar-estudo`](../.agents/skills/anotar-estudo/SKILL.md) | Palavras-chave inferidas e contribuição de um estudo para a pesquisa |
| [`contrastar-estudo-e-relatorio`](../.agents/skills/contrastar-estudo-e-relatorio/SKILL.md) | Contrastar o que o relatório e os artigos afirmam com o texto extraído e a ficha, e atualizar a ficha |

## Recálculo automático: hook de git e workflow

- **Script único:** [`atualizar_derivados.sh`](atualizar_derivados.sh) recalcula os arquivos gerados; `--verificar` só confere e sai com 1 se algo estiver fora de dia. Não faz commit nem `git add`.
- **Aviso de arquivos sem commit:** como as checagens leem o disco, `--verificar` (fora do `--rapido`) lista no fim o que não tem commit, sem mudar o código de saída. Antes de enviar, essa lista não deve aparecer, ou o que está nela não pode fazer falta ao envio.
- **Hook de pre-commit** em [`.githooks/pre-commit`](../.githooks/pre-commit): se o commit toca `05-pesquisa/`, `_rotinas/`, `diagramas/`, as skills ou o `Home.md`, roda a verificação rápida (cerca de 1,5 s) e bloqueia o commit com o comando de correção. **Para ativar** (uma vez por clone): `git config core.hooksPath .githooks`; para pular uma vez, `git commit --no-verify`.
- **Workflow** em [`.github/workflows/derivados.yml`](../.github/workflows/derivados.yml): a cada push e pull request, confere os arquivos gerados (`--verificar --ci`, com histórico completo para os cabeçalhos) e roda os testes e o build do site.

## Severidades e como ler o relatório

| Severidade | Significado | Faz a saída ser 1? |
|---|---|---|
| ERRO | Quebra a coerência: link ou âncora quebrados, faixa de linhas fora do arquivo, ID sem definição ou duplicado, número de `fatos.yaml` ausente ou divergente, segredo, PDF com sha256 errado | sim |
| AVISO | Pede revisão humana: heurística (símbolo fora da faixa), divergência antiga, data defasada, arquivo alterado no código | não |
| INFO | Contexto: arquivo posterior ao commit fixado, família ainda sem documento, resumo da rotina | não |

O [relatório](../_progresso/coerencia-relatorio.md) tem: cabeçalho (data, modo, commits), tabela de contagens por rotina e por severidade, e, para cada rotina, a contagem por regra e os **30 primeiros achados** (ERRO antes de AVISO). A primeira execução é o **relatório de base**: o que já divergia fica listado; corrija à mão, só o que for trivial e sem ambiguidade, com revisão. Para ver todos os achados de uma rotina: `python3 -I _rotinas/coerencia.py --so <rotina> --tudo`.

## `fatos.yaml`

Lista de itens com `nome`, `valor` (número com ponto decimal, sem separador de milhar), `unidade`, `data`, `fonte` (um `L-nn` de [verificações](../_progresso/verificacoes.md) ou texto livre), `consulta` (opcional, só SELECT/WITH), `tolerancia` (opcional), `documentos` (caminhos onde o fato aparece) e `padrao` (opcional, regex com o número no grupo `v`). O formato completo e os códigos de achado estão no topo de [`checar_fatos.py`](checar_fatos.py). Regras que valem para todo fato novo:

- o valor tem de existir **no texto** de pelo menos um dos documentos listados (nada de fato inventado);
- valores de sistemas externos não têm `consulta`; os de um banco local têm, para a skill [atualizar-fatos](../.agents/skills/atualizar-fatos/SKILL.md) reexecutar;
- arredondamentos só valem com 3 algarismos significativos para sufixos ("123,45 bi") e 2 para decimais ("12,3%").

## Como adicionar uma regra nova

1. **Novo fato numérico**: acrescente um item a `fatos.yaml` (copie um vizinho), liste os documentos e rode `python3 -I _rotinas/coerencia.py --so fatos`. Se o documento cita o número em mais de uma forma, use `padrao`.
2. **Nova família de identificadores**: acrescente uma entrada a `FAMILIAS` em [`checar_ids.py`](checar_ids.py) (nome, prefixo, regex, arquivo canônico, `principal` ou `info`, se confere saltos). Famílias `RQ-xxx` ainda não registradas aparecem como `ID-FAMILIA-NOVA` (INFO).
3. **Nova checagem numa rotina existente**: escreva o teste dentro de `checar(ctx)` e registre com `col.erro(...)`, `col.aviso(...)` ou `col.info(...)`, passando um **código de regra** em maiúsculas (por exemplo `LINK-CASO`) para aparecer na contagem por regra.
4. **Nova rotina**: crie `checar_<nome>.py` com `NOME`, `DESCRICAO` e `checar(ctx) -> list[Achado]` (copie a menor rotina, [`checar_latex.py`](checar_latex.py) ou [`checar_referencias.py`](checar_referencias.py)), termine com `c.executar_cli(NOME, DESCRICAO, checar)`, acrescente a tupla em `ROTINAS` de [`coerencia.py`](coerencia.py) e o nome em `ROTINAS_LISTA` do [`Makefile`](Makefile).
5. Rode `python3 -I _rotinas/coerencia.py` e confira o relatório; uma regra nova que gera centenas de achados em documentos antigos deve nascer como AVISO ou INFO, não ERRO.

Regra firme: **nunca imprima o valor de um segredo ou dado pessoal**; mostre só caminho, linha e tipo.

## Limitações conhecidas

- **Sem rede.** DOI e arXiv só têm o **formato** conferido. Para saber se a obra existe e se o título bate com o registro, use a skill [auditar-referencias](../.agents/skills/auditar-referencias/SKILL.md) (Scholar Sidekick).
- **Símbolos nas faixas de linhas** são heurística. Os ERROS (arquivo inexistente no commit fixado, faixa fora do arquivo) são exatos. Para o símbolo entre crases da mesma linha: se nenhum aparece na faixa citada, mas existe em outro ponto do arquivo, é INFO (`SIMBOLO-FORA-DA-FAIXA`); se nenhum existe no arquivo e todos são identificadores `snake_case`/`CamelCase`, é AVISO (`SIMBOLO-AUSENTE`; muitos são nomes de tarefa ou coluna que vêm de outro arquivo, então confira antes de corrigir); palavras comuns, hashes e páginas da wiki só geram INFO.
- **IDs do tipo `Lnn`** (verificações) se confundem com números de linha de código (`L48`). Só contam como ID de verificação os que aparecem em linha com link para `verificacoes.md`, na forma `L-nn` ou logo depois da palavra "verificação/verificações". Citações fora desses contextos não são conferidas.
- **Prefixos que colidem**: `M-nn` tem dois sentidos (métricas entre rodadas e indicadores da elicitação); a rotina aponta a colisão, mas não sabe qual é a certa.
- **`fatos.yaml`** só confere os documentos listados e, via `padrao`, frases que o padrão alcança; uma frase que cita o mesmo fato com outras palavras passa sem ser vista. Valores históricos de execuções anteriores podem gerar AVISO em outros documentos.
- **Data de modificação** (`atualizado` x mtime) depende do sistema de arquivos: um `git checkout` ou uma cópia sem preservar datas zera a comparação.
- **Banco**: `--completo` usa o atalho do compose local e só roda consultas SELECT/WITH com `default_transaction_read_only`; sem o banco no ar, as consultas são puladas com AVISO.
- **LaTeX**: `latexmk` roda numa cópia temporária; classes ausentes (por exemplo `llncs`) fazem a compilação falhar, e isso aparece como ERRO.
- **O que não é conferido**: se uma frase continua verdadeira; a qualidade de uma citação; links externos (`http`); imagens PNG; o conteúdo do `.xlsx`.

## Veja também

- [Relatório de coerência (gerado)](../_progresso/coerencia-relatorio.md)
- [Ferramentas de verificação das trilhas originais](../_progresso/ferramentas/README.md)
- [Convenções da documentação](../CONVENCOES.md)
- [Skill coerencia-artefatos](../.agents/skills/coerencia-artefatos/SKILL.md)
