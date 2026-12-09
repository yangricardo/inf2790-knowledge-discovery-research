---
titulo: Ficha de leitura: Gao et al. (2023), ALCE: avaliação automática de respostas com citações
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Gao et al. (2023), ALCE: avaliação automática de respostas com citações"
description: "Artigo do EMNLP 2023 que propõe o ALCE, um benchmark para medir se a resposta longa de um modelo de linguagem traz citações que a sustentam;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2305.14627"
  - resource: "https://doi.org/10.18653/v1/2023.emnlp-main.398"
  - resource: ../referencias-md/Gao-2023-alce-citations.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Gao et al. (2023), ALCE: avaliação automática de respostas com citações

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2305.14627](https://arxiv.org/pdf/2305.14627) (endereço deduzido do número arXiv; o PDF de lá pode ser outra versão) · **DOI:** [https://doi.org/10.18653/v1/2023.emnlp-main.398](https://doi.org/10.18653/v1/2023.emnlp-main.398) · **Página do artigo:** [https://arxiv.org/abs/2305.14627](https://arxiv.org/abs/2305.14627)
>
> **Texto extraído:** [`referencias-md/Gao-2023-alce-citations.md`](../referencias-md/Gao-2023-alce-citations.md) (marker-fast; 24 páginas, 25 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Gao-2023-alce-citations.pdf`, SHA-256 `ae9868f07f0f…`
>
> **Palavras-chave** inferidas da leitura: citation quality; shortcut cases; fluency; ELI5; ASQA; post-editing; hallucination
<!-- estudo:fim -->

Artigo do EMNLP 2023 que propõe o ALCE, um *benchmark* para medir se a resposta longa de um modelo de linguagem traz citações que a sustentam; está na pesquisa como a referência de como se mede suporte e precisão de citação, e como contraste do que essa medida não verifica (o valor numérico citado).

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Enabling Large Language Models to Generate Text with Citations*. Tianyu Gao, Howard Yen, Jiatong Yu e Danqi Chen (Universidade de Princeton: Departamento de Ciência da Computação e Princeton Language and Intelligence). *Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing* (EMNLP), pp. 6465-6488, 6 a 10/12/2023 | `[V]` PDF p. 1 (rodapé) |
| Link (DOI, arXiv ou página oficial) | [arXiv 2305.14627](https://arxiv.org/abs/2305.14627). DOI do registro nos anais: não consultado `[NV]`. Código e dados em `github.com/princeton-nlp/ALCE`, citado na nota 1 da p. 1; conteúdo não aberto nesta rodada | `[V]` citação; `[NV]` conteúdo |
| PDF local | `../referencias-pdf/Gao-2023-alce-citations.pdf` (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | Artigo de conferência, publicado nos anais do EMNLP 2023. O rodapé do PDF traz os direitos da Association for Computational Linguistics. A revisão por pares é a regra da conferência `[I]`; o PDF não descreve o processo | `[V]` PDF p. 1; `[I]` |

## 2. O que foi avaliado

- **Tarefa.** Dada uma pergunta e um corpus de passagens, o sistema devolve um texto de *n* afirmações (uma por frase) e cada afirmação cita de uma a três passagens do corpus (limite de 3 citações por afirmação, nota 4 da p. 2). As passagens têm 100 palavras (p. 3). `[V]`
- **Bases.** Três conjuntos já existentes, com 1.000 exemplos sorteados do conjunto de desenvolvimento de cada um (p. 3): ASQA (perguntas factuais ambíguas, resposta longa; corpus Wikipédia de 20/12/2018, 21 milhões de passagens), QAMPARI (a resposta é uma lista de entidades; mesma Wikipédia) e ELI5 (perguntas "como/por que/o quê" de um fórum; corpus Sphere, 899 milhões de passagens, filtrado do Common Crawl). `[V]` Tabela 1, p. 2, e p. 3.
- **Quem escreveu o gabarito.** As respostas curtas de ASQA e a lista de QAMPARI vêm dos conjuntos originais. No ELI5 não há resposta curta: três "subafirmações" por pergunta são geradas por um modelo de linguagem (text-davinci-003, com 3 exemplos anotados à mão) a partir da resposta original (p. 4 e p. 14). `[V]`
- **Três dimensões** (p. 3-5). (1) Fluência: MAUVE (comparação de distribuição entre texto gerado e texto humano), usada só como verificação de sanidade e omitida no QAMPARI. (2) Correção: ASQA, revocação por correspondência exata (EM, *exact match*), isto é, fração das respostas curtas do gabarito que aparecem como subcadeia do texto; QAMPARI, precisão e revocação por correspondência exata, com "revocação-5" (conta 100% se há pelo menos 5 respostas corretas); ELI5, revocação das subafirmações, verificada por um modelo de inferência de linguagem natural (NLI, *natural language inference*), o TRUE (T5-11B). (3) Qualidade da citação: **revocação de citação** (a afirmação é 1 se, e só se, existe citação e o modelo de NLI aceita que a concatenação das passagens citadas implica a afirmação; média sobre as afirmações) e **precisão de citação** (uma citação é "irrelevante" se, sozinha, não implica a afirmação e se retirá-la não muda o suporte das demais; a precisão só vale 1 se a afirmação tem revocação 1). `[V]` pp. 3-5.
- **Sistemas.** Recuperação por GTR e DPR (Wikipédia) e BM25 (Sphere), com as 100 melhores passagens (p. 5). Geração por *prompt*, sem treino: VANILLA (as k melhores passagens no contexto), SUMM e SNIPPET (resumos ou trechos no lugar das passagens), INTERACT (o modelo pede o texto completo), INLINESEARCH (busca durante a geração), CLOSEDBOOK (sem passagens; as citações vêm depois, por similaridade, em POSTCITE) e RERANK (4 respostas amostradas; fica a de maior revocação de citação automática). `[V]` pp. 5-6.
- **Modelos.** ChatGPT (gpt-3.5-turbo-0301, contexto de 4K), ChatGPT-16K, GPT-4 (8K), LLaMA, Alpaca, Vicuna, Oasst e LLaMA-2-Chat (p. 6). `[V]`
- **Execuções.** O texto declara três execuções com sementes diferentes, com duas demonstrações sorteadas de um conjunto de quatro, exceto o RERANK do ChatGPT, que roda uma vez (pp. 15 e 17). Temperatura 0,5 para ChatGPT e GPT-4 (p. 15). Os desvios-padrão estão nas Tabelas 19 a 21 (pp. 18-20), mas as linhas do ChatGPT-16K e do GPT-4 trazem "(−)" no lugar do desvio, o que sugere execução única que o texto não declara `[I]`. `[V]`
- **Avaliação humana** (pp. 8-9 e 15-16). 100 exemplos sorteados de ASQA e de ELI5, julgados por trabalhadores de uma plataforma de anotação (pagamento médio de 20 dólares por hora) em três sistemas: ChatGPT VANILLA, ChatGPT RERANK e Vicuna-13B VANILLA. Utilidade (nota de 1 a 5), revocação de citação (as passagens citadas, juntas, sustentam a frase por inteiro?) e precisão de citação (cada citação sustenta "totalmente", "parcialmente" ou "não"). `[V]`

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| **cerca de 50%** | Fração aproximada das respostas do ELI5 sem suporte completo nas passagens citadas, segundo o modelo de NLI | melhores sistemas (ChatGPT e GPT-4) | p. 1 (resumo) e p. 2; Tabela 6, p. 7 `[V]` |
| **73,6 / 72,5** | Revocação e precisão de citação no ASQA | ChatGPT, VANILLA, 5 passagens, média de 3 execuções | Tabela 4, p. 6 `[V]` |
| **40,4** | Revocação EM no ASQA: fração das respostas curtas do gabarito que são subcadeias do texto gerado | mesma condição | Tabela 4, p. 6; definição na p. 3 `[V]` |
| **84,8 / 81,6** | Revocação e precisão de citação após o RERANK (correção EM: 40,2) | ChatGPT, ASQA, uma execução; a seleção usa a própria revocação automática | Tabela 4, p. 6; p. 17 `[V]` |
| **26,7 / 26,7** | Revocação e precisão de citação sem passagens no contexto e com citação posterior por similaridade (correção EM: 38,3) | ChatGPT, ASQA, CLOSEDBOOK com POSTCITE | Tabela 4, p. 6 `[V]` |
| **20,8 / 20,8; 20,5 / 20,9** | QAMPARI: precisão e revocação-5 de correção; revocação e precisão de citação | ChatGPT, VANILLA, 5 passagens | Tabela 5, p. 7 `[V]` |
| **12,0; 51,1 / 50,0** | ELI5: revocação das subafirmações (correção); revocação e precisão de citação | ChatGPT, VANILLA, 5 passagens | Tabela 6, p. 7 `[V]` |
| **18,6 contra 12,0** | Revocação das subafirmações no ELI5 sem passagens (CLOSEDBOOK) contra com passagens (VANILLA); a citação do CLOSEDBOOK fica em 15,5 | ChatGPT | Tabela 6, p. 7 `[V]` |
| **0,698 / 0,525** | Kappa de Cohen entre o rótulo humano e o do ALCE para revocação e precisão de citação | 100 exemplos de ASQA e de ELI5 em três sistemas; o texto não diz se o kappa é por conjunto ou agrupado `[NV]` | p. 9 `[V]` |
| **85,1% / 77,6%** | Acurácia do ALCE, tomando a anotação humana como gabarito, para revocação e precisão de citação | idem | p. 9; §G.5, p. 17 `[V]` |
| **75,6% / 66,1%** | Revocação e precisão do ALCE ao apontar citações "irrelevantes"; o artigo atribui a precisão baixa à incapacidade do NLI de ver "suporte parcial" | idem | §G.5, p. 17 `[V]` |
| **80,0%** | Acurácia do modelo de NLI contra anotação humana ao decidir se a saída implica cada subafirmação | 120 pares (40 respostas do ELI5 vezes 3 subafirmações) | Apêndice A, p. 14 `[V]` |
| **112 de 120 (93,33%)** | Subafirmações geradas pelo modelo de linguagem que um humano julgou relevantes e fiéis ao gabarito | 40 respostas do ELI5 | Apêndice A, p. 14 `[V]` |
| **99,4 / 99,4** | Atalho: devolver a primeira passagem recuperada como resposta e citá-la dá revocação e precisão de citação quase perfeitas, com MAUVE de 20,8 e correção EM de 35,1 | ASQA | Tabela 11, p. 15 `[V]` |
| **56,8%** | Cobertura das respostas curtas do ASQA pelas 5 melhores passagens (revocação@5, GTR); com 100 passagens, 78,4% | ASQA | p. 5; Tabela 12, p. 16 `[V]` |
| **48,9** | Revocação EM do ChatGPT com 5 passagens "oráculo" (aproximação construída pelos autores, cuja revocação é 78,4) | ASQA, média de 3 execuções | Tabela 19, p. 18; Tabela 12, p. 16 `[V]` |

## 4. O que é comparado

- **Muda entre os sistemas:** a forma de entregar a evidência (passagens completas, resumos, trechos, busca durante a geração, nenhuma), o número de passagens (3, 5, 10 ou 20), o modelo, o recuperador, a instrução (completa ou curta), o número de demonstrações (0, 1 ou 2) e a seleção entre quatro respostas (RERANK). `[V]` pp. 5-8 e 16-17.
- **Não muda:** os três conjuntos e os 1.000 exemplos de cada um, as passagens de 100 palavras, o modelo de NLI (TRUE) como juiz de suporte, o teto de 3 citações por afirmação e as métricas. `[V]` pp. 3-5.
- **O que o desenho isola e o que não isola.** A comparação por componente é limpa onde só uma coisa muda (por exemplo, GTR contra DPR com o mesmo modelo, Figura 4, p. 8). A comparação entre modelos mistura tamanho de contexto, ajuste por instrução e número de passagens (3 para os modelos de 2K, 5 para os de 4K), de modo que o efeito do modelo não sai sozinho `[I]`.
- **Sem condição de ontologia, de dado tabular ou de SQL.** Nenhum sistema recupera linhas de tabela. `[V]`

## 5. Limites declarados pelos autores

Seção "Limitations" (p. 10) e Apêndice E (pp. 15-16):

- o MAUVE é sensível ao comprimento e pode ser instável; o ELI5 usa subafirmações geradas automaticamente, que podem não cobrir todas as respostas possíveis, dada a natureza aberta das perguntas `[V]`;
- a qualidade da citação é limitada pela acurácia do modelo de NLI; para a precisão de citação, o modelo não detecta o "suporte parcial" e gera uma pontuação menor que a humana `[V]`;
- os conjuntos não cobrem raciocínio de vários passos, raciocínio matemático nem completar código `[V]`;
- só *prompting*: não há treino, por falta de dado supervisionado com citações `[V]`;
- as pontuações automáticas podem ser enviesadas no RERANK, que escolhe a resposta pela própria revocação automática (p. 7); por isso os autores repetem a avaliação com humanos, e a diferença entre humano e ALCE só se destaca nesse sistema (p. 9) `[V]`;
- sobre a precisão: tentar medir "suporte parcial" com o ChatGPT deu resultados ruins, e os autores deixam para trabalho futuro coletar dado supervisionado para treinar um verificador melhor (Apêndice E, p. 16) `[V]`.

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

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: avaliação empírica. Abordagem: com LLM.

O estudo cria o ALCE, um benchmark automático para avaliar respostas de LLMs que citam passagens de um corpus de recuperação. Testa sistemas com ChatGPT, GPT-4 e LLaMA em três bases de perguntas (ASQA, QAMPARI e ELI5), medindo fluência, correção e qualidade da citação.

### Conclusões do estudo

- O estudo propõe o ALCE como benchmark automático para avaliar respostas de LLMs com citações. (p. 9: «We propose ALCE, the first automatic benchmark for evaluating LLM generations with citations.»)
- Os sistemas testados ainda têm margem considerável de melhora no ALCE. (p. 9: «We explore a variety of strategies for incorporating citations in LLMs and demonstrate that current systems have considerable room for improvement on ALCE.»)
- Entre as direções de pesquisa, o texto aponta melhorar a recuperação e sua integração com LLMs. (p. 9: «Our experiments highlight a number of promising research directions, including (1) enhancing retrieval and refining retrieval integrations in LLMs»)

### Subpergunta 1: tarefas e automação

- O ALCE exige sistemas de ponta a ponta que recuperam evidências de apoio, geram a resposta e a citam. (p. 1: «ALCE collects a diverse set of questions and retrieval corpora and requires building end-to-end systems to retrieve supporting evidence and generate answers with citations.»)
- A saída do LLM é dividida em afirmações pelos limites de frase. (p. 2: «In this work, we segment LLMs’ output into statements by sentence boundaries.»)
- No INLINESEARCH, o LLM pode chamar uma busca durante a geração. (p. 5: «In INLINESEARCH, we allow LLMs to call “search” during the generation process»)
- Para cada pergunta, o sistema recupera as 100 passagens melhor ranqueadas. (p. 5: «For each question, we retrieve the top-100 passages»)

### Subpergunta 2: arquiteturas

- Segundo o texto, outros trabalhos com modelos de recuperação incorporam passagens no treino e na inferência, mas não garantem fidelidade a elas nem dão citações explícitas. (p. 1: «Retrieval-augmented LMs (Borgeaud et al., 2022; Izacard et al., 2022) incorporate retrieved passages during both training and inference, but do not guarantee faithfulness to retrieved passages or explicitly provide …»)
- A janela de contexto limitada dos LLMs só comporta um punhado de passagens. (p. 5: «One noteworthy challenge is that existing LLMs all have limited context window and thus can only fit a handful of passages»)
- Resumos e trechos permitem mais passagens no contexto, mas são compressões com perda. (p. 5: «Though SUMM/SNIPPET allows for more retrieved passages, they are lossy compressions»)
- O CLOSEDBOOK com POSTCITE tem correção forte, mas qualidade de citação fraca. (p. 7: «CLOSEDBOOK+POSTCITE delivers strong correctness but poor citation quality»)

### Subpergunta 3: papel das pessoas

- Com as citações, o usuário pode verificar as afirmações do LLM. (p. 1: «users can easily verify LLMs’ claims with the provided citations»)
- Na avaliação humana, um anotador julga se o conjunto de passagens citadas apoia a frase. (p. 8: «the annotator is given a sentence and all passages that the sentence cited, and is asked to judge whether the passages fully support the sentence»)
- O texto diz que melhorar a precisão da citação é crucial para a satisfação do usuário e reduz a necessidade de revisão humana de passagens irrelevantes. (p. 4: «Although we prioritize citation recall as it entails a well-supported and truthful answer, enhancing precision is crucial for better user satisfaction, reducing the need for human review of extraneous»)

### Subpergunta 4: qualidade e proveniência

- A recall de citação é, para cada afirmação, 0 ou 1, e a média é tomada sobre todas as afirmações da resposta. (p. 4: «We calculate the citation recall of each statement (0 or 1) and average over all statements in the model response»)
- A qualidade da citação exige que a resposta seja bem apoiada pelas passagens citadas e que nenhuma passagem irrelevante seja citada. (p. 3: «Citation quality: whether the answer is well supported by the cited passages and no irrelevant passages are cited»)
- O objetivo declarado é que os LLMs gerem texto com citações, para melhorar a correção factual e a verificabilidade. (p. 1: «In this work, our aim is to allow LLMs to generate text with citations, improving their factual correctness and verifiability»)

### Subpergunta 5: avaliação

- Os dois atalhos testados têm citação quase perfeita, mas um tem fluência baixa e o outro, correção baixa. (p. 5: «Both cases have almost-perfect citation scores, but (1) has low fluency due to its unnaturally long length compared to human answers, and (2) has low correctness due to low coverage»)
- Entre a avaliação humana e o ALCE, a concordância é substancial para recall de citação (0.698) e moderada para precisão (0.525). (p. 9: «Furthermore, the Cohen’s kappa coefficient between human and ALCE suggests substantial agreement for citation recall (0.698) and moderate agreement for citation precision (0.525)»)
- Tratando as anotações humanas como padrão-ouro, o ALCE acerta 85.1% em recall de citação e 77.6% em precisão. (p. 17: «For citation recall, ALCE achieves an accuracy of 85.1%; for citation precision, ALCE has an accuracy of 77.6%»)
- No ASQA e no ELI5, o RERANK melhora a qualidade da citação, mas o texto alerta que os escores automáticos podem ter viés, e os autores também fizeram avaliação humana. (p. 7: «We observe that RERANK leads to consistent improvement in citation quality (on ASQA and ELI5). As the automatic scores may be biased in RERANK, we also conduct human evaluation»)

### Subpergunta 6: lacunas

- Os LLMs têm dificuldade de sintetizar vários documentos no contexto sem se distrair com os irrelevantes. (p. 2: «current LLMs struggle to synthesize multiple documents in context without being distracted by irrelevant ones»)
- Treinar um modelo para incorporar citações segue difícil pela falta de dados supervisionados. (p. 10: «Training a model directly to incorporate citations remains challenging due to the lack of supervised data»)
- Julgar automaticamente se uma citação suporta só parcialmente a afirmação é difícil, pois não há modelo existente para isso. (p. 15: «However, it is challenging to conduct such evaluation automatically, as there is no existing model that can judge whether a citation “partially” supports a claim»)

### O que foi medido

- suporte completo das citações (fração de respostas sem suporte total), melhores modelos, ELI5: faltam em 50% do tempo (texto: lack complete citation support 50% of the time) (base ELI5; respostas dos modelos mais fortes segundo o resumo) (p. 1: «For example, on the ELI5 dataset, even the best models lack complete citation support 50% of the time»)
- concordância (kappa de Cohen) entre avaliação humana e ALCE, recall e precisão de citação: 0.698 (recall, substancial); 0.525 (precisão, moderada) (avaliação humana das saídas; o trecho não especifica o conjunto) (p. 9: «Furthermore, the Cohen’s kappa coefficient between human and ALCE suggests substantial agreement for citation recall (0.698) and moderate agreement for citation precision (0.525)»)
- acurácia do ALCE contra anotações humanas, recall e precisão de citação: 85.1% (recall); 77.6% (precisão) (anotações humanas como padrão-ouro (apêndice G.5); conjunto não especificado na frase) (p. 17: «For citation recall, ALCE achieves an accuracy of 85.1%; for citation precision, ALCE has an accuracy of 77.6%»)
- acurácia do modelo NLI contra anotações humanas nas sub-afirmações: 80.0% (sub-afirmações do ELI5 (apêndice A)) (p. 14: «Using the human annotations as the ground truth label, we found that the NLI model achieved an accuracy of 80.0%»)

### Antes e depois dos LLMs

- Os LLMs passaram a ser usados para buscar informação, mas suas saídas tendem a alucinar. (p. 1: «Large language models (LLMs) have emerged as a widely-used tool for information seeking, but their generated outputs are prone to hallucination»)
- Segundo o texto, benchmarks anteriores (Lee et al., 2019; Bohnet et al., 2022) diferem do ALCE, que avalia geração de texto longo. (p. 2: «Different from previous benchmarks (Lee et al., 2019; Bohnet et al., 2022), ALCE evaluates long-text generation»)

### Limites

- A métrica de fluência MAUVE é sensível ao tamanho da saída e pode dar resultados instáveis. (p. 10: «Our evaluation still has room for improvement: (1) MAUVE is found to be sensitive to output length and may provide unstable results»)
- As afirmações geradas automaticamente para o ELI5 podem não cobrir todas as respostas possíveis, por causa da natureza aberta das perguntas. (p. 10: «for the ELI5’s correctness evaluation, the automatically generated claims may not cover all possible answers due to the open-ended nature of the questions»)
- O modelo NLI não detecta suporte parcial, e por isso a precisão de citação fica abaixo da avaliação humana. (p. 10: «our citation quality evaluation is limited by the accuracy of the NLI model; for citation precision, the NLI model cannot detect the case of “partially support” and thus leads to a lower citation precision score than …»)
- Os conjuntos de dados não cobrem cenários mais difíceis, como raciocínio com vários saltos, matemática e completar código. (p. 10: «Although we believe our curated datasets closely resemble the distribution of real-world user questions, we acknowledge that they do not cover more challenging scenarios, such as multi-hop reasoning, math reasoning, and …»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
