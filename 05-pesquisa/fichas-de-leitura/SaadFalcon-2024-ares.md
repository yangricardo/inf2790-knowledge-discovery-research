---
titulo: Ficha de leitura: Saad-Falcon et al. (2024), ARES: avaliação automática de RAG com juízes ajustados e PPI
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Saad-Falcon et al. (2024), ARES: avaliação automática de RAG com juízes ajustados e PPI"
description: "Artigo do NAACL 2024 que propõe o ARES, um método que ajusta juízes pequenos com dado sintético e os corrige com poucas anotações humanas (inferência amparada por predição, PPI) para pontuar e…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2311.09476"
  - resource: "https://doi.org/10.18653/v1/2024.naacl-long.20"
  - resource: ../referencias-md/SaadFalcon-2024-ares.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Saad-Falcon et al. (2024), ARES: avaliação automática de RAG com juízes ajustados e PPI

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2311.09476](https://arxiv.org/pdf/2311.09476) (endereço deduzido do número arXiv; o PDF de lá pode ser outra versão) · **DOI:** [https://doi.org/10.18653/v1/2024.naacl-long.20](https://doi.org/10.18653/v1/2024.naacl-long.20) · **Página do artigo:** [https://arxiv.org/abs/2311.09476](https://arxiv.org/abs/2311.09476)
>
> **Texto extraído:** [`referencias-md/SaadFalcon-2024-ares.md`](../referencias-md/SaadFalcon-2024-ares.md) (marker-fast; 17 páginas, 10 tabelas, 3 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/SaadFalcon-2024-ares.pdf`, SHA-256 `5a585d88f7b6…`
>
> **Palavras-chave** inferidas da leitura: retrieval-augmented generation; prediction-powered inference; synthetic training data; LM judges; context relevance; answer faithfulness; answer relevance; domain shifts
<!-- estudo:fim -->

Artigo do NAACL 2024 que propõe o ARES, um método que ajusta juízes pequenos com dado sintético e os corrige com poucas anotações humanas (inferência amparada por predição, PPI) para pontuar e ordenar sistemas de geração aumentada por recuperação (RAG); está na proposta como base de rigor do juiz de dimensões qualitativas, que o texto declara fora do semestre.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *ARES: An Automated Evaluation Framework for Retrieval-Augmented Generation Systems*. Jon Saad-Falcon, Omar Khattab, Christopher Potts (Universidade de Stanford) e Matei Zaharia (Databricks e Universidade da Califórnia em Berkeley). *Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies* (Volume 1: artigos longos), pp. 338-354, 16 a 21/06/2024 | `[V]` PDF p. 1 (rodapé) |
| Link (DOI, arXiv ou página oficial) | [arXiv 2311.09476](https://arxiv.org/abs/2311.09476). DOI dos anais: não consultado `[NV]`. Código e dados "no GitHub", sem endereço no texto extraído (pp. 1 e 2); conteúdo não aberto | `[V]` citação; `[NV]` conteúdo |
| PDF local | `../referencias-pdf/SaadFalcon-2024-ares.pdf` (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | Artigo de conferência, publicado nos anais do NAACL 2024. A revisão por pares é a regra da conferência `[I]`; o PDF não a descreve. O projeto de pesquisa começou durante um estágio na Databricks (nota da p. 1) | `[V]` PDF p. 1; `[I]` |

## 2. O que foi avaliado

- **Tarefa.** Pontuar e ordenar sistemas de RAG, componente por componente, com três classificadores binários sobre trios pergunta, passagem e resposta (p. 3): **relevância do contexto** (a passagem recuperada serve para responder à pergunta?), **fidelidade da resposta** (a resposta é fiel à passagem ou traz afirmação alucinada ou extrapolada?) e **relevância da resposta** (a resposta é pertinente, dada a pergunta e a passagem?). `[V]`
- **Entradas exigidas** (pp. 2-3): um conjunto de passagens do domínio, um conjunto humano de validação de cerca de 150 anotações ou mais ("preferência humana", com exemplos positivos e negativos) e pelo menos 5 exemplos de pergunta e resposta do domínio para o *prompt* de geração sintética. `[V]`
- **Três etapas** (pp. 3-4). (1) Um modelo gera perguntas e respostas sintéticas a partir das passagens (FLAN-T5 XXL, de 11,3 bilhões de parâmetros, p. 9) e descarta as perguntas que não recuperam a própria passagem; os negativos são "fracos" (passagem ou resposta sorteada ao acaso) e "fortes" (passagem do mesmo documento ou entre as 10 mais parecidas por BM25; resposta contraditória gerada pelo modelo). (2) Um juiz por métrica é ajustado a partir do DeBERTa-v3-Large (304 milhões de parâmetros), com uma cabeça de classificação binária e parada quando três épocas seguidas não melhoram a perda no conjunto humano de validação. (3) Os juízes pontuam uma amostra de trios de cada sistema e a PPI usa o conjunto humano para estimar o erro do juiz e produzir um intervalo de confiança (nível de 95%); os sistemas são ordenados pelo ponto médio do intervalo. `[V]`
- **Bases** (pp. 5-7). KILT (NQ, HotpotQA, FEVER e Wizards of Wikipedia, WoW) e SuperGLUE (MultiRC e ReCoRD), todas em inglês; para a fidelidade, dois conjuntos do AIS (*attributable to identified sources*), WoW e CNN/DM; os outros dois do AIS foram excluídos por tratarem de raciocínio sobre tabela (ToTTo) e de resumo de passagem (QReCC) (p. 7). `[V]`
- **Sistemas avaliados.** (a) **Sistemas simulados**: nove divisões de cada base, com taxa de acerto conhecida de 70% a 90%, de 2,5 em 2,5 pontos; os positivos são os pares originais e os negativos são passagens ou respostas sorteadas do mesmo documento da Wikipédia ou de outro (p. 5). A fidelidade não é avaliada nessas bases por falta de respostas alucinadas anotadas (p. 5). (b) **Sistemas reais** (NQ, WoW e FEVER): 3 recuperadores (BM25, *embeddings* Ada da OpenAI e ColBERTv2) vezes 3 modelos de geração (MPT-7B-Instruct, GPT-3.5-Turbo e GPT-4), mais o RAG do Facebook (DPR e BART), cada um com uma só passagem recuperada (pp. 7-8). `[V]`
- **Linhas de base** (p. 6). RAGAS na versão 0.0.18; um juiz GPT-3.5 (gpt-3.5-turbo-16k, versão de outubro de 2023) com poucos exemplos e PPI; e a "amostragem de anotações" (150 anotações por sistema simulado, 1.350 no total). `[V]`
- **Métrica.** Tau de Kendall entre o ranking verdadeiro e o do ARES, mais a acurácia do juiz em cada trio (p. 6). O texto define o tau como pares concordantes menos discordantes, sobre o total de pares, e considera tau acima de 0,9 como sucesso, em uma escala que diz ir de 0,0 a 1,0 `[V]` p. 6.
- **Número de execuções.** O texto não declara repetição com sementes diferentes nem desvio-padrão das Tabelas 1 a 6 `[V]` (ausência no texto).

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| **cerca de 150; 300; 200** | Tamanho do conjunto humano de validação: mínimo de entrada, valor dos experimentos principais e valor do AIS | método; KILT e SuperGLUE; AIS | pp. 2-3; pp. 6-7; p. 7 `[V]` |
| **tau > 0,9** | Critério de sucesso do artigo para o ranking dos sistemas | 9 sistemas simulados por base | p. 6, §4.3 `[V]` |
| **0,065 e 0,132** | Diferença média de tau entre ARES e RAGAS, em relevância de contexto e de resposta | 6 bases, sistemas simulados | p. 6; Tabela 1, p. 7 `[V]` |
| **59,9 e 14,4 pontos** | Diferença média de acurácia do juiz ao classificar o trio (contexto relevante? resposta relevante?) entre ARES e RAGAS; a introdução escreve 59,3 para o primeiro | 6 bases | p. 6; p. 2 `[V]` |
| **0,06** | Diferença média de tau contra o juiz GPT-3.5 com poucos exemplos e PPI (as duas métricas juntas) | 6 bases | p. 6 `[V]` |
| **0,08; 78%** | Vantagem de tau sobre a amostragem de anotações (150 anotações por sistema, 1.350 ao todo) usando 78% menos anotações | 6 bases | p. 6 `[V]` |
| **Tabela 3, com 150 anotações: 0,72 / 1,0; 0,83 / 0,89; 0,72 / 0,83** | Tau (contexto / resposta) por base (NQ; MultiRC; ReCoRD) conforme o número de anotações do PPI; com 400: 1,0 / 1,0; 0,89 / 0,94; 0,89 / 0,94; com 25: 0,44 / 0,89; 0,56 / 0,44; 0,44 / 0,56 | sistemas simulados; ARES com PPI | p. 15 `[V]` |
| **Tabela 4** | Tau com 500 rótulos do GPT-4 no lugar das anotações humanas: NQ 0,78 / 1,0, ReCoRD 0,78 / 0,72, MultiRC 0,89 / 0,78 (com humano: 0,94 / 1,0; 0,83 / 0,89; 0,94 / 0,89). A legenda diz queda de 0,05 a 0,30 | sistemas simulados | p. 15 `[V]` |
| **0,478 contra 0,458; 0,835 contra 0,859** | Proporção de respostas fiéis prevista pelo ARES contra a proporção verdadeira (WoW; CNN/DM), "dentro de 2,5 pontos"; acurácia do juiz de 62,5% e 84,0%; 707 e 510 exemplos; 200 anotações humanas | AIS | Tabela 2, p. 7 `[V]` |
| **Tabela 5** | Sistemas reais, tau de contexto e de resposta em NQ, WoW e FEVER: ARES com PPI 1,0 / 0,91 / 0,82 e 0,96 / 1,0 / 1,0; RAGAS 0,82 / 0,73 / 0,73 e 0,82 / 0,82 / 0,87. O texto diz médias de 0,91 e 0,97 | 10 sistemas por base | p. 16; p. 8 `[V]` |
| **95%; 7,4 e 6,1 pontos** | Cobertura empírica do intervalo de confiança do PPI (o valor verdadeiro médio cai dentro "mais de 95% das vezes") e largura média do intervalo, em pontos percentuais (contexto; resposta) | sistemas reais | p. 8 `[V]` |
| **Tabela 6** | Juiz ajustado em uma base e usado em outra (mudança de tipo de pergunta, de documento ou dos dois): tau de 0,78 a 1,0 com PPI de 300 anotações; a acurácia do juiz cai a 28,4% (resposta, NQ para FEVER), 22,6% (resposta, FEVER para NQ) e 29,1% (contexto, NQ para ReCoRD) | sistemas simulados | p. 16 `[V]` |
| **0,33; 0,28; 0,38** | Tau do juiz ajustado em NQ aplicado a outro idioma (XGLUE), a código (CodeSearchNet) e a extração de entidades (T-Rex); o texto diz "nas duas métricas" e não informa se há PPI `[NV]` | transferência drástica | p. 8 `[V]` |
| **15,0% a 36,4%** | Acurácia do RAGAS ao classificar a relevância do contexto nas 6 bases; a do ARES vai de 67,8% a 92,3% | sistemas simulados | Tabela 1, p. 7 `[V]` |

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

PPI é inferência apoiada em predição (*prediction-powered inference*). Rótulos em inglês, como impressos.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Figura 1 (2d9cac45)](../referencias-md/imagens/2d9cac45200ddde2.png)](../referencias-md/imagens/2d9cac45200ddde2.png) | 4 | Figura 1 (`2d9cac45`) | as três etapas do ARES em sequência, com um ícone sobre cada caixa | `[V]` três caixas ligadas por setas da esquerda para a direita: laranja, "Step #1: LLM Generation of Synthetic Dataset: Generate synthetic queries and answers from in-domain passages" (ícone de documentos); azul, "Step #2: Preparing LLM Judges: Train LLM judges with synthetic data" (ícone de rede); verde, "Step #3: Ranking RAG Systems with Confidence Intervals: Use LLM judges to evaluate RAG systems with PPI + human labels" (ícone de barras com uma estrela). A figura não mostra as três entradas exigidas (conjunto de passagens, conjunto humano de validação, exemplos de poucos disparos), que a legenda cita. Sem números | o texto e a legenda descrevem as mesmas três etapas e as três entradas; no texto extraído a tabela da figura saiu truncada ("Step : Prep", "es"), então os nomes completos das etapas só estão na imagem |

## 4. O que é comparado

- **Muda:** o tipo de juiz (ajustado em dado sintético; modelo comercial com poucos exemplos; RAGAS, com *prompts* fixos), o uso ou não do PPI (a linha "juiz do ARES" sem PPI contra "ARES") e a fonte da anotação do PPI (humana contra 500 rótulos do GPT-4). `[V]` pp. 6-7 e 15.
- **Não muda:** os sistemas simulados e seus rótulos, a métrica (tau de Kendall), o conjunto humano (300 anotações no ARES e no juiz GPT-3.5 com PPI, p. 7). `[V]`
- **O que o desenho não isola.** O RAGAS não recebe anotação humana alguma, e o ARES recebe 300; a diferença de 0,132 de tau mistura o juiz e a calibração humana. Só a comparação entre o juiz do ARES com e sem PPI isola o efeito do PPI `[I]`. O próprio artigo atribui o ganho sobre o RAGAS ao conjunto "técnicas de domínio para *prompt* e treino" e ao PPI (p. 6).
- **A validação principal usa sistemas simulados.** Os 9 sistemas de cada base não são sistemas de RAG: são divisões do conjunto com positivos originais e negativos sorteados (p. 5). Só a Tabela 5 usa sistemas reais, com uma passagem recuperada por pergunta (p. 8). `[V]`

## 5. Limites declarados pelos autores

Seção "Limitations" (p. 9) e §5.4 (p. 8):

- as anotações do conjunto humano em geral exigem quem conheça o domínio; em domínios especializados como direito, medicina e finanças, "podem exigir anotadores com especialização" `[V]`;
- o custo computacional: o DeBERTa-v3-Large e o FLAN-T5-XXL pedem GPUs de cerca de 32 GB, e o ajuste e a geração levam horas `[V]`;
- todas as bases são em inglês; o uso em outros idiomas é trabalho futuro, com outros modelos para o juiz e para a geração sintética `[V]`;
- o juiz não generaliza em mudanças drásticas: troca de idioma, de texto para código e de recuperar texto para extrair entidades, páginas ou citações, e cada caso exige passagens do domínio e exemplos novos (p. 8) `[V]`;
- a fidelidade não é avaliada em KILT e SuperGLUE, por falta de respostas alucinadas anotadas (p. 5) `[V]`;
- trabalhos futuros que o texto lista: GPT-4 no lugar de humanos, dado sintético mais robusto, *logits* do juiz para estreitar os intervalos e juízes maiores (pp. 8-9) `[V]`.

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

- Tipo: método ou sistema. Abordagem: com LLM.
- Não trata de: qualidade e proveniência.

O estudo apresenta o ARES, um framework que treina juízes leves com dados sintéticos gerados por LLM e usa inferência assistida por predição (PPI) com algumas centenas de anotações humanas para avaliar sistemas RAG. Os testes usam conjuntos do KILT, do SuperGLUE e do AIS, com sistemas simulados e sistemas RAG reais.

### Conclusões do estudo

- O ARES pode avaliar separadamente cada componente de um sistema RAG e exige poucas anotações humanas. (p. 8: «ARES can evaluate each component of a RAG system separately to help improve system understanding and create targeted solutions, and it requires only minimal human annotations.»)
- Nos experimentos do estudo, o ARES pontua e ranqueia sistemas RAG com precisão nas três dimensões avaliadas. (p. 8: «we found that ARES can accurately score and rank RAG systems based on context relevance, answer faithfulness, and answer relevance scores»)
- O texto recomenda explorar o uso do ARES em outros idiomas. (p. 9: «Future work should explore how ARES can be employed in other languages by utilizing»)

### Subpergunta 1: tarefas e automação

- O ARES gera consultas e respostas sintéticas a partir dos trechos do corpus, com LLMs geradores. (p. 3: «We generate synthetic queries and answers from the corpus passages using generative LLMs.»)
- As consultas sintéticas são filtradas: só fica a que o próprio retriever devolve como primeiro resultado o trecho de origem. (p. 3: «We then filter out low-quality queries by testing if a given query can retrieve its original passage as the top result using its retriever.»)
- A média dos rótulos dos juízes em cada tripla dá o desempenho do sistema RAG. (p. 4: «By averaging the individual predicted labels for each in-domain triple, we calculate the RAG system performance across»)

### Subpergunta 2: arquiteturas

- Os juízes são modelos leves, ajustados com um objetivo de aprendizado contrastivo. (p. 2: «These judges are lightweight models fine-tuned against a contrastive learning objective.»)
- Para cada métrica há um LLM separado, com uma cabeça classificadora binária, ajustado para separar exemplos positivos e negativos. (p. 3: «For each metric, a separate LLM with a binary classifier head is fine-tuned to classify positive and negative examples.»)
- Os juízes ajustados permitem ranquear sistemas RAG sem depender de APIs externas. (p. 5: «Our fine-tuned LLM judges allow us to rank RAG systems without relying on external APIs»)

### Subpergunta 3: papel das pessoas

- O ARES usa um conjunto pequeno de anotações humanas para calcular os intervalos de confiança. (p. 2: «PPI utilizes a small set of human annotated datapoints for computing its confidence intervals; we designate this annotated set as our human preference validation set,»)
- As anotações humanas do ARES costumam exigir um anotador familiarizado com o domínio da aplicação. (p. 9: «These annotations often require an annotator familiar with the RAG system’s domain»)
- Em domínios especializados, como direito, medicina e finanças, pode ser preciso anotadores com especialização. (p. 9: «more specialized domains, such as law, medicine, and finance, may require annotators with specialized expertise.»)

### Subpergunta 5: avaliação

- Em triplas query-passage-answer, o juiz do ARES prevê relevância do contexto e da resposta com mais precisão que o RAGAS. (p. 6: «the LLMjudge is substantially more accurate than RAGAS at predicting context relevance and answer relevance of a query-passage-answer triple.»)
- Abaixo de cerca de 100 a 150 anotações humanas, o ARES não distingue bem os sistemas alternativos. (p. 15: «We find that below about 100-150 datapoints in the human preference validation set, ARES cannot meaningfully distinguish between the alternate RAG systems based on»)
- Com rótulos do GPT-4 no lugar dos humanos, a tau de Kendall caiu na maioria dos casos, de 0,05 a 0,30. (p. 15: «While GPT-4 generated labels decreased Kendall’s tau in most settings by 0.05 to 0.30, the ability to cheaply»)
- Em aplicações reais de RAG, o ARES ranqueou com tau médio de 0,91 para relevância do contexto e 0,97 para relevância da resposta. (p. 8: «In Table 5, we found that ARES can reliably score and rank RAG systems in real-world applications, averaging a Kendall’s tau of 0.91 for context relevance and 0.97 for answer relevance.»)

### Subpergunta 6: lacunas

- O texto aponta como em aberto o uso do ARES em outros idiomas. (p. 9: «Future work should explore how ARES can be employed in other languages by utilizing»)
- Os juízes não generalizam quando a mudança de domínio é mais drástica, como trocar o idioma. (p. 8: «LLM judges are unable to generalize when making more drastic shifts in domain, such as: switching languages (e.g. English to»)
- Com um juiz treinado em NQ, a tau de Kendall foi 0,33 no conjunto XGLUE, usado para testar a transferência entre idiomas. (p. 8: «To test cross-lingual transfer, we used the XGLUE datasets (Liang et al., 2020); a LLM judge fine-tuned on NQ achieved a Kendall’s tau of 0.33 over both context relevance and answer relevance scoring for XGLUE.»)

### O que foi medido

- Acurácia de previsão do juiz ajustado do ARES menos a do RAGAS, em relevância do contexto e da resposta, em sistemas simulados: 59,9 pontos percentuais acima do RAGAS (contexto); 14,4 pontos acima (resposta) (conjuntos de KILT e SuperGLUE com sistemas simulados) (p. 6: «context relevance, ARES with a fine-tuned LLM-judge is 59.9 percentage points higher than RAGAS while for answer relevance, our system is 14.4 percentage points higher than RAGAS.»)
- Erro na estimativa de taxa de alucinação no AIS: dentro de 2,5 pontos de acurácia do valor correto (conjuntos WoW e CNN/DM do AIS) (p. 7: «We found that ARES can effectively score the AIS datasets, getting within 2.5 accuracy points of the correct scores.»)
- Tau de Kendall no ranqueamento de sistemas RAG reais, em relevância do contexto e da resposta: 0,91 (contexto) e 0,97 (resposta), em média (aplicações reais de RAG) (p. 8: «In Table 5, we found that ARES can reliably score and rank RAG systems in real-world applications, averaging a Kendall’s tau of 0.91 for context relevance and 0.97 for answer relevance.»)
- Tau de Kendall de juiz treinado em NQ aplicado a busca de código (CodeSearchNet): 0,28 (transferência de texto para código) (p. 8: «To test text-to-code, we used CodeSearchNet (Husain et al., 2019); an LLM judge fine-tuned on NQ achieved a Kendall’s tau of 0.28 over both context relevance and answer relevance scoring for»)
- Diferença de tau de Kendall ao trocar rótulos humanos por rótulos do GPT-4: queda de 0,05 a 0,30 na maioria dos casos (pseudo sistemas RAG com rótulos do GPT-4) (p. 15: «While GPT-4 generated labels decreased Kendall’s tau in most settings by 0.05 to 0.30, the ability to cheaply»)

### Antes e depois dos LLMs

- Segundo o texto, a avaliação por modelo é uma estratégia barata para testar a qualidade de saídas generativas. (p. 1: «Model-based evaluation is an inexpensive strategy to test generative output quality (Zheng et al., 2023).»)
- Segundo o texto, as estratégias atuais de avaliação por modelo usam um conjunto fixo de prompts escritos à mão, pouco adaptável a novos contextos. (p. 1: «Unfortunately, such strategies currently rely for evaluation on a fixed set of heuristically hand-written prompts, offering little»)
- Segundo o texto, as duas estratégias antigas, anotar à mão ou coletar preferências humanas, exigem muita expertise e custo alto de anotação. (p. 1: «Unfortunately, both of these strategies demand high expertise and impose considerable annotation costs.»)

### Limites

- Depende de um conjunto pequeno de anotações humanas, de cerca de 150 a 300 exemplos, que às vezes exige anotador especializado. (p. 9: «ARES relies on a small set of annotations in the human preference validation set (roughly 150-300 datapoints but more is better).»)
- Exige GPUs com cerca de 32 GB de memória e horas de processamento para ajustar os juízes e gerar os dados. (p. 9: «In ARES, DeBERTa-v3-Large (304M) and FLAN-T5-XXL (11.3B) required GPUs with about 32GB of memory to run, taking several hours»)
- Todos os conjuntos usados são em inglês, uma língua com muitas anotações disponíveis. (p. 9: «Additionally, all of the datasets used in our evaluation of ARES are in English, a well-resourced language with abundant annotations.»)
- Os juízes não generalizam quando a mudança de domínio é mais drástica, como trocar o idioma. (p. 8: «LLM judges are unable to generalize when making more drastic shifts in domain, such as: switching languages (e.g. English to»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
