---
titulo: 'Revisão de texto da segunda versão: língua e coerência'
trilha: PESQ
onda: 1
status: rascunho
atualizado: 2026-12-08
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Publication
title: "Revisão de texto da segunda versão: língua e coerência"
description: "Revisão de acentuação, pontuação, gramática e coerência do artigo, do formulário e das fichas, pedida em 08/12/2026, sobre o que está no repositório depois dos commits daquela tarde."
tags: ["Pesquisa", "Publicações"]
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: 0a8167c
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Revisão de texto da segunda versão: língua e coerência

Revisão de acentuação, pontuação, gramática e coerência do artigo, do formulário e das fichas, pedida em 08/12/2026, sobre o que está no repositório depois dos commits daquela tarde. A revisão não alterou arquivos. Depois dela, o autor aceitou as recomendações, aplicadas no mesmo dia: as letras a a h e as sugestões, menos as de número 59, 63 e 81 a 83; os ajustes das fichas (letra j) ficam para depois da entrega. Na letra b, trocou-se a frase, porque o conteúdo extraído fica no repositório. As tabelas retratam o texto de antes das mudanças `[V]`. Os caminhos curtos são de `latex/artigo-outlook-v2/sections/`; "formulário" é `formulario-research-kb-lab`. Os itens daqui se somam aos da [revisão crítica](revisao-critica-v2.md) e não os repetem.

## Resultado

- **Acentuação e ortografia:** o corretor do macOS em português não achou erro no artigo nem no formulário; o que apontou eram identificadores e termos técnicos. A leitura achou "MacOS" (criado pelo gerador) e uma crase numa ficha `[V]`.
- **Pontuação e gramática:** poucos erros, listados abaixo.
- **Coerência:** é onde está o que importa; as seis primeiras decisões abaixo são dela.
- **PDF:** 78 páginas, sem referência indefinida, comando à vista ou pontuação dobrada fora das iniciais das referências `[V]`.

Cada trecho foi localizado por programa no arquivo e na linha indicados `[V]`. A leitura foi feita por agentes auxiliares; conferi na fonte os que mudam o sentido `[V]`.

## Para decidir

Responda com as letras ou os números, ou "tudo".

| # | Questão | Recomendação |
|--:|---|---|
| a | `objetivos.tex:1` diz que a pergunta se desdobra em **cinco eixos**; `perguntas.tex:15` traz **seis subperguntas**, com outros temas (os cinco omitem avaliação e lacunas e incluem ferramentas de busca) | trocar a frase dos cinco eixos por uma remissão às seis subperguntas |
| b | `anexos-base.tex:78` afirma que o que não pode ser redistribuído **fica fora do repositório**. Hoje não é verdade (decisão 6 da revisão crítica) | tirar os textos reservados; sem isso, trocar a frase |
| c | `anexos-base.tex:114` e o formulário dizem que **cada** texto extraído tem link original; dois não têm | acrescentar "quando há" |
| d | O formulário (linha 864) **também** afirma "e não as etapas do ciclo", que nunca foi medido; a revisão crítica só apontava o artigo | retirar nos dois |
| e | `anexos-processo.tex:13` fala das 81 fichas "sem revisão" e fica fora da troca de redação já decidida | trocar junto, para não haver duas versões |
| f | "O autor declara ter conferido", num artigo de quatro autores | "um dos autores declara ter conferido" |
| g | `metodologia.tex:1` chama o trabalho de "revisão exploratória"; adiante é "Technology Outlook apoiado por mapeamento sistemático" | usar o segundo nome |
| h | Aplicar os 18 erros de língua e os 8 de coerência das duas primeiras tabelas, mais os consertos do gerador | sim |
| i | Aplicar as 57 sugestões | só as que couberem no prazo |
| j | Aplicar os 60 ajustes das fichas | depois da entrega |

## Erros de língua no que será entregue

| # | Onde | Hoje | Proposta | Por quê |
|--:|---|---|---|---|
| 1 | `problema.tex:1` | `fragmentados --- mas` | `fragmentados \mbox{---,} mas` | Falta a vírgula antes de "mas", depois do travessão. |
| 2 | `fundamentacao.tex:13` | `esperadas, que a exigência pode gerar falsa sensação de segurança e propõe` | `esperadas e que a exigência pode gerar falsa sensação de segurança, e propõe` | Paralelismo quebrado: "propõe" não é terceira oração com "que". |
| 3 | `fundamentacao.tex:19` | `a triagem ficou entre nenhum e moderado, a extração, moderada,` | `o desempenho na triagem ficou entre nenhum e moderado, na extração foi moderado,` | "A triagem ficou nenhum/moderado" não concorda; o que se gradua é o desempenho. |
| 4 | `metodologia.tex:63` | `, parte vetorial testada em 6 de dezembro de forma exploratória (Seção~\ref{sec:embeddings})` | `(a parte vetorial foi testada em 6 de dezembro, de forma exploratória; Seção~\ref{sec:embeddings})` | Frase solta, sem artigo nem verbo, colada ao VOSviewer. |
| 5 | `anexos-processo.tex:11` | `E uma regra de \textbf{conteúdo externo}` | `E há uma regra de \textbf{conteúdo externo}` | Terceiro item da enumeração ficou sem verbo. |
| 6 | `anexos-processo.tex:13` | `não garante que ela foi seguida` | `não garante que ela tenha sido seguida` | "Não garante que" pede subjuntivo. |
| 7 | `anexos-processo.tex:38` | `Não funcionou ou exigiu contorno:` | `Não funcionaram ou exigiram contorno:` | Concordância com a enumeração, como em "Facilitaram o trabalho" (linha 43). |
| 8 | `anexos-processo.tex:49` | `com autorização e em palavras próprias, e sugerir` | `com autorização, para descrevê-lo em palavras próprias, e sugerir` | Não se lê "em palavras próprias"; quem usa palavras próprias é a descrição. |
| 9 | `formulário.md:443` | `no de 06/12` | `no experimento de 06/12` | Na tabela de arquitetura, "no de 06/12" fica sem antecedente. |
| 10 | `formulário.md:492` | `PDF pp. 1-4` | `PDF pp. 1–4` | Intervalo com hífen; sai assim em `gerado/grafo.tex:38`. |
| 11 | `formulário.md:556` | `a triagem pelo GPT-4 ficou` | `o desempenho do GPT-4 na triagem ficou` | "triagem ficou entre nenhum e moderado" não concorda. |
| 12 | `formulário.md:583` | `em modelo local (Ollama 0.40.18)` | `modelos locais (Ollama 0.40.18)` | São dois modelos; "em modelo local" não concorda. |
| 13 | `formulário.md:712` | `o plano gratuito limitou, e` | `o plano gratuito limitou o uso, e` | Verbo transitivo sem complemento. |
| 14 | `formulário.md:717` | `atendeu o critério` | `atendeu ao critério` | Regência; o próprio texto usa "atender a". |
| 15 | `formulário.md:764` | `\| não \| controle mecânico` | `\| sem mudança \| controle mecânico` | No artigo sai "Limitação declarada; não". |
| 16 | `formulário.json:2820` | `"changed": "não"` | `"changed": "sem mudança"` | No artigo sai "Limitação declarada; não". Mesma célula no `.md`. |
| 17 | `formulário.md:856` | `fragmentados — mas` | `fragmentados —, mas` | Falta a vírgula antes de "mas", depois do travessão. |
| 18 | `formulário.md:880` | `o catálogo e o repositório` | `o catálogo, e o repositório` | Sem vírgula, o Drive parece guardar também o repositório. |

No `.md` do formulário, as linhas 322 e 455 (listas de fontes) têm pontuação a acertar; não vão para o JSON `[V]`.

## Consertos no gerador das tabelas

Estes nascem na montagem, em `latex/gerar_formulario.py` ou no JSON, e se perdem se corrigidos direto no `.tex` `[V]`:

- `gerado/grafo.tex`: "Princípios FAIR **apoia**" e "Riscos epistêmicos **questiona**": o verbo precisa ir para o plural.
- `gerado/infra.tex`, `auditoria.tex` e `comparacao.tex`: a maiúscula automática produz "MacOS", "Gemma3:12b" e "Qwen2.5-coder:7b".
- `gerado/etapas.tex:26,28` e `etapas-detalhe.tex:32,42`: a mesma repetição do item D1 da revisão crítica ("8.729 obras… 8.729 obras").
- `gerado/etapas-detalhe.tex:54,64`: a "Saída" mostra uma anotação (ferramentas usadas, "revocação não medida").
- `gerado/reprodutibilidade.tex`: os dois-pontos depois de "usuário" e "senha" foram postos à mão; levo-os ao formulário, senão se perdem ao gerar de novo.

## Coerência no que será entregue

| # | Onde | Hoje | Proposta | Por quê |
|--:|---|---|---|---|
| 19 | `resultados.tex:105` | `Ficaram de propósito` | `Ficaram de propósito fora da lista` | Frase incompleta; no contexto, parece que ficaram dentro da lista. |
| 20 | `declaracoes.tex:22` | `os PDFs ficam fora, salvo o que não tem de onde ser baixado de novo, assim como as respostas e os resumos das bases.` | `ficam fora as respostas e os resumos das bases, assim como os PDFs, salvo o que não tem de onde ser baixado de novo.` | Ambíguo: parece que respostas e resumos também são exceção e entram. |
| 21 | `arquitetura.tex:7` | `As peças se ligam em cinco momentos (Figura~\ref{fig:harness}).` | `As peças (Figura~\ref{fig:harness}) se ligam em cinco momentos.` | A figura mostra as peças e o fluxo, não cinco momentos. |
| 22 | `anexos-base.tex:143` | `em dois experimentos` | `em três experimentos` | São três (5, 8 e 9): a linha 28 do mesmo arquivo e a tabela de sistemas dizem isso. |
| 23 | `anexos-base.tex:179` | `no Apêndice~\ref{app:skills}` | `nas Tabelas~\ref{tab:skills1} a~\ref{tab:skills3}` | Remissão ao próprio apêndice em que o texto está. |
| 24 | `anexos-literatura.tex:229` | `que o publica diz como` | `que o publica (\texttt{revisao-site-e-zotero.md}, no repositório) diz como` | "A revisão" não foi apresentada no artigo; o leitor não a acha. |
| 25 | `formulário.md:83` | `(chave fayyad1996kdd)` | `(fayyad1996kdd)` | Na tabela de maturidade a chave vira número: sai "chave [n]". |
| 26 | `formulário.md:282` | `estão em publicações importantes` | `estão listadas entre as publicações` | No artigo lê-se como veículos importantes; remete ao campo seguinte. |

## Sugestões (opcionais)

| # | Onde | Hoje | Proposta | Por quê |
|--:|---|---|---|---|
| 27 | `resumo.tex:8` | `yet often lack` | `yet do not always have` | Português diz "nem sempre dispõem"; "often lack" afirma mais. |
| 28 | `introducao.tex:12` | `a arquitetura da base e os resultados` | `a arquitetura da base, os resultados e os grafos` | Seções 9 a 11 incluem os grafos, que o roteiro omite. |
| 29 | `introducao.tex:12` | `do fluxo às observações finais` | `do fluxo às observações adicionais` | O último apêndice se chama "Observações adicionais". |
| 30 | `perguntas.tex:15` | `A pergunta sobre o processo é a primeira subpergunta` | `No formulário, a pergunta sobre o processo é a primeira subpergunta` | Linha 7 a chama de segunda pergunta; só o formulário a lista como subpergunta. |
| 31 | `mapeamento.tex:15` | `com o Elsevier LeapSpace \cite{leapspace}, o OpenResearch \cite{openresearch} e os modos` |  | Omite o Gemini Notebook, listado entre as ferramentas da exploração em `fundamentacao.tex:42`, `metodologia.tex:98`, `anexos-base.tex:83` e `declaracoes.tex:9`. |
| 32 | `fundamentacao.tex:5` | `a ontologia de proveniência do \emph{World Wide Web Consortium} (PROV-O) oferece` | `a ontologia de proveniência PROV-O, do \emph{World Wide Web Consortium}, oferece` | A sigla entre parênteses parece ser a do consórcio. |
| 33 | `fundamentacao.tex:9` | `, o papel de LLMs para o gerenciamento de dados \cite{li2024llmdata} e seu uso` | `; há também trabalhos sobre o papel de LLMs para o gerenciamento de dados \cite{li2024llmdata} e sobre seu uso` | Falta paralelismo: oração com "se" coordenada a sintagmas nominais. |
| 34 | `fundamentacao.tex:13` | `e entre as citações reais havia` | `e, entre as citações reais, havia` | Adjunto deslocado entre vírgulas. |
| 35 | `fundamentacao.tex:19` | `Nenhuma dessas diretrizes` | `Nenhuma das diretrizes citadas` | "Dessas" não tem antecedente próximo: a frase anterior trata do ASReview. |
| 36 | `fundamentacao.tex:48` | `manter essa trilha` | `manter a trilha entre as etapas` | "Essa trilha" não tem antecedente nesta seção. |
| 37 | `metodologia.tex:84` | `uma pessoa pelos dados (coleta e junção de repetidos); outra pela análise e pelo agrupamento` | `uma pessoa nos dados (coleta e junção de repetidos); outra na análise e no agrupamento` | Paralelismo com "no protocolo", "na triagem"; "pelos" pede "responsável". |
| 38 | `metodologia.tex:106` | `e recusou ainda assim outros 11` | `e recusou, ainda assim, outros 11` | Locução intercalada entre vírgulas. |
| 39 | `metodologia.tex:118` | `Mesmo título com autor ou ano diferente` |  | A frase anterior da mesma linha junta anos que diferem em até um; "ano diferente" indo à revisão manual contradiz isso. Se for o caso, dizer "anos mais distantes". |
| 40 | `metodologia.tex:118` | `o critério que a uniu` | `o critério que a produziu` | O critério une registros, não a própria junção. |
| 41 | `resultados.tex:105` | `\emph{support}, de \emph{decision support}, \emph{large} e \emph{language}, de \emph{large language models}, e \emph{multi}` | `\emph{support}, de \emph{decision support}; \emph{large} e \emph{language}, de \emph{large language models}; e \emph{multi}` | Ponto e vírgula separa os três grupos, que já têm vírgulas internas. |
| 42 | `resultados.tex:105` | `(18.101), as expressões se desfazem` | `(18.101); as expressões se desfazem` | Separa orações coordenadas num período que já tem várias vírgulas. |
| 43 | `resultados.tex:1` | `com o corpus de 2 de dezembro de 2026.` | `com o corpus de 2 de dezembro de 2026, salvo na Seção~\ref{sec:embeddings}.` | O agrupamento (linha 146) usa outro corpus, de 8.750 obras. |
| 44 | `resultados.tex:39` | `Obras em exatamente cada combinação de bases.` | `Obras em cada combinação exata de bases.` | Posição de "exatamente" deixa a legenda truncada. |
| 45 | `resultados.tex:47` | `237 em livro e 2.509 estão` | `237 em livro, e 2.509 estão` | Muda o sujeito e o verbo; a vírgula evita leitura enganosa. |
| 46 | `resultados.tex:101` | `os cinco últimos são quase só de 2026` |  | Pela linha 109, 2026 ocupa os segmentos 41 a 99 de cem; em dez segmentos, seriam os seis últimos, e não cinco. |
| 47 | `resultados.tex:136` | `crescem \emph{retrieval}, \emph{reasoning}, \emph{evidence} e \emph{agentic}` |  | A tabela (linhas 117–131) não traz retrieval isolado nem data governance, citado no mesmo parágrafo; reasoning quase não muda de 2025 para 2026 (32,3 e 33,5). |
| 48 | `resultados.tex:136` | `reforça a decisão pendente sobre o escopo dessa frente` | `reforça a necessidade de decidir sobre o escopo dessa frente` | Um crescimento não reforça uma decisão que ainda não foi tomada. |
| 49 | `resultados.tex:146` | `As três fórmulas do Scopus foram exportadas de novo` | `Os resultados das três fórmulas do Scopus foram exportados de novo` | O que se exporta são os registros, não as fórmulas. |
| 50 | `resultados.tex:148` | `três cortes possíveis, de 2.499` | `três cortes possíveis, que deixariam 2.499` | Não se sabe se os números são obras mantidas ou retiradas. |
| 51 | `grafos.tex:28` | `formam um quarto grupo próprio` |  | Com a recuperação fundida aos modelos, o leitor conta só três grupos. Falta dizer que o grupo 2 se divide em dois no mapa completo (ver 05-pesquisa/buscas/mapas-de-termos/programa-completo.png). |
| 52 | `grafos.tex:46` | `Não foram construídos:` | `Nenhum dos dois foi construído:` | Frase sem sujeito expresso; depende só do título da subseção. |
| 53 | `arquitetura.tex:7` | `arquivos gerados em desacordo.` | `arquivos gerados em desacordo com a fonte.` | Falta o complemento: em desacordo com o quê. |
| 54 | `discussao.tex:13` | `e não só a quarta fórmula, como previa o desenho` |  | O desenho descrito no artigo (`metodologia.tex`, linha 63) não diz que o Voyant receberia só a quarta fórmula; o leitor não tem onde conferir. |
| 55 | `discussao.tex:3` | `Ela não está respondida.` |  | "Respostas preliminares" não menciona as seis subperguntas propostas em `perguntas.tex`, linha 15; vale dizer que também seguem sem resposta. |
| 56 | `futuro.tex:10` | `uma lista de palavras vazias ajustada ao corpus` |  | A lista ampliada já foi usada na segunda sessão (`resultados.tex`, linha 105); a linha 142 anuncia outro próximo passo: uma versão com as palavras vazias. |
| 57 | `conclusao.tex:1` | `antes e depois dos LLMs e o processo` | `antes e depois dos LLMs, e o processo` | Evita ler "antes e depois dos LLMs e o processo". |
| 58 | `declaracoes.tex:9` | `das obras com identificador digital da primeira versão` | `das obras da primeira versão com identificador digital` | Ambíguo: parece identificador digital da primeira versão. |
| 59 | `declaracoes.tex:9` | `usado principalmente com o modelo Claude Sonnet 5.5` |  | `anexos-base.tex`, linha 8, diz que o modelo da sessão principal raramente foi anotado; vale dizer de onde vem o "principalmente". |
| 60 | `anexos-base.tex:67` | `nesta e nas duas seções seguintes` | `neste artigo` | Sobra da primeira versão; não há duas seções seguintes correspondentes. |
| 61 | `anexos-base.tex:78` | `\item[Terceiros são dado.]` | `\item[Conteúdo de terceiros é dado.]` | O princípio trata do conteúdo, não das pessoas. |
| 62 | `anexos-base.tex:137` | `Das anotações, 71` | `Das 104 anotações, 71` | Total não foi dito antes; é o de `anexos-processo.tex:13`. |
| 63 | `anexos-base.tex:8` | `O modelo da sessão principal e o custo raramente foram anotados` |  | `declaracoes.tex:9` afirma que o agente foi usado principalmente com um modelo nomeado. Dizer de onde vem essa informação, se quase não houve registro. |
| 64 | `anexos-processo.tex:38` | `um envio acima do limite ao arXiv` | `quatro pedidos ao arXiv acima do limite` | `metodologia.tex:106` fala em quatro pedidos. |
| 65 | `anexos-processo.tex:49` | `termos dos grupos que ficaram fora` | `termos do vocabulário que ficaram fora das fórmulas` | "Fora" de quê não está dito; "grupos" não foi apresentado. |
| 66 | `anexos-processo.tex:53` | `que serve de base, alcançou` | `que serve de linha de base, alcançou` | No artigo, "base" é fonte de busca ou base de conhecimento. |
| 67 | `anexos-processo.tex:53` | `superou a base com` | `superou a linha de base com` | Mesmo termo de `gerado/comparacao.tex`: "linha de base". |
| 68 | `anexos-processo.tex:31` | `a mineração de processos ficou como trabalho futuro` |  | A Seção de pesquisa futura (`futuro.tex` e `gerado/futuro.tex`) não menciona mineração de processos. |
| 69 | `formulário.md:351` | `registra 44 registros` | `aponta 44 registros` | Repetição "registra registros". |
| 70 | `formulário.md:353` | `a partir dos PDFs: texto` | `a partir dos PDFs — texto` | Dois dois-pontos na mesma frase. |
| 71 | `formulário.md:721` | `Relevância e interpretação ainda` | `A avaliação de relevância e a interpretação ainda` | Relevância não se "exerce"; o que se exerce é a avaliação. |
| 72 | `formulário.md:745` | `só para leitura, e a reunião` | `só para leitura, a reunião` | Dois "e" no fim da enumeração. |
| 73 | `formulário.md:773` | `colunas não comparáveis` | `contagens por base não comparáveis` | Na tabela de limitações não se sabe que colunas são. |
| 74 | `formulário.md:824` | `o catálogo e o repositório para texto` | `o catálogo, e o repositório para texto` | Mesma ambiguidade da linha 880. |
| 75 | `formulário.md:888` | `baixado de novo, parte das fontes` | `baixado de novo; parte das fontes` | Itens com vírgula interna pedem ponto e vírgula. |
| 76 | `formulário.md:888` | `em outra pasta do Drive` | `em uma pasta privada do Drive` | "outra" sem pasta citada antes; ver linha 393. |
| 77 | `formulário.md:904` | `do NLTK somada` | `do NLTK em inglês somada` | Falta o idioma da lista; `anexos-processo.tex` diz "em inglês". |
| 78 | `formulário.md:446` | `revisão por amostra` |  | Parece revisão humana, que as linhas 355 e 389 negam. `anexos-processo.tex:43` diz que a amostra é revista por modelo. |
| 79 | `gerado/sistemas-ia.tex:16` | `Não há arquivo de prompts; as instruções reutilizáveis são as skills` |  | Montagem: repete `anexos-base.tex:171`, a frase imediatamente anterior à tabela; a célula ainda é a única com ponto final. |
| 80 | `gerado/publicacoes.tex:13` | `Também voltam em duas apresentações do grupo` |  | Montagem: nota vira item da lista de publicações e repete a Seção de obras recorrentes, citada em `mapeamento.tex:11`. |
| 81 | `formulário.md:731` | `\| Sistema \| Modelo e versão \| Período \|` |  | JSON diverge: contrib.ai[].prompts (coluna Prompts de `sistemas-ia.tex`) não existe nesta tabela do .md. |
| 82 | `formulário.md:675` | `Obtenção e leitura dos documentos` |  | JSON diverge: etapa chama-se "Obtenção dos documentos" (workflow e limits.reflections); .md linhas 675 e 762 incluem "leitura". |
| 83 | `formulário.md:567` | `para cruzar palavras-chave de estudos` |  | JSON diverge: audits[0].task acrescenta "(rodadas de 28 e 29/11/2026)", e a data é só 28/11. |

## Fichas de leitura (não vão na entrega)

Dos 60 ajustes, 36 são números em formato inglês (decimal com ponto, milhar com vírgula): `Skarlinski-2024-paperqa2.md` (20), `Reimers-2019-sentence-bert.md` (12), `Priem-2022-openalex.md` (3), `Ouzzani-2016-rayyan.md` (1) `[V]`.

| # | Onde | Hoje | Proposta | Por quê |
|--:|---|---|---|---|
| 84 | `Asai-2026-openscholar.md:155` | `31% na p. 3; e 31,9% na Tabela 4` | `31% na p. 3 e 31,9% na Tabela 4` | Ponto e vírgula antes de "e" no último item da enumeração. |
| 85 | `Asai-2026-openscholar.md:162` | `também é citado no artigo; ainda sem ficha.` | `também é citado no artigo ([ficha](Skarlinski-2024-paperqa2.md)).` | A ficha do PaperQA2 já existe. |
| 86 | `Asai-2026-openscholar.md:163` | `citado no artigo; ainda sem ficha.` | `citado no artigo ([ficha](Walters-2023-citacoes-fabricadas.md)).` | A ficha de Walters e Wilder já existe. |
| 87 | `Edge-2024-graphrag.md:83` | `Entre as condições globais, e entre elas e TS,` | `Entre as condições C0 a C3, e entre elas e TS,` | A linha 66 define "global" como C0 a C3 e TS. |
| 88 | `Edge-2024-graphrag.md:177` | `grafo de afirmações do artigo` | `grafo conceitual do artigo` | A relação está no grafo conceitual; afirmações são outra tabela. |
| 89 | `Green-2022-supervisao-humana.md:107` | `qualidade e procedência` | `qualidade e proveniência` | A subpergunta do artigo usa "proveniência". |
| 90 | `Hogan-2021-knowledge-graphs.md:54` | `Requisitos se expressam por CQs (Grüninger e Fox, 1995)` | `Requisitos se expressam por questões de competência (CQs, do inglês *competency questions*; Grüninger e Fox, 1995)` | Sigla CQ usada sem definição. |
| 91 | `Hogan-2021-knowledge-graphs.md:140` | `Na fundamentação e na tabela de afirmações, "métodos próprios"` | `Na tabela de afirmações, "métodos próprios"` | `fundamentacao.tex`, linha 5, diz "literatura própria", não "métodos próprios". |
| 92 | `Ji-2023-alucinacao.md:129` | `[Walters (2023), citações fabricadas` | `[Walters e Wilder (2023), citações fabricadas` | A obra tem dois autores. |
| 93 | `Li-2024-llm-gerencia-dados.md:97` | `ou que o banco vetorial reduz o custo em quanto` | `nem em quanto o banco vetorial reduz o custo` | Frase malformada: "reduz o custo em quanto". |
| 94 | `Liu-2026-seguranca-skills.md:132` | `com scripts a 40,6% e 88,5% sem a 24,2% dão 26,1%` | `com scripts, a 40,6%, e 88,5% sem eles, a 24,2%, dão 26,1%` | Sem vírgulas, "sem a 24,2%" parece frase truncada. |
| 95 | `Page-2021-prisma-2020.md:144` | `um fluxograma, se separa` | `um fluxograma, decidir se separa` | Item sem verbo principal. |
| 96 | `Pan-2024-llm-grafos.md:119` | `2 codificador-decodificador` | `2 codificadores-decodificadores` | Concordância de número. |
| 97 | `Priem-2022-openalex.md:91` | `tabela de ferramentas e relato da coleta` | `tabela de estratégias de coleta e relato da coleta` | `metodologia.tex` não tem tabela de ferramentas; ela está em `fundamentacao.tex`. |
| 98 | `Reimers-2019-sentence-bert.md:100` | `Frase da tabela de técnicas` | `Frase da tabela de ferramentas` | A linha 39 de `fundamentacao.tex` é da tabela de ferramentas. |
| 99 | `Shumailov-2024-colapso-modelos.md:45` | `em autocodificadores variacionais e` | `em autocodificadores variacionais (VAE) e` | A sigla VAE aparece na linha 114 sem ter sido definida. |
| 100 | `Tan-2024-llm-anotacao.md:69` | `1 billion personas` | `1 bilhão de personas` | Número em inglês, fora de citação. |
| 101 | `Tan-2024-llm-anotacao.md:129` | `pode ser lido como a etapa` | `pode ser lida como a etapa` | Concordância com síntese de dados. |
| 102 | `Thomas-2025-raise-escolher-usar.md:136` | `usa vetores e agrupamento, não conferimos` | `usa vetores e agrupamento; não conferimos` | Vírgula entre orações independentes. |
| 103 | `Thomas-2025-raise-escolher-usar.md:145` | `lembra que ele pede` | `lembra que ela pede` | Concordância: a PRISMA, feminino. |
| 104 | `Thomas-2025-raise-escolher-usar.md:150` | `(proposta de entrada no relatório de auditoria das citações)` |  | Não achei esse relatório no repositório; a tabela de citações de `revisao-critica-v2.md` só diz que a parte 3 não é citada, sem propor entrada. |
| 105 | `Tricco-2018-prisma-scr.md:71` | `responderam a 3ª rodada` | `responderam à 3ª rodada` | Crase: responder à rodada. |
| 106 | `Tricco-2018-prisma-scr.md:128` | `: ainda sem ficha.` | `: [ficha](Kitchenham-2022-segress.md).` | A ficha já existe: `Kitchenham-2022-segress.md`, na mesma pasta. |
| 107 | `Walters-2023-citacoes-fabricadas.md:41` | `a mesma instrução, com cerca de 2.000 palavras` | `a mesma instrução, que pedia cerca de 2.000 palavras` | Como está, a instrução é que teria 2.000 palavras (ver linha 61). |

## Veja também

- [Publicações](README.md)
- [Revisão crítica da segunda versão do artigo](revisao-critica-v2.md)
- [Formulário Research KB Lab: respostas sugeridas](formulario-research-kb-lab.md)
