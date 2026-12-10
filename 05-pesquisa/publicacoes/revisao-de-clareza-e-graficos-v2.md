---
titulo: 'Revisão de clareza e gráficos da segunda versão do artigo'
trilha: PESQ
onda: 1
status: rascunho
atualizado: 2026-12-10
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Publication
title: "Revisão de clareza e gráficos da segunda versão do artigo"
description: "Revisão pedida em 09/12/2026, depois de montar as duas versões do seminário. Ela olha para o artigo com as perguntas que o autor fez ao longo do dia e responde a três coisas: o que está difícil de…"
tags: ["Pesquisa", "Publicações"]
x-kdr-criado: 2026-12-09
x-kdr-primeiro-commit: 29d32bd
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Revisão de clareza e gráficos da segunda versão do artigo

Revisão pedida em 09/12/2026, depois de montar as duas versões do seminário. Ela olha para o artigo com as perguntas que o autor fez ao longo do dia e responde a três coisas: o que está difícil de ler, que números pedem origem ou data, e que gráficos faltam. Nenhum `.tex` da v2 foi alterado; a aplicação dos itens, numa cópia nova, está na seção 10, e a segunda rodada de revisão dessa cópia, na seção 12. Cada item é uma sugestão, e o autor decide.

As revisões de 08/12 cuidaram de outro assunto: [a revisão crítica](revisao-critica-v2.md) conferiu afirmações contra os estudos, e [a revisão de texto](revisao-de-texto-v2.md) cuidou de língua e coerência de frase. Este relatório trata de **clareza, estrutura e explicação**. Onde há contato (a frase de `arquitetura.tex:7`, por exemplo), o item diz.

Os caminhos são de `latex/artigo-outlook-v2/sections/`, salvo indicação. Etiquetas (`CONVENCOES.md`, seção 2): `[V]` é o que li ou contei nos arquivos citados nesta sessão, com o comando na seção 8, mas sem registro em `_progresso/verificacoes.md`; `[I]` é inferência minha; `[H]` é hipótese a testar.

## 1. Resumo

| Tema | Achado |
|---|---|
| Clareza | 19 trechos, em três prioridades (seção 4). Os sete da prioridade 1 respondem a perguntas que o autor teve de fazer durante o dia: o que "executada" quer dizer, qual é o "antes" e o "depois", quem relata cada coisa, quais skills geram quais produtos, de onde vêm as palavras-chave. |
| Números | Seis pedem origem, data ou conjunto (seção 5). Dez pontos do levantamento inicial foram corrigidos (seção 3), quatro deles por não serem divergência. |
| Gráficos | Sete candidatos, quatro para o corpo, e um bloqueado (seção 6). Um dos nove do levantamento inicial (tipo × onde saiu) já existe no artigo. |
| Skills | Os registros divergem do artigo em três pontos (seção 7). |
| Entrega | O artigo da v2 está entregue (`gerado/etapas.tex:46`). Aplicar os itens pede uma pasta nova (seção 9). |

## 2. O que a conversa de hoje mostra

Os pedidos do autor caem nos mesmos buracos, e todos têm um correspondente no artigo.

| Pedido do autor | O que se fez nos slides | Lacuna no artigo |
|---|---|---|
| "O que quer dizer que, das etapas do protocolo, só a identificação foi executada?"; "mencione as outras etapas" | slide do protocolo com as etapas ilustradas | `discussao.tex:3` usa a frase sem listar as etapas, e a tabela de `gerado/etapas.tex` mostra dez etapas "em andamento", cinco "concluídas" e uma "não iniciada" `[V]` |
| "Faltou o que era antes e o que é depois"; "as comparações com e sem LLM quase não abordam o sem LLM" | slide de tarefas e automação | o "antes" é genérico (`introducao.tex:1`), e a tabela de `sintese.tex:38-48` tem as colunas "Resultado relatado" e "Ressalva", sem a linha de base sem LLM como coluna `[V]` |
| "O pacote de ligações é relato do artigo ou leitura sua?" | rótulo de quem relata, e "rasa" como leitura do grupo | o artigo cita o COATER só para "conferiu uma ontologia antes e depois" (`lacunas.tex:32`, p. 5-6); o detalhe da conferência (10 avaliações revisadas, pacote confirmado, o resto delegado) está no estudo, p. 6 do PDF (`referencias-md/Lammel-2026-coater.md:351`) `[V]` |
| "Explique as skills que geraram o produto de análise" (duas vezes) | slide único das skills | a descrição das 21 skills fica no apêndice (`anexos-base.tex:177-181`); o corpo as cita de passagem `[I]` |
| "Faltou explorar as palavras-chave declaradas, as extraídas dos resumos e a síntese por ficha" | slides de palavras-chave e de ficha | cinco coisas chamadas de palavra-chave: declaradas (64 dos 147 estudos), inferidas (147), de autor do corpus de busca (`resultados.tex:59`), termos latentes (`futuro.tex:19`) e os 182 termos do site (`anexos-site.tex:24`) `[V]` |
| "Reforce com citações"; "não precisa mencionar uma v2" | citação com página; rótulo "Leitura do grupo" | "versão" aparece no texto visível em doze lugares (item 8) `[V]` |
| "Mais slides sobre palavras-chave, anos, tipos e conferências de maior peso" | slides de Mapeamento | os gráficos de ano, tipo, palavras e veículos já existem no artigo; o de "conferências de maior peso" depende de `buscas/veiculos.toml`, que não tem nenhuma entrada confirmada (só o modelo comentado) `[V]` |

## 3. Correções ao levantamento inicial

O primeiro levantamento foi feito por leitura rápida. Conferi cada citação de arquivo e linha, e estes pontos mudaram:

| Levantamento inicial | O que encontrei |
|---|---|
| a atribuição do COATER estaria em `sintese.tex:26` | `sintese.tex:26` trata do papel humano; a passagem do artigo é `lacunas.tex:32` `[V]` |
| "177 × 182 termos" não fecham | não são o mesmo conjunto: 177 é o número de obras da combinação "tarefa, avaliação e proveniência" (`tab-restrita.tex:14`); 182 são os termos do site (`anexos-site.tex:24`) `[V]` |
| "36 × 35 fichas" divergem | batem: 36 fichas redigidas e anotações de 35 delas (`gerado/declaracao-ia.tex:2`), 35 estudos anotados (`gerado/zotero-notas.tex:6`); em `anotacoes.json`, 35 têm contribuição e 147 têm palavras-chave inferidas `[V]` |
| "115, 116 e 117 fichas" divergem | são momentos diferentes; a linha de 115 traz data (`anexos-processo.tex:18`) e a de 117 é o total final (`anexos-base.tex:137`); só a de 116 (`anexos-pedidos.tex:8`) não traz data `[V]` |
| "110 × 84 obras de 2027" divergem | são dois conjuntos: 110 nas 8.729 obras (`resultados.tex:27`), 84 nas 7.775 do Voyant (`resultados.tex:109`) `[V]` |
| "538, 1.320 e 1.058 sem origem" | o artigo já explica a diferença para 548, 1.346 e 1.080 (`resultados.tex:5`); o que falta é uma origem citável, porque a fonte é "os slides do grupo" `[V]` |
| "revisão superficial" repetida cerca de 45 vezes | 24 ocorrências dessa expressão e 14 de "por alto" (seção 8) `[V]` |
| `anexos-base.tex:179` descreve as skills | a descrição está em `:177` e a lista das não usadas em `:181`; `:179` fica nesse bloco `[V]` |
| "`mapeamento.tex` cita achados do corpus antes do Método" | `mapeamento.tex:24` fala do mapeamento exploratório (59 obras); o que adianta a Metodologia é o vocabulário (item 14) `[V]` |
| nove gráficos candidatos | "tipo de documento × onde saiu" já existe (`res-tipo`, `res-onde-saiu`); restam sete, mais o dos veículos, que está bloqueado `[V]` |

## 4. Trechos a reescrever

### Prioridade 1: o leitor não consegue reconstruir

| # | Onde | Problema | Proposta | Evid. |
|--:|---|---|---|---|
| 1 | `discussao.tex:3`; `gerado/etapas.tex:5-46` | "Das etapas do protocolo, só a identificação foi executada" convive com uma tabela de etapas da pesquisa em que extração, síntese e validação estão "em andamento". São duas listas de etapas, e a frase não lista as do protocolo. | "Do protocolo (identificação, triagem, extração e síntese; `futuro.tex:1`), só a identificação foi concluída como previsto. A extração e a síntese rodaram de forma exploratória, por IA e fora do protocolo (Tabela~\ref{tab:etapas-fluxo})." | `[V]` texto, `[I]` redação |
| 2 | `introducao.tex:1`; `sintese.tex:36-48` | O "antes" é "regras, modelos específicos ou trabalho manual", sem tarefa nem período. A tabela de comparações não tem a linha de base sem LLM como coluna. | Dizer na introdução que "antes" é até 2022 e "depois" é de 2023 em diante (`gerado/escopo.tex:4`); acrescentar à tabela uma coluna "Sem LLM (linha de base)". Exemplo já na tabela: em grafos, o método supera os anteriores em duas de três bases e na terceira fica abaixo do sem LLM. | `[V]` texto, `[I]` proposta |
| 3 | `lacunas.tex:17` | "Foram marcados" não diz quem marcou os 19, 54, 36 e 34 (somam 143). | Dizer que a marcação veio da extração por modelo menor e que não foi conferida estudo a estudo. Confirmar com o autor antes. | `[V]` soma, `[I]` quem marcou |
| 4 | `anexos-base.tex:177-181` | A definição, o inventário e o estado de uso das skills ficam no apêndice, e não há ligação produto → skill → quem confere. | Quadro no corpo, em `arquitetura.tex`: produto, skill ou rotina, quando roda, o que grava, quem confere. Linhas de partida: estudo novo → `novo-estudo` → ficha; palavras-chave inferidas e contribuição → `anotar-estudo` → `anotacoes.json`; lacunas → `avaliar-lacuna-e-oportunidade`; coerência → `coerencia-artefatos`. | `[V]` nomes e usos em `recursos.json` |
| 5 | `futuro.tex:19`; `anexos-base.tex:137`; `resultados.tex:59`; `anexos-site.tex:24` | Cinco sentidos de "palavra-chave" explicados em pedaços, em seções distantes. | Quadro único: **declaradas** (programa extrai do texto, 64 estudos), **inferidas** (assistente de IA, 147; 112 conferidas por programa, 35 não), **de autor do corpus de busca**, **termos latentes** (1.233 distintas → 115 em dois ou mais estudos → 84 fora das fórmulas → 12 propostos) e **vocabulário do site** (182 candidatos). | `[V]` números |
| 6 | `anexos-base.tex:137`; `sintese.tex:5`; `gerado/declaracao-ia.tex:2` | O caminho ficha → extração → síntese está espalhado e não diz o modelo de cada passo. | Três passos, cada um com modelo, o que grava e quem confere: fichas (36 redigidas por agentes em 08/12; 117 no total); extração (Haiku leu 68 estudos e extraiu 1.921 itens, e uma rotina achou os trechos nas páginas indicadas; depois, 143 textos); síntese preliminar (IA, revisão superficial do grupo). | `[V]` números |
| 7 | `resumo.tex:2` e `:8` | Dois parágrafos de cerca de 350 palavras (348 e 351). | Resumo de 150 a 200 palavras: contexto, o que foi feito, o que se achou, o limite principal. | `[V]` contagem, `[I]` meta |

### Prioridade 2: termos e números

| # | Onde | Problema | Proposta | Evid. |
|--:|---|---|---|---|
| 8 | `main.tex:30` (`\versao`, usado em `capa.tex:7`); `introducao.tex:3`; `objetivos.tex:1`; `conclusao.tex:7`; `grafos.tex:23`; `anexos-base.tex:183`; `anexos-literatura.tex:233`; `declaracoes.tex:9`; `gerado/etapas.tex:46`; `gerado/etapas-detalhe.tex:25`; `futuro.tex:11`; `anexos-formulas.tex:4` | "Versão 2", "segunda versão", "esta versão", "primeira versão". Três sentidos: o artigo, a segunda rodada de fórmulas, e o nome de arquivo `formulas-propostas-v2.toml`. Fora da lista, o caminho `artigo-outlook-v2` aparece na cópia literal de um pedido (`anexos-pedidos.tex:71`) e não deve mudar. | Tirar a numeração do artigo (capa só com a data; "em estado preliminar"; "este artigo"). Chamar a segunda rodada de fórmulas de "rodada 2 de fórmulas". Manter o nome do arquivo. Em `gerado/*.tex`, corrigir no JSON do formulário. | `[V]` linhas, `[I]` redação |
| 9 | `resultados.tex:31`, `:152`; `discussao.tex:15`; `anexos-site.tex:45`; `anexos-base.tex:137`; `mapeamento.tex:48` | Sete tamanhos de corpus, sem uma tabela que os junte: 16.773 registros, 8.729 obras, 8.750 (experimento), 7.260 (mapa), 7.775 (Voyant), 7.646 (VOSviewer), 144 e 147 estudos. As contas fecham (8.750 − 653 − 756 − 81 = 7.260; 7.775 − 129 = 7.646). | Tabela "conjunto → tamanho → regra de entrada → onde se usa", na Metodologia. | `[V]` |
| 10 | `anexos-base.tex:137`; `gerado/declaracao-ia.tex:2`; `mapeamento.tex:48`; `futuro.tex:19`; `gerado/etapas.tex:30`; `anexos-processo.tex:18` | **68** são: estudos da síntese preliminar; fichas com leitura de figuras; obras do corpus-semente que estão na base (de 93). **64** são: estudos com palavras-chave declaradas; referências do artigo com ficha; obras com texto na auditoria de citações. | Dar um nome a cada conjunto na primeira vez ("68 estudos da síntese", "64 referências com ficha") e usar só o nome depois. | `[V]` |
| 11 | `metodologia.tex:74` e outras | "Registro", "obra" e "estudo" aparecem como se fossem a mesma coisa, e "etapa" tem 39 ocorrências em dois sistemas: as do protocolo e as da tabela do formulário. | Definir uma vez (registro: linha de uma base; obra: registros juntados; estudo: obra lida e com ficha) e chamar a tabela do formulário de "fases da pesquisa". | `[V]` 39, `[I]` o resto |
| 12 | `declaracoes.tex:9`; `futuro.tex:19`; `anexos-base.tex:177` | "Agente de código", "assistente de IA", "assistente" e "modelo" para a mesma coisa; o glossário tem `harness`, mas não separa skill, rotina e pedido em lote. | Uma linha no glossário para cada termo e uma regra: "agente" é o programa que age; "modelo" é o LLM por baixo. | `[I]` |
| 13 | `main.tex:120`; `sintese.tex:1` | A seção se chama "Síntese crítica" e a primeira frase diz que não é a síntese crítica prevista. | Renomear para "Síntese preliminar". | `[V]` |

### Prioridade 3: estrutura e leitura

| # | Onde | Problema | Proposta | Evid. |
|--:|---|---|---|---|
| 14 | `main.tex:105-109`; `mapeamento.tex:48` | O Mapeamento vem antes da Metodologia e fala de "obras recuperadas pelas fórmulas" e de "base de 144 estudos", que só a Metodologia define. | Duas linhas no começo do Mapeamento ("mapeamento exploratório, anterior ao protocolo") ou inverter a ordem. | `[V]` ordem, `[I]` proposta |
| 15 | `metodologia.tex:63`, `:74`, `:78`, `:82` × `:110`, `:118`; `limitacoes.tex:5` | A Metodologia mistura o plano ("deve registrar", "previsto") e o que se executou ("cada fórmula é um registro", "os registros são juntados"); a coleta se afastou do plano (`limitacoes.tex:5`). | Duas subseções: "Protocolo proposto" e "O que foi executado na identificação", com o quadro dos desvios. | `[V]` linhas |
| 16 | todo o artigo | "Revisão superficial" (24) e "por alto" (14) designam a mesma prática. A definição está em `gerado/zotero-notas.tex:6`. | Definir na primeira vez ("leitura por alto do grupo, sem conferência na fonte") e remeter depois. | `[V]` contagem, `[I]` mesmo sentido |
| 17 | `fundamentacao.tex:54` (289 palavras); `sintese.tex:24` (286); `resultados.tex:136` (266); `anexos-base.tex:137` (264); `anexos-processo.tex:18` (256) | Parágrafos de mais de 250 palavras. | Dividir cada um em dois ou três, ou passar a lista de números para tabela. | `[V]` contagem |
| 18 | `fundamentacao.tex:17` | PRISMA-ScR, SEGRESS, RAISE e GAIDeT aparecem sem expansão e não estão em `tab-glossario.tex`. | Expandir na primeira vez e incluir no glossário (e PRISMA-trAIce). | `[V]` |
| 19 | `arquitetura.tex:7`; `diagramas/pm-25-harness-de-pesquisa.puml` | O texto conta **cinco momentos** (entrada, análise e os demais); o diagrama tem **seis blocos** (Autor, Fontes, Skills, Rotinas, Saídas, Ferramentas e modelos). A revisão de texto (item 21) só mexeu na ordem da frase. | Numerar os momentos na figura ou organizar o texto pelos blocos. | `[V]` blocos, `[I]` a figura vem do diagrama |

## 5. Números que pedem origem, data ou conjunto

| Número | Onde | O que falta | Evid. |
|---|---|---|---|
| 538, 1.320 e 1.058 do Scopus | `resultados.tex:5` | origem citável: hoje é "os slides do grupo" | `[V]` |
| 110 e 84 obras com data de 2027 | `resultados.tex:27`, `:109` | dizer o conjunto em cada frase (8.729 e 7.775) | `[V]` |
| "large language model" de 2% a 40% | `resultados.tex:59` | o n de 2023 e de 2024 junto das frações; o texto diz que os anos de 2020 a 2023 têm de 47 a 88 obras e que as frações oscilam | `[V]` texto, `[I]` pedido |
| 19, 54, 36 e 34 | `lacunas.tex:17` | quem marcou (item 3) | `[V]` |
| 1.921 itens e 29 de 39 no teste prévio | `sintese.tex:5` | onde está o registro do teste | `[V]` texto, `[I]` pedido |
| 144 estudos; 116 fichas | `mapeamento.tex:48`; `anexos-pedidos.tex:8` | a data (o índice tem 147 desde 09/12, `anexos-base.tex:137`) | `[V]` |

## 6. Gráficos

O artigo é `article` de 11 pt, só com `tikz` (sem `pgfplots`), e as figuras vêm de `../artigo-outlook/figuras/` (`main.tex:5`, `:22`, `:54`), o que `main.tex:3` assume: "as figuras são as da primeira versão". Duas rotinas geram gráficos: `_rotinas/perfil_referencias.py` (TikZ em `tab-perfil.tex`) e `_rotinas/coleta/graficos.py` (16 SVG em `05-pesquisa/buscas/graficos/`). Já estão no artigo os gráficos de ano, ano por base e por fórmula, tipo, onde saiu, veículos, países, categorias do arXiv, co-ocorrência, citações, palavras de autor e palavras por período `[V]`.

| # | Gráfico | Dados | Onde | Esforço | Evid. |
|--:|---|---|---|---|---|
| a | **Fluxo em duas colunas**, no estilo PRISMA. Obras das buscas: 16.773 registros → 8.729 obras → triagem "não iniciada". Base de estudos, em 08/12: 144 → 143 com texto → 117 com ficha → 68 com leitura das figuras. | `resultados.tex:31`; `anexos-base.tex:137` | corpo, Metodologia | médio | `[V]` números |
| b | **Vocabulário antes e depois de 2023**, gráfico de inclinação em três períodos (n = 925, 764 e 5.957, somando 7.646). Exemplo: "language model" 2,3% → 50,9% → 62,2%; "knowledge graph" 15,5% → 42,7% → 35,7%. Complementa o `res-palavras-periodo`, que usa só palavras de autor e hoje está no apêndice (`anexos-literatura.tex:152`). | `buscas/expressoes-do-corpus.md:24-32` | corpo, Resultados | baixo | `[V]` números |
| c | **Abordagem com ou sem LLM** nos 143 estudos: 19, 54, 36 e 34 (não se aplica), em barra única; versão posterior por período. Legenda dizendo que a marcação é do modelo. | `lacunas.tex:17`; estender `perfil_referencias.py` | corpo, Síntese | baixo | `[V]` números, `[I]` quem marcou |
| d | **Origem das palavras-chave e funil dos termos latentes**: 1.233 → 115 → 84 → 12. | `futuro.tex:19`; `tab-restrita.tex` | corpo, Futuro | baixo | `[V]` números |
| e | Matriz "quem fez o quê": IA, programa, leitura por alto e conferência na fonte, por produto. | `gerado/declaracao-ia.tex`; `recursos-de-ia/recursos.json` | apêndice | médio | `[I]` |
| f | Tópicos por ano, de 2025 para 2026, hoje em tabela. | `tab-topicos.tex` | apêndice | baixo | `[V]` existe a tabela |
| g | Linha do tempo das etapas, de 08/10 a 09/12. | `gerado/etapas.tex` | apêndice | médio | `[I]` |

Bloqueado: "conferências de maior peso". O `buscas/veiculos.toml` não tem entrada confirmada, então o gráfico `res-veiculos` conta as grafias separadas `[V]`. Depende de o autor confirmar os blocos `[[veiculo]]`.

Para qualquer figura nova: legenda com n, data do corpus e `[I]` onde o modelo classificou; um `\ref` no texto; e a regra de `CONVENCOES.md` (seção 8) para diagramas. As fontes dos gráficos (b) e (d) leem textos que **não estão no git** (`expressoes_periodo.py`, `termos_latentes.py`), então só as saídas em Markdown e `.tex` se regeneram a partir do repositório `[V]`.

## 7. Skills: onde os registros divergem do artigo

| Ponto | Artigo | Registro | Evid. |
|---|---|---|---|
| Quais skills ainda não foram usadas | sete: revisão de escopo, registro de buscas, rodada de buscas, escolha de candidatos, condensação com aprovação, auditoria adversarial, triagem em dupla (`anexos-base.tex:181`) | os diagramas `diagramas/pm-32` e `pm-33` marcam "(ainda sem uso)" em seis: revisão de escopo, registro de buscas, triagem em dupla, condensação com aprovação, escolha de candidatos e **preparação do corpus do Voyant**, que o artigo dá como usada; faltam a rodada de buscas e a auditoria adversarial | `[V]` |
| Quem registra o uso | "14 usadas" vem de inventário feito à mão (`anexos-processo.tex:13`) | `recursos.json` tem as 21 skills como recursos, mas **nenhum dos 9 momentos cita uma skill** | `[V]` |
| Estudos anotados | 147 com palavras-chave inferidas, 35 com contribuição (`futuro.tex:19`) | em `anotacoes.json`: 112 anotados por Haiku, 34 por Sonnet e 1 por agente; 35 com contribuição (34 + 1) | `[V]` contagem, `[I]` que os 35 são os 34 + 1 |

Consequência: o seminário só pode dizer "14 usadas e 7 não" como inventário do grupo, e não como dado do registro.

## 8. Como conferi

Comandos rodados em `latex/artigo-outlook-v2/`, sem alterar arquivos:

```text
grep -n -i -E "versão 2|segunda versão|esta versão|primeira versão" sections/*.tex sections/gerado/*.tex main.tex
cat main.tex sections/*.tex sections/gerado/*.tex | grep -o "revisão superficial" | wc -l    # 24; com "por alto", 14
grep -n -E "\b64\b|\b68\b" sections/*.tex sections/gerado/*.tex
grep -n "ainda sem uso" ../../../../diagramas/pm-3[23]*.puml
python3 -I -c "import json; d=json.load(open('../../../referencias-md/anotacoes.json')); print(len(d['anotacoes']))"   # 147
```

As contagens de palavras de parágrafo tiram os comandos LaTeX e as chaves de citação; servem para ordenar, não para citar.

## 9. Para decidir

Responda com os números, ou "tudo" para aceitar as recomendações.

| # | Decisão | Recomendação |
|--:|---|---|
| 1 | Onde aplicar as correções do `.tex`: o PDF da v2 está entregue com SHA-256. | Numa pasta nova, copiada da v2; a v2 fica como foi entregue. |
| 2 | Quais itens aplicar primeiro. | Prioridade 1 (itens 1 a 7), depois o item 8. |
| 3 | Protótipo dos gráficos (a) e (b) como próximo passo. | Sim: são os de maior valor e menor risco. |
| 4 | Confirmar os blocos de `buscas/veiculos.toml` para liberar o gráfico de veículos. | Sim, por você: depende de saber qual grafia é qual evento. |
| 5 | Corrigir os diagramas `pm-32` e `pm-33` e registrar, em `recursos.json`, qual skill cada momento usou. | Sim, antes de qualquer número de "skills usadas" ir a um documento novo. |

## 10. Aplicação na cópia `latex/artigo-outlook-v3/`

Em 09/12/2026, com o "sim, todos" do autor, os 19 itens foram aplicados numa **cópia nova** da v2, [`latex/artigo-outlook-v3/`](latex/artigo-outlook-v3/main.tex). A v2 e o PDF entregue não mudaram: o SHA-256 do PDF da v2 segue o que está em [Publicações](README.md) `[V]`. A cópia compila sem erro, sem referência indefinida nem rótulo duplicado, com as mesmas 37 caixas largas da v2 e 120 páginas, contra 116 `[V]`. Não há PDF gravado da v3, e ela não é uma versão entregue.

"Aplicado" quer dizer que o texto da cópia mudou como o item propunha. "Em parte" quer dizer que o que mora em arquivo gerado, ou que depende de decisão do autor, ficou como estava.

| # | Situação | O que mudou na v3 |
|--:|---|---|
| 1 | aplicado | `14-discussao.tex` lista as quatro etapas do protocolo e diz o que cada uma teve; a subseção ganhou o rótulo `sec:protocolo`. |
| 2 | aplicado | `03-introducao.tex` define "antes" (até 2022) e "depois" (2023 em diante). A tabela de `13-sintese.tex` passou a ter a coluna "Sem LLM (linha de base)" e a de ressalva. |
| 3 | aplicado | `17-lacunas.tex` diz que 19, 54, 36 e 34 são a marcação do modelo que fez a extração, no campo `abordagem`, sem conferência estudo a estudo. |
| 4 | aplicado | `10-arquitetura.tex`: tabela produto → skill ou rotina → quando roda → o que grava → quem confere; os cinco últimos produtos dizem que não vêm de skill. |
| 5 | aplicado | `09-metodologia.tex`: tabela das seis origens de palavras-chave, com quantas, quem produz e como foi conferida. |
| 6 | aplicado | `24-anexos-base.tex`: o parágrafo de 264 palavras foi dividido, e a tabela ficha → extração → síntese traz o modelo de cada passo. |
| 7 | aplicado | `02-resumo.tex`: dois parágrafos de cerca de 190 e 200 palavras (contagem aproximada, sem os comandos) `[V]`. |
| 8 | em parte | Capa só com a data; `\versao` removida; "esta versão" e "primeira versão" trocadas por "o artigo" e "o texto de 3 de dezembro"; "versão 2" das fórmulas virou "segunda rodada de fórmulas". Ficaram: `gerado/21a-etapas.tex:46`, `gerado/21b-etapas-detalhe.tex:25` e `gerado/26e-reflexoes.tex:16`, que saem do JSON do formulário entregue; o nome `formulas-propostas-v2.toml`; e o caminho `artigo-outlook-v2` dentro do pedido copiado em `25-anexos-pedidos.tex`. "Versão do protocolo" ficou, porque é outra coisa. |
| 9 | aplicado | `09-metodologia.tex`, `tab:conjuntos`: cinco conjuntos de obras e seis de estudos, com tamanho, regra e onde se usa. O texto do artigo não explica por que o corpus do agrupamento tem 8.750 obras e não 8.729 (21 a mais); a tabela diz isso, e a causa está por apurar `[NV]`. |
| 10 | aplicado | Os conjuntos de 68 (três) e de 64 (dois) têm nome na mesma tabela. As ocorrências soltas desses números ficaram. |
| 11 | em parte | "Registro", "obra", "estudo" e os três sentidos de "etapa" estão definidos em `sec:termos`. O título da Tabela 'Etapas da pesquisa e situação' é gerado e não mudou. |
| 12 | em parte | "Agente", "modelo", "assistente", "harness", "skill", "rotina" e "pedido" estão definidos em `sec:termos`. O glossário é gerado a partir de obras da base e não ganhou linhas. |
| 13 | aplicado | `main.tex`: "Síntese preliminar". |
| 14 | aplicado | Duas frases no começo do Mapeamento: exploratório, anterior à triagem, com remissão a `sec:termos`. A ordem das seções não mudou. |
| 15 | em parte | A Metodologia ganhou um guia que diz quais subseções são plano e quais descrevem o que foi feito, e os desvios da coleta viraram tabela (`tab:desvios`). As subseções não foram reordenadas. |
| 16 | em parte | "Revisão superficial" e "leitura por alto" são definidas como a mesma prática em `sec:termos`. As cerca de 38 ocorrências não foram trocadas. |
| 17 | em parte | Quatro parágrafos de mais de 250 palavras foram divididos (`07-fundamentacao.tex`, `13-sintese.tex`, `11-resultados.tex`, `26-anexos-processo.tex`), além do de `24-anexos-base.tex` (item 6). Restam dois de 225 a 230 palavras. |
| 18 | em parte | PRISMA-ScR, SEGRESS, RAISE, PRISMA-trAIce e GAIDeT estão expandidas na primeira vez em `07-fundamentacao.tex`, a partir do título de cada obra. Não entraram no glossário gerado. |
| 19 | aplicado | `10-arquitetura.tex` diz que a figura tem seis blocos e que, no trabalho com um estudo, eles atuam em cinco momentos. A figura não foi redesenhada. |

**Gráficos.** (a) `fig:fluxo`, fluxo das duas frentes, com n de cada passo, e (b) `fig:vocab-periodos`, inclinação de oito expressões em três períodos, ligados ao texto de `11-resultados.tex`. São protótipos em TikZ, escritos à mão em `sections/11a-fig-fluxo.tex` e `sections/11c-fig-vocabulario.tex`: nenhuma rotina os regenera, e os rótulos do segundo foram deslocados à mão. Os números vêm de `11-resultados.tex`, `24-anexos-base.tex` e de `buscas/expressoes-do-corpus.md` `[V]`. Os dois foram vistos renderizados em PNG `[V]`. Os demais (c a g) não foram feitos; o de veículos segue bloqueado por `buscas/veiculos.toml`.

**Diagramas.** `diagramas/pm-33-skills-metodo.puml` passou a marcar "(ainda sem uso)" em `rodar-buscas-estruturadas` e `auditar-adversarialmente` e deixou de marcar `preparar-corpus-voyant`, e o SVG foi refeito com `plantuml`. Isso alinha o diagrama ao inventário do artigo, que é feito à mão `[D]`; se o inventário estiver errado, o diagrama também estará. O `pm-32` já marcava só a revisão de escopo e não mudou. Os diagramas por etapa e as figuras `etapas` e `mapa`, copiadas da primeira versão, não foram refeitos.

**O que fica para o autor**

- Decisão 4 (blocos de `buscas/veiculos.toml`): é sua, e libera o gráfico de veículos.
- Registrar em `recursos.json` qual skill cada momento usou: pede o que só o grupo sabe, e não foi preenchido.
- Os arquivos gerados do formulário (itens 8, 11 e 12) mudam no JSON entregue, não na cópia; decidir se vale reabrir o formulário.
- As rotinas que gravam tabelas do artigo continuam apontando para `artigo-outlook-v2` (`gerar_anexo_ferramentas.py`, `expressoes_periodo.py`, `gerar_glossario.py`, `perfil_referencias.py`, `termos_latentes.py`, `latex/gerar_formulario.py`). As tabelas geradas da v3 são cópias de 09/12; se um número mudar, a v3 só o recebe se as rotinas forem parametrizadas ou a tabela for copiada de novo.
- Enquanto a v3 existir, o índice de estudos (`referencias-md/indice.json`) conta as citações dela e deixa de contar as da v2, porque `_rotinas/indexar_estudos.py` só considera, entre `X` e `X-vN`, a de maior número (`[V]`: 235 citações, todas da v3 depois de `atualizar_derivados.sh`). Se a v2 deve continuar como a referência do índice, a v3 precisa ficar fora de `publicacoes/latex/` até a entrega. Decisão do autor em 09/12/2026: manter a v3 onde está, com o índice contando as citações dela.
- Frases novas da v3 não passaram pela comparação com a fonte feita em 08/12. As que citam números do repositório foram conferidas nos arquivos citados, as células da tabela de `13-sintese.tex` seguem as frases dos slides, que levam página e foram comparadas com os originais antes; só a ressalva sobre as 18 equipes (Caufield) foi relida no texto extraído nesta rodada, e as siglas de `07-fundamentacao.tex` seguem o título de cada obra na base ou no `refs.bib` `[I]`.

## 11. Site: recursos de apoio e ideia de navegação (v3)

Em 09/12/2026 o autor pediu mais detalhe, no artigo, sobre os recursos de apoio do site em Docusaurus e sobre a ideia de navegação. Para escrever, li `site/README.md`, `site/docusaurus.config.ts`, `site/sidebars.ts`, `site/escopo.mts`, `site/package.json`, as cinco páginas de `site/src/pages/` (estudos, termos, grafo, espaço latente e recursos de IA), os componentes `ChipTermo`, `RelacoesDoTermo`, `TermosDoDocumento` e `MetadadosOKF`, o `theme/DocItem/Content` e os pesos da pontuação em `_rotinas/indexar_estudos.py` `[V]`. Os 147 estudos, os 182 termos (todos candidatos) e os 94 que alcançam algum item foram contados nos JSON gerados `[V]`. O `npm test`, rodado em `site/` em 09/12/2026, passou: 72 testes, nenhuma falha `[V]`.

| Onde na v3 | O que entrou |
|---|---|
| `10-arquitetura.tex` | subseção "Como se navega na base" e a figura `fig:site-navegacao` (`sections/10b-fig-navegacao.tex`, TikZ): as seis entradas do menu e os links que existem entre elas. |
| `27-anexos-site.tex` | roteiro na abertura; subseção "Entradas e navegação" (`sec:site-navegacao`, `tab:site-entradas`); detalhes da barra lateral, do cabeçalho do documento, das colunas e da pontuação da tabela de estudos (pesos escolhidos pelo grupo, não medidos), das relações e das formas de cada termo, da legenda do grafo, do mapa do espaço latente e da tela de julgamento; subseções novas "Recursos de apoio à leitura" (`tab:site-apoio`) e "Acesso, verificações e limites". |

A v3 compila: 123 páginas (eram 120), sem referência indefinida e com os mesmos 37 avisos de caixa cheia da v2 `[V]`.

- **O que é leitura minha `[I]`:** a "ideia de navegação" (o mesmo conteúdo por quatro caminhos, com o termo do vocabulário como liga entre as entradas). O README do site não a enuncia assim; ela resume o que o código faz, e o artigo a apresenta como leitura do grupo. Se o desenho teve outra intenção, o texto precisa mudar.
- **Não vi o site rodando nesta rodada `[NV]`:** o comportamento descrito (borda tracejada do termo candidato, texto ao passar o ponteiro, ordenação das colunas, os endereços com `?termo=`) vem do código e do README. As imagens do artigo são de 08/12 e não foram refeitas nesta rodada; a seção 12 registra que o site foi aberto depois, em modo de desenvolvimento, e que há 14 capturas novas.
- **Acesso e publicação `[D]`:** o login, o 401 em rota inexistente, o cookie de sete dias e a regra de limite de tentativas vêm do README e dos testes do `middleware.ts`; a regra do painel da hospedagem não é conferida por nenhum teste.
- **Renomeação dos `.tex` da v3 (09/12/2026, com o OK do autor, incluindo os gerados):** os 74 arquivos de `sections/` ganharam prefixo pela ordem em que aparecem no PDF. Os 28 de texto levam `NN-` (de `01-capa` a `28-anexos-glossario`, na ordem dos `\input` do `main.tex`). Os 46 chamados dentro deles (figuras, tabelas e `gerado/`) levam o número do arquivo que os chama e uma letra, na ordem do `\input` (por exemplo `gerado/10a-descricao-base`, `10b-fig-navegacao`, `gerado/10c-elementos`). Os 28 `\input` do `main.tex` e os 46 dos arquivos que os chamam foram trocados, e o comentário de `11a-fig-fluxo.tex` foi atualizado. O texto dos arquivos não mudou. Depois da troca, a v3 recompilou do zero com 123 páginas, os mesmos 37 avisos de caixa cheia, sem referência indefinida, e o texto extraído do PDF ficou idêntico ao de antes `[V]`. Antes de renomear, guardei uma cópia dos arquivos da v3 fora do repositório, porque a pasta não está no Git.
- **Atenção às rotinas:** as rotinas e o gerador do formulário gravam os nomes antigos, e apontam para a v2. Para recopiar uma tabela gerada para a v3, o nome muda assim:

```text
gerado/subperguntas.tex           -> gerado/05a-subperguntas.tex
gerado/propostas.tex              -> gerado/05b-propostas.tex
gerado/versoes.tex                -> gerado/05c-versoes.tex
gerado/reflexao-pergunta.tex      -> gerado/05d-reflexao-pergunta.tex
gerado/escopo.tex                 -> gerado/06a-escopo.tex
gerado/mapeamento.tex             -> gerado/08a-mapeamento.tex
gerado/publicacoes.tex            -> gerado/08b-publicacoes.tex
tab-perfil.tex                    -> 08c-tab-perfil.tex
gerado/descricao-base.tex         -> gerado/10a-descricao-base.tex
fig-navegacao.tex                 -> 10b-fig-navegacao.tex
gerado/elementos.tex              -> gerado/10c-elementos.tex
gerado/arquitetura.tex            -> gerado/10d-arquitetura.tex
fig-fluxo.tex                     -> 11a-fig-fluxo.tex
tab-expressoes.tex                -> 11b-tab-expressoes.tex
fig-vocabulario.tex               -> 11c-fig-vocabulario.tex
tab-grupos.tex                    -> 12a-tab-grupos.tex
gerado/grafo.tex                  -> gerado/12b-grafo.tex
gerado/limitacoes.tex             -> gerado/15a-limitacoes.tex
gerado/validade.tex               -> gerado/16a-validade.tex
tab-latentes.tex                  -> 18a-tab-latentes.tex
tab-excluir.tex                   -> 18b-tab-excluir.tex
tab-restrita.tex                  -> 18c-tab-restrita.tex
tab-propostas.tex                 -> 18d-tab-propostas.tex
tab-topicos.tex                   -> 18e-tab-topicos.tex
gerado/futuro.tex                 -> gerado/18f-futuro.tex
gerado/declaracao-ia.tex          -> gerado/20a-declaracao-ia.tex
gerado/etapas.tex                 -> gerado/21a-etapas.tex
gerado/etapas-detalhe.tex         -> gerado/21b-etapas-detalhe.tex
gerado/filtros.tex                -> gerado/22a-filtros.tex
gerado/buscas.tex                 -> gerado/22b-buscas.tex
gerado/outras-estrategias.tex     -> gerado/22c-outras-estrategias.tex
gerado/corpus.tex                 -> gerado/22d-corpus.tex
gerado/criterios.tex              -> gerado/22e-criterios.tex
gerado/zotero-notas.tex           -> gerado/22f-zotero-notas.tex
gerado/zotero.tex                 -> gerado/22g-zotero.tex
gerado/comparacao.tex             -> gerado/24a-comparacao.tex
gerado/sistemas-ia.tex            -> gerado/24b-sistemas-ia.tex
gerado/automacao.tex              -> gerado/26a-automacao.tex
gerado/auditoria.tex              -> gerado/26b-auditoria.tex
gerado/afirmacoes.tex             -> gerado/26c-afirmacoes.tex
gerado/alternativos.tex           -> gerado/26d-alternativos.tex
gerado/reflexoes.tex              -> gerado/26e-reflexoes.tex
gerado/infra.tex                  -> gerado/26f-infra.tex
gerado/reprodutibilidade.tex      -> gerado/26g-reprodutibilidade.tex
gerado/maturidade.tex             -> gerado/26h-maturidade.tex
tab-glossario.tex                 -> 28a-tab-glossario.tex
```

## 12. Segunda rodada no v3: datas, fontes internas, trechos reescritos, ferramentas e capturas

Em 09/12/2026, com a v3 já feita, o autor pediu uma revisão de texto em oito frentes e, ao rejeitar a primeira versão do plano, mais os links das apresentações no Google Drive. Esta seção registra o que foi pedido, o que mudou, como cada número foi refeito e o que ficou para o autor decidir. O inventário linha a linha, que o autor mandou "aplicar e mostrar depois", está na seção 12.7. A v2 e o PDF entregue não foram tocados; nada foi enviado para fora da máquina além das cinco buscas na web da seção 12.2; não houve commit.

### 12.1 Pedido e decisões

- **Pedido:** tirar datas muito específicas e dizer "entre novembro e dezembro", menos nas mudanças de redação das perguntas; reescrever cinco trechos (a pergunta "já foi abordada", a seção Publicações, a seção Ferramentas existentes, a definição de revisão superficial e a frase das "outras 25"); revisar as menções a documentos internos e reescrevê-las em tom autoral, dizendo se o número é derivado; pôr a data 10 de dezembro de 2026 num lugar melhor; mais capturas do site no anexo, com variações; reforçar graphify, RTK, Python, TypeScript e Docusaurus como recursos do harness, com links, e falar de algumas tentativas de testes de hipóteses; e indicar os links das apresentações curta e longa no Drive.
- **Decisões do autor nas perguntas:** datas "revistas contextualmente, em alguns textos o tom fica estranho, e talvez possa ser melhor explicado nas tabelas em apêndice"; inventário "aplicar e mostrar depois"; capturas "por endereço e por clique", com permissão para subir o site em modo de desenvolvimento e acrescentar uma entrada ao `.claude/launch.json`.
- **Leitura minha `[I]`:** "tendo como referência os artigos já escritos" foi entendido como reescrever Publicações a partir das obras que o próprio `refs.bib` cita e do perfil da base, sem buscas novas. Se a intenção era outra (por exemplo, os artigos que o grupo escreveu), o bloco precisa mudar.

### 12.2 O que mudou, por frente

| Frente | O que mudou na v3 |
|---|---|
| Datas e período | Âncora única no começo de `09-metodologia.tex`: a pesquisa e a coleta ocorreram entre novembro e dezembro de 2026 e os números são os do repositório no fechamento, datado de 10 de dezembro de 2026. A capa, o `\date` e a linha de entrega de `21a-etapas.tex` levam 10 de dezembro. Nos demais lugares, o dia virou a descrição do evento ("na coleta completa", "na primeira entrega") ou ordem relativa. Ficam com data: o histórico das versões das perguntas, a tabela de execução das buscas (a data de cada busca é o dado que o PRISMA-S pede, e a legenda agora diz isso), as datas de acesso do `refs.bib` e as telas capturadas. |
| Menções a documentos internos | "Uma apresentação de 25 de novembro informa" e "slides do grupo" viraram contas do próprio corpus (59 obras, 53 estudos científicos, seis verbetes) ou plano do grupo; os totais de 4.519, 2.504 e 2.457 da primeira fórmula do Scopus, que não existem em nenhum registro do repositório, ficaram como anotação do grupo, sem resposta guardada e sem refazer a consulta; nomes de arquivos `.md` saíram do corpo. Os pedidos transcritos em `25-anexos-pedidos.tex` continuam citando arquivos, porque são cópia do que foi pedido. |
| Trechos reescritos | "A pergunta já foi abordada?" deixou de dizer "não verificado" e diz que o grupo não fez revisão sistemática e que a checagem é da triagem prevista; Publicações foi reescrita em prosa, em três blocos, com `\cite` de obras do `refs.bib`; "Revisão superficial" é a leitura por alto do que a IA produziu, sem conferência na fonte no momento da leitura, que pode ser reconferida depois (a reconferência feita foi por máquina); as "outras 25" viraram 44 de 116, em três tipos (16, 9 e 19) com exemplos. |
| Ferramentas e harness | Tabela "Ferramentas consideradas" dividida em "para identificar, triar e ler obras" e "para construir e operar o repositório (o harness)", com Claude Code, Python, TypeScript, Docusaurus, graphify, RTK, Marker, Ollama, PlantUML, Git, LaTeX e Drive; subseção "Ferramentas de apoio ao harness" em `10-arquitetura.tex`, com o que cada uma faz e o limite. Cinco entradas novas no `refs.bib`: `pythondocs`, `typescriptdocs`, `docusaurusdocs`, `graphifyrepo` e `rtkrepo`. Cada endereço apareceu num resultado de busca na web feita em 09/12/2026 (cinco buscas, uma por entrada); o conteúdo das páginas não foi lido além do resultado `[NV]`. O texto diz que graphify e RTK ainda não têm momentos de uso registrados no índice de recursos. |
| Testes de hipóteses | Parágrafo "O que se testou antes de adotar" em `10-arquitetura.tex` (H3, H5 com H9, H8 e H1, relidos nas páginas de `05-pesquisa/experimentos/`). A contradição entre `24-anexos-base.tex` ("os dez primeiros no repositório de origem") e `27-anexos-site.tex` (H10 e H11 deste estudo) foi corrigida: os nove primeiros vêm do repositório de origem, o décimo foi proposto e não executado e o décimo primeiro foi feito aqui. As duas tabelas das mesmas tentativas (`tab:experimentos` e `tab:hipoteses`) ficaram, com os textos alinhados. |
| Capturas do site | Subseção nova "Variações de tela" (`sec:site-variacoes`) em `27-anexos-site.tex`, com oito figuras de duas imagens ou de uma (estudos, ficha, termos, grafo, espaço latente em duas vistas, dez maiores, recursos de IA e celular), 14 PNG novos em `figuras/` (1.400 por 824 pixels; celular, 390 por 844), tema claro e escuro, por endereço e por clique. A barra mostra "Julgar (local)" e "Sair" nas sete capturas antigas e não nas novas; a tela de julgamento não foi aberta. |
| Links do Drive | Duas entradas novas em "Disponibilidade", em `20-declaracoes.tex` (versão longa, de 30 min e 40 slides; versão curta, de 10 min e 19 slides), com o endereço `?usp=sharing`, sem o parâmetro que identifica a conta dona. Os mesmos endereços estão na linha do seminário de `05-pesquisa/enderecos-do-grupo.md`. Título, pasta e permissões foram lidos de novo no Drive antes de gravar `[V]`: qualquer pessoa com o link vê, só o grupo edita. |
| Perfil e números | Tabela de perfil e texto refeitos (seção 12.3), contagem do grafo atualizada, 147 e 144 explicados pela regra de cada conjunto. |

### 12.3 Números refeitos e como `[V]`

| Número no texto | Valor agora | De onde |
|---|---|---|
| Obras citadas no artigo, na base e fora dela | 116, 72 e 44 (16 páginas, ferramentas e relatos; 9 artigos de método; 19 de contexto) | cópia da rotina `_rotinas/perfil_referencias.py` apontada para o `refs.bib` e as seções do v3, rodada com `python3 -I`; a cópia estava fora do repositório (pasta temporária da sessão). Em 10/12/2026 a rotina passou a aceitar `--artigo` e o arquivo `08c-tab-perfil.tex` foi regerado por ela, sem ajuste à mão; ver o [relatório de coerência](revisao-de-coerencia-artigo-v3-e-apresentacoes.md), seção 6.1 |
| Citadas de 2023 em diante; sem ano; pré-publicações; periódicos | 66 de 116; 11; 28; 46 | mesma saída |
| Obras com identificador e achadas no OpenAlex | 94 e 73 | cache da consulta anterior; não consultei de novo (seção 12.5) |
| Estudos da base por veículo | 144 com entrada no `.bib`: 52 pré-publicações, 92 em cerca de 60 veículos; *Lecture Notes in Computer Science* 6, *ACM Computing Surveys* 6, *Proceedings of the VLDB Endowment* 5, *Advances in Neural Information Processing Systems* 5 | funções `entradas` e `veiculo` da rotina, sobre `05-pesquisa/referencias.bib` ligado ao índice por `bib_chave`. A conferência mostrou que o "cinco" da série só vale somando as edições (36, 37, 38 e 2015), e o texto passou a dizer isso |
| Grafo do repositório | 8.348 nós, 12.951 ligações, 388 comunidades; 85% extraídas e 15% inferidas (1.904) | relatório do graphify em `graphify-out/`, que fica fora do Git; os números mudam a cada montagem |
| Estudos no índice | 147 | `05-pesquisa/referencias-md/indice.json` |
| Termos e itens alcançados | 182 termos, 94 com algum item | `site/static/termos/indice-termos.json`, contados com `python3 -I` |
| Testes do site | 72, nenhuma falha | `npm test` em `site/`, rodado no fim desta rodada |
| Apresentações | 40 e 19 slides | metadados do Drive lidos nesta rodada |

**Achado sobre o perfil `[V]`:** a rotina, rodada com as seções da v2, dá 111 obras citadas e 72 na base (e não 93 e 68). A página `05-pesquisa/perfil-das-referencias.md` (de 09/12/2026, 01:14) e o texto da v2 mostram 93 e 68, ou seja, foram gerados quando o artigo tinha menos entradas e não foram refeitos depois. Não alterei a página (a rotina continua apontando para a v2).

### 12.4 Arquivos gerados reescritos à mão

Doze arquivos de `sections/gerado/` deixaram de ser iguais, byte a byte, à saída de `latex/gerar_formulario.py`, e a primeira linha de cada um passou a dizer "Gerado do formulário por ../gerar_formulario.py e reescrito à mão no v3": `08a-mapeamento`, `08b-publicacoes` (reescrito por inteiro), `10d-arquitetura`, `20a-declaracao-ia`, `21a-etapas`, `22b-buscas`, `22f-zotero-notas`, `24a-comparacao`, `26b-auditoria`, `26d-alternativos`, `26f-infra` e `26h-maturidade`. A tabela `08c-tab-perfil.tex` é a saída da cópia da rotina, com a legenda ajustada à mão. Se o formulário entregue for regerado, esses trechos voltam ao que estava; o rótulo `lit.mapping.alreadyAddressed` do formulário continua com o texto antigo.

### 12.5 O que ficou sem registro ou sem fazer

- **Registro de verificações:** `_progresso/verificacoes.md` tem uma linha e `_rotinas/fatos.yaml` não guarda fato nenhum `[V]`. Três frases (`10-arquitetura`, `14-discussao` e `gerado/26h-maturidade`) diziam que o registro guarda como cada número foi medido e que há números recalculados por rotina; foram reescritas para o que existe. Os números da seção 12.3 e a auditoria de 151 pares (`26-anexos-processo.tex`) não estão no registro `[NV]`; a skill `registrar-verificacao` serve para isso, se o autor quiser.
- **OpenAlex:** 21 das 94 obras com identificador não têm contagem de citações no cache. Atualizar exige `--consultar`, que envia consultas à API do OpenAlex; não rodei sem autorização.
- **Rotinas:** a rotina do perfil e as demais que gravam tabelas do artigo seguem apontando para a v2. Parametrizar o caminho evitaria a cópia fora do repositório; decisão do autor.
- **Fichas da fase final:** o artigo diz 35 em `25-anexos-pedidos.tex` (a lista do `fichas-de-leitura/README.md` também tem 35) e 36 em `20a-declaracao-ia.tex` e `24-anexos-base.tex`, como já era na v2. Só troquei a data dessas frases; não achei na lista do README a ficha que faria 36, e a diferença segue sem explicação `[NV]`. Decidir qual número fica.

### 12.6 Avisos ao autor

1. **Credenciais publicadas `[V]`:** `20-declaracoes.tex:17` e `gerado/26g-reprodutibilidade.tex:2` trazem o usuário e a senha do site em texto claro; é assim também na v2 e no PDF entregue. Não mexi (fora do pedido) e não copio os valores aqui. Convém trocar a senha e tirar o par do texto.
2. **PDF entregue desatualizado:** traz 93, 68 e 25 (seção 12.3) e 6.896 nós no grafo.
3. **Defeito do site `[V]`:** no tema claro, o termo escolhido na página de estudos (`ChipTermo`, classe `.ativo`, `site/src/components/ChipTermo/styles.module.css`) usa `var(--ifm-background-color)` como cor do texto, que é transparente nesse tema; o rótulo fica ilegível (no escuro, legível). Não corrigi; sugestão: `--ifm-background-surface-color`. Por isso a variação com termo está no tema escuro.
4. **Capturas antigas:** `site-documentacao`, `site-espaco`, `site-estudos`, `site-grafo`, `site-grupos`, `site-recursos` e `site-termos` ainda mostram "Julgar (local)" e "Sair" na barra. Datas dentro das imagens (por exemplo 2026-12-08 no cabeçalho e "Gerado em 2026-12-06") continuam, porque são o conteúdo da tela.
5. **Tabelas duplicadas:** `tab:experimentos` (`24-anexos-base.tex`) e `tab:hipoteses` (`27-anexos-site.tex`) descrevem as mesmas 11 tentativas. Decidir se uma fica só com remissão à outra.
6. **RTK `[V]`:** o ganho que o texto cita, 8,6% neste repositório (58,1% no uso global), é a estimativa da própria ferramenta (bytes divididos por 4); o texto diz isso.
7. **Compilação `[V]`:** a v3 foi de 123 para 134 páginas, com 37 avisos de caixa cheia (os mesmos da v2), sem referência nem citação indefinida; as páginas alteradas e as figuras novas foram vistas renderizadas. A rotina de coerência fechou com 0 erros e 128 avisos (eram 123): os cinco novos são as entradas do `refs.bib` sem ano (Python, TypeScript, Docusaurus, graphify e RTK), como as outras seis páginas e ferramentas já citadas sem data de publicação. O `.claude/launch.json` ganhou a entrada `site-docusaurus` (`npm --prefix site start`, porta 3000); o servidor foi parado no fim.

### 12.7 Inventário das edições

São 170 edições em 36 arquivos da v3, registradas no momento de cada troca (a linha é a do arquivo naquele momento). "Antes" e "depois" aparecem cortados em 90 caracteres, e as crases do LaTeX viram acento agudo. A classe diz o que a troca foi: data, documento interno, sem lastro, trecho reescrito, número refeito, ferramenta, figura ou cabeçalho de arquivo gerado.

| # | Arquivo:linha | Classe | Antes → depois |
|--:|---|---|---|
| 1 | `main.tex:30` | entrega | `\date{9 de dezembro de 2026}` → `\date{10 de dezembro de 2026}` |
| 2 | `01-capa.tex:6` | entrega | `& 9 de dezembro de 2026 \\` → `& 10 de dezembro de 2026 \\` |
| 3 | `02-resumo.tex:2` | coleta | `Coletas de 1º e 2 de dezembro de 2026 em quatro bases retornaram 16.773 registros, reduzid…` → `Ao longo da pesquisa, conduzida entre novembro e dezembro de 2026, as coletas em quatro ba…` |
| 4 | `02-resumo.tex:8` | coleta | `Collections run on 1 and 2 December 2026 from four databases returned 16,773 records, redu…` → `Over the course of the study, conducted between November and December 2026, collections fr…` |
| 5 | `05-perguntas.tex:15` | plano do grupo | `a partir dos temas que o grupo listou em 26 de novembro (etapas do ciclo` → `a partir dos temas que o grupo listou ao planejar a execução (etapas do ciclo` |
| 6 | `05-perguntas.tex:31` | trecho reescrito | `\paragraph{A pergunta já foi respondida?} Não se verificou: não houve revisão sistemática.…` → `\paragraph{A pergunta já foi abordada na literatura?} O grupo não fez revisão sistemática,…` |
| 7 | `refs.bib:469` | refs | `@misc{gemininotebook, author = {{Google}}, title = {{Gemini Notebook}}, howpublished = {\u…` → `@misc{gemininotebook, author = {{Google}}, title = {{Gemini Notebook}}, howpublished = {\u…` |
| 8 | `07-fundamentacao.tex:23` | trecho reescrito | `A Tabela~\ref{tab:ferramentas} situa as ferramentas consideradas neste trabalho.` → `A Tabela~\ref{tab:ferramentas} situa as ferramentas consideradas. Na parte de cima estão a…` |
| 9 | `07-fundamentacao.tex:28` | data | `\caption{Ferramentas consideradas e situação em 8 de dezembro de 2026.}\label{tab:ferramen…` → `\caption{Ferramentas consideradas neste trabalho e o uso de cada uma.}\label{tab:ferrament…` |
| 10 | `07-fundamentacao.tex:33` | trecho reescrito | `Scopus, OpenAlex \cite{priem2022openalex}, arXiv, Semantic Scholar \cite{kinney2023s2} & i…` → `\multicolumn{3}{@{}l}{\emph{Para identificar, triar e ler obras}} \\ \addlinespace[2pt] Sc…` |
| 11 | `07-fundamentacao.tex:60` | trecho reescrito | `A necessidade que levou ao material descrito adiante foi a de manter a trilha entre as eta…` → `A necessidade que levou ao material descrito adiante foi a de manter a trilha entre as eta…` |
| 12 | `10-arquitetura.tex:46` | trecho novo | `\subsection{O caminho de um estudo}` → `\subsection{Ferramentas de apoio ao \emph{harness}}\label{sec:harness-apoio} Além do agent…` |
| 13 | `10-arquitetura.tex:7` | sem lastro | `Na \textbf{memória do projeto}, o grafo e o índice de estudos permitem perguntar o que cit…` → `Na \textbf{memória do projeto}, o grafo e o índice de estudos permitem perguntar o que cit…` |
| 14 | `10-arquitetura.tex:75` | data | `Do caminho completo, até 3 de dezembro só a coleta e a junção de repetidos haviam sido exe…` → `Do caminho completo, só a coleta e a junção de repetidos foram executadas para este estudo…` |
| 15 | `10-arquitetura.tex:39` | trecho reescrito | `tabela do artigo e página em Markdown & números recalculados por rotina \\` → `tabela do artigo e página em Markdown & números recalculados por rotina; a tabela só muda …` |
| 16 | `gerado/22b-buscas.tex:1` | cabeçalho de arquivo gerado | `% Gerado por ../gerar_formulario.py a partir do JSON do formulário; não edite.` → `% Gerado do formulário por ../gerar_formulario.py e reescrito à mão no v3 (legenda); ver o…` |
| 17 | `gerado/22b-buscas.tex:5` | legenda explicada | `\caption{Buscas executadas, uma linha por busca. F.: número da fórmula.}\label{tab:buscas}…` → `\caption{Buscas executadas, uma linha por busca. Data: dia em que a busca foi executada. F…` |
| 18 | `22-anexos-literatura.tex:95` | data explicada | `A tabela cobre as execuções das quatro fórmulas. As contagens de 9 de dezembro, das fórmul…` → `A tabela cobre as execuções das quatro fórmulas e guarda a data de cada uma, porque a PRIS…` |
| 19 | `22-anexos-literatura.tex:99` | sem lastro | `A apresentação de 5 de novembro registra uma primeira fórmula do Scopus, restrita a public…` → `A primeira fórmula do Scopus, restrita a publicações de 2025, buscava revisões; o grupo an…` |
| 20 | `22-anexos-literatura.tex:108` | trecho reescrito | `\subsection{Obras recorrentes nas apresentações, não conferidas}\label{sec:obras}` → `\subsection{Obras citadas nos materiais do grupo, não conferidas}\label{sec:obras}` |
| 21 | `22-anexos-literatura.tex:110` | documento interno | `As obras da Tabela~\ref{tab:obras} voltam nas apresentações do grupo. Autores, ano, local …` → `As obras da Tabela~\ref{tab:obras} são citações que o grupo reuniu nos materiais de aprese…` |
| 22 | `22-anexos-literatura.tex:140` | data | `Todas as contagens são do corpus de 2 de dezembro de 2026, antes da triagem.` → `Todas as contagens são do corpus da coleta completa, antes da triagem.` |
| 23 | `22-anexos-literatura.tex:216` | documento interno | `A apresentação de 5 de novembro previa também priorizar as obras mais citadas e os estudos…` → `Uma versão anterior do plano do grupo previa também priorizar as obras mais citadas e os e…` |
| 24 | `22-anexos-literatura.tex:233` | data | `obras citadas no texto de 3 de dezembro conferidas no OpenAlex` → `obras citadas no texto da primeira versão conferidas no OpenAlex` |
| 25 | `22-anexos-literatura.tex:99` | correção | `A fórmula foi substituída pelas de acima, que cobrem` → `A fórmula foi substituída pelas fórmulas acima, que cobrem` |
| 26 | `gerado/08a-mapeamento.tex:1` | cabeçalho de arquivo gerado | `% Gerado por ../gerar_formulario.py a partir do JSON do formulário; não edite.` → `% Gerado do formulário por ../gerar_formulario.py e reescrito à mão no v3 (dois itens); ve…` |
| 27 | `gerado/08a-mapeamento.tex:10` | trecho reescrito | `\item[A pergunta já foi abordada?] Não verificado: não houve revisão sistemática da litera…` → `\item[A pergunta já foi abordada?] O grupo não fez revisão sistemática. O mapeamento explo…` |
| 28 | `gerado/08a-mapeamento.tex:8` | documento interno | `As obras que voltam nas apresentações do grupo estão listadas entre as publicações.` → `As obras que o grupo cita em seus materiais, sem conferência, estão na Seção~\ref{sec:obra…` |
| 29 | `gerado/08b-publicacoes.tex:1` | trecho reescrito (arquivo inteiro) | `% Gerado por ../gerar_formulario.py a partir do JSON do formulário; não edite. \begin{item…` → `% Gerado do formulário por ../gerar_formulario.py e reescrito à mão no v3 (texto em prosa,…` |
| 30 | `08-mapeamento.tex:5` | trecho reescrito | `\subsection{Publicações} A lista a seguir vem de uma leitura seletiva e não é ordem de imp…` → `\subsection{Publicações} \input{sections/gerado/08b-publicacoes}` |
| 31 | `08-mapeamento.tex:20` | documento interno / conta do grupo | `a engenharia de ontologias e bases de conhecimento concentrava 30,2\% das obras, enquanto …` → `a engenharia de ontologias e bases de conhecimento concentrava 30,2\% dos estudos científi…` |
| 32 | `08-mapeamento.tex:44` | documento interno | `entre eles os copiados da pesquisa de origem e as fontes de uma nota interna de curadoria.` → `os copiados da pesquisa de origem e os que o grupo acrescentou depois, a partir de fontes …` |
| 33 | `08-mapeamento.tex:44` | data | `três artigos sobre métodos de revisão baixados em 8 de dezembro, guardados sem texto extra…` → `três artigos sobre métodos de revisão baixados já na fase de redação, guardados sem texto …` |
| 34 | `08-mapeamento.tex:44` | trecho reescrito / número refeito | `e as 93 obras citadas neste artigo, das quais 68 estão na base. As outras 25 são páginas e…` → `e as 116 obras citadas neste artigo, das quais 72 estão na base. As outras 44 não têm estu…` |
| 35 | `08-mapeamento.tex:46` | número refeito | `entre as citadas, 49 de 93, porque os fundamentos e os guias de método puxam as datas para…` → `entre as citadas, 66 de 116, porque os fundamentos e os guias de método puxam as datas par…` |
| 36 | `08-mapeamento.tex:46` | número refeito | `peso que cai entre as citadas (21 de 93), em que os periódicos são a maior parte (43)` → `peso que cai entre as citadas (28 de 116), em que os periódicos são o maior grupo (46)` |
| 37 | `08c-tab-perfil.tex:1` | número refeito (arquivo inteiro) | `(tabela com 93 obras citadas)` → `(tabela refeita com 116 obras citadas; refazer ao final)` |
| 38 | `08-mapeamento.tex:44` | correção | `O\textquotesingle Malley` → `O'Malley` |
| 39 | `09-metodologia.tex:1` | âncora de período | `Esta seção apresenta o desenho definido pelo grupo e como a coleta foi feita.` → `Esta seção apresenta o desenho definido pelo grupo e como a coleta foi feita. A pesquisa e…` |
| 40 | `09-metodologia.tex:7` | trecho reescrito | `\emph{Revisão superficial} e \emph{leitura por alto} designam a mesma prática: o grupo lê …` → `\emph{Revisão superficial} e \emph{leitura por alto} designam a mesma prática: o grupo lê …` |
| 41 | `09-metodologia.tex:9` | número refeito | `Números iguais não são conjuntos iguais: 68 designa três deles e 64, dois.` → `Números iguais não são conjuntos iguais: 68 e 64 designam, cada um, dois deles.` |
| 42 | `09-metodologia.tex:19` | data | `tudo o que as quatro bases devolveram em 1º e 2 de dezembro &` → `tudo o que as quatro bases devolveram na coleta completa &` |
| 43 | `09-metodologia.tex:29` | data / conjunto explicado | `Base de estudos & 144 em 8/12; 147 em 9/12 & estudos reunidos por outros caminhos, e não e…` → `Base de estudos & 147 no índice; 144 com texto ou ficha & estudos reunidos por outros cami…` |
| 44 | `09-metodologia.tex:35` | número refeito | `Obras citadas que estão na base & 68, de 93 &` → `Obras citadas que estão na base & 72, de 116 &` |
| 45 | `09-metodologia.tex:39` | data | `obras citadas com texto extraído, em 8/12 &` → `obras citadas que tinham texto extraído quando a auditoria foi feita &` |
| 46 | `09-metodologia.tex:46` | documento interno | `Numa apresentação de 5 de novembro, o grupo o dividiu em oito etapas, numeradas de 0 a 7:` → `O grupo o dividiu, no início da pesquisa, em oito etapas, numeradas de 0 a 7:` |
| 47 | `09-metodologia.tex:131` | data | `(a parte vetorial foi testada em 6 de dezembro, de forma exploratória, com o modelo` → `(a parte vetorial foi testada de forma exploratória, depois da coleta, com o modelo` |
| 48 | `09-metodologia.tex:152` | data | `O plano de execução de 26 de novembro distribuía o trabalho por função:` → `O plano de execução do grupo distribuía o trabalho por função:` |
| 49 | `09-metodologia.tex:152` | documento interno / data | `O cronograma apresentado em 25 de novembro previa reconciliar o acervo em 25 e 26, buscar …` → `O cronograma previa, entre novembro e dezembro, reconciliar o acervo, buscar, analisar o t…` |
| 50 | `09-metodologia.tex:166` | data | `boa para começar, mas, sem fórmula, data ou total, não se repete & 19/08 a 10/11 \\` → `boa para começar, mas, sem fórmula, data ou total, não se repete & no início, antes das fó…` |
| 51 | `09-metodologia.tex:167` | data | `e a fonte ainda precisa ser lida & desde 16/11 \\` → `e a fonte ainda precisa ser lida & desde a exploração inicial \\` |
| 52 | `09-metodologia.tex:168` | data | `para o Scopus há um \emph{script} próprio & 30/11 a 02/12 \\` → `para o Scopus há um \emph{script} próprio & na coleta estruturada \\` |
| 53 | `09-metodologia.tex:169` | data | `sem pedido à interface da base & 6/12, no Scopus, para o experimento \\` → `sem pedido à interface da base & depois da coleta, no Scopus, para o experimento \\` |
| 54 | `09-metodologia.tex:174` | data | `Na coleta completa de 2 de dezembro, o OpenAlex recebeu` → `Na coleta completa, o OpenAlex recebeu` |
| 55 | `09-metodologia.tex:174` | data | `Em 30 de novembro, um defeito da rotina enviou quatro pedidos ao arXiv` → `Nos primeiros testes, antes da coleta completa, um defeito da rotina enviou quatro pedidos…` |
| 56 | `09-metodologia.tex:190` | data / documento interno | `o material do grupo previa 1º de dezembro; a coleta completa foi feita no dia 2 \\` → `o plano do grupo previa congelá-las um dia antes de a coleta completa ser feita \\` |
| 57 | `09-metodologia.tex:213` | data | `Uma amostra de 60 obras e o critério de decisão foram fixados em 2 de dezembro; nenhum cas…` → `Uma amostra de 60 obras e o critério de decisão foram fixados antes de qualquer julgamento…` |
| 58 | `09-metodologia.tex:269` | trecho reescrito (definição) | `\textbf{Revisão superficial pelo grupo} é a leitura por alto do que a IA produziu, sem con…` → `\textbf{Revisão superficial pelo grupo} é a leitura por alto do que a IA produziu, sem con…` |
| 59 | `09-metodologia.tex:1` | âncora de período | `e os números do texto são os do repositório em 10 de dezembro de 2026, salvo onde se diz o…` → `e os números do texto são os do repositório no fechamento do artigo, datado de 10 de dezem…` |
| 60 | `11a-fig-fluxo.tex:14` | data | `nas quatro bases, em 1º e 2 de dezembro de 2026\\ n = 16.773}` → `nas quatro bases, na coleta completa\\ n = 16.773}` |
| 61 | `11a-fig-fluxo.tex:20` | data / conjunto explicado | `\\ n = 144 em 8/12; 147 em 9/12}` → `\\ n = 147 no índice; 144 com texto ou ficha}` |
| 62 | `11a-fig-fluxo.tex:30` | data | `\caption{As duas frentes do trabalho até 9 de dezembro de 2026, com o n de cada passo.` → `\caption{As duas frentes do trabalho no fechamento deste texto, com o n de cada passo.` |
| 63 | `11-resultados.tex:1` | data | `com o corpus de 2 de dezembro de 2026, salvo na Seção~\ref{sec:embeddings}.` → `com o corpus da coleta completa, salvo na Seção~\ref{sec:embeddings}.` |
| 64 | `11-resultados.tex:5` | documento interno / data | `As contagens do Scopus registradas nos slides do grupo (538, 1.320 e 1.058) são um pouco m…` → `As contagens do Scopus anotadas no registro das fórmulas, ao propô-las (538, 1.320 e 1.058…` |
| 65 | `11-resultados.tex:19` | data | `Registros de 1º/12, repetidos em 2/12 & 25 &` → `Primeira página do Scopus, repetida na coleta completa & 25 &` |
| 66 | `11-resultados.tex:99` | data | `Em 3 de dezembro de 2026, o corpus foi levado ao Voyant Tools` → `Depois da coleta, o corpus foi levado ao Voyant Tools` |
| 67 | `11-resultados.tex:105` | data | `Primeira sessão no Voyant Tools com o corpus de 2 de dezembro de 2026 (7.775 obras:` → `Primeira sessão no Voyant Tools com o corpus da coleta completa (7.775 obras:` |
| 68 | `11-resultados.tex:105` | data | `não anos. Captura de tela de 3 de dezembro de 2026.}` → `não anos. Captura de tela.}` |
| 69 | `11-resultados.tex:109` | data | `antes da triagem. Captura de tela de 3 de dezembro de 2026.}` → `antes da triagem. Captura de tela.}` |
| 70 | `11-resultados.tex:160` | data | `Em 6 de dezembro, depois da identificação, testou-se se` → `Depois da identificação, testou-se se` |
| 71 | `12-grafos.tex:5` | data | `Também em 3 de dezembro, o corpus foi levado ao VOSviewer` → `Também depois da coleta, o corpus foi levado ao VOSviewer` |
| 72 | `12-grafos.tex:23` | data / número refeito | `Em 8 de dezembro, antes do fechamento deste texto, o deste repositório tinha 6.896 nós, 10…` → `No fechamento deste texto, o deste repositório tinha 8.348 nós, 12.951 ligações e 388 comu…` |
| 73 | `14-discussao.tex:5` | sem lastro | `regras de junção com o critério gravado; números recalculados por rotina; uma norma única` → `regras de junção com o critério gravado; alguns números recalculados por rotina; uma norma…` |
| 74 | `14-discussao.tex:15` | data | `Os dois receberam texto em 3 de dezembro, antes da triagem` → `Os dois receberam texto depois da coleta, antes da triagem` |
| 75 | `15-limitacoes.tex:15` | data | `pedidas num retorno recebido em 22 de outubro,` → `pedidas num retorno recebido ainda em outubro,` |
| 76 | `20-declaracoes.tex:9` | data | `Em 8 de dezembro, o Claude Code também completou a extração e as fichas,` → `Na fase final da redação, o Claude Code também completou a extração e as fichas,` |
| 77 | `20-declaracoes.tex:9` | data | `Título, autores, ano e local das obras do texto de 3 de dezembro com identificador digital` → `Título, autores, ano e local das obras do texto da primeira versão com identificador digit…` |
| 78 | `20-declaracoes.tex:13` | trecho reescrito | `A base de conhecimento do grupo é compartilhada e versionada, e está em três endereços:` → `A base de conhecimento do grupo é compartilhada e versionada, e está nos endereços abaixo:` |
| 79 | `20-declaracoes.tex:20` | links das apresentações | `\url{https://drive.google.com/drive/folders/1PtH9snPGiqTSdI3VmWlZ0TZ5tFbYjOkM} \end{itemiz…` → `\url{https://drive.google.com/drive/folders/1PtH9snPGiqTSdI3VmWlZ0TZ5tFbYjOkM} \item \text…` |
| 80 | `24-anexos-base.tex:24` | ferramenta com link | `graphify & grafo de conhecimento sobre documentos e código, usado como índice \\` → `graphify \cite{graphifyrepo} & grafo de conhecimento sobre documentos e código, usado como…` |
| 81 | `24-anexos-base.tex:25` | ferramenta com link | `RTK & filtrar a saída de comandos para gastar menos contexto do agente \\` → `RTK \cite{rtkrepo} & filtrar a saída de comandos para gastar menos contexto do agente (Seç…` |
| 82 | `24-anexos-base.tex:26` | ferramenta com link | `PlantUML e Docusaurus & diagramas escritos como texto e site dos documentos \\` → `Python \cite{pythondocs} & rotinas de coleta, junção, análise e conferência, só com a bibl…` |
| 83 | `24-anexos-base.tex:84` | data | `o histórico soma 542 registros de versão (\emph{commits}) de 10 de novembro a 3 de dezembr…` → `o histórico soma 542 registros de versão (\emph{commits}), feitos entre novembro e dezembr…` |
| 84 | `24-anexos-base.tex:89` | data explicada | `\caption{Fases da construção, em 2026.}\label{tab:fases}` → `\caption{Fases da construção, em ordem. A primeira é anterior ao repositório; as outras ci…` |
| 85 | `24-anexos-base.tex:92` | data | `Período & Fase & O que se fez \\` → `Ordem & Fase & O que se fez \\` |
| 86 | `24-anexos-base.tex:94` | data | `19/08 a 10/11 & Exploração &` → `1 & Exploração &` |
| 87 | `24-anexos-base.tex:95` | data | `10 a 13/11 & Estrutura &` → `2 & Estrutura &` |
| 88 | `24-anexos-base.tex:96` | data | `15 a 17/11 & Leitura em volume &` → `3 & Leitura em volume &` |
| 89 | `24-anexos-base.tex:97` | data | `18 a 20/11 & Curadoria das fontes &` → `4 & Curadoria das fontes &` |
| 90 | `24-anexos-base.tex:98` | data | `27 a 29/11 & Processo explícito &` → `5 & Processo explícito &` |
| 91 | `24-anexos-base.tex:99` | data | `30/11 a 02/12 & Busca registrada &` → `6 & Busca registrada &` |
| 92 | `24-anexos-base.tex:138` | data | `Os pedidos que geraram as fichas escritas em 8 de dezembro estão na Seção~\ref{sec:pedidos…` → `Os pedidos que geraram as fichas escritas na fase final da redação estão na Seção~\ref{sec…` |
| 93 | `24-anexos-base.tex:148` | data | `as 36 fichas de 8/12, por subagentes Sonnet em pedido em lote` → `as 36 fichas da fase final, por subagentes Sonnet em pedido em lote` |
| 94 | `24-anexos-base.tex:157` | data / documento interno / conjunto explicado | `Neste repositório, no fim de 8 de dezembro, o índice tinha 144 estudos (79 copiados da pes…` → `Neste repositório, o índice tem 147 estudos. Dos 147, 144 têm texto extraído ou ficha (ent…` |
| 95 | `24-anexos-base.tex:161` | data | `e valem até 3 de dezembro: 104 estudos no índice` → `e foram contados no começo de dezembro: 104 estudos no índice` |
| 96 | `24-anexos-base.tex:167` | contradição corrigida | `Os dez primeiros foram feitos no repositório de origem e tratam do processo e das ferramen…` → `Os nove primeiros foram feitos no repositório de origem e tratam do processo e das ferrame…` |
| 97 | `24-anexos-base.tex:172` | data | `\caption{Experimentos sobre o processo e as ferramentas, com a situação em 6 de dezembro.}` → `\caption{Experimentos sobre o processo e as ferramentas, com a situação no fechamento dest…` |
| 98 | `24-anexos-base.tex:201` | data | `e, na maior parte das criadas a partir de 27 de novembro, a origem das ideias.` → `e, na maior parte das criadas depois que o processo ficou explícito, a origem das ideias.` |
| 99 | `24-anexos-base.tex:201` | data | `Elas surgiram em levas: seis em 12 de novembro, quatro no dia 18, duas no dia 27, duas no …` → `Elas surgiram em sete levas, entre novembro e dezembro, de uma a seis \emph{skills} por le…` |
| 100 | `24-anexos-base.tex:207` | data | `Mapa, como em 3 de dezembro, de 20 das \emph{skills}, sem a de preparação do corpus do Voy…` → `Mapa de 20 das \emph{skills}, sem a de preparação do corpus do Voyant, e de suas chamadas,` |
| 101 | `18d-tab-propostas.tex:4` | data | `quantas obras cada base informou em 9 de dezembro;` → `quantas obras cada base informou na consulta feita ao final da redação;` |
| 102 | `18e-tab-topicos.tex:4` | data | `contadas em 9 de dezembro de 2026 (o ano de 2026 está incompleto)` → `contadas ao final da redação (o ano de 2026 está incompleto)` |
| 103 | `21-anexos-fluxo.tex:4` | data | `situa cada etapa da pesquisa em 8 de dezembro.` → `situa cada etapa da pesquisa no fechamento deste texto.` |
| 104 | `25-anexos-pedidos.tex:7` | data | `em 35 fichas escritas em 8 de dezembro, com um texto a mais na chamada;` → `em 35 fichas escritas na fase final da redação, com um texto a mais na chamada;` |
| 105 | `25-anexos-pedidos.tex:66` | data | `\paragraph{Texto a mais na chamada de 8 de dezembro}` → `\paragraph{Texto a mais na chamada da fase final}` |
| 106 | `gerado/10d-arquitetura.tex:1` | cabeçalho de arquivo gerado | `% Gerado por ../gerar_formulario.py a partir do JSON do formulário; não edite.` → `% Gerado do formulário por ../gerar_formulario.py e reescrito à mão no v3 (datas e menções…` |
| 107 | `gerado/10d-arquitetura.tex:26` | data | `no experimento de 06/12, um vetor de 384` → `no experimento feito depois da coleta, um vetor de 384` |
| 108 | `gerado/20a-declaracao-ia.tex:1` | cabeçalho de arquivo gerado | `% Gerado por ../gerar_formulario.py a partir do JSON do formulário; não edite.` → `% Gerado do formulário por ../gerar_formulario.py e reescrito à mão no v3 (datas e menções…` |
| 109 | `gerado/20a-declaracao-ia.tex:2` | data | `Em 8 de dezembro, agentes também redigiram 36 fichas` → `Na fase final da redação, agentes também redigiram 36 fichas` |
| 110 | `gerado/20a-declaracao-ia.tex:2` | data | `Em 8 de dezembro, o agente também inferiu palavras-chave` → `Nessa mesma fase, o agente também inferiu palavras-chave` |
| 111 | `gerado/20a-declaracao-ia.tex:2` | data | `Em 9 de dezembro, propôs o título,` → `No fechamento do texto, propôs o título,` |
| 112 | `gerado/21a-etapas.tex:1` | cabeçalho de arquivo gerado | `% Gerado por ../gerar_formulario.py a partir do JSON do formulário; não edite.` → `% Gerado do formulário por ../gerar_formulario.py e reescrito à mão no v3 (datas e menções…` |
| 113 | `gerado/21a-etapas.tex:46` | data | `Primeira versão do artigo em 03/12 e segunda em 09/12, data da entrega.` → `Primeira versão do artigo no início de dezembro e segunda no fechamento, com data de entre…` |
| 114 | `gerado/22f-zotero-notas.tex:1` | cabeçalho de arquivo gerado | `% Gerado por ../gerar_formulario.py a partir do JSON do formulário; não edite.` → `% Gerado do formulário por ../gerar_formulario.py e reescrito à mão no v3 (datas e menções…` |
| 115 | `gerado/22f-zotero-notas.tex:2` | documento interno | `uma apresentação de 5 de novembro cita uma skill para baixar os estudos e organizá-los em …` → `o grupo usou uma skill para baixar os estudos e organizá-los em coleções e anotou 44 regis…` |
| 116 | `gerado/22f-zotero-notas.tex:6` | data | `rodou em 08/12 para 35 estudos.` → `rodou, na fase final da redação, para 35 estudos.` |
| 117 | `gerado/24a-comparacao.tex:1` | cabeçalho de arquivo gerado | `% Gerado por ../gerar_formulario.py a partir do JSON do formulário; não edite.` → `% Gerado do formulário por ../gerar_formulario.py e reescrito à mão no v3 (datas e menções…` |
| 118 | `gerado/24a-comparacao.tex:3` | data | `\item[Data:] 29/11/2026` → `\item[Data:] fim de novembro de 2026` |
| 119 | `gerado/26b-auditoria.tex:1` | cabeçalho de arquivo gerado | `% Gerado por ../gerar_formulario.py a partir do JSON do formulário; não edite.` → `% Gerado do formulário por ../gerar_formulario.py e reescrito à mão no v3 (datas e menções…` |
| 120 | `gerado/26b-auditoria.tex:4` | data | `(rodadas de 28 e 29/11/2026)` → `(duas rodadas, no fim de novembro de 2026)` |
| 121 | `gerado/26d-alternativos.tex:1` | cabeçalho de arquivo gerado | `% Gerado por ../gerar_formulario.py a partir do JSON do formulário; não edite.` → `% Gerado do formulário por ../gerar_formulario.py e reescrito à mão no v3 (datas e menções…` |
| 122 | `gerado/26d-alternativos.tex:18` | data | `Usado em 06/12 nas três fórmulas do Scopus,` → `Usado, depois da coleta, nas três fórmulas do Scopus,` |
| 123 | `gerado/26d-alternativos.tex:26` | data | `Desenho de 08/10; deu lugar` → `Desenho inicial, de outubro; deu lugar` |
| 124 | `gerado/26d-alternativos.tex:28` | data | `Critério de 05/11 que não está nos critérios atuais;` → `Critério de um plano de novembro que não está nos critérios atuais;` |
| 125 | `gerado/26d-alternativos.tex:30` | data | `O experimento de 06/12 atendeu ao critério escrito antes;` → `O experimento, feito depois da coleta, atendeu ao critério escrito antes;` |
| 126 | `gerado/26f-infra.tex:1` | cabeçalho de arquivo gerado | `% Gerado por ../gerar_formulario.py a partir do JSON do formulário; não edite.` → `% Gerado do formulário por ../gerar_formulario.py e reescrito à mão no v3 (datas e menções…` |
| 127 | `gerado/26f-infra.tex:16` | data | `o agrupamento de 06/12 rodou em Windows` → `o agrupamento exploratório rodou em Windows` |
| 128 | `gerado/26f-infra.tex:18` | data | `o agrupamento de 06/12 usou outra máquina,` → `o agrupamento exploratório usou outra máquina,` |
| 129 | `gerado/26f-infra.tex:26` | data | `(os experimentos de 28 e 29/11 rodaram na 0.40.18)` → `(os experimentos do fim de novembro rodaram na 0.40.18)` |
| 130 | `gerado/26f-infra.tex:30` | data | `no agrupamento de 06/12, fastembed` → `no agrupamento exploratório, fastembed` |
| 131 | `gerado/26h-maturidade.tex:1` | cabeçalho de arquivo gerado | `% Gerado por ../gerar_formulario.py a partir do JSON do formulário; não edite.` → `% Gerado do formulário por ../gerar_formulario.py e reescrito à mão no v3 (datas e menções…` |
| 132 | `gerado/26h-maturidade.tex:24` | data | `um catálogo em planilha sem edição desde 05/11.` → `um catálogo em planilha sem edição desde novembro.` |
| 133 | `26-anexos-processo.tex:18` | data | `Em 8 de dezembro, subagentes compararam cada frase com citação` → `Na fase final da redação, subagentes compararam cada frase com citação` |
| 134 | `26-anexos-processo.tex:20` | data | `No mesmo dia, as fichas de 115 estudos foram comparadas` → `Na mesma fase, as fichas de 115 estudos foram comparadas` |
| 135 | `26-anexos-processo.tex:35` | documento interno / data | `Três apresentações de 8 de outubro propunham construir um método` → `O plano inicial do grupo, de outubro, propunha construir um método` |
| 136 | `26-anexos-processo.tex:53` | data | `Até 3 de dezembro, nenhuma proposta de termo havia sido decidida.` → `Nenhuma proposta de termo havia sido decidida na análise descrita nesta seção.` |
| 137 | `26-anexos-processo.tex:59` | data | `resultados até 30 de novembro, em amostras pequenas.}` → `resultados das rodadas feitas antes da coleta completa, em amostras pequenas.}` |
| 138 | `26-anexos-processo.tex:74` | data | `avaliados em múltiplos casos (8/10) &` → `avaliados em múltiplos casos (plano inicial) &` |
| 139 | `26-anexos-processo.tex:75` | data | `dentro do tema (8/10) &` → `dentro do tema (plano inicial) &` |
| 140 | `26-anexos-processo.tex:76` | data | `voltada a revisões (5/11) &` → `voltada a revisões (plano de novembro) &` |
| 141 | `26-anexos-processo.tex:77` | data | `as obras mais citadas e as revisões (5/11) &` → `as obras mais citadas e as revisões (plano de novembro) &` |
| 142 | `26-anexos-processo.tex:79` | data | `buscas congeladas em 1º de dezembro & coleta completa no dia 2 \\` → `buscas congeladas na data prevista no plano & coleta completa um dia depois \\` |
| 143 | `26-anexos-processo.tex:81` | data | `experimento em 6 de dezembro; reduzir o corpus` → `experimento feito depois da coleta; reduzir o corpus` |
| 144 | `26-anexos-processo.tex:86` | data / documento interno | `o material do grupo previa congelar as buscas em 1º de dezembro, e a coleta completa foi f…` → `o plano do grupo previa congelar as buscas um dia antes da coleta completa, que ocorreu no…` |
| 145 | `27-anexos-site.tex:4` | data | `em 8 de dezembro; a versão publicada só muda` → `na fase final da redação; a versão publicada só muda` |
| 146 | `27-anexos-site.tex:132` | data | `Em 9 de dezembro de 2026, os 72 testes automáticos do site passaram;` → `No fechamento deste texto, os 72 testes automáticos do site passaram;` |
| 147 | `27-anexos-site.tex:138` | data | `As hipóteses 1 a 9, de 28 a 30 de novembro, testaram` → `As hipóteses 1 a 9, feitas no fim de novembro, testaram` |
| 148 | `27-anexos-site.tex:138` | contradição corrigida | `as hipóteses 10 e 11 tratam do corpus deste estudo (Tabela~\ref{tab:hipoteses}).` → `as hipóteses 10 e 11 tratam do corpus deste estudo, e só a 11 foi executada (Tabela~\ref{t…` |
| 149 | `27-anexos-site.tex:166` | data | `amostra de 60 obras e critério fixados em 2 de dezembro; nenhum caso julgado` → `amostra de 60 obras e critério fixados antes do julgamento; nenhum caso julgado` |
| 150 | `22-anexos-literatura.tex:115` | documento interno | `\caption{Obras citadas nas apresentações do grupo, sem conferência.}` → `\caption{Obras citadas nos materiais do grupo, sem conferência.}` |
| 151 | `gerado/26h-maturidade.tex:36` | sem lastro corrigido | `Metadados conferidos no OpenAlex e números recalculados por rotina; as 117 fichas` → `Metadados conferidos no OpenAlex; parte dos números (perfil das referências, termos, conta…` |
| 152 | `10-arquitetura.tex:77` | figura copiada para o v3, nota sem data | `\figuralarga{caminho}{O caminho de um estudo na pesquisa. Ícones: Font Awesome Free (CC BY…` → `\figuralarga{figuras/caminho}{O caminho de um estudo na pesquisa. Ícones: Font Awesome Fre…` |
| 153 | `27-anexos-site.tex:2` | macro de figura dupla | `\section{O site da base de conhecimento}\label{app:site}` → `\section{O site da base de conhecimento}\label{app:site} % duas capturas lado a lado, com …` |
| 154 | `27-anexos-site.tex:27` | ferramenta com link | `O repositório é também um site, gerado com o Docusaurus (programa que monta sites de docum…` → `O repositório é também um site, gerado com o Docusaurus \cite{docusaurusdocs} (programa qu…` |
| 155 | `27-anexos-site.tex:155` | ferramenta com link | `Antes de compilar, a verificação de tipos e a de formato do índice de termos reprovam` → `Antes de compilar, a verificação de tipos (o compilador \texttt{tsc} do TypeScript) e a de…` |
| 156 | `27-anexos-site.tex:151` | subseção nova com capturas | `\subsection{Acesso, verificações e limites}` → `\subsection{Variações de tela}\label{sec:site-variacoes} As figuras anteriores mostram uma…` |
| 157 | `27-anexos-site.tex:15` | macro de figura empilhada | `% duas capturas de celular, em pé` → `% duas capturas empilhadas, quando o desenho pede mais largura (#7 é a largura de cada ima…` |
| 158 | `27-anexos-site.tex:5` | float flexível | `\newcommand{\duplafigura}[6]{% \begin{figure}[H]\centering` → `\newcommand{\duplafigura}[6]{% \begin{figure}[htbp]\centering` |
| 159 | `27-anexos-site.tex:23` | float flexível | `\newcommand{\duplamovel}[6]{% \begin{figure}[H]\centering` → `\newcommand{\duplamovel}[6]{% \begin{figure}[htbp]\centering` |
| 160 | `27-anexos-site.tex:176` | figura empilhada | `\duplafigura{figuras/site-grafo-ontologia}{(a) com as páginas}{figuras/site-grafo-sem-pagi…` → `\duplavertical{figuras/site-grafo-ontologia}{(a) com as páginas}{figuras/site-grafo-sem-pa…` |
| 161 | `27-anexos-site.tex:180` | figura empilhada | `\duplafigura{figuras/site-espaco-mapa}{(a) mapa latente, tema claro}{figuras/site-espaco-t…` → `\duplavertical{figuras/site-espaco-mapa}{(a) mapa latente, tema claro}{figuras/site-espaco…` |
| 162 | `27-anexos-site.tex:184` | float flexível | `\begin{figure}[H] \centering \fbox{\includegraphics[width=0.78\textwidth]{figuras/site-esp…` → `\begin{figure}[htbp] \centering \fbox{\includegraphics[width=0.78\textwidth]{figuras/site-…` |
| 163 | `27-anexos-site.tex:192` | float flexível | `\begin{figure}[H] \centering \fbox{\includegraphics[width=0.92\textwidth]{figuras/site-rec…` → `\begin{figure}[htbp] \centering \fbox{\includegraphics[width=0.92\textwidth]{figuras/site-…` |
| 164 | `08c-tab-perfil.tex:1` | número refeito (arquivo inteiro) | `(versão da rodada, antes do último refazer)` → `(tabela refeita ao final com as citações finais)` |
| 165 | `10-arquitetura.tex:64` | caixa cheia | `\texttt{\_rotinas/GRAFO.md}` → `\texttt{\_rotinas/\allowbreak GRAFO.md}` |
| 166 | `gerado/08b-publicacoes.tex:6` | nuance da contagem de veículos | `Estas saem em cerca de sessenta veículos, e só quatro se repetem em cinco estudos ou mais:` → `Estas saem em cerca de sessenta veículos (contando cada edição de uma série como um), e só…` |
| 167 | `10-arquitetura.tex:58` | precisão da contagem | `\texttt{\_rotinas/}, 56 arquivos` → `\texttt{\_rotinas/}, 56 arquivos \texttt{.py}` |
| 168 | `27-anexos-site.tex:195` | número da tela com a data da captura | `de 82 recursos e 12 momentos no índice.}` → `de 82 recursos e 12 momentos no índice, na hora da captura (depois dela o índice ganhou o …` |
| 169 | `27-anexos-site.tex:195` | legenda mais simples | `de 82 recursos e 12 momentos no índice, na hora da captura (depois dela o índice ganhou o …` → `de 82 recursos e 12 momentos no índice na hora da captura.}` |
| 170 | `27-anexos-site.tex:10` | macro corrigida | `\caption{#5}\label{#6} (nas três macros de figura dupla)` → `\caption{#5}, com o \label dentro da legenda de cada chamada (a rotina de coerência lia \l…` |

## Veja também

- [Revisão crítica da segunda versão do artigo](revisao-critica-v2.md)
- [Revisão de texto da segunda versão: língua e coerência](revisao-de-texto-v2.md)
- [Conferência das citações do artigo v2](coerencia-citacoes-v2.md)
- [Publicações](README.md)
- [Cópia do artigo com as correções](latex/artigo-outlook-v3/main.tex)
