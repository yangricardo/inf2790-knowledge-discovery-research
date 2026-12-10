---
titulo: 'Revisão de clareza e gráficos da segunda versão do artigo'
trilha: PESQ
onda: 1
status: rascunho
atualizado: 2026-12-09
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

Revisão pedida em 09/12/2026, depois de montar as duas versões do seminário. Ela olha para o artigo com as perguntas que o autor fez ao longo do dia e responde a três coisas: o que está difícil de ler, que números pedem origem ou data, e que gráficos faltam. Nenhum `.tex` da v2 foi alterado; a aplicação dos itens, numa cópia nova, está na seção 10. Cada item é uma sugestão, e o autor decide.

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
- **Não vi o site rodando nesta rodada `[NV]`:** o comportamento descrito (borda tracejada do termo candidato, texto ao passar o ponteiro, ordenação das colunas, os endereços com `?termo=`) vem do código e do README. As imagens do artigo são de 08/12 e não foram refeitas.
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

## Veja também

- [Revisão crítica da segunda versão do artigo](revisao-critica-v2.md)
- [Revisão de texto da segunda versão: língua e coerência](revisao-de-texto-v2.md)
- [Conferência das citações do artigo v2](coerencia-citacoes-v2.md)
- [Publicações](README.md)
- [Cópia do artigo com as correções](latex/artigo-outlook-v3/main.tex)
