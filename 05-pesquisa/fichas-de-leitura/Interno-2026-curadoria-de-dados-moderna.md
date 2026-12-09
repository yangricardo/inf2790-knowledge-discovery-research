---
titulo: Ficha de leitura: Interno (2026), Curadoria de Dados Moderna: nota interna de estado da arte
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Interno (2026), Curadoria de Dados Moderna: nota interna de estado da arte"
description: "Relatório interno de 25 páginas, sem autoria no PDF, que resume o estado da arte da curadoria de dados."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: ../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf
  - resource: ../referencias-md/Interno-2026-curadoria-de-dados-moderna.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Interno (2026), Curadoria de Dados Moderna: nota interna de estado da arte

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte:** sem endereço público; o PDF fica fora do git (`05-pesquisa/referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf`)
>
> **Texto extraído:** [`referencias-md/Interno-2026-curadoria-de-dados-moderna.md`](../referencias-md/Interno-2026-curadoria-de-dados-moderna.md) (marker-fast; 25 páginas, 10 tabelas, 2 imagens)
>
> **Palavras-chave** inferidas da leitura: deduplicação difusa; MinHash; Locality-Sensitive Hashing; ruído de rótulos; Confident Learning; contratos de dados; Data Mesh
<!-- estudo:fim -->

Relatório interno de 25 páginas, sem autoria no PDF, que resume o estado da arte da curadoria de dados. Está na pesquisa como mapa de termos e ferramentas para a curadoria assistida por IA (P3) e a governança da base de conhecimento (P4), **não como fonte primária**: é nota do projeto, não literatura.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Tipo, autoria, data e peso probatório | PDF de 25 páginas, sem autoria nem data impressa, gerado pelo Google Docs. Título interno: *Estado da Arte na Curadoria de Dados: Métodos, Tecnologias e Arquiteturas para Sistemas Analíticos e Inteligência Artificial*. Cita fontes de 2026 (p. 8, nota 91). O índice local o classifica como `Interno` e registra proveniência e autoria como não declaradas. **Peso:** nota do projeto, sem experimento próprio; tudo o que afirma e cita é `[D]` (declarado pelo documento, sem conferência na fonte) | `[V]` PDF pp. 1, 8 e 25; `[NV]` (quem escreveu e como) |
| PDF local | `../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf` (fora do git; não há endereço público; sha256 no INDEX) | `[V]` |
| Fontes do documento | 91 itens numerados (pp. 20-25): artigos no arXiv e na PubMed, mas também blogues, páginas de fornecedores, agregadores (Semantic Scholar, ResearchGate) e arquivos de repositório comunitário; os itens 1, 2, 3 e 6 são a mesma obra, e os itens 60 e 66 a 72, outra | `[V]` PDF pp. 20-25 |

Lido o texto inteiro e o infográfico da p. 13, com os números conferidos no PDF; as fontes citadas não foram abertas naquela leitura; a conferência posterior está na [seção 11](#11-reavaliação-contra-as-fontes-08122026) `[V]`.

## 2. O que foi avaliado

Não há avaliação nem experimento do próprio documento `[V]`. Ele contém, em ordem: IA centrada em dados (pp. 1-2); curadoria em escala web, FineWeb, Dolma e deduplicação exata, difusa e semântica (pp. 2-6); curadoria multimodal (pp. 6-7); ruído de rótulos e *Confident Learning* (pp. 7-9); curadoria online e agêntica (pp. 9-10); dados sintéticos e colapso de modelo (pp. 10-14); privacidade e desaprendizagem (p. 14); governança com *Data Mesh*, *Data Fabric* e *Data Lakehouse*, e contratos de dados no padrão ODCS (*Open Data Contract Standard*) com validação, linhagem e quarentena (pp. 14-19). As diretrizes finais (pp. 19-20) são `[D]`: auditar rótulos antes de mudar a arquitetura; manter uma fração verificada de dado humano (limiar de 10% citado) e verificadores sobre amostra sintética; adotar contrato de dados executável no portão de integração contínua.

## 3. Os números e o que cada um mede

| Número | O que mede | Quem originou (nota do documento) | Onde |
|---|---|---|---|
| 120 h para 7,5 h; US$ 4.320,00 para US$ 491,55; 16x | Deduplicação difusa de 8 TB do RedPajama v2: 256 núcleos de CPU contra 8 GPUs A100; custo e fator de velocidade | nota 21, arquivo `SKILL.md` de repositório comunitário, e não a documentação do fabricante | p. 4; lista p. 21 `[D]` |
| 50% | Fração das imagens do LAION com ao menos um duplicado semântico | artigo SemDeDup (nota 39) | p. 5 `[D]` |
| 0,70 para 0,83; 0,54 para 0,66 | F1 de uma tarefa de fala clínica, antes e depois da recalibração de rótulos | nota 49 | p. 8 `[D]` |
| 0,85 para 0,97; 0,80 para 0,94 | Precisão antes (rótulos ruidosos) e depois do método EBLA, com ruído de 15%/15% e de 30%/20% | nota 56 (PMC13653038) | p. 8; infográfico p. 13 `[D]` |
| 20 para 28 | Perplexidade no WikiText-2 após cinco épocas de treino recursivo sem dado humano | artigo de colapso de modelo (nota 66) | pp. 11-12 `[D]` |
| 99,9% | Exemplo de limiar de completude em contrato de dados de relato financeiro | nota 86 (blogue) | p. 17 `[D]` |

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Imagens abertas em tamanho cheio. `[V]` é o que está impresso na imagem; `[I]` é leitura nossa. Todos os números abaixo são os do infográfico, que o documento cita de fontes secundárias `[D]`.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Infográfico "Curadoria Rigorosa Eleva a Precisão Clínica Enq](../referencias-md/imagens/4a8699dc6f113aee.png)](../referencias-md/imagens/4a8699dc6f113aee.png) | p. 13 | Infográfico "Curadoria Rigorosa Eleva a Precisão Clínica Enquanto o Treino Sintético Recursivo Degrada a Perplexidade" (`4a8699dc`) | Página inteira com três gráficos de barras, uma caixa de destaque e um parágrafo de síntese | `[V]` Gráfico 1, "Escala de Grandes Corpora Abertos de Pré-Treino", em trilhões de tokens medidos com tokenizer GPT-2: FineWeb (v1.4 Total) 18.5 T; FineWeb (v1.0 Inicial) 15 T; Dolma 3 (OLMo 3) 9.3 T; FineWeb-Edu (Alto) 5.4 T; Dolma v1 3 T; FineWeb-Edu (Muito Alto) 1.3 T. Gráfico 2, "Recuperação de Desempenho com Curadoria e Adjudicação de Rótulos", pontuação de 0.0 a 1.0, antes (ruidoso) e depois (curado): Fala Clínica (F1 Binário) 0.70 e 0.83 (+19%); Fala Clínica (F1 Multiclasse) 0.54 e 0.66 (+22%); EBLA (ruído 15%/15%) 0.85 e 0.97 (+14%); EBLA (ruído 30%/20%) 0.80 e 0.94 (+17%). Caixa de destaque: com ruído de 30%/20%, o protocolo EBLA preserva precisão de 0,94, acima do Cleanlab em +0,04 (+4 p.p.). Gráfico 3, "Colapso de Modelo em Treino Sintético Recursivo (WikiText-2)", pontos de perplexidade (menor é melhor), eixo de 0 a 35: Modelo Base (dados humanos originais) 20 pts (Baseline); Treino Recursivo (5 épocas sintéticas, 0% humano) 28 pts (+40% degradação). O rótulo da segunda barra aparece cortado na imagem ("eino Recursivo"). `[I]` A mesma imagem imprime +19% e +22% sobre as barras e +13% e +12% no parágrafo de síntese; 0,13 e 0,12 são diferenças em pontos, e +19% e +22% são variações relativas | O texto extraído traz todos os números, mas fora do lugar: no Gráfico 1 lê "37" e "1.37" onde a imagem diz "3 T" e "1.3 T", e no Gráfico 2 mistura as barras de grupos diferentes (por exemplo "0.85 0.80" na mesma célula). A ficha (seções 3 e 8) já traz 0,70 a 0,83, 0,54 a 0,66, 0,85 a 0,97, 0,80 a 0,94, 20 a 28 e a diferença entre pontos e relativos; os seis volumes de corpora do Gráfico 1 só aparecem completos na imagem |
| [![Diagrama de arquitetura de dados (3749cd40)](../referencias-md/imagens/3749cd40c79a95cb.png)](../referencias-md/imagens/3749cd40c79a95cb.png) | p. 16 | Diagrama de arquitetura de dados (`3749cd40`) | Fluxograma em camadas, de cima para baixo, com setas e linhas tracejadas | `[V]` Camada Sociotécnica: Data Mesh, com Domínio de Negócio A, B e C. Portão de Contratos de Dados (ODCS v3.1.0), com três caixas em sequência: Esquema e Semântica, Regras de Qualidade e SLAs, Validação CI/CD e Quarentena; desta última sai uma seta vermelha para "Quarentena e Bloqueio de Erros". Camada de Inteligência: Data Fabric, com Metadados Ativos (DataHub / OpenMetadata) e Linhagem de Dados (OpenLineage / Marquez). Plataforma Física: Data Lakehouse (Apache Iceberg). Saídas: Consumo Analítico e Treino de IA. `[I]` Os três domínios alimentam o portão; só o que passa pelo portão segue para a camada de inteligência e para a plataforma; linhas tracejadas azuis sem legenda contornam as bordas esquerda e direita e ligam a plataforma e a camada de inteligência de volta aos domínios e ao portão | O texto extraído traz os nomes das camadas e das caixas, mas truncados em tabelas ("Q", "e oqueio") e sem as setas; a sequência no portão, a quarentena e as linhas tracejadas só aparecem na imagem. O texto corrido da p. 15 descreve o Data Mesh e o Data Fabric |

## 4. O que é comparado

**Tipos de método**, sem experimento próprio: deduplicação exata, difusa e semântica (p. 6); *Confident Learning* e EBLA (p. 8); *Data Mesh*, *Data Fabric* e *Data Lakehouse* (pp. 15-16). Cada comparação repete a de uma fonte citada `[V]`.

## 5. Limites declarados pelos autores

O documento não traz seção de limites nem descreve como as fontes foram buscadas e escolhidas `[V]` (ausência no texto). As reservas vêm das fontes: o *Data Mesh* deve ser evitado em organização pequena, com latência muito baixa ou com sistema monolítico integrado (p. 15); o EBLA supera o Cleanlab no ruído severo (p. 8) `[D]`.

## 6. O que o projeto usa

A versão desta seção no emendas-etl-docs tratava da pesquisa sobre emendas parlamentares e não foi copiada. Refazer para esta pesquisa (skill `anotar-estudo`).

## 7. O que não podemos afirmar

A versão desta seção no emendas-etl-docs tratava da pesquisa sobre emendas parlamentares e não foi copiada. Refazer para esta pesquisa (skill `anotar-estudo`).

## 8. Cálculos e leituras nossas (`[I]`)

A versão desta seção no emendas-etl-docs tratava da pesquisa sobre emendas parlamentares e não foi copiada. Refazer para esta pesquisa (skill `anotar-estudo`).

## 9. Referências cruzadas

A versão desta seção no emendas-etl-docs tratava da pesquisa sobre emendas parlamentares e não foi copiada. Refazer para esta pesquisa (skill `anotar-estudo`).

## 10. Para o autor reler

A versão desta seção no emendas-etl-docs tratava da pesquisa sobre emendas parlamentares e não foi copiada. Refazer para esta pesquisa (skill `anotar-estudo`).

## 11. Reavaliação contra as fontes (08/12/2026)

Em 08/12/2026 baixamos 26 trabalhos citados pela nota (25 do arXiv e um do Research Square), lemos pelo PubMed o artigo do método EBLA e usamos dois que já estavam na base. Conferimos 48 afirmações. A coluna "o que a fonte diz" vem do texto do PDF, com a página do arquivo `[V]`; o veredito é leitura de um assistente de inteligência artificial (IA), sem revisão humana `[I]`. As versões lidas são as atuais, que podem não ser as que a nota consultou.

**Vereditos:** *confere*; *exagera* (a fonte diz menos, ou com ressalva que a nota tira); *número diverge*; *fonte não diz*; *fonte não acadêmica*; *não obtida*.

**Resultado:** 17 conferem; 11 exageram; 14 em que a fonte indicada não diz o que a nota diz; 5 apoiadas só em fonte não acadêmica; 1 cuja fonte não foi obtida. Nenhum número conferido divergiu da fonte onde ela o traz.

| # | Tema | O que a nota afirma | p. na nota | O que a fonte diz | Veredito |
|--:|---|---|---|---|---|
| 1 | Dados | A IA centrada em dados se divide em dados de treino, dados de inferência e manutenção | 1 | [Zha](../referencias-md/Zha-2025-ia-centrada-dados.md), p. 1 | confere |
| 2 | Dados | Seleção e geração de variáveis tabulares usam aprendizado por reforço e modelos generativos | 1 | [Wang](../referencias-md/Wang-2025-data-centric-ai-levantamento.md), p. 1: é o tema do levantamento | confere |
| 3 | Dados | Ganhos só com arquitetura chegaram a rendimentos decrescentes; em grafos há cinco etapas | 1 | [Zha](../referencias-md/Zha-2025-ia-centrada-dados.md), indicado como fonte, não diz nenhuma das duas | fonte não diz |
| 4 | Dados | A avaliação de 25 conjuntos demonstra que rubricas arquivísticas são viáveis | 2 | [Bhardwaj](../referencias-md/Bhardwaj-2024-praticas-curadoria-ml.md), p. 1: o achado é que pesquisadores de aprendizado de máquina têm dificuldade de aplicar os princípios de curadoria | exagera |
| 5 | Dados | O DataPerf avalia visão, fala, aquisição, depuração e prompts de difusão | 2 | [Zha](../referencias-md/Zha-2025-ia-centrada-dados.md), p. 5: lista seis tarefas diferentes (treino, teste, seleção, depuração, fatiamento e valoração) | fonte não diz |
| 6 | Dados | Há desenvolvimento automático centrado em dados e sistemas como o DataMaster | 2 | [Zha](../referencias-md/Zha-2025-ia-centrada-dados.md), indicado como fonte, não usa o termo nem cita o sistema | fonte não diz |
| 7 | Pré-treino | FineWeb: 96 coletas, 15 trilhões de tokens, mais de 50 filtros candidatos, suficiente para modelo de mais de 500 bilhões de parâmetros | 2-3 | [FineWeb](../referencias-md/Penedo-2024-fineweb.md), pp. 1 e 7 | confere |
| 8 | Pré-treino | A versão inicial ocupa 44 TB, a 1.4 chega a 18,5 trilhões de tokens e o FineWeb-Edu tem um recorte de 5,4 trilhões | 2-3 | [FineWeb](../referencias-md/Penedo-2024-fineweb.md), pp. 1 e 8: traz 15 trilhões e um recorte educativo de 1,3 trilhão; os outros três números não estão no artigo | fonte não diz |
| 9 | Pré-treino | FineWeb-Edu melhora MMLU e ARC | 3 | [FineWeb](../referencias-md/Penedo-2024-fineweb.md), p. 9: MMLU de 33% para 37%, ARC de 46% para 57% | confere |
| 10 | Pré-treino | FineWeb-2 cobre 1.893 pares de língua e escrita | 3 | página do repositório do conjunto | fonte não acadêmica |
| 11 | Pré-treino | Reidratar e filtrar por embeddings melhora a aprendizagem em 20 línguas, com o português | 3 | [Messmer](../referencias-md/Messmer-2025-selecao-multilingue.md), pp. 1-2: o efeito foi medido em cinco línguas (chinês, alemão, francês, árabe e dinamarquês), sem o português; as 20 são o alcance do conjunto liberado | exagera |
| 12 | Pré-treino | O Dolma deduplica por parágrafo e de forma difusa com MinHash | 3 | [Dolma](../referencias-md/Soldaini-2024-dolma.md), pp. 6-7: a web é deduplicada de forma exata (endereço, documento e parágrafo); MinHash aparece só no código, que já chegou deduplicado | exagera |
| 13 | Pré-treino | O Dolma 3 tem cerca de 9,3 trilhões de tokens | 3 | [OLMo 3](../referencias-md/Olmo-2025-olmo3.md), p. 14: 9,31 trilhões no conjunto-fonte e 5,93 trilhões na mistura de treino (a nota indica um blogue) | confere |
| 14 | Pré-treino | O DataDecide avaliou 25 receitas com 30 mil pontos de checagem | 3 | portal de notícias e arquivo em site de compartilhamento | fonte não acadêmica |
| 15 | Pré-treino | A curadoria de pós-treino (Dolci Think SFT) tem quatro etapas | 3 | [OLMo 3](../referencias-md/Olmo-2025-olmo3.md), pp. 39-42 | confere |
| 16 | Deduplicação | Na GPU, 8 TB caem de 120 h para 7,5 h e de US$ 4.320,00 para US$ 491,55 | 4 | arquivo `SKILL.md` de repositório comunitário; a multiplicação de horas por preço fecha | fonte não acadêmica |
| 17 | Deduplicação | 50% das imagens do LAION têm ao menos um duplicado semântico | 5 | [SemDeDup](../referencias-md/Abbas-2023-semdedup.md), p. 3 | confere |
| 18 | Deduplicação | Remover 50% não causa perda de desempenho, dobra a velocidade e melhora fora da distribuição | 5 | [SemDeDup](../referencias-md/Abbas-2023-semdedup.md), pp. 1 e 3: a perda é "mínima", não nula; o resto confere | exagera |
| 19 | Deduplicação | Custa 0,29 de uma época (0,91% do treino) e ganha 15% de eficiência no C4 | 5 | [SemDeDup](../referencias-md/Abbas-2023-semdedup.md), pp. 12 e 3 | confere |
| 20 | Deduplicação | O método D4 combina deduplicação semântica e protótipos | 5 | [Schelpe](../referencias-md/Schelpe-2026-deduplicacao-rag.md), p. 5: só cita o D4 como deduplicação com diversificação | fonte não diz |
| 21 | Deduplicação | Existem SCDP, deduplicação suave, VeCLIP e WRAP | 5, 6 e 10 | atribuídos ao [SemDeDup](../referencias-md/Abbas-2023-semdedup.md), que não os descreve | fonte não diz |
| 22 | Multimodal | O DataComp parte de 12,8 bilhões de pares imagem e texto | 6 | [DataComp](../referencias-md/Gadre-2023-datacomp.md), pp. 1-2 | confere |
| 23 | Multimodal | A qualidade do alinhamento entre imagem e legenda é o fator determinante | 6 | [DataComp](../referencias-md/Gadre-2023-datacomp.md), p. 7: o melhor combina filtro de imagem e pontuação CLIP, com exceção da menor escala | exagera |
| 24 | Multimodal | O EcoDatum melhora 28% sobre a linha de base do DataComp | 6 | [Xu](../referencias-md/Xu-2025-curadoria-multimodal.md), pp. 1 e 6: na pontuação média em 38 avaliações | confere |
| 25 | Multimodal | No HunyuanVideo 1.5, a curadoria responde pela qualidade de uma arquitetura leve | 6 | [Relatório do modelo](../referencias-md/Wu-2025-hunyuanvideo.md), p. 1: a curadoria é um de vários componentes; o número citado pela nota aponta outro artigo | exagera |
| 26 | Multimodal | Selecionar lotes em conjunto acelera a aprendizagem | 7 | [Evans](../referencias-md/Evans-2024-selecao-conjunta.md), p. 1 | confere |
| 27 | Rótulos | O Confident Learning independe do modelo, supõe ruído condicional à classe e usa probabilidades fora da amostra | 7-8 | [Confident Learning](../referencias-md/Northcutt-2019-confident-learning.md), pp. 1-3 | confere |
| 28 | Rótulos | Estima os erros com garantias de exatidão mesmo com modelo imperfeito | 8 | [Confident Learning](../referencias-md/Northcutt-2019-confident-learning.md), pp. 1-2: a exatidão vale sob condições suficientes, que a nota omite | exagera |
| 29 | Rótulos | Ruído sistemático corrompe calibração, equidade entre grupos e aplicações clínicas | 7 | [Confident Learning](../referencias-md/Northcutt-2019-confident-learning.md), indicado como fonte, não trata de equidade nem de clínica | fonte não diz |
| 30 | Rótulos | O método foi estendido a objetos, entidades e múltiplos anotadores | 8 | [Confident Learning](../referencias-md/Northcutt-2019-confident-learning.md), indicado como fonte, não descreve essas extensões | fonte não diz |
| 31 | Rótulos | Na retina, o Cleanlab reduziu a revisão manual | 8 | [Chen](../referencias-md/Chen-2026-rotulos-retina.md), p. 2 (pré-publicação); a nota indica o número de outra fonte | confere |
| 32 | Rótulos | Na fala para rastreio de demência, F1 sobe de 0,70 para 0,83 e de 0,54 para 0,66 | 8 | [Confident Learning](../referencias-md/Northcutt-2019-confident-learning.md), indicado como fonte, não tem nada sobre fala ou demência; a origem fica desconhecida | fonte não diz |
| 33 | Rótulos | O EBLA leva a "precisão" de 0,85 a 0,97 e de 0,80 a 0,94 e supera o Cleanlab por 0,01 a 0,04 | 8 | [Gutierrez e Papa](https://doi.org/10.14814/phy2.71127), lido pelo PubMed: os números conferem, e a métrica é a acurácia | confere |
| 34 | Rótulos | O EBLA serve a regimes de muito ruído sem referência e eleva a precisão clínica | 13 e 19 | o mesmo artigo: ruído simulado num conjunto de câncer de mama (569 casos); os autores o propõem como análise de sensibilidade, não como substituto | exagera |
| 35 | Rótulos | Auditar rótulos antes de mudar a arquitetura, porque o ruído domina o erro de generalização | 19 | [Confident Learning](../referencias-md/Northcutt-2019-confident-learning.md), indicado como fonte, não afirma isso | fonte não diz |
| 36 | Rótulos | Contra ataques de troca de rótulos, a auditoria precisa de um espaço de representação não contaminado e de um conjunto de detetores | 8-9 | [Confident Learning](../referencias-md/Northcutt-2019-confident-learning.md), indicado como fonte, não trata de ataques | fonte não diz |
| 37 | Seleção | O DetGain seleciona online pela contribuição à precisão média | 9 | [Sun](../referencias-md/Sun-2025-curadoria-deteccao.md), p. 1 | confere |
| 38 | Seleção | O Labeling Copilot trata mais de 10 milhões de amostras, comprime vetores para 8 ou 16 bytes e rotula por consenso | 9-10 | [Ganguly](../referencias-md/Ganguly-2025-labeling-copilot.md), pp. 2 e 4 | confere |
| 39 | Sintéticos | O Cosmopedia tem mais de 30 milhões de amostras geradas pelo Mixtral | 10 | páginas do repositório do conjunto | fonte não acadêmica |
| 40 | Sintéticos | Sem mais de 30 milhões de prompts diversos, os geradores se repetem | 10 | [Chen](../referencias-md/Chen-2024-diversidade-sinteticos.md), p. 1: acha correlação entre diversidade e desempenho, sem esse limiar | fonte não diz |
| 41 | Sintéticos | Shumailov demonstrou o colapso: três fontes de erro e perplexidade de 20 para 28 | 11 | [Shumailov](../referencias-md/Shumailov-2024-colapso-modelos.md), pp. 2 e 4. A fonte 60 da nota é, na verdade, o [comentário de Borji](../referencias-md/Borji-2024-nota-colapso.md), que lê o efeito como estatístico | confere |
| 42 | Sintéticos | O colapso foi observado em misturas gaussianas, autocodificadores, modelos de linguagem e modelos de difusão | 11 | [Shumailov](../referencias-md/Shumailov-2024-colapso-modelos.md), p. 1: os experimentos cobrem os três primeiros; para difusão há só o argumento teórico de que o fenômeno é geral | exagera |
| 43 | Sintéticos | Guardar 10% de dado humano é um limiar de governança | 12 e 20 | [Shumailov](../referencias-md/Shumailov-2024-colapso-modelos.md), p. 4: 10% foi o valor usado num experimento, não um limiar testado | exagera |
| 44 | Sintéticos | Verificadores, ForTIFAI, Neon e ressonância neuronal evitam o colapso | 14 | a fonte 69 é o próprio [Shumailov](../referencias-md/Shumailov-2024-colapso-modelos.md), de 2024, que não os descreve | fonte não diz |
| 45 | Privacidade | A desaprendizagem age nos parâmetros e deixa o modelo indistinguível de um que não viu o dado | 14 | [Bourtoule](../referencias-md/Bourtoule-2019-machine-unlearning.md), pp. 1-5: a garantia vem de retreinar fragmentos, não de editar parâmetros. [Khan](../referencias-md/Khan-2026-durableun.md), p. 1, fonte 73: a quantização restaura parte do conteúdo esquecido, mesmo após auditoria (Tabela 1, p. 4: em quatro dos sete métodos; três não tinham esquecido) | exagera |
| 46 | Governança | Data Mesh, Data Fabric, Lakehouse, contratos de dados e o padrão ODCS 3.1.0 | 14-19 | blogues, páginas de fornecedores e documentação de produto | fonte não acadêmica |
| 47 | Governança | Falta co-design de dados e modelo; contratos, Zero-ETL e pipelines declarativos formam a base das infraestruturas prontas para IA | 2 e 17 | as fontes indicadas (11 e 88) não foram obtidas; o co-design aparece em [Zha](../referencias-md/Zha-2025-ia-centrada-dados.md), p. 28 | não obtida |
| 48 | Conclusões | Cascata de deduplicação e filtros poda 50%, corta quase 90% do custo e dobra a velocidade, citando o FineWeb | 19 | soma o [SemDeDup](../referencias-md/Abbas-2023-semdedup.md) com o arquivo `SKILL.md`; o [FineWeb](../referencias-md/Penedo-2024-fineweb.md) não afirma isso | fonte não diz |

### O que isso muda

- **Os 26 trabalhos baixados foram lidos por inteiro** com o mesmo pré-prompt da síntese; o que acrescentam está na [seção 9 da síntese](../sintese-preliminar.md#9-acréscimo-os-26-trabalhos-citados-pela-nota-interna) `[V]`.
- **A nota não serve como fonte.** Serve como lista de pistas: quem for usar uma afirmação cita o trabalho original, com a página, e não a nota `[I]`.
- **A numeração das citações não é confiável.** Há números que apontam outro trabalho (fontes 44 e 60) e blocos inteiros de afirmações presos a uma fonte que não as contém (fontes 2, 33, 49 e 69) `[V]`.
- **As ressalvas somem.** Onde a fonte diz "perda mínima", "sob condições" ou "análise de sensibilidade", a nota afirma sem limite `[V]`.
- **A parte de governança não tem base acadêmica** na própria nota; para a pesquisa, essa frente continua sem fonte `[I]`.
- **Não conferido:** os parâmetros de ferramentas comerciais (pp. 4-5 e 17-18), as afirmações de curadoria digital sobre estudos arquivísticos (p. 1) e os demais itens da lista de fontes que são páginas da web `[NV]`.

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: levantamento. Abordagem: compara os dois.

A nota faz um levantamento do estado da arte em curadoria de dados para IA e sistemas analíticos, cobrindo pré-treino em escala web, deduplicação, ruído de rótulos, curadoria agêntica, dados sintéticos e arquiteturas de dados como Data Mesh, Data Fabric, Lakehouse e contratos de dados. O material é a literatura citada ao longo do texto, sobretudo artigos e documentação técnica.

### Conclusões do estudo

- A curadoria de dados passou a ser o núcleo do desempenho da IA moderna, segundo a análise do estado da arte. (p. 19: «a curadoria de dados deixou de ser uma etapa preliminar de higiene informática para se tornar o núcleo determinístico do desempenho»)
- O texto recomenda a adoção de pipelines em cascata que combinam deduplicação difusa acelerada por GPU com outras deduplicações. (p. 19: «A adoção de pipelines em cascata — combinando deduplicação difusa acelerada por GPU via MinHash+LSH com deduplicação»)
- Antes de aumentar a complexidade do modelo, as equipes devem diagnosticar o ruído de rótulos. (p. 19: «Antes de escalar a complexidade de um modelo, as equipas de engenharia devem implementar diagnósticos»)
- O texto conclui que a ingestão recursiva de dados gerados por IA, sem filtro, leva à perda de variância e ao colapso do modelo. (p. 20: «a ingestão recursiva não filtrada de dados gerados por IA conduz inevitavelmente à perda de variância nas caudas da distribuição e ao colapso funcional do modelo»)

### Subpergunta 1: tarefas e automação

- Segundo o texto, a filtragem de pré-treino passou a usar classificadores neuronais e anotações sintéticas. (p. 3: «para a filtragem semântica baseada em classificadores neuronais e anotações sintéticas»)
- Segundo o texto, outro trabalho sintetiza exemplos para casos raros ou funde anotações de vários modelos. (p. 9: «sintetizar novos exemplos para casos raros da cauda longa, ou fundir anotações de múltiplos modelos para elevar a precisão dos rótulos»)
- Segundo o texto, outro trabalho transforma rótulos fracos e ruidosos em pseudo-rótulos de alta fidelidade. (p. 10: «transformando rótulos fracos e ruidosos em pseudo-rótulos de alta fidelidade que superam a robustez de qualquer modelo individual»)
- Segundo o texto, a validação automática bloqueia a implantação e coloca registros inválidos em quarentena. (p. 18: «lote de dados violar os limiares de qualidade acordados, o portão de validação bloqueia automaticamente a implementação no CI/CD, coloca os registos inválidos em quarentena»)

### Subpergunta 2: arquiteturas

- Segundo o texto, a remoção de redundância tem três níveis: exata, difusa e semântica. (p. 4: «O estado da arte estrutura a remoção de redundância em três níveis progressivos de complexidade algorítmica e profundidade semântica: deduplicação exata, deduplicação difusa (fuzzy) e deduplicação semântica»)
- Segundo o texto, a deduplicação difusa usa assinaturas MinHash combinadas com Locality-Sensitive Hashing (LSH). (p. 4: «recorre à geração de assinaturas estatísticas MinHash combinadas com Locality-Sensitive Hashing (LSH)»)
- Segundo o texto, outro trabalho, o SemDeDup, supera a limitação léxica extraindo embeddings de cada exemplo. (p. 4: «O SemDeDup supera esta limitação extraindo representações vetoriais (embeddings) de cada exemplo através de»)
- Segundo o texto, o Data Mesh não é solução universal e deve ser evitado em três cenários específicos. (p. 15: «Contudo, a maturidade prática deste paradigma em 2026 revelou que o Data Mesh não é uma solução universal e deve ser evitado em três cenários específicos»)

### Subpergunta 3: papel das pessoas

- Segundo o texto, outro trabalho usa um agente que rotula dados sem o custo proibitivo da anotação humana manual. (p. 10: «para rotular tanto os dados recuperados como os sintetizados sem incorrer no custo proibitivo da anotação humana manual, o agente orquestra múltiplos modelos fundacionais de visão»)
- Segundo o texto, o agente pode atuar sozinho ou em colaboração humana, sob supervisão. (p. 9: «autónomo (ou operando em colaboração human-in-the-loop, sob supervisão humana) avalia iterativamente as fraquezas do modelo alvo»)
- Segundo o texto, dados de interações humanas genuínas tornaram-se um ativo escasso e indispensável. (p. 14: «recolhidos a partir de interações humanas genuínas tornaram-se um ativo escasso e indispensável para ancorar a variância das caudas da distribuição»)

### Subpergunta 4: qualidade e proveniência

- Segundo o texto, a curadoria digital oferece quadros teóricos para lidar com problemas de proveniência. (p. 1: «a curadoria digital fornece quadros teóricos rigorosos para lidar com problemas de proveniência»)
- Segundo o texto, remover o registro da base não basta se dados protegidos já foram memorizados pelo modelo. (p. 14: «quando dados protegidos, direitos de autor ou informações sensíveis escapam à filtragem inicial e são memorizados nos pesos de um modelo fundacional, a simples remoção do registo na base de dados não cumpre o»)
- Segundo o texto, contratos de dados são acordos formais e legíveis por máquina entre produtores e consumidores. (p. 17: «Um contrato de dados moderno funciona como um acordo de governação formal e legível por máquina (machine-readable, expresso em YAML, JSON, OpenAPI, Protobuf ou Avro) estabelecido entre produtores e consumidores»)
- Segundo o texto, os LLMs geradores colapsam rapidamente em estruturas repetitivas e vieses de exposição. (p. 10: «desenhados para forçar variações de estilo e profundidade, os LLMs geradores colapsam rapidamente em estruturas frásicas repetitivas e vieses de exposição»)

### Subpergunta 5: avaliação

- Segundo o texto, uma suíte de referência avalia técnicas de curadoria mantendo a arquitetura do modelo fixa. (p. 2: «avalia técnicas centradas em dados através de visão computacional, fala, aquisição de amostras, depuração (debugging) e desenho de prompts para modelos de difusão, mantendo a arquitetura do modelo fixa»)
- Segundo o texto, outro trabalho, o EBLA, elevou a precisão em ruído de 15%/15% e de 30%/20%, superando o Cleanlab em todos os cenários. (p. 8: «condições de ruído de 15%/15%, o EBLA elevou a precisão de 0,85 para 0,97, e sob ruído severo de 30%/20% elevou a precisão de 0,80 para 0,94, superando o Cleanlab em todos os cenários»)
- Segundo o texto, outro trabalho treinou em cinco épocas por geração sem dados humanos, e a perplexidade subiu de 20 para 28. (p. 11: «treinado durante cinco épocas em cada geração sem reter dados originais humanos, a perplexidade degrada-se de 20 para 28 pontos»)
- Segundo o texto, modelos treinados neste subconjunto demonstram saltos de desempenho em MMLU e ARC. (p. 3: «Modelos treinados neste subconjunto demonstram saltos substanciais de desempenho em benchmarks intensivos em conhecimento e raciocínio académico, como MMLU e ARC»)

### Subpergunta 6: lacunas

- Segundo o texto, aplicar às cegas heurísticas calibradas para o inglês degrada severamente outras línguas. (p. 3: «a aplicação cega de heurísticas calibradas para a língua inglesa degrada severamente línguas com morfologias ou sistemas de escrita distintos»)
- Segundo o texto, o Cleanlab treina sobre todo o conjunto ruidoso e corrige depois, o que é apontado como limite. (p. 8: «como o Cleanlab treina o modelo inicial sobre a totalidade do conjunto ruidoso e aplica a correção post hoc»)
- Segundo o texto, detectores baseados em protótipos podem ser contornados por atacantes adaptativos. (p. 8: «protótipos podem ser contornados por atacantes adaptativos, exigindo que a auditoria de rótulos seja realizada num espaço de representação que nunca tenha aprendido os rótulos corrompidos»)

### O que foi medido

- Pontuação de fala clínica para rastreio de demência, após recalibração de rótulos (trabalho citado): 0,70 para 0,83 em binária (+13%); 0,54 para 0,66 em multiclasse (+12%) (conjunto interno de fala clínica) (p. 8: «pontuação de 0,70 para 0,83 (+13%) em classificação binária e de 0,54 para 0,66 (+12%) em classificação multiclasse no conjunto interno»)
- Precisão de adjudicação EBLA, comparada com o Cleanlab, sob dois níveis de ruído: de 0,85 para 0,97 (ruído 15%/15%); de 0,80 para 0,94 (ruído 30%/20%) (rótulos com ruído de 15%/15% e de 30%/20%) (p. 8: «condições de ruído de 15%/15%, o EBLA elevou a precisão de 0,85 para 0,97, e sob ruído severo de 30%/20% elevou a precisão de 0,80 para 0,94»)
- Perplexidade em modelos de linguagem em treino recursivo sem dados humanos: de 20 para 28 pontos (treino recursivo de cinco épocas por geração, sem reter dados humanos) (p. 11: «treinado durante cinco épocas em cada geração sem reter dados originais humanos, a perplexidade degrada-se de 20 para 28 pontos»)
- Melhoria do método EcoDatum sobre a linha de base do DataComp, em eficiência de treino e qualidade de representação: 28% (método EcoDatum sobre a linha de base do DataComp) (p. 6: «método EcoDatum, que alcança uma melhoria de 28% sobre a linha de base do DataComp em eficiência de treino e qualidade de representação»)
- Parcela de imagens do corpus com pelo menos um duplicado semântico: 50% (corpus LAION-440M) (p. 5: «A aplicação do SemDeDup a conjuntos de dados de escala web revelou que 50% das imagens no corpus LAION (LAION-440M) possuíam pelo menos um duplicado semântico»)

### Antes e depois dos LLMs

- Segundo o texto, o esgotamento de dados humanos de alta qualidade impulsionou a geração de dados sintéticos em larga escala. (p. 10: «O esgotamento progressivo dos dados públicos de alta qualidade gerados por humanos e a eficácia comprovada de dados estruturados no treino de modelos compactos impulsionaram a geração de dados sintéticos em larga escala»)
- Segundo o texto, a proliferação de conteúdo gerado por IA na internet, recolhido de novo em web scraping, introduziu uma patologia. (p. 10: «a proliferação massiva de conteúdos gerados por IA na Internet — que passam a ser inevitavelmente recolhidos em novos ciclos de web scraping — introduziu uma patologia»)
- Segundo o texto, antes, as receitas de filtragem, deduplicação e mistura eram tratadas como segredos comerciais de laboratórios proprietários. (p. 2: «Durante anos, as receitas exatas de filtragem, deduplicação e mistura de fontes foram tratadas como segredos comerciais rigorosamente guardados por laboratórios»)

### Limites

- Investigações recentes de 2026 expuseram limites importantes nos métodos de curadoria de rótulos. (p. 8: «Não obstante, investigações recentes de 2026 expuseram limites importantes que»)
- O Data Mesh não é solução universal e deve ser evitado em três cenários específicos. (p. 15: «Contudo, a maturidade prática deste paradigma em 2026 revelou que o Data Mesh não é uma solução universal e deve ser evitado em três cenários específicos»)
- Segundo o texto, a literatura alerta que as dinâmicas de otimização interagem com as amostras e pede co-design de dados e modelo. (p. 2: «formas intrincadas como as dinâmicas internas de otimização dos modelos interagem com a estrutura estatística das amostras, apontando para a necessidade de um co-design holístico entre conjunto de dados e modelo»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
