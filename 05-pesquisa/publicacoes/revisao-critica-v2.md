---
titulo: 'Revisão crítica da segunda versão do artigo'
trilha: PESQ
onda: 1
status: rascunho
atualizado: 2026-12-08
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Publication
title: "Revisão crítica da segunda versão do artigo"
description: "Revisão, pedida em 08/12/2026, da segunda versão do artigo da disciplina INF2790, do formulário Research KB Lab, das notas e das citações."
tags: ["Pesquisa", "Publicações"]
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: 8f53f91
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Revisão crítica da segunda versão do artigo

Revisão, pedida em 08/12/2026, da segunda versão do artigo da disciplina INF2790, do formulário Research KB Lab, das notas e das citações. Depois dela, o autor aceitou as recomendações, e elas foram aplicadas no mesmo dia, com exceções registradas em [Situação](#situação) `[V]`. As demais seções retratam o texto de antes das mudanças.

## Situação

| Decisão | O que foi feito |
|---|---|
| 1 a 4 e 8 | aplicadas |
| 5 | não confirmada: as ressalvas sobre as subperguntas e as ameaças à validade ficam |
| 6 | não aplicada, por decisão do autor: o conteúdo extraído dos PDFs fica na íntegra, com as figuras, mesmo o de obras que não podem ser redistribuídas |
| 7 | não aplicada, por decisão do autor: e-mails que vêm nas publicações não são mascarados |
| 9 | aplicada no `fontes.json` |

Correção a este relatório: `Gao-2023-alce-citations` não é de direitos reservados; pela política da ACL Anthology, lida em 08/12/2026, a licença é CC BY 4.0 `[V]`.

## Para decidir

Responda com os números, ou "tudo" para aceitar as recomendações.

| # | Decisão | Recomendação |
|--:|---|---|
| 1 | Corrigir os erros de conteúdo nas citações ([pacote A](#pacote-a-erros-de-conteúdo-nas-citações)) | sim, antes de entregar |
| 2 | Preencher as páginas e acertar a bibliografia ([pacotes B](#pacote-b-páginas-do-grafo-e-das-afirmações) e [C](#pacote-c-bibliografia)) | sim |
| 3 | Tirar erros visíveis e notas internas ([pacote D](#pacote-d-erros-visíveis-e-notas-internas)) e dizer o que o trabalho é e não é ([pacote E](#pacote-e-enquadramento-e-leitura-dos-resultados)) | sim |
| 4 | Trocar "sem revisão humana" por "revisão humana superficial (leitura por alto, sem conferência na fonte)" ([pacote F](#pacote-f-redação-sobre-a-revisão-humana)) | já decidido por você; aplico junto |
| 5 | O grupo passou os olhos nas subperguntas e na tabela de ameaças à validade? | diga "sim" só se for verdade; sem isso, as ressalvas ficam |
| 6 | Textos integrais de terceiros no repositório público ([ver](#textos-de-terceiros-no-repositório)) | antes de enviar o endereço, tirar os de direitos reservados declarados e conferir os demais depois |
| 7 | Mascarar trechos com forma de e-mail em 21 textos extraídos antigos | sim |
| 8 | Gravar no índice de estudos as palavras-chave e a contribuição propostas para as 35 fichas novas (todas passaram na conferência automática; entram como não revisadas) | sim |
| 9 | Fixar fora do git os quatro PDFs sem endereço de origem (Cormack, a tese de Medeiros, o documento interno e Almentero). A rotina de download os libera cada vez que roda; nesta rodada isso aconteceu, e desfiz antes de qualquer commit | sim, marcando no `fontes.json` |

## O que o trabalho é

É um relato de processo, um protocolo preliminar e a descrição do corpus da fase de identificação. Não é uma revisão, porque nenhuma obra foi triada, e ainda não é um Technology Outlook, porque não há comparação, projeção nem síntese `[I]`. O resumo diz isso bem; o objetivo e partes da síntese prometem mais. É provável que o avaliador pergunte três coisas: o que foi respondido, quem conferiu e se dá para repetir `[I]`.

## Pacote A: erros de conteúdo nas citações

Conferidos nas páginas dos PDFs `[V]`. Os caminhos são de `latex/artigo-outlook-v2/sections/`.

| # | Onde | O artigo diz | A fonte diz | Proposta |
|---|---|---|---|---|
| A1 | `fundamentacao.tex:54` (Liu e colegas, 2026) | com 34.198 *skills* para escolher, os resultados se aproximam da linha sem *skill*, e o refinamento recupera parte da perda | isso só vale quando as *skills* feitas para as tarefas saem do acervo (pp. 2 e 7). Com elas, os três modelos ficam acima da linha sem *skill*: 40,1, 33,5 e 26,7 contra 35,4, 21,8 e 20,5 (p. 8) | "o ganho diminui; retiradas do acervo as feitas para as tarefas, os resultados ficam perto da linha sem *skill* ou abaixo dela. O refinamento para a consulta ajuda em dois dos três modelos quando há *skills* relevantes, e quase nada quando faltam" |
| A2 | `fundamentacao.tex:23` (OpenScholar) | o GPT-4o fabricou entre 78% e 90% das citações, e a acurácia do sistema ficou no nível de especialistas | 78–90% é o resumo (p. 1); a tabela dá 78,7% em computação e 94,8% em biomedicina, sem recuperação; a paridade é dita da variante de 8 bilhões de parâmetros (p. 4) | usar os números da tabela, dizer "sem recuperação" e nomear a variante |
| A3 | `grafos.tex:5` (VOSviewer) | extrai expressões nominais, conta pares, posiciona e agrupa, com a referência de 2010 | o artigo de 2010 apresenta o mapa a partir de uma matriz de coocorrência; não fala em expressões nominais nem em tesauro | citar também van Eck e Waltman (2011), [arXiv:1109.2058](https://arxiv.org/abs/1109.2058), que descreve a extração de expressões nominais, a seleção por relevância e o agrupamento (pp. 1–2); contagem binária, tesauro, filtro de 60% e cor por ano ficam ditos como opções da versão usada |
| A4 | `fundamentacao.tex:17` | a PRISMA 2020 tem extensões, entre elas a PRISMA-ScR (para revisões de escopo) | a PRISMA-ScR é de 2018 e estende a PRISMA de 2009 (Page e colegas, p. 3) | separar a frase e dizer que é extensão da versão de 2009 |
| A5 | `fundamentacao.tex:39` e `metodologia.tex:63` | Sentence-BERT e HDBSCAN, usados no experimento | o experimento usou o modelo `BAAI/bge-small-en-v1.5` (`resultados.tex:146`) | nomear o modelo; acrescentar a referência do UMAP, usado e não citado ([arXiv:1802.03426](https://arxiv.org/abs/1802.03426)) |
| A6 | `gerado/afirmacoes.tex` (Khraisha) | a triagem pelo GPT-4 ficou entre nenhum e moderado | o resumo faz uma exceção: com instruções muito confiáveis, o texto completo chegou ao nível humano. O corpo do artigo já diz isso | acrescentar a exceção na tabela |
| A7 | `fundamentacao.tex:13` (Green) | conclui que as pessoas não conseguem supervisionar | argumenta que a evidência indica isso (pp. 1 e 7) | "argumenta que a evidência indica que..." |
| A8 | `fundamentacao.tex:54` (SkillsBench) | documentação extensa quase não ajudou; os resultados são razão para não instalar coleções de terceiros | o grupo "extensa" tem 5 tarefas (p. 28); o estudo não mede coleções de terceiros | dizer o tamanho do grupo; ligar a segunda razão ao estudo de segurança |
| A9 | `fundamentacao.tex:35`, `:9` | Rayyan com "avaliadores cegos entre si"; "síntese de dados" | a ocultação é opção (p. 9); o levantamento trata de geração de dados sintéticos | "com opção de ocultar as decisões dos demais"; "geração de dados sintéticos" |
| A10 | `fundamentacao.tex:52`, `:5`, `anexos-base.tex:129` | páginas da web: *skills* "versionadas"; agente de inicialização "separado"; PROV-O para "registrar de onde algo veio"; "esquema do fluxo" | *skills* guardadas no repositório; os dois agentes diferem só na instrução inicial; representar e trocar informação de proveniência; descrição das etapas de uma revisão (páginas lidas em 08/12) | usar a redação da fonte |
| A11 | `arquitetura.tex:5` | *harness* inclui "modelos", próximo de "tudo o que não é o modelo" | a lista contradiz a definição citada | tirar "modelos" |
| A12 | `fundamentacao.tex:54` (segurança das *skills*) | as com *scripts* eram "2,12 vezes mais propensas" a ter vulnerabilidade | 2,12 é razão de chances; as taxas são 40,6% e 24,2% (pp. 11–12), ou 1,7 vez. A redação "mais propensas" é dos próprios autores | "a proporção foi de 40,6% nas que incluíam *scripts*, contra 24,2% nas só de instruções (razão de chances de 2,12)" |

A1 e A12 são os que um avaliador atento mais cobraria, junto com A3 `[I]`.

Ressalvas opcionais: o PaperQA2 mediu tarefas com literatura de biologia; a SEGRESS já aproveita a PRISMA-ScR nos mapeamentos e não teve validação preliminar neles (p. 19).

## Pacote B: páginas do grafo e das afirmações

Muda no formulário (`.md`, `.json`, aplicativo) e as tabelas são geradas de novo.

**Grafo conceitual (página 33 do PDF).**

| Relação | Nota proposta |
|---|---|
| Green questiona Supervisão humana | "Examina 41 políticas para algoritmos de governo e argumenta que a evidência indica que as pessoas não cumprem a supervisão prescrita; a exigência então dá falsa sensação de segurança e dilui a responsabilidade. Propõe supervisão institucional (PDF pp. 1, 7 e 9)." `[V]` |
| LLM relaciona-se com grafo | Pan e colegas, PDF pp. 1 e 5–6 (pré-publicação lida) `[V]` |
| RAG estende LLM | Gao e colegas, PDF p. 1: a recuperação leva ao modelo conhecimento de bases externas `[V]` |
| GraphRAG estende RAG | Edge e colegas, PDF pp. 2–3 `[V]` |
| Proveniência apoia curadoria | PROV-O, Recomendação do W3C de 30/04/2013, resumo e seção 1; a ligação com curadoria é leitura nossa `[I]` |
| Riscos epistêmicos questionam LLM | Messeri e Crockett, só o resumo lido: trata de ferramentas de IA na pesquisa em geral `[D]` |
| Entidades apoiam grafo | Fellegi e Sunter, só o resumo lido: modelo matemático de ligação de registros `[D]` |
| Princípios FAIR apoiam curadoria | pp. 1–4; a relação é inferência nossa `[I]` |
| Ontologia relaciona-se com grafo | Hogan e colegas, arXiv v6, p. 57 `[V]` |

**Tabela de afirmações.** Walters e Wilder: pp. 1 e 4. Khraisha: p. 1 da pré-publicação. Green: pp. 1 e 7. Hogan: "criar, enriquecer, avaliar, refinar e publicar", arXiv v6. Gebru: arXiv v8, p. 4. "Sem ficha" vira "ficha pronta, sem revisão" `[V]`.

## Pacote C: bibliografia

| Entrada | Mudança |
|---|---|
| `vaneck2010vosviewer` | ano 2010, volume 84, pp. 523–538 |
| `flemyng2025position` | trocar para a versão lida: *Environmental Evidence* 14:20, doi 10.1186/s13750-025-00374-5 |
| `lopopolo2026harness`, `young2025harnesses`, `zhang2025skills` | "Lopopolo, Ryan"; "Young, Justin"; "Zhang, Barry and Lazuka, Keith and Murag, Mahesh" |
| entradas de páginas sem ano | acrescentar o ano da página |
| `gebru2021datasheets`, `hogan2021knowledge`, `pan2024roadmap`, `zha2025datacentric` | manter a publicada e anotar a pré-publicação lida, de onde vêm as páginas |
| `gao2023rag`, `edge2024graphrag`, `barbaste2026harness`, `li2026skillsbench`, `skarlinski2024paperqa2`, `liu2026wild`, `liu2026security`, `kinney2023s2` | anotar a versão lida (v5, v2, v1, v4, v2, v1, v1, v2) |
| `wilkinson2016fair`, `narayan2022wrangle`, `rethlefsen2021prismas`, `mcinnes2017hdbscan`, `fayyad1996kdd`, `tricco2018scr`, `ouzzani2016rayyan`, `tan2024annotation`, `higgins2008dcc`, `shumailov2024collapse`, `vandeschoot2021asreview`, `reimers2019sbert`, `kitchenham2022segress`, `li2024llmdata` | volume, número, páginas ou link que faltam |
| novas | van Eck e Waltman (2011); UMAP (McInnes, Healy e Melville, 2018) |

Os 41 identificadores (DOI e arXiv) conferem com o OpenAlex em título, autoria e ano, e nenhuma obra aparece como retratada `[V]`.

## Pacote D: erros visíveis e notas internas

| # | Onde | Problema `[V]` | Proposta |
|---|---|---|---|
| D1 | `gerado/etapas.tex:22,24` e `etapas-detalhe.tex:7,18` | texto repetido ("16.773 registros. Quatro bases, 16.773 registros.") | uma frase só, no formulário |
| D2 | `gerado/maturidade.tex:46` | "onze limitações e seis decisões"; são 13 e 8 | atualizar |
| D3 | `gerado/reflexoes.tex:20` | célula cortada ("Defeito declarado; não") | completar |
| D4 | formulário, "pergunta já respondida" | situação "Não verificado" com nota que começa por "Sim." | tirar o "Sim." |
| D5 | `metodologia.tex:78` | "o material do grupo cita os dois valores" | escolher 30 e apagar a nota |
| D6 | `metodologia.tex:71` | o protocolo lista só Scopus e OpenAlex | as quatro bases |
| D7 | `anexos-processo.tex:77` | diz que o agrupamento era depois da triagem; a metodologia o põe antes | acertar a linha da tabela |
| D8 | `anexos-processo.tex:116` | lista de pendências dos autores ("o que cada fórmula quer achar") | tirar do artigo |
| D9 | `futuro.tex:1` | descreve a tarefa da disciplina em vez da pesquisa | reescrever em duas frases |
| D10 | `declaracoes.tex:3` | CRediT "não atribuídos no formulário no fechamento" | marque os papéis no aplicativo; sem isso, "não atribuídos" |
| D11 | `perguntas.tex:15`, `ameacas.tex:1` | "redação proposta", "o grupo precisa revisá-la" | depende da decisão 5 |
| D12 | Figura da p. 68 | diz 20 *skills*; são 21 | legenda com a data da figura (o arquivo é o da primeira versão) |

## Pacote E: enquadramento e leitura dos resultados

| # | Achado | Proposta |
|---|---|---|
| E1 | "e não as etapas do ciclo" (`resultados.tex:148,152`, `sintese.tex:7`) nunca foi medido: o experimento comparou só com 4 dos 8 agrupamentos temáticos `[V]` | retirar, e dizer com o que se comparou |
| E2 | O objetivo promete mapear, comparar, projetar e sintetizar; a conclusão não volta a ele `[V]` | separar "objetivo da pesquisa" de "o que esta versão entrega" e fechar a conclusão com isso |
| E3 | A fórmula 2 e o ramo de riscos da fórmula 3 exigem termos da era dos LLMs, o que enviesa o "antes e depois"; o outro ramo da fórmula 3 e as fórmulas 1 e 4 não têm essa exigência `[V]` | declarar como limitação principal |
| E4 | Tabela 12: *provenance* vai de 17,5 a 9,3 e "volta a subir" só recupera parte; recuperação aumentada fica estável de 2025 a 2026 `[V]` | ajustar o texto e a síntese |
| E5 | O corte 2022/2023 não tem argumento nem citação, e a coluna 2020–2023 o atravessa `[V]` | declarar como escolha a testar |
| E6 | A pergunta sobre o processo não tem critério nem teste `[I]` | dizer "descrevemos os mecanismos; o efeito não foi medido" |
| E7 | Das 117 obras do índice de PDFs, 79 foram copiadas da pesquisa de origem `[V]` | dizer quantas são herdadas onde o artigo conta estudos |
| E8 | O apêndice "Auditoria humana" não relata auditoria desta pesquisa, e a tabela de afirmações não traz os sinais da síntese `[I]` | renomear para "Verificação humana: o que falta" |
| E9 | Contagens de estudos e fichas desatualizadas depois desta rodada `[V]` | atualizar para os números finais |

**Para depois da entrega** `[I]`: encurtar os apêndices (78 páginas, com repetição); citar ou retirar as 12 figuras e 12 tabelas que o texto nunca chama; dar fonte para "Technology Outlook" e um glossário; publicar comandos, consultas traduzidas e lista de identificadores para o corpus poder ser repetido; reescrever a Seção 7 em prosa; trocar a captura ilegível do Voyant.

## Pacote F: redação sobre a revisão humana

Vale para o artigo, o formulário, as fichas que já existiam, os vereditos de imagem, o tesauro e a lista de afirmações. As fichas escritas agora continuam como não revisadas, e as frases sobre **verificação** na fonte não mudam: revisão superficial não é verificação. Não marco revisão humana no índice de estudos; esse registro é seu.

Onde: no formulário, 14 trechos; no artigo, `anexos-base.tex:137`, `anexos-literatura.tex:231`, `anexos-processo.tex:38`, `grafos.tex:5,32`, `limitacoes.tex:8,10` e sete arquivos de `gerado/`; no relatório sobre o site, uma linha `[V]`.

## Textos de terceiros no repositório

O repositório é público e versiona o texto convertido das obras; o site o publica `[V]`. No índice dos PDFs, 44 das 117 obras têm licença aberta declarada, 70 não têm licença confirmada e 3 apareciam como de direitos reservados: `Cormack-2009-rrf` (ACM), a tese `Medeiros-2026` e `Gao-2023-alce-citations`, este último um engano (ver [Situação](#situação)). Pela leitura de uma ficha, `Fayyad-1996-kdd` (AAAI) também `[V]`. A segunda versão do artigo convida o leitor a esse endereço.

Decidido pelo autor em 08/12/2026: o conteúdo fica como está. As opções eram: (a) tirar os de direitos reservados do repositório e do site e conferir os demais depois, que era a recomendação; (b) tirar todos os sem licença confirmada; (c) deixar como está. Em qualquer caso, o que já foi enviado continua no histórico do git, e reescrever o histórico é decisão e ação sua. Não sou advogado `[I]`.

A pasta do Drive citada no artigo abre para quem tem o link e tem PDFs de editoras: vale movê-los antes de entregar `[V]`.

## Não obtido: baixe se quiser

Ponha o arquivo em `~/Downloads` e me avise; registro e converto pelas rotinas.

| Obra | Link | Por que falta |
|---|---|---|
| Khraisha e colegas, versão publicada (acesso aberto) | [10.1002/jrsm.1715](https://doi.org/10.1002/jrsm.1715) | o site recusa pedido automático; a cópia daqui é a pré-publicação |
| Holst e colegas, PRISMA-trAIce (acesso aberto) | [10.2196/80247](https://doi.org/10.2196/80247) | o site recusa pedido automático |
| Messeri e Crockett | [10.1038/s41586-024-07146-0](https://doi.org/10.1038/s41586-024-07146-0) | fechado |
| Parasuraman e Riley | [10.1518/001872097778543886](https://doi.org/10.1518/001872097778543886) | fechado |
| Fellegi e Sunter | [10.1080/01621459.1969.10501049](https://doi.org/10.1080/01621459.1969.10501049) | fechado |
| Suchikova e colegas, GAIDeT | [10.1080/08989621.2025.2544331](https://doi.org/10.1080/08989621.2025.2544331) | fechado |
| Cohen, kappa | [10.1177/001316446002000104](https://doi.org/10.1177/001316446002000104) | fechado |

## Fichas de leitura

35 fichas novas e 3 completadas, escritas por agentes auxiliares no modelo de dez seções, a partir do texto e do PDF de cada obra `[V]`. Nenhuma foi revisada por pessoa. Conferi de novo, na fonte, os trechos que sustentam as principais correções; o resto ficou com a conferência dos agentes e a conferência automática de números `[V]`.

## Fora do artigo, para saber

- `indice.json` e o texto extraído do segundo documento RAISE trazem o título do primeiro; o posicionamento de Flemyng está sem título no índice `[D]` (apontado pela leitura de uma ficha).
- Um documento antigo sobre curadoria, e a ficha dele, dão de Shumailov uma leitura de números que a ficha nova não sustenta `[D]`.
- Duas *skills* ligam o nome RAISE a um endereço que pode ser o do posicionamento conjunto `[NV]` (não aberto).

## Tabela das citações

Uma linha por trecho citado e chave. "Confere" só onde o trecho foi achado; "resumo" e "página da web" dizem o que foi lido.

| Onde | Chave | Situação | Páginas lidas |
|---|---|---|---|
| `anexos-base.tex:83` | `leapspace` | não conferido: a página recusou o acesso | n/a |
| `anexos-base.tex:83` | `openresearch` | a ferramenta existe (página da web) | n/a |
| `anexos-base.tex:83` | `gemininotebook` | a ferramenta existe (página da web) | n/a |
| `anexos-base.tex:129` | `peel3` | confere (página da web) | n/a |
| `anexos-base.tex:129` | `pkbbootstrap` | ressalva, A10 (página da web) | n/a |
| `anexos-base.tex:131` | `agentskills2025spec` | confere (página da web) | n/a |
| `anexos-base.tex:131` | `vandeschoot2021asreview` | confere | 3 |
| `anexos-base.tex:177` | `agentskills2025spec` | confere (página da web) | n/a |
| `anexos-base.tex:187` | `lopopolo2026harness` | ressalva, A10 (página da web) | n/a |
| `anexos-literatura.tex:4` | `priem2022openalex` | confere | 3 |
| `anexos-literatura.tex:4` | `kinney2023s2` | confere | 6 |
| `anexos-processo.tex:11` | `cohen1960kappa` | só o registro bibliográfico foi conferido | n/a |
| `anexos-processo.tex:13` | `li2026skillsbench` | confere em parte, A8 | 7, 8 |
| `anexos-processo.tex:13` | `liu2026wild` | confere | 1, 8 |
| `arquitetura.tex:5` | `barbaste2026harness` | confere | 3 |
| `declaracoes.tex:9` | `suchikova2025gaidet` | confere (só o resumo) | n/a |
| `declaracoes.tex:22` | `kinney2023s2` | confere | 1 |
| `discussao.tex:13` | `tricco2018scr` | confere | 9 |
| `discussao.tex:13` | `kitchenham2022segress` | confere (ressalva opcional) | 1, 13, 19 |
| `discussao.tex:13` | `rethlefsen2021prismas` | confere | 3 |
| `fundamentacao.tex:5` | `fayyad1996kdd` | confere | 3 |
| `fundamentacao.tex:5` | `higgins2008dcc` | confere | 1 |
| `fundamentacao.tex:5` | `wilkinson2016fair` | confere | 1 |
| `fundamentacao.tex:5` | `gebru2021datasheets` | confere | 1 |
| `fundamentacao.tex:5` | `w3c2013provo` | ressalva, A10 (página da web) | n/a |
| `fundamentacao.tex:5` | `hogan2021knowledge` | confere | 1 |
| `fundamentacao.tex:5` | `fellegi1969linkage` | confere (só o resumo) | n/a |
| `fundamentacao.tex:9` | `pan2024roadmap` | confere | 1 |
| `fundamentacao.tex:9` | `gao2023rag` | confere | 1 |
| `fundamentacao.tex:9` | `edge2024graphrag` | confere | 1, 3 |
| `fundamentacao.tex:9` | `narayan2022wrangle` | confere | 1 |
| `fundamentacao.tex:9` | `li2024llmdata` | confere | 1 |
| `fundamentacao.tex:9` | `tan2024annotation` | ressalva, A9 | 1 |
| `fundamentacao.tex:9` | `zha2025datacentric` | confere | 1 |
| `fundamentacao.tex:13` | `messeri2024illusions` | confere (só o resumo) | n/a |
| `fundamentacao.tex:13` | `walters2023fabrication` | confere | 1, 4 |
| `fundamentacao.tex:13` | `parasuraman1997automation` | confere (só o resumo) | n/a |
| `fundamentacao.tex:13` | `green2022oversight` | ressalva, A7 | 1 |
| `fundamentacao.tex:17` | `page2021prisma` | versão, A4 | 2, 3, 7 |
| `fundamentacao.tex:17` | `rethlefsen2021prismas` | confere | 1, 15 |
| `fundamentacao.tex:17` | `tricco2018scr` | versão, A4 | 3, 10 |
| `fundamentacao.tex:17` | `kitchenham2022segress` | confere | 1 |
| `fundamentacao.tex:17` | `thomas2026raise` | omissão (opcional: a frase está certa para a raise 1; a orientação sobre escolher e usar ferramentas está na parte 3, não citada) | 1, 2 |
| `fundamentacao.tex:17` | `flemyng2025position` | confere | 1 |
| `fundamentacao.tex:17` | `holst2025traice` | confere (só o resumo) | n/a |
| `fundamentacao.tex:17` | `suchikova2025gaidet` | confere (só o resumo) | n/a |
| `fundamentacao.tex:19` | `khraisha2024replace` | confere com o resumo da versão publicada | 1, 2, 7 |
| `fundamentacao.tex:19` | `vandeschoot2021asreview` | confere | 1 |
| `fundamentacao.tex:23` | `asai2026openscholar` | ressalva, A2 | 1, 4 |
| `fundamentacao.tex:23` | `skarlinski2024paperqa2` | confere com o resumo (ressalva opcional) | 1, 2 |
| `fundamentacao.tex:33` | `priem2022openalex` | confere | 3 |
| `fundamentacao.tex:33` | `kinney2023s2` | confere | 6 |
| `fundamentacao.tex:35` | `ouzzani2016rayyan` | ressalva, A9 | 9 |
| `fundamentacao.tex:36` | `vandeschoot2021asreview` | confere | 1 |
| `fundamentacao.tex:37` | `vaneck2010vosviewer` | confere | 2 |
| `fundamentacao.tex:38` | `sinclair_voyant` | a ferramenta existe (página da web) | n/a |
| `fundamentacao.tex:39` | `reimers2019sbert` | omissão, A5 | 1 |
| `fundamentacao.tex:39` | `mcinnes2017hdbscan` | omissão: o experimento usou baai/bge-small-en-v1.5 sobre título, palavras-chave e resumo (`05-pesquisa/experimentos/11-embeddings-clusters-espaco-latente.md`), não um modelo do artigo citado; o artigo citado não mede qualidade de agrupamento | 1 |
| `fundamentacao.tex:42` | `leapspace` | não conferido: a página recusou o acesso | n/a |
| `fundamentacao.tex:42` | `openresearch` | a ferramenta existe (página da web) | n/a |
| `fundamentacao.tex:42` | `gemininotebook` | a ferramenta existe (página da web) | n/a |
| `fundamentacao.tex:52` | `barbaste2026harness` | omissão (menor); o restante confere | 1, 3, 5, 10, 48 |
| `fundamentacao.tex:52` | `lopopolo2026harness` | ressalva, A10 (página da web) | n/a |
| `fundamentacao.tex:52` | `young2025harnesses` | ressalva, A10 (página da web) | n/a |
| `fundamentacao.tex:54` | `agentskills2025spec` | confere (página da web) | n/a |
| `fundamentacao.tex:54` | `zhang2025skills` | confere (página da web; os limites de 64 e 1.024 são da especificação) | n/a |
| `fundamentacao.tex:54` | `li2026skillsbench` | ressalva, A8 | 1, 4, 7, 8, 28 |
| `fundamentacao.tex:54` | `liu2026wild` | erro, A1 | 7, 10 |
| `fundamentacao.tex:54` | `liu2026security` | razão de chances lida como proporção, A12 | 1, 11 |
| `gerado/afirmacoes.tex:16` | `wilkinson2016fair` | confere | 4 |
| `gerado/afirmacoes.tex:18` | `gebru2021datasheets` | versão (o conteúdo confere no arxiv v8; a chave cita a cacm) | 2, 4 |
| `gerado/afirmacoes.tex:20` | `hogan2021knowledge` | exagero (leve) | 1, 58 |
| `gerado/afirmacoes.tex:22` | `walters2023fabrication` | confere, falta a página (pacote B) | 1 |
| `gerado/afirmacoes.tex:24` | `khraisha2024replace` | omissão, A6 | 1 |
| `gerado/afirmacoes.tex:26` | `green2022oversight` | confere | 1 |
| `gerado/grafo.tex:26` | `hogan2021knowledge` | versão (o conteúdo confere no arxiv v6; a chave cita a acm) | 57 |
| `gerado/grafo.tex:28` | `fellegi1969linkage` | confere (só o resumo) | n/a |
| `gerado/grafo.tex:30` | `pan2024roadmap` | confere | 1, 5 |
| `gerado/grafo.tex:32` | `gao2023rag` | confere | 1 |
| `gerado/grafo.tex:34` | `edge2024graphrag` | confere | 2, 3 |
| `gerado/grafo.tex:36` | `w3c2013provo` | ressalva, A10 (página da web) | n/a |
| `gerado/grafo.tex:38` | `wilkinson2016fair` | exagero | 1 |
| `gerado/grafo.tex:40` | `messeri2024illusions` | confere (só o resumo) | n/a |
| `gerado/grafo.tex:42` | `green2022oversight` | confere | 1, 9 |
| `gerado/maturidade.tex:22` | `fayyad1996kdd` | confere | n/a |
| `grafos.tex:5` | `vaneck2010vosviewer` | referência não sustenta, A3 | 4, 8 |
| `introducao.tex:1` | `pan2024roadmap` | confere | 14, 19 |
| `introducao.tex:1` | `narayan2022wrangle` | confere | 1, 2 |
| `introducao.tex:1` | `tan2024annotation` | confere | 1 |
| `introducao.tex:1` | `li2024llmdata` | confere | 1, 3, 4 |
| `introducao.tex:1` | `asai2026openscholar` | confere | 1 |
| `introducao.tex:1` | `ji2023hallucination` | confere | 1 |
| `introducao.tex:1` | `walters2023fabrication` | confere | 1 |
| `introducao.tex:1` | `messeri2024illusions` | confere (só o resumo) | n/a |
| `introducao.tex:1` | `shumailov2024collapse` | confere | 1 |
| `mapeamento.tex:15` | `leapspace` | não conferido: a página recusou o acesso | n/a |
| `mapeamento.tex:15` | `openresearch` | a ferramenta existe (página da web) | n/a |
| `metodologia.tex:106` | `kinney2023s2` | confere (licença da API, lida em 08/12) | 6 |
| `resultados.tex:97` | `sinclair_voyant` | a ferramenta existe (página da web) | n/a |

## Veja também

- [Publicações](README.md)
- [Formulário Research KB Lab: respostas sugeridas](formulario-research-kb-lab.md)
- [Site e rotinas no lugar do Zotero](revisao-site-e-zotero.md)
- [Fichas de leitura](../fichas-de-leitura/README.md)
