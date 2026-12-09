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

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
