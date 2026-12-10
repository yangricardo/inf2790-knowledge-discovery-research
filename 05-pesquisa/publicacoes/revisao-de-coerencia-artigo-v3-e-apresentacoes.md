---
titulo: 'Revisão de coerência entre números e seções: artigo v3 e apresentações'
trilha: PESQ
onda: 1
status: rascunho
atualizado: 2026-12-10
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Publication
title: "Revisão de coerência entre números e seções: artigo v3 e apresentações"
description: "Revisão pedida em 09/12/2026, depois da segunda rodada no v3 (relatório de clareza, seção 12). O pedido foi conferir a coerência dos números e das seções do artigo e das apresentações."
tags: ["Pesquisa", "Publicações"]
x-kdr-criado: 2026-12-10
x-kdr-primeiro-commit: 604823c
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Revisão de coerência entre números e seções: artigo v3 e apresentações

Revisão pedida em 09/12/2026, depois da segunda rodada no v3 ([relatório de clareza, seção 12](revisao-de-clareza-e-graficos-v2.md)). O pedido foi conferir a coerência dos números e das seções do artigo e das apresentações. A primeira versão deste relatório só **sugeriu**: nada foi editado. Em 10/12/2026 o autor aprovou as edições E1 a E8 e E11 a E14 (seção 6) e elas foram aplicadas (seção 6.1). Os dois decks do Drive foram trocados no mesmo dia, com autorização do autor (seção 6.1). Ficam para o autor o 35 × 36 (E9 e E10) e o que está na seção 6.2.

Duas frentes: (a) artigo `latex/artigo-outlook-v3/` contra as duas apresentações de `apresentacao/seminario-v2/` (a de 30 min, com 40 slides, e a de 10 min, com 19); (b) o artigo contra si mesmo, entre seções, tabelas, figuras e resumo. Etiquetas conforme `CONVENCOES.md`, seção 2: `[V]` é o que li ou contei nos arquivos citados nesta sessão; `[I]` é inferência minha; `[H]` é hipótese.

## 1. Resumo

Nenhum número de corpus diverge. O que diverge é o que mudou no artigo na segunda rodada e não chegou aos decks (perfil das referências e datas) e uma descrição do trabalho dos subagentes que os decks contam com mais do que o registro permite.

| Nº | Onde | Achado | Peso | Seção |
|---|---|---|---|---|
| 1 | Slide do perfil das referências (30 min) | Mostra 93 obras citadas e a barra 43, 9, 5, 21, 15. O artigo v3 tem 116 citadas e 46, 14, 7, 28, 21. | alto: número desatualizado | 3.1 |
| 2 | Slide da skill `anotar-estudo` (30 min, slide 12; 10 min, slide 9) | Diz que o Haiku recebeu a skill e a ficha e produziu, nos 112 estudos, palavras-chave e contribuição. O registro diz que ele recebeu a extração e o começo do texto e produziu só palavras-chave, e que ninguém leu. | alto: afirma mais do que o registro | 3.2 |
| 3 | Decks e artigo | O artigo v3 usa "entre novembro e dezembro" e 10 de dezembro de 2026; os decks mantêm datas exatas (9 de dezembro, 1º e 2 de dezembro, "09/12/2026"). | médio: estilo, com um erro de data pequeno | 3.3 |
| 4 | Slide da revisão superficial (30 min, slide 15) | Define "por alto" sem a ressalva do v3 ("pode ser reconferida depois"). | baixo | 3.4 |
| 5 | Slide dos riscos de skills (30 min, slide 33) | Traz a precisão de 86,7% da ferramenta que achou os 26,1%; o artigo traz só o 26,1%. | baixo | 3.5 |
| 6 | Artigo: `25-anexos-pedidos:7` × `24-anexos-base:148` × `gerado/20a:2` | 35 × 36 fichas escritas na fase final. A soma 35 + 82 = 117 só fecha com 35. | médio: duas contas no mesmo texto | 4.1 |
| 7 | Artigo: `25-anexos-pedidos:8` | "Copiada para 116 fichas" e o artigo tem 117 fichas, sem dizer por quê. | baixo: bate, mas sem explicação | 4.2 |
| 8 | Artigo: `10-arquitetura:58` × `25-anexos-pedidos:143` | 56 arquivos `.py` e 40 entradas no inventário; 22 `.py` ficam fora, entre eles os 4 do graphify. | médio | 4.3 |
| 9 | Repositório | `perfil-das-referencias.md` e `_rotinas/perfil_referencias.py` apontavam para a v2 (93, 68, 25). A tabela do v3 foi gerada por uma cópia da rotina que não estava no repositório. | médio: reprodutibilidade (resolvido em 10/12, seção 6.1) | 4.4 |
| 10 | Artigo e decks | A data da capa (10/12) e a dos decks (9/12) são de documentos diferentes e não se contradizem. | nenhum: só registro | 3.3 |

O que foi conferido e bate está na seção 5.

## 2. Como conferi `[V]`

1. Texto dos dois decks extraído dos HTML (`fonte/slides.html`, `fonte/anim-*.html`) e texto do PDF do v3 (`build/main.pdf`, 134 páginas), lidos em arquivos de trabalho fora do repositório.
2. Para cada número dos decks, procurei o mesmo número no artigo, com o contexto, e, onde havia fonte no repositório, refiz a conta: `anotacoes.json`, `recursos.json`, `refs.bib`, fichas de leitura, `_rotinas/`, `.agents/skills/`.
3. Somas e partições do artigo refeitas à mão (seção 5).
4. Os nomes de tabela, figura e seção que o rodapé de cada slide cita ("Fonte: tabela ...") conferidos no artigo v3. Todos existem, menos "demais tipos" (slide 20), que o rodapé declara ser conta do grupo.
5. Limite: não reabri o PDF para ver a aparência, só o texto. O que não verifiquei: as figuras do corpus (slides 16 a 26) conferem com as contagens do texto do artigo, mas não refiz cada barra a partir dos dados.

## 3. Apresentações × artigo

### 3.1 Perfil das referências está na versão antiga (alto) `[V]`

- **Deck de 30 min, slide 12a** (`fonte/slides.html:355-369`): legenda "Citadas no artigo (93)"; barras citadas 43, 9, 5, 21, 15; rodapé "as 93 obras citadas incluem 25 que estão fora da base".
- **Artigo v3** (`sections/08c-tab-perfil.tex:80-93`): Citadas (116) com 46 periódicos, 14 conferências, 7 capítulos, livros ou teses, 28 pré-publicações, 21 outros; 72 na base e 44 fora, e as 44 são 16 páginas, ferramentas e especificações, 9 artigos de método e 19 de contexto (`08-mapeamento`).
- O bloco "Base (144)" do slide (47, 32, 7, 52, 6) continua certo.
- **Por que mudou:** o texto da v2 dizia 93 citadas (contagem defasada: o `refs.bib` da v2 já tinha 111 entradas), e a segunda rodada acrescentou 5 entradas `@misc` (Python, TypeScript, Docusaurus, graphify e RTK), chegando a 116. O deck foi montado com o texto da v2.
- **Deck de 10 min:** não tem o slide; só cita a rotina `perfil_referencias.py`.
- **Sugestão:** trocar a legenda, os cinco valores e a largura das barras (11 px por unidade: 506, 154, 77, 308, 231) e o rodapé para "as 116 citadas incluem 44 que estão fora da base". A frase do slide ("Mais de um terço da base são pré-publicações (52 de 144); só 25 têm ficha") não muda.

### 3.2 A skill de anotação: o deck conta mais do que o registro (alto) `[V]`

Texto do slide, igual nos dois decks (`fonte/anim-sa.html:25-26`; 30 min slide 12; 10 min slide 9):

- Passo 2: "Haiku em 112 estudos: **recebe a skill, a ficha e o texto extraído**; Sonnet anotou 34, e um agente, 1".
- Passo 3: "**5–10** palavras-chave por estudo, **mais a contribuição para a pesquisa**, gravadas em anotacoes.json".

O que os registros dizem:

| Item | Slide | Registro |
|---|---|---|
| Entrada do Haiku | a skill, a ficha e o texto extraído | "extração por subpergunta, títulos de seção e começo de cada texto" (`recursos.json`, momento de 2026-12-08, palavras-chave: as declaradas extraídas por programa e as inferidas por subagentes Haiku para os 112 estudos que não as tinham) |
| Saída do Haiku | palavras-chave e contribuição | "palavras-chave ...; sem contribuição nem rótulos" |
| Revisão | (o passo 5 diz "0 de 147 relidas" e "o grupo leu por alto") | "um programa conferiu que cada termo aparece no texto; nenhuma pessoa leu"; 6 de 881 termos descartados |
| Quantidade por estudo | 5 a 10 | é a regra da skill (`SKILL.md`, passo 5); nos dados, 5 a 9 nos 112 do Haiku (875 palavras no total) e 6 a 9 nos 35 com contribuição (271 no total). Dentro da regra: sem divergência. |
| Contribuição | para os 147, implícito | só os 35 de Sonnet (34) e do agente (1) têm `contribuicao` |

O artigo v3 já diz o certo e não precisa mudar: a tabela de etapas traz "palavras-chave inferidas (112 dos 147); 35 com contribuição", e `gerado/22f-zotero-notas:6` diz que a skill de anotação "rodou, na fase final da redação, para 35 estudos". O artigo também diz que os 112 passaram por conferência de programa e os outros 35 não `[V]`.

Duas leituras do slide e uma sugestão:

- A leitura generosa (a skill é o conjunto de regras que o lote usa) não se sustenta pelo registro: o pedido do Haiku era de palavras-chave, sem a parte da contribuição da skill. `[I]`
- A leitura estrita muda o título: "Uma skill em ação: anotar-estudo" vale inteiro só para os 35 estudos; para os 112, o que rodou foi um pedido em lote, com a conferência de termos da mesma skill.
- **Sugestão** para o passo 2: "Haiku em 112 estudos: recebe a extração e o começo do texto e propõe palavras-chave; Sonnet anotou 34, e um agente, 1, com a skill inteira". Para o passo 3: "5–10 palavras-chave por estudo; a contribuição para a pesquisa só nos 35 do Sonnet e do agente". O passo 4 ("112 de 147 conferidas") e o passo 5 ("0 de 147 relidas") estão certos.

### 3.3 Datas (médio) `[V]`

O artigo v3 usa "entre novembro e dezembro de 2026" no corpo e deixa datas exatas só em tabelas de registro. Nos decks:

| Onde | Texto | Situação |
|---|---|---|
| Capa dos dois decks | "9 de dezembro de 2026" | Dia do seminário. Certo para o deck. O artigo traz 10 de dezembro por decisão do autor: são dois documentos, sem contradição. |
| 30 min, slide 5 (`slides.html:105`) | "Coletas de 1º e 2 de dezembro de 2026" | Correto: bate com `gerado/22b-buscas.tex` (01/12 e 02/12). O artigo só mantém essas datas na tabela de registro. Opcional: "Coletas feitas no começo de dezembro". |
| 30 min, slide 18 (`slides.html:239`) | "corpus de 2 de dezembro de 2026" | Correto no fato; mesma observação. |
| Slides 12 (30 min) e 9 (10 min), rodapé | "anotacoes.json do repositório (09/12/2026)" | **Ajustar.** As anotações são de 2026-12-08 (`anotado_em`); 09/12 é o dia da leitura do arquivo. Sugestão: "anotacoes.json do repositório, no fechamento do material". O comentário de `anim-sa.html:3` ("Posição em 09/12/2026") é interno e pode ficar. |

### 3.4 Revisão superficial (baixo) `[V]`

- **Slide 15 (30 min):** "Por alto: sem conferência na fonte, sem registro item a item e sem revisão independente."
- **Artigo v3** (`09-metodologia`, definições): "leitura por alto do que a IA produziu, sem conferência na fonte no momento da leitura; o produzido pode ser reconferido depois contra a fonte, e este artigo diz onde isso ocorreu".
- Os dois não se contradizem; o slide omite a ressalva. Sugestão: acrescentar "no momento da leitura; a reconferência, quando houve, foi por programa ou subagente" ao rodapé ou à nota do slide. A coluna "Conferência por máquina" do slide já mostra isso.

### 3.5 Riscos de skills: o 86,7% só está no deck (baixo) `[V]`

- **Slide 33 (30 min)** (`fonte/slides.html:477`): "de 31.132 skills, achados de uma ferramenta automática (SkillScan, precisão de 86,7%)".
- **Artigo:** "de 31.132 skills analisadas, 26,1% tinham ao menos um padrão de vulnerabilidade" e "pelo menos um padrão potencialmente perigoso" `[59, p. 9]`, sem a precisão.
- A ficha confirma o 86,7% (precisão do SkillScan contra o rótulo humano, com revocação de 82,5%; ficha de Liu, 2026, linha 70). A ressalva do deck é a mais honesta. Sugestão: acrescentar ao artigo uma oração com a precisão, para que o 26,1% não pareça medida direta. Não há erro de número.

### 3.6 Outros números dos decks conferidos contra o artigo

Todos batem, sem ação. Resumo: 16.773 registros e 8.729 obras; contagens por base; 4.334 de fonte única; 85,7% de 2023 em diante (7.479 de 8.729); 2.235 obras com palavras-chave de autor (26%); 64 estudos com palavras-chave declaradas; 1.233, 115, 84 e 12 termos latentes; 143 extrações, 117 fichas, 68 na síntese (27 até 2022 e 41 de 2023 em diante); 1.921 itens; 652 vereditos de imagem; 151 pares de frase e obra; 30 termos de glossário; teste prévio com 4 textos e 29 de 39; 21 skills no repositório (14 usadas e 7 não usadas); 49 linhas e 328 caracteres de descrição da skill `anotar-estudo` (conferidos no arquivo); lacunas 19, 54, 36 e 34 de 143; resultados dos estudos (54,2% e 72,55%; 3 e 98 acertos; 35 a 78%; 3, 4 e 18 de 20; 55% e 18% de citações fabricadas; 109 ligações e 10 conferidas, de Lämmel, 2026); 1.978 obras em repositórios e 374 e 69 do tipo "artigo". As perguntas (central, do processo e as seis subperguntas) estão iguais nos slides 3 e 4 e no artigo, assim como o título do artigo e o do deck.

## 4. Dentro do artigo

### 4.1 35 × 36 fichas da fase final (médio) `[V]`

- `sections/25-anexos-pedidos.tex:7`: "35 fichas escritas na fase final da redação" e "das outras 82, em sua maioria herdadas da pesquisa de origem, não há registro do pedido usado". 35 + 82 = **117**, o total de fichas.
- `sections/24-anexos-base.tex:148`: "as 36 fichas da fase final".
- `sections/gerado/20a-declaracao-ia.tex:2`: "agentes também redigiram 36 fichas".
- `sections/gerado/22f-zotero-notas.tex:6`: 35 estudos anotados `[V]`, que é outra contagem (anotações) e está certa.
- A [primeira revisão](revisao-de-clareza-e-graficos-v2.md) (seção 3) já tinha visto que 36 fichas foram redigidas e 35 foram anotadas, e a segunda rodada (seção 12.6) deixou a diferença **sem explicação**. O número de fichas do repositório (117) está certo `[V]`; não achei no repositório qual é a 36ª ficha.
- **Decisão do autor:** qual vale. Se 36, trocar "das outras 82" por "das outras 81" em `25-anexos-pedidos:7` (a soma continua 117). Se 35, trocar o 36 nos dois outros lugares. Se as duas valem (36 redigidas, 35 com pedido registrado), uma frase em `25-anexos-pedidos:7` explica.

### 4.2 116 × 117 fichas (baixo) `[V]`

- `25-anexos-pedidos:8`: a extração foi "copiada depois por rotina para 116 fichas". O artigo diz 117 fichas em todo o resto.
- O repositório confirma: 116 fichas têm a seção "Extração por subpergunta" e a 117ª, de uma ferramenta, não tem texto extraído (`_progresso/tarefas-sintese.md:126`). O número está certo, mas o leitor vê 116 e 117 sem ligação.
- **Sugestão:** "para 116 das 117 fichas (a de uma ferramenta, sem texto extraído, ficou de fora)".

### 4.3 56 arquivos `.py` e 40 entradas (médio) `[V]`

- `10-arquitetura:58`: "56 arquivos `.py`" em `_rotinas/` `[V]` (contei 56).
- `25-anexos-pedidos:143` e a Tabela 55: "40 entradas de rotinas do inventário". Contei 40 linhas: 34 arquivos `.py` da raiz, 2 `.sh` e 4 de `experimentos/`.
- Ficam fora do inventário 22 `.py` da raiz: `_comum`, `achar_pagina`, `atualizar_home`, `carimbar_atualizado`, os 11 `checar_*` e `gerar_bib` e `gerar_cabecalhos`, os 4 `graphify_*` e `indexar_termos`.
- O problema não é o número, é a lacuna de leitura: a segunda rodada deu ao graphify papel de ferramenta do harness e os arquivos dele não aparecem no inventário.
- **Sugestão:** uma frase antes da Tabela 55 dizendo que o inventário lista as rotinas por etapa, que as conferências `checar_*` rodam dentro de `coerencia.py` e que os `graphify_*` alimentam o grafo, com a ligação para a seção do grafo; ou mais quatro linhas para o graphify. Antes, conferir se `coerencia.py` de fato chama os `checar_*` `[NV]`.

### 4.4 Perfil das referências: repositório defasado (médio) `[V]`

- `05-pesquisa/perfil-das-referencias.md` (gerado em 09/12 às 01:14) diz 93 citadas e 68 na base. `_rotinas/perfil_referencias.py` lê o `refs.bib` da v2.
- A tabela do v3 foi gerada por uma cópia da rotina apontada para o v3 (cabeçalho de `sections/08c-tab-perfil.tex`). A cópia está fora do repositório, de modo que o v3 não reproduz o próprio número.
- Com o `.bib` da v2 a rotina dá 111 citadas e 72 na base, e não 93 e 68; o 93 do artigo antigo e dos decks **não é reproduzível** `[V]`. (A explicação pode estar na versão do `.bib` na hora; `[H]`.)
- **Resolvido em 10/12/2026 (E13):** a rotina ganhou `--artigo`, `--saida-md` e `--saida-tex`, com o padrão na v2; a página do repositório e a tabela do v3 foram regeradas por ela (seção 6.1).

### 4.5 Outros pontos de coerência entre seções `[V]`

| Ponto | Situação |
|---|---|
| 8.729 obras, 8.750 (espaço latente), 7.775 (Voyant), 7.646 (VOSviewer), 7.260 entraram | Cada conjunto é definido no texto e na tabela de conjuntos (Tabela 7 e a de corpora); 7.646 = 7.775 − 129 (outros idiomas). Sem divergência. |
| 144, 147, 143, 117, 116, 68 | 147 no índice; 144 com texto extraído ou ficha (143 com texto e 117 com ficha, mais três trabalhos de método só em PDF); 68 na síntese. Definidos na Tabela 7 e em `24-anexos-base:157`. |
| 64 e 68 designam dois conjuntos cada | Dito na Seção 8.1; as ocorrências conferem. |
| 182 termos × 150 termos × 768 termos | 182 é o vocabulário do site; 150 e 768 são do mapa do VOSviewer (150 mais frequentes; mapa completo). Sem relação. |
| 6.896 e 8.348 nós; 14.471 | Grafo de antes e de agora, mais o da pesquisa de origem; já explicado no texto (segunda rodada). |
| Resumo do artigo (`02-resumo`) | 16.773, 8.729, 68, "entre novembro e dezembro de 2026" e "só a identificação foi concluída": todos conferem com o corpo. |

## 5. O que bate: somas e partições refeitas `[V]`

| Conta | Resultado |
|---|---|
| Registros por base: 2.999 + 7.897 + 1.316 + 4.561 | 16.773 |
| Junção: 16.773 − 6.342 − 1.128 − 161 − 413 | 8.729 |
| Fonte única: 2.753 + 970 + 352 + 259 | 4.334 |
| Por período: 1.250 + 7.479; 7.479 ÷ 8.729 | 8.729; 85,7% |
| Vereditos de imagem: 110 + 149 + 128 + 265; imagens guardadas 110 + 149 + 128 | 652; 387 |
| Auditoria de frases: 126 + 24 + 1 | 151 |
| Abordagem: 19 + 54 + 36 + 34 | 143 |
| Síntese por período: 14 + 13 + 18 + 23; metade antiga 14 + 13; recente 18 + 23 | 68; 27 e 41 |
| Colunas da tabela de perfil (ano e veículo) para Base, Com ficha, Na síntese e Citadas | 144, 117, 68 e 116 em todas |
| Base de 2023 em diante: 48 + 54; citadas: 22 + 44 | 102 de 144; 66 de 116 (o texto diz os dois) |
| Skills: 14 usadas + 7 não usadas; pastas em `.agents/skills/` | 21; 21 |
| Inventário de rotinas: linhas da tabela | 40 |
| Skill `anotar-estudo`: linhas do arquivo; tamanho da descrição | 49; 328 caracteres |

## 6. Inventário das edições sugeridas

Situação em 10/12/2026: E1 a E8 e E11 a E14 foram aprovadas e aplicadas (seção 6.1); E9 e E10 ficam com o autor (6.2). A tabela abaixo é o inventário como foi apresentado para o OK, com as linhas de antes da edição. Os decks mudam em `fonte/` e pedem regerar os dois HTML com `montar.py`; as cópias do Google Slides pedem regerar os `.pptx` com `exportar_slides.py` e **substituir os arquivos no Drive**, o que só faço com a sua autorização (envia algo para fora da máquina).

| Nº | Arquivo e linha | Mudança | Origem |
|---|---|---|---|
| E1 | `apresentacao/seminario-v2/fonte/slides.html:361` | "Citadas no artigo (93)" → "(116)" | 3.1 |
| E2 | `fonte/slides.html:362-366` | Barras citadas: 43 → 46, 9 → 14, 5 → 7, 21 → 28, 15 → 21, com as larguras 506, 154, 77, 308 e 231 px | 3.1 |
| E3 | `fonte/slides.html:369` | "as 93 obras citadas incluem 25 que estão fora da base" → "as 116 citadas incluem 44 que estão fora da base" | 3.1 |
| E4 | `fonte/anim-sa.html:25` | Passo 2: entrada do Haiku "a extração e o começo do texto" e saída "palavras-chave" | 3.2 |
| E5 | `fonte/anim-sa.html:26` | Passo 3: manter "5–10 palavras-chave por estudo" (é a regra da skill) e trocar "mais a contribuição para a pesquisa" por "a contribuição só nos 35 do Sonnet e do agente" | 3.2 |
| E6 | `fonte/anim-sa.html:32` | Rodapé: "(09/12/2026)" → "no fechamento do material" | 3.3 |
| E7 | `fonte/slides.html:191` (slide 15, nota "Por alto") | Acrescentar "no momento da leitura" e "a reconferência, quando houve, foi por programa ou subagente" | 3.4 |
| E8 | `fonte/slides.html:105` e `:239` | Opcional: "Coletas de 1º e 2 de dezembro de 2026" → "no começo de dezembro", se quiser o mesmo estilo do artigo | 3.3 |
| E9 | `sections/25-anexos-pedidos.tex:7` | Resolver 35 × 36 (a escolha é do autor, seção 4.1) | 4.1 |
| E10 | `sections/24-anexos-base.tex:148` e `gerado/20a-declaracao-ia.tex:2` | Alinhar ao número escolhido em E9 | 4.1 |
| E11 | `sections/25-anexos-pedidos.tex:8` | "para 116 fichas" → "para 116 das 117 fichas (a de uma ferramenta, sem texto extraído, ficou de fora)" | 4.2 |
| E12 | `sections/25-anexos-pedidos.tex:143` (antes da Tabela 55) | Frase sobre os 22 `.py` fora do inventário, ou mais linhas para os `graphify_*` | 4.3 |
| E13 | `sections/08c-tab-perfil.tex` e `_rotinas/perfil_referencias.py` | Parametrizar a rotina e regenerar `05-pesquisa/perfil-das-referencias.md` para o v3 | 4.4 |
| E14 | artigo, frase dos 26,1% de 31.132 skills (`[59, p. 9]`, seção de riscos); linha a localizar ao aplicar | Acrescentar a precisão de 86,7% da ferramenta | 3.5 |

Decisões que só o autor toma: E9 (qual número de fichas vale); E13 (parametrizar a rotina da v2, que é versão já entregue, ou guardar uma cópia para o v3); (o reenvio dos dois decks ao Drive foi autorizado e feito em 10/12, seção 6.1); e, vindo da segunda rodada e ainda sem resposta, se o usuário e a senha do site continuam impressos no `20-declaracoes` e no `gerado/26g-reprodutibilidade` do v3.

### 6.1 Aplicado em 10/12/2026 `[V]`

| Nº | Resultado |
|---|---|
| E1, E2, E3 | Slide do perfil das referências (30 min) com "Citadas (116)", as barras 46, 14, 7, 28 e 21 e o rodapé "as 116 obras citadas incluem 44 que estão fora da base". Visto renderizado: nada cortado. |
| E4, E5 | Slide da skill: o Haiku "recebe a extração e o começo do texto, só para as palavras-chave"; Sonnet (34) e um agente (1) "seguem a skill inteira"; a contribuição "só nos 35 de Sonnet e do agente". Vale para os dois decks (é a mesma animação). Visto renderizado: o texto cabe nos cartões. |
| E6 | Rodapé: "anotacoes.json do repositório, no fechamento do material". O comentário interno de `anim-sa.html:3` ("Posição em 09/12/2026") ficou. |
| E7 | Slide 15: "Por alto: sem conferência na fonte no momento da leitura (a reconferência, quando houve, foi por programa ou subagente), sem registro item a item e sem revisão independente." Cabe em duas linhas. |
| E8 | Slide 5: "Coletas feitas no começo de dezembro de 2026". Slide 18: "corpus da coleta completa". |
| HTML e pptx | Os dois HTML refeitos com `montar.py` e os dois `.pptx` locais com `exportar_slides.py`. A conferência de layout do próprio deck (`#check`) dá os mesmos 8 avisos do deck anterior no de 30 min (slides 16, 17, 22, 28 e 34, de caixas `.big`) e 1 no de 10 min (slide 13): nenhum é dos slides editados e nenhum é novo. |
| E11 | `25-anexos-pedidos.tex:8`: "para 116 das 117 fichas (a ficha de uma ferramenta, sem texto extraído, ficou de fora)". |
| E12 | `25-anexos-pedidos.tex:143`: frase dizendo que o inventário deixa de fora 22 arquivos `.py` de apoio (11 `checar_*`, que rodam por `coerencia.py`, conferido em `coerencia.py:29-39`; 4 `graphify_*`, que montam as camadas do grafo; e 7 de uso comum). Nenhuma linha nova na tabela. |
| E14 | `07-fundamentacao.tex:68`: o 26,1% passou a dizer que o padrão foi apontado por uma ferramenta automática de precisão 86,7% contra o rótulo de pessoas em 200 skills, com página 7 do estudo (conferida na ficha e no texto extraído). |
| E13 | `_rotinas/perfil_referencias.py` aceita `--artigo` (padrão `artigo-outlook-v2`), `--saida-md` e `--saida-tex` (padrão: o arquivo `*tab-perfil.tex` do artigo escolhido) e reconhece as tabelas geradas por sufixo, como em `08c-tab-perfil`. A legenda da segunda tabela agora sai da rotina com o mês da consulta e a contagem das obras achadas. A v2 não foi tocada: a rotina foi rodada para ela só com saídas em pasta temporária e deu 111 citadas e 72 na base. Para o v3 ela deu 144, 117, 68 e 116 (72 na base), 94 com identificador e 73 achadas; a segunda execução reproduziu a primeira, byte a byte. `08c-tab-perfil.tex` do v3 agora é a saída da rotina, sem ajuste à mão; `05-pesquisa/perfil-das-referencias.md` foi regerado para o v3. |
| Efeito colateral | A lista das dez obras mais mencionadas mudou: com a citação nova de E14, o estudo de segurança de skills passou a 5 menções e entrou no lugar do posicionamento conjunto sobre IA em síntese de evidências (4 menções). É a rotina contando; não há texto que cite a lista pelo nome. |
| Compilação | `latexmk` do zero: 133 páginas (eram 134), 37 avisos de caixa cheia (os mesmos), nenhuma referência indefinida. Trechos E11, E12 e E14 vistos no texto do PDF. |
| Rotinas | `perfil_referencias.py` gera de novo a página e a tabela do v3 sem `--consultar`; não consultei o OpenAlex. |
| Drive | Autorizado pelo autor em 10/12/2026. O conector só cria arquivos e muda metadados, não substitui o conteúdo de um arquivo; por isso os dois `.pptx` regerados foram enviados como Slides novos na mesma pasta do grupo e os dois anteriores foram para a lixeira do Drive (30 dias para restaurar). Os endereços mudaram e já estão trocados em `enderecos-do-grupo.md` e em `20-declaracoes.tex` do v3 (que depois passou a citar só a pasta: 6.6); nenhum endereço antigo sobrou no repositório. Lido no Drive, depois do envio: título e pasta iguais, leitura por link e os mesmos editores da pasta, 40 e 19 slides nos `.pptx`, e o texto novo presente nos dois (perfil de 116 obras citadas, 44 fora da base, passo do Haiku, "começo de dezembro de 2026", nota "Por alto" com a reconferência) `[V]`. As animações dos Slides novos não foram tocadas `[NV]`. Os identificadores novos não têm separador e estouravam a margem em 31 e 60 pt; `main.tex` ganhou, depois do `\hypersetup`, uma regra que deixa o `\url` quebrar a linha entre letras e dígitos. Compilação depois disso: 133 páginas, 37 avisos de caixa cheia (os mesmos de antes) e nenhuma referência indefinida. |

### 6.2 O que continua com o autor

- **E9 e E10 (35 × 36 fichas):** não apliquei. Falta dizer qual número vale.
- **Drive:** resolvido em 10/12/2026 (seção 6.6): os dois Slides foram trocados, e o artigo passou a citar só a pasta do grupo.
- **Credenciais do site:** resolvido em 10/12/2026 (seção 6.5): saíram de `20-declaracoes` e de `gerado/26g-reprodutibilidade` do v3. Continuam impressas na v2 e no PDF já entregue, que não mexi.
- **Rotinas da v2:** as outras rotinas que gravam tabelas do artigo (`gerar_anexo_ferramentas.py`, `expressoes_periodo.py`, `gerar_glossario.py`, `termos_latentes.py`) continuam apontadas para a v2, como diz a seção 12.6 do relatório de clareza; só a do perfil foi parametrizada.

### 6.3 Releitura de uma afirmação: "A ontologia garante?" e a tese de Medeiros (slide 36), em 10/12/2026

A pedido do autor, a afirmação do cartão foi relida no texto extraído da tese (páginas do PDF) `[V]`.

- **Relação com garantia semântica:** é direta. A propriedade avaliada é a "validade semântica" (se a representação preserva a interpretação pretendida da fonte), uma das três lentes da avaliação, ao lado da ancoragem ontológica e da explicitude formal (pp. 101 e 114). A tese afirma que a validade semântica não é garantida por restringir a geração a uma ontologia de referência (p. 114) e repete a ideia em outros pontos (pp. 92 e 222).
- **O que sustenta:** a cláusula de sigilo foi comparada em quatro contratos (Tabela 6.16, pp. 111–112). Em três, "manter a confidencialidade" foi classificada como dever de agir; no OCS 195/2022, "manter sigilo" como dever de omitir. A tese chama o caso primeiro de "possível" inconsistência (p. 112) e depois de descompasso entre o sentido da fonte e a relação escolhida (p. 114). Razão dada: a ontologia define as estruturas disponíveis, mas escolher a certa depende de interpretar o texto (p. 114). O erro atinge a validade semântica sem invalidar as outras duas lentes (p. 115).
- **Limites da evidência:** um caso em quatro contratos, uma família de cláusulas, inspeção por um especialista (p. 101), sem taxa de erro. No trecho lido, a tese não diz qual leitura de "sigilo" está certa nem se houve segundo avaliador `[NV]`. A tese diz ainda que a maioria das cláusulas equivalentes convergiu (p. 114).
- **Não é divergência estrita:** Sequeda e Allemang dizem que a ontologia eleva o acerto (72,55% com reparos, ou seja, ainda erra), medido em respostas de um teste de seguros; Medeiros observa a escolha da relação num caso. As duas coisas cabem juntas `[I]`. A pergunta "garante?" é do grupo, como o rodapé do slide já dizia.

Edições aplicadas (o autor aprovou): `fonte/slides.html` (cartão do slide 36 e rodapé: "Ela só oferece as relações; escolher a certa exige interpretar o texto. Em 1 de 4 contratos, o sigilo virou dever de omitir, e nos outros, de agir", com "pp. 111–112 e 114" e o aviso de que é um caso só, julgado por inspeção, sem taxa de erro); `sections/13-sintese.tex:75` do v3 (a frase passou a descrever o caso e a dizer que os resultados não se contradizem); `05-pesquisa/sintese-preliminar.md:201`. Uma primeira redação do cartão ficou grande demais (passava do limite do slide em 36 px) e foi encurtada; a conferência de layout voltou aos 8 avisos de antes, nenhum no slide 36. Deck de 30 min e `seminario-30min.pptx` refeitos; o deck de 10 min não tem o cartão. Artigo v3 compilado: 133 páginas, 37 avisos de caixa cheia, nenhuma referência indefinida. O artigo v2, já entregue, mantém a frase antiga.

**Drive (segunda troca do dia, autorizada pelo autor):** só o deck de 30 min foi enviado de novo, como Slides novo na mesma pasta do grupo; o anterior foi para a lixeira do Drive (30 dias para restaurar) e o endereço foi trocado em `enderecos-do-grupo.md` e em `20-declaracoes.tex` do v3. Lidos no Drive depois do envio: título e pasta iguais, leitura por link e os mesmos editores da pasta, 40 slides, e a frase nova do rodapé do slide 36 achada pela busca de texto do Drive `[V]`; o deck de 10 min não mudou e continua no mesmo endereço; as animações dos Slides novos não foram tocadas `[NV]`. O artigo v3 foi recompilado com o endereço novo: 133 páginas, 37 avisos de caixa cheia, nenhuma referência indefinida, e o link aparece no PDF.

### 6.4 Slide de disponibilidade com print do site e códigos QR, em 10/12/2026

A pedido do autor, o slide "Disponibilidade" ganhou links e códigos QR, e um print do site junto ao endereço do site. Antes, ele existia só no deck de 30 min (`data-m10="0"`); passou a entrar também no de 10 min (`data-m10="1"`), que fecha agora com ele e tem **20 slides**. O de 30 min continua com 40.

- **Print:** o grafo de termos do site aberto em "ontologia", a mesma captura do anexo do site do artigo v3 (`figuras/site-grafo-ontologia.png`), copiada para `fonte/img/` e reduzida a 1120 px de largura; a legenda diz o que cada forma é (círculos, hexágonos e losangos), como no anexo.
- **Links e códigos QR:** site, repositório e pasta do grupo no Google Drive (a pasta saiu depois: ver 6.5), os mesmos endereços já publicados na seção Disponibilidade do artigo; no HTML os endereços são clicáveis. O site continua pedindo acesso: o cartão do site diz "documentação para leitura, com usuário e senha" (antes mandava ver a seção do artigo, que já não traz as credenciais), sem repetir usuário e senha. Os dois decks do Google Slides não ganharam código QR próprio; quem os procura chega pela pasta do grupo, que o artigo publica.
- **Como foi feito:** `gerar_qr.py` (novo, só biblioteca padrão, versões 1 a 6, correção M) desenha o QR em SVG pela macro `{{qr:endereço|rótulo}}` do `montar.py`; a macro `{{foto:nome|descrição}}` embute a imagem. O extrator e o exportador passaram a levar fotos além do brasão: no `.pptx` o print é imagem e cada QR é um só traçado editável.
- **O que conferi `[V]`:** os três códigos foram lidos pelo leitor de QR do macOS (CoreImage) em duas condições: na renderização de cada deck, a 1280 por 720, e na geometria do `.pptx` redesenhada em imagem. O codificador foi testado com endereços de todos os tamanhos de 1 a 6 (de 11 a 106 caracteres, com acento). A conferência de layout do deck não trouxe advertência nova: ficam as 8 do deck de 30 min e a única do de 10 min, que já existiam.
- **O que não conferi `[NV]`:** como o Google Slides desenha o `.pptx` (imagem e traçado dos QR); isso só se vê depois de enviar. Nada foi enviado ao Drive nessa etapa (o envio veio depois: 6.6). O tamanho do QR na sala (cerca de 3 pixels por módulo no palco de 1280) não foi testado com projetor.

### 6.5 Entrada pública do site, PDF no Drive e novo cartão do slide, em 10/12/2026

A pedido do autor: a página inicial do site passa a rodar o seminário de 30 minutos embutido; o cabeçalho ganha um acesso ao login e um link para baixar o PDF atual; o PDF do artigo v3 vai para a pasta do grupo no Drive; e, no slide "Disponibilidade", o cartão da pasta do grupo passa a ser o do PDF. Nada foi publicado: o site e os `.pptx` mudaram só nesta cópia, sem commit.

- **Site (`site/`):** sem sessão, só `GET` e `HEAD` em `/` e `/index.html` respondem 200, com uma página própria do `middleware.ts` (sem script e sem formulário; política de conteúdo `frame-src 'self'`) que embute `/apresentacao.html`, traz o botão **Entrar** (leva a `/__entrar`) e o link do PDF; `/apresentacao.html` também passa sem sessão. O resto continua em 401, inclusive `/assets/`, onde está o texto de cada documento (por isso a página pública não usa a home do Docusaurus). Com sessão, `/` é a home do Docusaurus, que embute o mesmo seminário acima do texto do `README.md`, e o cabeçalho ganha o item "PDF" (`PDF_DO_ARTIGO` em `docusaurus.config.ts`). O seminário é copiado de `seminario-v2.html` para `static/apresentacao.html` no `prebuild` (`scripts/copiar-indices.mts`, arquivo ignorado pelo Git). Arquivos: `middleware.ts`, `docusaurus.config.ts`, `scripts/copiar-indices.mts`, `scripts/testar-middleware.test.mts`, `scripts/verificar-publicacao.mts`, `.gitignore`, `README.md` (seção Autenticação), `src/components/ApresentacaoEmbutida/` (novo) e `src/theme/DocItem/Content/index.tsx`.
- **PDF no Drive:** o conector recusa arquivos acima de cerca de 7 MB e o `build/main.pdf` tem 8,6 MB; enviei uma cópia reduzida pelo Ghostscript (5,6 MB, 133 páginas, mesmos links e marcadores). Detalhes e o endereço estão em `enderecos-do-grupo.md`. O artigo v3 não leva o endereço do próprio PDF: o ID só existe depois do envio.
- **Slide:** o terceiro cartão virou "Artigo em PDF", com o código QR do endereço acima; o rodapé agora diz que os códigos abrem o site, o repositório e o PDF. Os dois HTML e os dois `.pptx` foram regerados (40 e 20 slides).
- **O que conferi `[V]`:** os 76 testes do site passam (29 do middleware: 4 novos e os que usavam `/` como endereço fechado foram ajustados); `npm run build` termina sem erro de tipo e sem problema nos 144 markdown; com o `npm run serve` local e credenciais de teste criadas só para isso (apagadas depois), o `npm run verificar-publicacao` deu 17 de 18, e a que falha é a do endereço do build (o build aponta para `localhost:3000` e o servidor local ficou em outra porta), o que é o esperado; no navegador vi a página pública com o seminário rodando no quadro, a tela de login e a home do Docusaurus com sessão, com o seminário embutido e o item "PDF". O código QR novo foi lido pelo leitor do macOS (CoreImage), e o `.pptx` traz o cartão novo e nenhum da pasta nos dois decks.
- **Conserto fora do pedido:** a checagem do endereço canônico do `verificar-publicacao` já falhava, porque o minificador do build tira as aspas de `rel=canonical`; passou a aceitar com e sem aspas.
- **O que não conferi `[NV]`:** o site na Vercel (a entrada pública só vale depois de publicar a partir do Git); o PDF aberto pelo link do Drive num navegador (li título, pasta, tamanho e permissão pelo conector); as 132 páginas do PDF reduzido além do texto e de uma página; a página pública em celular e em Safari; os Slides do Drive, que foram trocados depois (6.6).
- **Credenciais fora do PDF, a pedido do autor:** a primeira cópia que enviei ao Drive imprimia o usuário e a senha do site (seção Disponibilidade e anexo de reprodutibilidade do v3), e o link dela já estava na página pública, no cabeçalho e no slide. Tirei as duas passagens do v3 (`sections/20-declaracoes.tex`, que passa a dizer que o acesso é por usuário e senha e que eles não constam do texto, e `sections/gerado/26g-reprodutibilidade.tex`, cujo cabeçalho agora diz que foi reescrito à mão e que a próxima geração apaga a mudança), recompilei (133 páginas, 37 caixas cheias, 0 referências indefinidas, como antes), reduzi de novo, conferi o texto extraído (nenhuma credencial) e enviei a cópia nova; a antiga foi para a lixeira do Drive e o endereço foi trocado no `middleware.ts`, no `docusaurus.config.ts`, no slide e no registro de endereços `[V]`. Ainda aberto: o endereço antigo continua abrindo para quem o tiver até a lixeira do Drive ser esvaziada (30 dias, ou antes, se você esvaziar); a v2 e o PDF entregue continuam com as credenciais e não foram tocados; e como o PDF novo não traz o acesso, quem avaliar precisa receber o usuário e a senha por outro canal `[NV]`. Esse endereço do PDF mudou de novo depois (6.6), e nessa etapa houve um erro meu, que deixou no Drive, por cerca de dois minutos, um PDF com as credenciais.

### 6.6 Troca dos Slides no Drive, ciclo de endereços e um erro com as credenciais, em 10/12/2026

A pedido do autor ("Sim, trocar"), os dois `.pptx` regerados substituíram os Slides do Drive. Nada foi commitado.

- **Ciclo de endereços:** o PDF do artigo citava os dois Slides pelo endereço, e o código QR do slide de Disponibilidade cita o PDF. O conector só cria arquivos, e o ID só existe depois do envio; não achei na lista de ferramentas do conector nenhuma que reserve o ID antes `[V]`. Por isso não há ponto fixo: trocar um muda o ID do outro, indefinidamente. O PDF também dizia "19 slides" para a versão curta, que agora tem 20. Com o aval do autor ("Sim, só a pasta"), o artigo passou a citar só a pasta do grupo (`20-declaracoes.tex`: as duas apresentações pelo título, sem contagem de slides). O custo é um clique a mais para o leitor chegar a cada Slide.
- **Sequência:** PDF recompilado, reduzido e enviado; endereço trocado em `middleware.ts`, `docusaurus.config.ts`, no slide e em `enderecos-do-grupo.md`; os dois HTML e os dois `.pptx` regerados (40 e 20 slides); Slides novos enviados; para a lixeira do Drive foram o PDF anterior, os dois Slides antigos, os dois intermediários (que citavam um PDF já substituído) e o PDF enviado por engano (abaixo). Os endereços novos estão em `enderecos-do-grupo.md`; nenhum endereço antigo sobrou no repositório `[V]`.
- **Erro meu, com as credenciais:** ao enviar o PDF seguinte, conferi só a contagem da palavra "senha" (uma ocorrência antes e uma depois), e a contagem igual me enganou. A frase do anexo de reprodutibilidade (`sections/gerado/26g-reprodutibilidade.tex`) tinha voltado ao texto com o usuário e a senha, mantendo só o comentário do topo; o arquivo foi regravado às 01:06:53, antes do seu commit das 01:17, e não sei o que o regravou `[NV]`. O PDF foi para o Drive assim, ficou por cerca de dois minutos (leitura por link, sem ligação em página, slide ou registro) e, quando li o contexto da palavra, pus esse arquivo na lixeira. Refiz a troca da frase, recompilei e passei a conferir pelos padrões "usuário:" e "senha:" e pelo contexto de cada ocorrência. O PDF enviado depois não tem os padrões `[V]`.
- **O que conferi `[V]`:** PDF final com 133 páginas, 721 anotações de link (quatro a menos, as dos dois endereços de Slides que saíram), 1 índice de marcadores, 4 palavras de diferença para o compilado (hifenização), nenhum padrão de credencial e nenhum endereço de Slides no texto; as duas passagens do v3 dizem que o acesso é por usuário e senha, que não constam do texto. A compilação do v3: 133 páginas, 37 caixas cheias e nenhuma referência indefinida. No Drive, título, pasta e leitura por link dos três arquivos novos, e o tamanho do PDF igual ao enviado. O código QR do PDF foi decodificado a partir da imagem gerada.
- **O que não conferi `[NV]`:** o PDF lido de volta do Drive; as animações dos Slides novos; o texto das duas cópias finais dos Slides (li o do deck de 10 min numa cópia intermediária, que difere das finais só pelo código QR, e a busca de texto do Drive ainda não tinha indexado as finais).
- **Com o autor:** esvaziar a lixeira do Drive fecha de vez os endereços antigos, inclusive o do PDF que trazia as credenciais (até lá, ficam 30 dias abertos a quem os tiver); o commit das 01:17 deixou `26g-reprodutibilidade.tex` com as credenciais na frase, e a correção está só na cópia local; o histórico do Git, que já as tinha antes, não foi reescrito.

### 6.7 PDF versionado e seletor na home (30 min, 10 min e o PDF), em 10/12/2026

A pedido do autor ("por convenção e versionamento, pode ser melhor manter o link para este pdf versionado", e depois "inclua também na home um switch ... a versão de 10 minutos e o próprio pdf como viewer"). Nada foi publicado nem commitado nesta etapa.

- **Convenção de versões:** o PDF publicado é um arquivo com versão e data no nome (`Artigo INF2790: Technology Outlook (v3, 2026-12-10).pdf`); o endereço dele não se troca nem se apaga, e uma versão nova ganha arquivo e endereço novos, por commit do autor. O arquivo foi renomeado no Drive sem mudar o ID `[V]`. A regra está no `site/README.md` e em `enderecos-do-grupo.md`; os dois comentários de `PDF_DO_ARTIGO` a repetem. O rótulo do cabeçalho do site é "PDF v3": com "PDF (v3)" o título do site perdia 8 px e ficava cortado em 1400 px no cabeçalho de produção (medido no navegador); "PDF v3" cabe `[V]`.
- **Página pública (`middleware.ts`):** seletor de três vistas feito só de CSS (botões de opção escondidos e rótulos; a página continua sem script e sem formulário): seminário de 30 min (abre assim), seminário de 10 min e o PDF no visualizador do Google Drive (`.../preview` do mesmo arquivo do cabeçalho). `/apresentacao-10min.html` passa sem sessão como o de 30 min, só em `GET` e `HEAD` e só no caminho exato; a política de conteúdo ganhou `frame-src 'self' https://drive.google.com`, e o único servidor de fora que ela cita é esse.
- **Home com login (`ApresentacaoEmbutida`):** o mesmo seletor em React; cada quadro só é montado ao ser escolhido pela primeira vez e depois fica montado, escondido, para não reiniciar. O endereço do PDF vem de `customFields.pdfDoArtigo`. `scripts/copiar-indices.mts` copia também `seminario-v2-10min.html` para `static/apresentacao-10min.html` (ignorado pelo Git, como o de 30 min).
- **O que conferi `[V]`:** 77 testes passam (um novo, do seletor e da prévia; o das apresentações passou a cobrir os dois endereços e os parecidos); `npm run build` sem erro de tipo e sem problema nos 144 markdown; com o `npm run serve` local e credenciais de teste criadas só para isso (apagadas depois), vi no navegador a página pública com os três botões, o de 10 minutos e o PDF carregando só quando escolhidos (na carga só `apresentacao.html` foi pedido) e o visualizador do Drive mostrando o PDF; no celular o seletor quebra em duas linhas; e vi a home do Docusaurus com sessão, com o seletor e o item do cabeçalho.
- **Depois do push (commit `e7c165c`, deploy no ar em cerca de 4 minutos) `[V]`:** no site publicado, sem login, `npm run verificar-publicacao` passa as 13 verificações que faz sem credencial, entre elas a entrada pública (200, `GET` e `HEAD`), `/apresentacao.html` e `/apresentacao-10min.html` (200) e os fechados (`/estudos`, índice, arquivo estático, `/assets/`, rota inexistente, cookie inventado e senha errada, todos 401). A política de conteúdo da entrada veio com `frame-src 'self' https://drive.google.com` e sem outro servidor de fora. `/apresentacao-30min.html` e `/apresentacao-10min.html/` dão 401, e a prévia do PDF no Drive responde 200. Os extensionless `/apresentacao` e `/apresentacao-10min` passam pelo middleware, mas dão 404 na Vercel, porque lá não há arquivo nesse caminho (o `/apresentacao` já era assim; só o `serve` local os redireciona de `.html`); não vaza nada.
- **O que não conferi `[NV]`:** a entrada publicada vista num navegador (só o HTML e os cabeçalhos); o login, o índice da busca e o endereço do build no site publicado, que pedem `DOCS_USUARIO` e `DOCS_SENHA`; o visualizador do Drive em outros navegadores e com bloqueio de cookies de terceiros. Antes do push, rodei o `npm run verificar-publicacao` contra o `npm run serve` local (porta 3101, credenciais de teste criadas só para isso e descartadas): 17 das 18 verificações passam, inclusive as novas do seminário de 10 minutos e da prévia do PDF, o login e a sessão. A 18ª, "o HTML publicado aponta para este endereço (DOCS_URL no build)", falha porque o build local aponta para `http://localhost:3000`; ela depende do endereço do build e não tem relação com esta mudança `[V]`.
- **Limite:** o visualizador é do Google Drive, então a página pública passa a carregar conteúdo do Google quando o PDF é escolhido (por isso o `frame-src`). Quem não quiser isso usa o link "Abrir o PDF no Drive" ou o botão do cabeçalho.

### 6.8 Entregas de 9 para 10 de dezembro, em 10/12/2026

A pedido do autor ("atualize as entregas de 9 para 10 de dezembro"), com o inventário aprovado antes das edições. Nada foi commitado nem enviado ao Drive nesta etapa.

- **Aplicado `[V]`:** a data da capa do slide 1 ("Grupo 4 · 10 de dezembro de 2026") na fonte dos slides, nos dois HTML regerados por `montar.py` e nos dois `.pptx` regerados por `exportar_slides.py` (40 e 20 slides; conferi dentro de cada `.pptx` que a data nova aparece uma vez e a antiga nenhuma); o prazo de `_progresso/plano-de-controle.md` e a "entrega é em 10/12" de `_progresso/tarefas-sintese.md` (o "aprovado em 08/12" fica); a janela "De 04 a 10/12" de `05-pesquisa/experimentos/README.md` e o "depois de 10/12" de `recursos-de-ia/skills.md`. O artigo v3 já dizia 10 de dezembro.
- **Desfeito `[V]`:** a troca em `formulario-research-kb-lab.md` e `.json` ("segunda em 09/12, data da entrega"). A rotina `gerar_formulario.py` gera a tabela de etapas da v2 (`etapas.tex`) a partir desse JSON, e a coerência passou a acusar `GERADO-DESATUALIZADO` (1 erro). Como a v2 é documento entregue e não se altera, o texto do rascunho voltou ao que era. Com a troca desfeita a coerência voltou a 0 erros e 127 avisos. Se o autor quiser a data nova no formulário, é preciso decidir antes o que fazer com a tabela da v2, ou mudar a regra da rotina para a v3.
- **Pendente, com o autor `[NV]`:** os dois Google Slides no Drive ainda mostram "9 de dezembro de 2026" na capa. Trocá-los é uma ação para fora da máquina e dá IDs novos, que só `enderecos-do-grupo.md` cita; falta a autorização e decidir se os anteriores vão para a lixeira ou ficam.
- **Não tocados:** a v1 e a v2 (inclusive o PDF entregue e a linha da v2 na tabela de versões de `publicacoes/README.md`), os registros de buscas, os candidatos e os registros de uso de IA, que guardam a data em que o trabalho aconteceu, e os comentários "Posição em 09/12/2026" dos arquivos `anim-*.html`.

## 7. Registros e limites

- **Uso de IA:** a conferência e a aplicação foram feitas pelo assistente (Claude Code), sem subagentes; a leitura dos textos e as contas foram de programa e de leitura do assistente, e nenhuma pessoa leu ainda este relatório nem as edições. O registro está em `recursos-de-ia/momentos.md` (momento de 2026-12-09).
- **O que não foi verificado:** a aparência dos slides que não foram editados e das figuras do artigo; as barras dos slides 16 a 26 contra os dados de origem; o conteúdo do Google Slides, que é uma cópia gerada dos mesmos HTML (se os HTML mudarem, as cópias ficam defasadas até serem regeradas).
- **Fora do pedido:** as credenciais do site aparecem impressas em dois arquivos do v3. Não as repito aqui.

## Veja também

- [Revisão de clareza e gráficos](revisao-de-clareza-e-graficos-v2.md), seção 12 (segunda rodada no v3) e seção 12.6 (avisos ao autor).
- [Perfil das referências](../perfil-das-referencias.md) (defasada, seção 4.4).
- [Recursos de IA: momentos](../recursos-de-ia/momentos.md).
