---
titulo: "Curadoria de Dados Moderna"
title: "Curadoria de Dados Moderna: nota interna de estado da arte"
sidebar_label: "Interno-2026-curadoria-de-dados-moderna"
type: Extracted Text
resource: "../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf"
sources:
  - resource: ../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf
generated:
  by: pdf_para_markdown.py
  at: 2026-11-18
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf"
pdf-local: ../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf
pdf-versionado: sim
pdf-drive: "https://drive.google.com/file/d/14hziJuwjRpBkjT2aMaUBBBrHRJZFgcXT/view"
url-inferida: nao
sha256-pdf: ca79554cb900b78950d797d1f8582bf099718b1f90b2f6e264b52b36fcfe6481
paginas: 25
paginas-com-texto: 25
imagens-unicas: 2
paginas-com-tabela-em-colunas: []
tabelas-html: 10
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-11-18
---

# Curadoria de Dados Moderna: nota interna de estado da arte

> **PDF (sem endereço original; fica no repositório):** [Interno-2026-curadoria-de-dados-moderna.pdf](../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf) · **Cópia no Drive (acesso restrito):** [abrir](https://drive.google.com/file/d/14hziJuwjRpBkjT2aMaUBBBrHRJZFgcXT/view) · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (25 páginas); 2 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 10 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf#page=1)*

## Estado da Arte na Curadoria de Dados: Métodos, Tecnologias e Arquiteturas para Sistemas Analíticos e Inteligência Artificial

## A Inversão de Paradigma: Da Engenharia Centrada em Modelos à Curadoria Centrada em Dados

A evolução contemporânea da inteligência artificial (IA) e da engenharia de sistemas analíticos atravessa uma reestruturação epistemológica profunda: a transição do paradigma centrado no modelo (model-centric AI) para o paradigma centrado nos dados (data-centric AI — DCAI) 1 . Durante mais de uma década, o ciclo de vida convencional da aprendizagem automática tratou os conjuntos de dados como artefactos estáticos e imutáveis, concentrando os esforços de investigação na arquitetura de redes neuronais, na otimização de hiperparâmetros e no aumento da escala computacional 3 . Contudo, a maturação e a convergência das arquiteturas baseadas em Transformers demonstraram que os ganhos marginais obtidos exclusivamente através de modificações arquiteturais atingiram um patamar de rendimentos decrescentes, deslocando o estrangulamento do desempenho para a qualidade, a representatividade e a topologia dos dados de entrada 2 .

Na sua formulação formal, a IA centrada em dados organiza-se segundo uma taxonomia orientada a objetivos que abrange todo o ciclo de vida informacional, dividida em três missões estruturais: o desenvolvimento de dados de treino (training data development), o desenvolvimento de dados de inferência (inference data development) e a manutenção contínua de dados (data maintenance) 2 . Esta estruturação não se limita a dados não estruturados de texto ou imagem; estende-se de forma crítica a dados tabulares — onde a seleção e a geração de variáveis (feature selection e feature generation) recorrem hoje a abordagens de aprendizagem por reforço e modelos generativos para transformar o espaço de representação 7 —, a dados em grafos (cobrindo recolha, exploração, melhoria, utilização e manutenção) 2 e a ambientes de computação na periferia (Edge Machine Learning), onde limitações severas de largura de banda e armazenamento exigem dimensões específicas de avaliação e mitigação de qualidade de dados na origem9 .

Paralelamente, observa-se uma convergência interdisciplinar entre a engenharia de aprendizagem automática e os princípios clássicos dos estudos arquivísticos e da curadoria digital 10 . Historicamente definida como a atividade de manter e acrescentar valor a dados de investigação digitais para utilização atual e futura, a curadoria digital fornece quadros teóricos rigorosos para lidar com problemas de proveniência, representatividade, integridade e ética que a comunidade de aprendizagem automática frequentemente negligenciou em favor de métricas estritas de precisão 10 . O trabalho sobre dados envolveu historicamente competências

*[página 2 do PDF](../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf#page=2)*

tácitas subvalorizadas na literatura científica, mas avaliações empírica e metodologicamente estruturadas sobre 25 conjuntos de dados de aprendizagem automática demonstram a viabilidade de operacionalizar rubricas e ferramentas arquivísticas diretamente nos fluxos de construção de datasets 10 .

Esta sistematização deu origem a duas tendências de segunda ordem na engenharia de dados moderna. A primeira é a padronização da avaliação de algoritmos de curadoria através de suítes de referência como o DataPerf, que avalia técnicas centradas em dados através de visão computacional, fala, aquisição de amostras, depuração (debugging) e desenho de prompts para modelos de difusão, mantendo a arquitetura do modelo fixa 2 . A segunda é a emergência do desenvolvimento automático centrado em dados (Automatic Data-Centric Development — ) e de sistemas de investigação autónoma como o DataMaster, que procuram automatizar o escalonamento e a execução de tarefas de engenharia de dados que antes exigiam intervenção manual intensiva de especialistas de domínio 2 . Contudo, a literatura alerta também para o risco de um foco exclusivamente centrado em dados negligenciar as formas intrincadas como as dinâmicas internas de otimização dos modelos interagem com a estrutura estatística das amostras, apontando para a necessidade de um co-design holístico entre conjunto de dados e modelo (dataset-model co-design) 11 .

## Curadoria em Escala Web para Modelos Fundacionais: Filtragem, Deduplicação e Mistura

O pré-treino de Grandes Modelos de Linguagem (LLMs) e de Modelos de Linguagem e Visão (VLMs) exige hoje o processamento de múltiplos biliões — ou triliões ( ), na escala curta anglo-saxónica — de tokens extraídos de repositórios públicos como o Common Crawl 5 . Durante anos, as receitas exatas de filtragem, deduplicação e mistura de fontes foram tratadas como segredos comerciais rigorosamente guardados por laboratórios proprietários, mesmo quando os pesos dos modelos eram disponibilizados publicamente 5 . A resposta científica a esta assimetria materializou-se na criação de pipelines de curadoria totalmente abertos, reprodutíveis e validados por estudos sistemáticos de ablação, destacando-se os ecossistemas FineWeb (desenvolvido pela Hugging Face através da biblioteca datatrove) 5 , Dolma (desenvolvido pelo Allen Institute for AI — AI2) 14 e NeMo Curator (desenvolvido pela NVIDIA) 18 .

## Arquitetura de Pipelines de Pré-Treino e Filtragem Orientada por Modelos

A construção do conjunto de dados FineWeb ilustra a complexidade da engenharia de curadoria contemporânea. Extraído a partir de 96 snapshots do Common Crawl (abrangendo dados desde 2013 até às atualizações incrementais de 2025, expandindo-se de 15 triliões de tokens e 44 TB em disco na versão inicial para mais de 18,5 triliões de tokens na versão 1.4.0), o FineWeb fornece volume suficiente para treinar um modelo ótimo segundo as leis de escala de Chinchilla com mais de 500 mil milhões de parâmetros 5 . Utilizando a biblioteca datatrove — desenhada para escalar horizontalmente em milhares de núcleos de CPU — e validando cada

*[página 3 do PDF](../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf#page=3)*

decisão através de modelos de ablação treinados com a biblioteca nanotron (avaliados a cada 1.000 passos de treino com baixa variância entre amostragens), os investigadores selecionaram e afinaram um conjunto restrito de filtros heurísticos a partir de mais de cinquenta filtros candidatos da literatura 5 . O resultado superou sistematicamente corpora de referência anteriores, como C4, The Pile, RefinedWeb, SlimPajama, RedPajama2 e Dolma-v1.6 5 . A evolução mais significativa na filtragem de pré-treino reside na passagem de heurísticas léxicas (como contagem de palavras, rácio de URLs, caracteres não alfanuméricos ou fração de linhas repetidas) 21 para a filtragem semântica baseada em classificadores neuronais e anotações sintéticas. Inspirado pela evidência de que dados com estrutura pedagógica aceleram a aquisição de capacidades de raciocínio, o subconjunto FineWeb-Edu aplicou um classificador personalizado treinado para pontuar o valor educativo de documentos web, isolando subconjuntos de 5,4 triliões de tokens (conteúdo educativo elevado) e 1,3 triliões de tokens (conteúdo educativo muito elevado) 5 . Modelos treinados neste subconjunto demonstram saltos substanciais de desempenho em benchmarks intensivos em conhecimento e raciocínio académico, como MMLU e ARC 5 , levando à adoção industrial de classificadores equivalentes acelerados por GPU, como o nemocurator-fineweb-nemotron-4-edu-classifier e modelos de qualidade baseados na arquitetura DeBERTa (nvidia/quality-classifier-deberta) 21 . Na frente multilingue, a transição do FineWeb para o FineWeb-2 demonstrou que a aplicação cega de heurísticas calibradas para a língua inglesa degrada severamente línguas com morfologias ou sistemas de escrita distintos 24 . O FineWeb-2 adaptou individualmente o pipeline de curadoria — compreendendo identificação de idioma, deduplicação global, filtragem de qualidade e anonimização de informação pessoal identificável (PII) — a mais de 1.000 línguas, disponibilizando dados filtrados para 1.893 pares língua-escrita identificados por códigos ISO 639-3 24 . Adicionalmente, demonstrou-se que a reidratação controlada de dados após a deduplicação global e a aplicação de filtragem baseada em representações de embeddings textuais (focada em documentos estruturados e ricos em conhecimento através de 20 línguas, incluindo o português) elevam significativamente a eficiência de aprendizagem em regimes de repetição de tokens 26 .

De forma complementar, o ecossistema Dolma da AI2 formalizou a curadoria em operações modulares de filtragem (qualidade e conteúdo), deduplicação ao nível do parágrafo e fuzzy via MinHash, e mistura ponderada de fontes (source mixing) 17 . Evoluindo dos 3 triliões de tokens originais para aproximadamente 9,3 triliões de tokens no Dolma 3 (integrando páginas web, PDFs científicos, bases de código e matemática para o treino do modelo OLMo 3) 14 , esta linha de investigação culminou na criação da suíte DataDecide 30 . Ao avaliar 25 receitas de pré-treino distintas através de 30.000 checkpoints de LLMs, o DataDecide provou empiricamente que o efeito composto da filtragem de qualidade, da deduplicação e da proporção de mistura de domínios governa a trajetória de capacidade do modelo muito antes da saturação dos pesos 27 . Na fase de pós-treino (Supervised Fine-Tuning — SFT), fluxos como o Dolci Think SFT estruturam a curadoria em quatro etapas rigorosas: recolha de prompts e geração de traços de raciocínio (reasoning traces), filtragem de qualidade, mistura de dados e descontaminação rigorosa contra conjuntos de teste para evitar fugas de avaliação (data leakage) 28 .

*[página 4 do PDF](../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf#page=4)*

## A Tríade da Deduplicação e o Salto de Eficiência por GPU

A presença de dados duplicados ou quase duplicados em corpora de escala web induz memorização severa, desperdiça orçamento computacional (FLOPs) e enviesa a distribuição aprendida pelo modelo 32 . O estado da arte estrutura a remoção de redundância em três níveis progressivos de complexidade algorítmica e profundidade semântica: deduplicação exata, deduplicação difusa (fuzzy) e deduplicação semântica 18 .

Na base da pirâmide encontra-se a deduplicação exata, que calcula hashes criptográficos (tipicamente MD5) sobre o conteúdo textual ou binário de cada documento para identificar e remover cópias idênticas carácter a carácter 18 . Embora possua velocidade extrema e escalabilidade ilimitada, falha perante alterações mínimas de formatação, cabeçalhos dinâmicos ou pequenos erros tipográficos 18 . O segundo nível, a deduplicação difusa (fuzzy deduplication), recorre à geração de assinaturas estatísticas MinHash combinadas com Locality-Sensitive Hashing (LSH) e algoritmos de componentes conexas em grafos para detetar documentos quase duplicados (tipicamente em torno de 80% de similaridade de Jaccard sobre n-gramas de caracteres, utilizando configurações como char\_ngrams=24, num\_bands=20 e minhashes\_per\_band=13, ou 260 hashes distribuídos em 20 buckets) 18 . Historicamente, a execução de MinHash+LSH e de filtragem em escala de múltiplos terabytes representava um estrangulamento severo em clusters de CPU. A introdução de arquiteturas aceleradas por GPU — como o NVIDIA NeMo Curator, reescrito na sua versão 1.x sobre um motor distribuído baseado em Ray (RayClient e XennaExecutor) aliado a operações de dataframes em GPU via Dask e RAPIDS/cuDF 19 — transformou a economia deste processo. Ao processar os 8 TB do corpus RedPajama v2, a deduplicação difusa acelerada em 8 GPUs NVIDIA A100 reduz o tempo de execução de 120 horas (num cluster de 256 núcleos de CPU, a um custo horário agregado de \$36,00/hora) para apenas 7,5 horas (a um custo horário agregado de \$65,54/hora nas GPUs), alcançando um ganho de velocidade (speedup) de 16x, uma redução de 40% no custo total de propriedade (TCO) e uma queda no custo computacional direto de \$4.320,00 para \$491,55 (uma poupança direta de 88,6%) 21 . Ganhos de magnitude semelhante verificam-se na deduplicação exata de 1 TB de dados — onde o tempo cai de 8 horas (em 64 núcleos de CPU) para 0,5 horas (em 4 GPUs A100), representando igualmente um speedup de 16x — e na filtragem de qualidade sobre 100 GB de texto, que passa de 2 horas (em 32 núcleos de CPU) para 0,2 horas (em 2 GPUs A100), equivalente a uma aceleração de 10x 21 .

O terceiro e mais avançado nível é a deduplicação semântica, formalizada pelo algoritmo SemDeDup (Abbas et al.) 32 . Métodos léxicos como MD5 ou MinHash são incapazes de identificar paráfrases, traduções ou imagens capturadas sob ângulos ligeiramente distintos que partilham exatamente o mesmo significado semântico 18 . O SemDeDup supera esta limitação extraindo representações vetoriais (embeddings) de cada exemplo através de modelos fundacionais pré-treinados — utilizando codificadores como CLIP para dados multimodais/imagens ou modelos de linguagem como OPT, EmbeddingGemma, all-MiniLM-L6-v2 e pipelines baseados em vLLM (VLLMEmbeddingModelStage) para texto 21 . Como o cálculo da similaridade de cosseno par-a-par em conjuntos de milhares de milhões de

*[página 5 do PDF](../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf#page=5)*

exemplos é computacionalmente intratável ( ), o SemDeDup particiona primeiro o espaço de embeddings em grupos (por exemplo, clusters) através do algoritmo K-means 32 . Em implementações industriais de grande escala sobre ficheiros Parquet, o ajuste dos centróides do K-means é frequentemente realizado sobre uma fração amostral configurável dos dados (ex.: kmeans\_fit\_data\_fraction=0.1, ou 10% dos ficheiros gerados, mantendo apenas uma matriz contígua float32 na memória da GPU), atribuindo-se posteriormente todos os documentos aos respetivos clusters 35 . Dentro de cada cluster, calcula-se então a similaridade de cosseno entre todos os pares, removendo os exemplos cuja distância seja inferior a um limiar (eps) e retendo apenas um representante por grupo semântico 18 .

A aplicação do SemDeDup a conjuntos de dados de escala web revelou que 50% das imagens no corpus LAION (LAION-440M) possuíam pelo menos um duplicado semântico 39 . A remoção de 50% do conjunto de treino através deste método não causou perda de desempenho após a convergência, duplicou a velocidade de aprendizagem (alcançando o mesmo desempenho 2x mais rápido) e melhorou a generalização fora da distribuição (out-of-distribution — OOD), consumindo em GPU apenas o equivalente a 0,29 de uma única época de treino (0,91% do custo total de treino do modelo) 39 . No corpus textual C4, o SemDeDup superou métodos anteriores de deduplicação léxica (NearDup) com ganhos de eficiência de 15% 32 . Este paradigma evoluiu ainda para abordagens híbridas como o método D4 (que combina deduplicação semântica com seleção guiada por protótipos) 40 , Swift Cross-Dataset Pruning (SCDP, utilizando mediana geométrica sobre embeddings TF-IDF) 33 e soft deduplication, que preserva a integridade do conjunto de dados mas reduz seletivamente o peso de amostragem de exemplos com elevada probabilidade de ocorrência medida por modelos de n-gramas 33 .

<table>
<tr><th>Dimensão de</th><th>Deduplicação</th><th>Deduplicação</th><th>Deduplicação</th></tr>
<tr><td>Análise</td><td>Exata</td><td>Difusa (Fuzzy)</td><td>Semântica</td></tr>
<tr><td></td><td></td><td></td><td>(SemDeDup)</td></tr>
<tr><td>Mecanismo</td><td>Hashing</td><td>Assinaturas</td><td>Extração de</td></tr>
<tr><td>Algorítmico</td><td>criptográfico</td><td>estatísticas</td><td>embeddings via</td></tr>
<tr><td>Principal</td><td>determinístico</td><td>MinHash sobre</td><td>modelos</td></tr>
<tr><td></td><td>(MD5) sobre o</td><td>n-gramas +</td><td>fundacionais (CLIP,</td></tr>
<tr><td></td><td>conteúdo bruto 18 .</td><td>Locality-Sensitive</td><td>OPT, vLLM) +</td></tr>
<tr><td></td><td></td><td>Hashing (LSH) e</td><td>clustering K-means</td></tr>
<tr><td></td><td></td><td>grafos de</td><td>+ similaridade de</td></tr>
<tr><td></td><td></td><td>componentes</td><td>cosseno</td></tr>
<tr><td></td><td></td><td>conexas 18 .</td><td></td></tr>
<tr><td></td><td></td><td></td><td>intra-cluster ( ) 18 .</td></tr>
<tr><td>Alvo de</td><td>Cópias idênticas</td><td>Quase-duplicados</td><td>Conteúdo com</td></tr>
</table>

*[página 6 do PDF](../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf#page=6)*

<table>
<tr><th>Redundância</th><th>carácter a carácter</th><th>(~80% similaridade)</th><th>significado</th></tr>
<tr><td></td><td>ou ficheiros</td><td>com variações de</td><td>equivalente mas</td></tr>
<tr><td></td><td>binários iguais 18 .</td><td>formatação,</td><td>expressão lexical ou</td></tr>
<tr><td></td><td></td><td>cabeçalhos ou</td><td>visual distinta</td></tr>
<tr><td></td><td></td><td>pequenos erros</td><td>(paráfrases,</td></tr>
<tr><td></td><td></td><td>tipográficos 18 .</td><td>traduções,</td></tr>
<tr><td></td><td></td><td></td><td>perspetivas</td></tr>
<tr><td></td><td></td><td></td><td>visuais) 18 .</td></tr>
<tr><td>Modalidades</td><td>Texto e ficheiros</td><td>Texto (escalável até</td><td>Texto, Imagem e</td></tr>
<tr><td>Suportadas</td><td>binários 34</td><td>à ordem dos</td><td>Vídeo (escalável até</td></tr>
<tr><td></td><td></td><td>petabytes) 34 .</td><td>à ordem dos</td></tr>
<tr><td></td><td></td><td></td><td>terabytes devido ao</td></tr>
<tr><td></td><td></td><td></td><td>custo de inferência</td></tr>
<tr><td></td><td></td><td></td><td>de embeddings) 34 .</td></tr>
<tr><td>Desempenho e</td><td>1 TB processado em</td><td>8 TB (RedPajama</td><td>Custo de execução</td></tr>
<tr><td>Economia</td><td>0,5 horas com 4x</td><td>v2) em 7,5 horas (</td><td>com 50k clusters</td></tr>
<tr><td>Computacional</td><td>GPUs A100 vs. 8</td><td>491, 55)𝑐𝑜𝑚8𝑥𝐺𝑃𝑈𝑠𝐴1</td><td>equivale a 0,29</td></tr>
<tr><td></td><td>horas em CPU de</td><td>4.320,00) em CPU</td><td>épocas de treino</td></tr>
<tr><td></td><td>64 núcleos</td><td>de 256 núcleos</td><td>(0,91% do treino</td></tr>
<tr><td></td><td>(speedup de 16x) 21 .</td><td>(speedup de 16x,</td><td>total); poda 50% do</td></tr>
<tr><td></td><td></td><td>TCO -40%) 21 .</td><td>LAION duplicando a</td></tr>
<tr><td></td><td></td><td></td><td>velocidade de</td></tr>
<tr><td></td><td></td><td></td><td>treino e gera 15%</td></tr>
<tr><td></td><td></td><td></td><td>de ganho no C4 39 .</td></tr>
</table>

## Curadoria Multimodal, Aprendizagem Contrastiva e Seleção Conjunta de Lotes

No domínio multimodal, a curadoria deixou de avaliar modalidades isoladamente para otimizar o alinhamento entre representações visuais e textuais. O benchmark DataComp (com o seu conjunto candidato COMMONPOOL de 12,8 mil milhões de pares imagem-texto) estabeleceu que a filtragem da qualidade do alinhamento imagem-legenda é o fator determinante na eficácia de modelos contrastivos como o CLIP 41 . Avanços recentes sobre esta base incluem o método EcoDatum, que alcança uma melhoria de 28% sobre a linha de base do DataComp em eficiência de treino e qualidade de representação 43 , a estratégia de filtragem CAT (Complexity, Action, and Text-spotting) para tarefas visão-linguagem zero-shot 33 , e o esquema VeCLIP, que combina textos alternativos (AltTexts) originais da web com legendas sintéticas visualmente enriquecidas (Visual-enriched Captions — VeC) 33 . Em modelos de geração de vídeo de última geração, como o HunyuanVideo 1.5, pipelines rigorosos de curadoria visual e de coerência de movimento são igualmente responsáveis por permitir que arquiteturas leves atinjam qualidade visual de estado da arte 44 .

*[página 7 do PDF](../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf#page=7)*

Mais profundamente, a investigação em pré-treino multimodal e aprendizagem contrastiva visual demonstrou que a utilidade de um ponto de dados não é uma propriedade intrínseca e isolada da amostra, mas depende do contexto dos outros exemplos com os quais é agrupado durante o treino 46 . Na aprendizagem contrastiva, a curadoria rigorosa de pares positivos e negativos governa diretamente a geometria do espaço latente e a velocidade de convergência 47 . Levando este princípio ao limite, Evans et al. demonstraram que a seleção conjunta de exemplos (Joint Example Selection) — na qual lotes (batches) inteiros de dados são selecionados conjuntamente com base na sua informação coletiva e complementaridade, em vez de pontuar e filtrar exemplos individualmente — acelera substancialmente a aprendizagem multimodal em larga escala 46 .

## Diagnóstico de Ruído de Anotação, Curadoria Online e Sistemas Agênticos

Quando a curadoria transita do pré-treino auto-supervisionado para a aprendizagem supervisionada, o ajuste fino e a perceção visual (como classificação, reconhecimento de entidades ou deteção de objetos), o principal obstáculo deixa de ser a redundância lexical e passa a ser o ruído de rótulos (label noise) e a escassez de exemplos em regiões críticas da distribuição 48 . Embora a literatura clássica sugerisse que redes neuronais profundas treinadas em milhares de milhões de exemplos poderiam absorver níveis arbitrários de ruído uniforme, estudos empíricos recentes demonstram que erros sistemáticos de anotação corrompem severamente a calibração do modelo, degradam a equidade entre subgrupos e comprometem aplicações clínicas e de segurança crítica 49 .

## Confident Learning e a Desambiguação de Incertezas

O estado da arte teórico e prático para o diagnóstico e limpeza de erros de anotação é o Confident Learning (CL), formalizado por Northcutt et al. e implementado na biblioteca aberta Cleanlab 49 . Ao contrário de abordagens centradas no modelo que alteram a função de perda ou a arquitetura (como Co-Teaching ou MentorNet), o Confident Learning opera de forma totalmente agnóstica ao modelo e à modalidade, exigindo apenas duas entradas: o vetor de rótulos ruidosos observados e a matriz de probabilidades previstas fora da amostra (out-of-sample predicted probabilities) (tipicamente de 3 ou mais folds) 50 . , obtida através de validação cruzada

O desafio matemático fundamental na deteção de erros de rótulo consiste em desambiguar duas fontes distintas de incerteza presentes nas previsões de qualquer modelo: a incerteza epistémica (ruído do próprio modelo devido a capacidade ou treino imperfeito) e a incerteza aleatória (ruído real nos rótulos dos dados, onde a classe verdadeira latente foi corrompida para ) 50 . Para separar estas duas componentes sem depender dos dados brutos, o Confident Learning assume um processo de ruído condicional à classe (class-conditional label noise), segundo o qual a probabilidade de transição de um rótulo verdadeiro para um rótulo

observado ruicoso  $\dot { i } , \, P ( \tilde { y } = \dot { i } \mid y ^ { * } = j ) \quad ,$  cepence exclusivamente das classes envolvicas

*[página 8 do PDF](../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf#page=8)*

e é independente das características específicas da instância 50 .

Com base neste axioma, o algoritmo calcula primeiro um limiar de confiança específico para cada classe , , definido como a probabilidade média prevista pelo modelo para todos os exemplos cujo rótulo observado é 50 . De seguida, constrói a matriz de contagem conjunta confiante (confident joint), , que contabiliza quantos exemplos rotulados como possuem uma probabilidade prevista para a classe superior ao limiar 50 . Ao normalizar e calibrar esta matriz pelas contagens marginais observadas, o método estima com garantias teóricas de exatidão a distribuição conjunta real entre rótulos ruidosos e rótulos verdadeiros latentes, , mesmo quando o modelo subjacente é imperfeito 50 . Os elementos fora da diagonal principal da matriz estimada revelam exatamente a fração de exemplos incorretamente rotulados entre cada par de classes (por exemplo, identificando que 3% das imagens rotuladas como uma classe pertencem na realidade a outra), permitindo ordenar e podar os exemplos com erro antes de retreinar o modelo final 50 Este quadro foi expandido com sucesso para classificação de tokens (reconhecimento de entidades mencionadas), classificação multi-rótulo, deteção de objetos (ObjectLab e análise de ruído espacial estruturado em caixas delimitadoras como no NoisyBox) e inferência de consenso entre múltiplos anotadores 49 . O impacto prático desta curadoria de rótulos é particularmente visível na inteligência artificial médica: na criação de conjuntos de dados multimodais de imagens da retina, o Cleanlab reduziu substancialmente o esforço de revisão manual 49 ; de forma ainda mais expressiva, na avaliação cognitiva baseada na fala para rastreio de demência, a recalibração neuropsicologicamente informada dos rótulos elevou a pontuação de 0,70 para 0,83 (+13%) em classificação binária e de 0,54 para 0,66 (+12%) em classificação multiclasse no conjunto interno, com ganhos de validação externa de +4%, +5% e +9% nos corpora Pitt, ADReSS e PROCESS-2, comprovando que a qualidade dos rótulos — e não a arquitetura do modelo — constituía o verdadeiro estrangulamento clínico 49 . Não obstante, investigações recentes de 2026 expuseram limites importantes que exigem abordagens complementares. Primeiro, como o Cleanlab treina o modelo inicial sobre a totalidade do conjunto ruidoso e aplica a correção post hoc, em cenários onde nenhum instrumento de referência pode ser assumido como livre de erros ou sob taxas de ruído extremas, métodos de adjudicação em comité que treinam exclusivamente sobre subconjuntos enriquecidos — como o algoritmo EBLA — evitam a propagação de ruído durante o treino: sob condições de ruído de 15%/15%, o EBLA elevou a precisão de 0,85 para 0,97, e sob ruído severo de 30%/20% elevou a precisão de 0,80 para 0,94, superando o Cleanlab em todos os cenários (com vantagem absoluta de precisão de 0,01 sob ruído de 10%/10% até 0,04 no regime severo de 30%/20%) 56 . Segundo, em contextos de segurança adversarial (ataques de label-flipping e envenenamento adaptativo de dados), detetores estáticos baseados em protótipos podem ser contornados por atacantes adaptativos, exigindo que a auditoria de rótulos seja realizada num espaço de representação que nunca tenha aprendido os rótulos corrompidos ou através de ensembles de detetores que combinem confident learning, dinâmica de treino (training

*[página 9 do PDF](../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf#page=9)*

dynamics) e incerteza evidencial 49 .

## Curadoria de Dados Online e Sistemas Agênticos Autónomos

Enquanto o Confident Learning atua tipicamente em lotes estáticos, duas frentes adicionais redefinem a seleção de amostras em sistemas complexos: a curadoria de dados online (Online Data Curation) e a curadoria agêntica (Agentic Data Curation) 48 . A curadoria online seleciona dinamicamente as amostras de treino em cada iteração com base no estado evolutivo do modelo 57 . Embora já consolidada em tarefas simples de classificação, a sua extensão para problemas estruturados como a deteção de objetos era dificultada pela presença de múltiplos objetos por imagem e pela natureza global da métrica de avaliação. O método DetGain (Sun et al.) resolveu este problema formulando a seleção online através da contribuição marginal de cada amostra para a precisão média ao nível do conjunto de dados (dataset-level Average Precision — AP), demonstrando forte robustez perante dados de baixa qualidade e elevada sinergia quando combinado com técnicas de destilação de conhecimento 57 .

Na fronteira mais avançada da engenharia de dados encontra-se a transformação de pipelines estáticos em sistemas agênticos de investigação e curadoria em ciclo fechado, cujo expoente na visão computacional é o Labeling Copilot 48 . Nos sistemas tradicionais, as etapas de recolha, filtragem e anotação funcionam como módulos desconectados executados sequencialmente. Num quadro agêntico orientado a objetivos (goal-driven), um agente autónomo (ou operando em colaboração human-in-the-loop, sob supervisão humana) avalia iterativamente as fraquezas do modelo alvo e utiliza sinais de qualidade trocados entre módulos para decidir dinamicamente se deve procurar mais dados reais não rotulados, sintetizar novos exemplos para casos raros da cauda longa, ou fundir anotações de múltiplos modelos para elevar a precisão dos rótulos antes de ajustar finamente o modelo alvo 48 .

Para operar à escala industrial sobre conjuntos de dados superiores a 10 milhões ou mil milhões de amostras, esta arquitetura agêntica unifica três mecanismos técnicos de alta escalabilidade 48 . O primeiro mecanismo consiste numa ferramenta de recuperação calibrada e escalável em memória, na qual o agente combina estratégias clássicas de aprendizagem ativa (active learning) com deteção de exemplos fora da distribuição (OOD) reformuladas dentro de um espaço de pesquisa de vizinhos mais próximos aproximados (Approximate Nearest Neighbors — ANN) baseado em FAISS 48 . Para evitar varrimentos lineares incomportáveis de complexidade , o espaço vetorial é particionado em células de Voronoi através de estruturas de ficheiros invertidos (IndexIVF), restringindo a pesquisa em tempo de consulta a um pequeno subconjunto de células e reduzindo a complexidade computacional para aproximadamente 48 . Além disso, para conjuntos de dados que excedem a memória RAM principal, o sistema aplica Quantização de Produto (IndexIVFPQ), decompondo os vetores em subvetores e quantizando cada um independentemente; isto comprime o custo de memória por vetor de bytes para apenas 8 ou 16 bytes, viabilizando a aprendizagem ativa em memória à escala de mil milhões de exemplos 48 .

O segundo mecanismo da arquitetura agêntica é uma ferramenta de síntese controlável por linguagem, acionada sempre que o módulo de recuperação identifica lacunas semânticas onde

*[página 10 do PDF](../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf#page=10)*

não existem dados reais suficientes, tais como condições meteorológicas adversas ou combinações raras de objetos 48 . Consoante a complexidade da cena desejada, o agente orquestra modelos de legendagem e LLMs multimodais de estado da arte (GPT-4, BLIP, Florence 2) para gerar prompts textuais ricos, que são subsequentemente fornecidos a modelos de difusão guiados por instrução (Stable Diffusion, DALL-E), gerando variações semânticas finas (por exemplo, "um carro à noite sob chuva") enquanto preserva rigorosamente a identidade estrutural dos objetos 48 . Finalmente, o terceiro mecanismo materializa-se numa estratégia de anotação por consenso multi-ferramenta: para rotular tanto os dados recuperados como os sintetizados sem incorrer no custo proibitivo da anotação humana manual, o agente orquestra múltiplos modelos fundacionais de visão (como DETIC e GroundingDINO) como "peritos" independentes 48 . As previsões diversas destes modelos são agregadas através de algoritmos de fusão espacial sofisticados, como Soft-NMS (Soft Non-Maximum Suppression) e Weighted-NMS, transformando rótulos fracos e ruidosos em pseudo-rótulos de alta fidelidade que superam a robustez de qualquer modelo individual 48 .

## Dados Sintéticos, o Paradoxo do Colapso de Modelos e Desaprendizagem Automática

O esgotamento progressivo dos dados públicos de alta qualidade gerados por humanos e a eficácia comprovada de dados estruturados no treino de modelos compactos impulsionaram a geração de dados sintéticos em larga escala 58 . Seguindo a demonstração pioneira da série de modelos Phi (como o Phi-1.5) de que dados sintéticos com qualidade de "manual escolar" (textbook-quality) reduzem drasticamente o número de parâmetros necessários para atingir capacidades de raciocínio complexas, a comunidade de código aberto desenvolveu o projeto Cosmopedia (nas suas versões v0.1, v0.2 e v2, integradas no SmolLM-corpus) 58 .

O Cosmopedia constitui o maior conjunto de dados sintéticos aberto da literatura, compreendendo mais de 30 milhões de amostras — incluindo manuais escolares sintéticos, artigos de blogue, histórias e guias práticos no estilo WikiHow — geradas pelo modelo Mixtral-8x7B-Instruct-v0.1 58 . A principal lição técnica extraída da construção do Cosmopedia é que a qualidade de um corpus sintético não depende apenas da capacidade do modelo gerador, mas fundamentalmente da curadoria de prompts (prompt curation) e da engenharia de templates 63 . Sem uma semente diversificada de mais de 30 milhões de prompts extraídos de fontes curadas e templates de geração desenhados para forçar variações de estilo e profundidade, os LLMs geradores colapsam rapidamente em estruturas frásicas repetitivas e vieses de exposição 63 . De forma análoga, técnicas como o Web Rephrase Augmented Pre-training (WRAP) utilizam modelos ajustados por instrução para parafrasear documentos reais da web em estilos específicos (como o formato enciclopédico da Wikipédia ou pares de pergunta-resposta), combinando dados reais e reformulações sintéticas no pré-treino conjunto para acelerar a convergência 33 .

## A Mecânica Matemática do Colapso de Modelos (Model Collapse)

No entanto, a proliferação massiva de conteúdos gerados por IA na Internet — que passam a ser inevitavelmente recolhidos em novos ciclos de web scraping — introduziu uma patologia

*[página 11 do PDF](../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf#page=11)*

estatística grave no ecossistema de curadoria: o colapso de modelos (model collapse), demonstrado teoricamente e empiricamente por Shumailov et al. na revista Nature 60 . O colapso de modelos é um processo degenerativo universal que afeta gerações sucessivas de modelos generativos (observado em Modelos de Mistura Gaussiana — GMMs, Variational Autoencoders — VAEs, LLMs e modelos de difusão de imagem/multimodais) quando os dados gerados por uma geração acabam por poluir o conjunto de treino da geração seguinte 66 .

Matematicamente, o processo de aprendizagem com dados geracionais na geração envolve uma mistura estocástica de dados provenientes da distribuição original humana ( ), dados de gerações anteriores ( ) e dados gerados pelo novo modelo ( ) 67 . Quando um modelo é treinado recursivamente sobre amostras geradas ( , com no caso limite), a degradação ocorre devido à acumulação composta de três fontes específicas de erro ao longo das gerações 60 . A primeira e mais fundamental é o erro de aproximação estatística (statistical approximation error), que resulta do facto de se amostrar um número finito de pontos em cada geração (variância amostral) 66 . Mesmo na ausência de quaisquer outros erros, a probabilidade de um evento raro localizado nas caudas da distribuição não ser amostrado num conjunto de tamanho finito é estritamente positiva 66 . Como o processo geracional forma uma cadeia de Markov onde a distribuição na geração depende apenas das amostras da geração , se um estado discreto com probabilidade não for amostrado (o que ocorre com probabilidade ), a sua probabilidade passa a zero nas gerações subsequentes; no limite, a cadeia de Markov possui pelo menos um estado absorvente e converge com probabilidade 1 para uma função delta de Dirac (uma estimativa pontual com variância nula), fazendo desaparecer primeiro as caudas da distribuição e encolhendo progressivamente o suporte do modelo 66 .

A esta perda de variância estatística somam-se o erro de expressividade funcional (functional expressivity error) — decorrente do facto de aproximadores de funções como redes neuronais de tamanho finito apenas serem aproximadores universais no limite em que o seu tamanho tende para o infinito, introduzindo distorções na densidade modelada — e o erro de aproximação funcional (functional approximation error), que decorre das limitações do procedimento de aprendizagem e otimização 66 . De forma crítica, maior poder de aproximação pode funcionar como uma espada de dois gumes: o sobreajuste (overfitting) do modelo de densidade leva o modelo a extrapolar incorretamente e a atribuir regiões de alta densidade a zonas de baixa densidade não cobertas pelo suporte do conjunto de treino, fazendo com que esses erros espúrios sejam amostrados com frequência arbitrária na geração seguinte 66 . As experiências em modelos de linguagem ajustados no conjunto wikitext2 (utilizando pesquisa em feixe de 5 vias para geração) demonstram este efeito de forma inequívoca: quando o modelo é treinado durante cinco épocas em cada geração sem reter dados originais humanos, a perplexidade degrada-se de 20 para 28 pontos, acompanhada por saídas repetitivas e perda de conhecimento das caudas 66 . Em contrapartida, quando se preservam apenas 10% dos

*[página 12 do PDF](../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf#page=12)*

dados de treino originais humanos em cada nova geração (num regime de dez épocas), a degradação da perplexidade é drasticamente mitigada 66 .

*[página 13 do PDF](../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf#page=13)*

RELATÓRIO DE ESTADO DA ARTE · CURADORIA DE DADOS

## Curadoria Rigorosa Eleva a Precisão Clinica Enquanto o Treino Sintético Recursivo Degrada a Perplexidade

1. Escala de Grandes Corpora Abertos de Pré-Treino Volume total vs. subconjuntos filtrados por densidade pedagógica (Triliões de tokens)

• Corpora Gerais

• Filtragem FineWeb-Edu

<table>
<tr><th>FineWeb (v1.4 Total)</th><th></th><th>18.5 T</th></tr>
<tr><td>FineWeb (v1.0 Inicial)</td><td></td><td>15 T</td></tr>
<tr><td>Dolma 3 (OLMo 3)</td><td>9.3T</td><td></td></tr>
<tr><td>5.4 T  FineWeb-Edu (Alto)</td><td></td><td></td></tr>
<tr><td>37 Dolma v1</td><td></td><td></td></tr>
<tr><td>FineWeb-Edu (Muito Alto) 1.37</td><td></td><td></td></tr>
<tr><td></td><td>10 T</td><td>15 T 20 T21T</td></tr>
</table>

Triliões de tokens (medidos com tokenizer GPT-2)

## 2. Recuperação de Desempenho com Curadoria e Adjudicação de

## Rótulos

Comparativo de F1 e Acurácia antes e após recalibração / protocolo EBLA

• Antes (Ruidoso)

Depois (Curado)

<table>
<tr><th></th><th>0.97 (+14%)</th></tr>
<tr><td></td><td>0.94 (+17%)</td></tr>
<tr><td>0.83 (+19%)</td><td>0.85 0.80</td></tr>
<tr><td>0.70</td><td></td></tr>
<tr><td>0.66 (+22%)</td><td></td></tr>
<tr><td>0.54</td><td></td></tr>
</table>

<table>
<tr><th>Fala Clínica</th><th>Fala Clínica</th><th>EBLA</th><th>EBLA</th></tr>
<tr><td>(F1 Binário)</td><td>(F1 Multiclasse)</td><td>(Ruido 15%/15%)</td><td>(Ruido 30%/20%)</td></tr>
</table>

į Robustez a Ruído Severo: Sob contaminação extrema (30%/20%), o protocolo de comités EBLA preserva uma precisão de 0,94, superando métodos concorrentes como o Cleanlab em +0,04 (+4 p.p.) absolutos por treinar estritamente sobre subconjuntos enriquecidos.

## 3. Colapso de Modelo em Treino Sintético Recursivo (WikiText-

2)

Degradação da perplexidade em 5 épocas com 0% de dados humanos preservados (Menor é melhor) • Referência Humana • Colapso Recursivo

<table>
<tr><th>Modelo Base (Dados Humanos Originais)</th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th></th><th colspan="6">20 pts (Baseline)</th><th></th></tr>
<tr><td>eino Recursivo (5 Épocas Sintéticas, 0% Humano)</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td colspan="3">28 pts (+40% degradação)</td></tr>
<tr><td></td><td>5</td><td></td><td></td><td>10</td><td></td><td></td><td>15</td><td>20</td><td></td><td>25</td><td></td><td></td><td>30</td><td></td><td>35</td></tr>
<tr><td></td><td colspan="14">Pontos de Perplexidade no WikiText-2 (Menor é melhor)</td><td></td></tr>
</table>

Sintese quantitativa das fronteiras da curadoria moderna. No topo, a escala dos corpora abertos de pré-treino atinge 18,5 triliões de tokens no FineWeb (v1.4) e 9,3 triliões no Dolma 3, enquanto a filtragem pedagógica isola 1,3 triliões de tokens de altíssima densidade no FineWeb-Edu. Ao centro, a recalibração de rótulos clínicos eleva o F1 em +13% (binário) e +12% (multiclasse), enquanto o método EBLA atinge 0,94 de precisão mesmo sob ruído severo (30%/20%). Na base, o treino recursivo exclusivo em dados sintéticos sem retenção de dados humanos degrada a perplexidade no WikiText-2 de 20 para 28 pontos (+40% de erro relativo).

Fontes de dados: Hugging Face (FineWeb v1.4), Hugging Face (FineWeb-Edu), Soldaini et al. (Dolma 3T), AI2 (Dolma 3 / OLMo 3), Avaliação Clínica de Fala & Confident Learning, Protocolo EBLA (PMC13653038), Nature (Shumailov et al., 2024).

![imagem 1 da página 13 do PDF (1046x1999 px)](imagens/4a8699dc6f113aee.png)

*[página 14 do PDF](../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf#page=14)*

Esta descoberta gerou implicações profundas de terceira ordem para a curadoria de dados contemporânea. Em primeiro lugar, assiste-se a uma valorização estratégica dos dados de origem humana verificada: os dados recolhidos a partir de interações humanas genuínas tornaram-se um ativo escasso e indispensável para ancorar a variância das caudas da distribuição ( ) na presença de conteúdos gerados por LLMs na web 68 . Em segundo lugar, consolidou-se o paradigma da curadoria sintética assistida por verificadores: estudos subsequentes demonstram que o colapso de modelos não é inevitável se os dados sintetizados passarem por verificadores (verifiers) — mesmo que imperfeitos — ou por filtragem rigorosa antes de reentrarem no conjunto de treino, podendo inclusive superar o desempenho do treino exclusivo em dados humanos 69 . Em terceiro lugar, emergiram objetivos de treino resilientes que integram a defesa contra o colapso diretamente no ciclo de otimização, destacando-se o método ForTIFAI (que utiliza objetivos de treino conscientes da confiança para retardar substancialmente o início do colapso sob exposição a dados sintéticos), o método Neon (Negative Extrapolation frOm self-traiNing, que converte a direção de degradação do auto-treino num sinal de extrapolação negativa para auto-aperfeiçoamento universal) e diagnósticos baseados em ressonância neuronal (neural resonance) em cadeias de Markov para estabilizar modelos multimodais que co-evoluem mutuamente 69 .

## Privacidade, Redação de PII e Desaprendizagem Automática (Machine Unlearning)

Além da integridade estatística, a curadoria de dados moderna está vinculada a restrições legais e éticas estritas. Na fase de pré-processamento, bibliotecas como o datatrove (no FineWeb-2) e o NeMo Curator (através do módulo PIIRedactor) executam a deteção e anonimização automatizada de informações pessoais identificáveis — substituindo ou suprimindo endereços de correio eletrónico, números de telefone, nomes de pessoas e localizações geográficas —, bem como a remoção de domínios específicos em resposta a notificações legais (Cease and Desist) 13 .

Contudo, quando dados protegidos, direitos de autor ou informações sensíveis escapam à filtragem inicial e são memorizados nos pesos de um modelo fundacional, a simples remoção do registo na base de dados não cumpre o "direito ao esquecimento" (right to be forgotten) consagrado em regulamentações como o Regulamento Geral sobre a Proteção de Dados (RGPD / GDPR) 73 . Como o retreino completo de um LLM desde o início após cada pedido de exclusão é financeiramente e ecologicamente inviável, a curadoria estendeu-se ao domínio pós-treino através da Desaprendizagem Automática (Machine Unlearning — MU) 73 . Os algoritmos de Machine Unlearning atuam cirurgicamente sobre os parâmetros do modelo para remover a influência estatística e a memorização de pontos de dados específicos solicitados para exclusão, garantindo que o comportamento do modelo resultante seja indistinguível de um modelo que nunca tivesse observado tais amostras durante o treino 73 .

## Governação Computacional, Arquiteturas

## Empresariais e Contratos de Dados

*[página 15 do PDF](../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf#page=15)*

depende da arquitetura organizacional e tecnológica que governa o fluxo de dados desde os sistemas operacionais até aos modelos consumidores. O estado da arte arquitetural resolveu a antiga dicotomia entre centralização e descentralização ao estabelecer que Data Mesh, Data Fabric e Data Lakehouse não são paradigmas concorrentes, mas sim três camadas complementares que operam em níveis de abstração distintos 77 .

## A Convergência entre Data Mesh, Data Fabric e Data Lakehouse

O Data Mesh é um modelo organizacional e sociotécnico que transfere a propriedade e a responsabilidade pelos dados analíticos de uma equipa central monolítica para as equipas de domínio de negócio onde os dados são gerados 77 . No Data Mesh, cada domínio trata os seus dados como um produto (Data Product), sendo diretamente responsável pela limpeza, qualidade e publicação de interfaces estáveis para o resto da organização, de forma análoga a APIs numa arquitetura de microsserviços 81 . Contudo, a maturidade prática deste paradigma em 2026 revelou que o Data Mesh não é uma solução universal e deve ser evitado em três cenários específicos: em organizações pequenas que não possuem múltiplas equipas de engenharia independentes; em sistemas com requisitos estritos de latência ultrabaixa (onde uma rede descentralizada introduz sobrecarga face a uma plataforma integrada); ou quando a organização opera satisfatoriamente sobre um sistema monolítico altamente integrado (como um ecossistema SAP), onde a plataforma analítica nativa é mais eficiente 81 .

Em contrapartida, o Data Fabric é uma arquitetura tecnológica e um conceito de integração agnóstico ao domínio que centraliza a inteligência sobre os dados distribuídos 77 . Enquanto o Data Mesh distribui a responsabilidade humana, o Data Fabric utiliza metadados ativos para automatizar a descoberta, a governação e a integração em todo o património de dados 80 . Na base física de ambos encontra-se o Data Lakehouse — exemplificado por formatos de tabela abertos como o Apache Iceberg combinados com motores como Databricks, Snowflake, BigQuery ou Trino 78 . O plano de controlo de metadados que une estas camadas apoia-se em plataformas de catálogo e governação abertas como DataHub e OpenMetadata (bem como soluções comerciais como Collibra e Collate), aliadas ao padrão aberto OpenLineage e ao seu servidor de referência Marquez, que capturam eventos de execução em tempo real para rastrear a linhagem exata de cada tabela e coluna através do Lakehouse 83 .

*[página 16 do PDF](../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf#page=16)*

## Camada Sociotécnica: Data Mesh

<table>
<tr><th>Domínio de</th><th>Domínio de</th><th>Domínio de</th></tr>
<tr><td>Negócio A</td><td>Negócio B</td><td>Negócio C</td></tr>
<tr><td></td><td></td><td></td></tr>
<tr><td>666</td><td>గర్ద</td><td>650</td></tr>
</table>

## Portão de Contratos de Dados (ODCS v3.1.0)

<table>
<tr><th>Regras de Esquema e</th><th>Validação</th></tr>
<tr><td>Qualidade e Semântica</td><td>CI/CD e</td></tr>
<tr><td>SLAs</td><td>Quarentena</td></tr>
<tr><td></td><td>Q</td></tr>
<tr><td></td><td>e oqueio</td></tr>
<tr><td></td><td>de Erros</td></tr>
</table>

## Camada de Inteligência: Data Fabric

Metadados Ativos (DataHub / OpenMetadata) Linhagem de Dados (OpenLineage / Marquez)

Plataforma Física: Data Lakehouse (Apache Iceberg)

Consumo Analítico

Treino de IA

![imagem 1 da página 16 do PDF (768x1376 px)](imagens/3749cd40c79a95cb.png)

*[página 17 do PDF](../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf#page=17)*

## Operacionalização de Contratos de Dados (Data Contracts) e o Padrão ODCS

A descentralização promovida pelo Data Mesh cria um risco estrutural imediato: se cada equipa de domínio alterar formatos de data (por exemplo, de 2025-03-12 para 12/03/25), renomear colunas (ex.: de customer\_id para cust\_id) ou permitir valores nulos de forma independente, os pipelines a jusante quebram silenciosamente, corrompendo painéis executivos e modelos de aprendizagem automática 86 . A solução de estado da arte para este problema — que, juntamente com arquiteturas Zero-ETL e pipelines declarativos, forma a tríade fundamental das infraestruturas de dados prontas para IA 88 — é a implementação de Contratos de Dados (Data Contracts) 86 . Importa sublinhar que, embora complementem perfeitamente o Data Mesh, os contratos de dados não exigem uma arquitetura Data Mesh para serem implementados, podendo ser adotados autonomamente por qualquer equipa para estabilizar interfaces críticas 89 .

Um contrato de dados moderno funciona como um acordo de governação formal e legível por máquina (machine-readable, expresso em YAML, JSON, OpenAPI, Protobuf ou Avro) estabelecido entre produtores e consumidores sob uma metodologia contract-first (definido antes da construção do pipeline) 86 . Na sua arquitetura interna, um contrato completo integra seis dimensões indissociáveis: a definição estrita de esquema e estrutura (nomes de atributos, tipos de dados, formatos e restrições sintáticas) 87 ; a semântica de negócio explícita (significado dos campos, unidades de medida, regras de domínio e atribuição clara de proprietário ou ownership) 84 ; as regras mensuráveis de qualidade de dados (como limiares de 99,9% de completude em conjuntos de dados de relato financeiro, intervalos aceitáveis e validação de chaves) 86 ; os objetivos de nível de serviço ou SLAs/SLOs (garantias operacionais de frescura como atualização horária, latência máxima, disponibilidade, cadência de entrega e janelas de suporte) 81 ; as políticas de acesso e termos de uso (controlo de acesso baseado em funções ou RBAC, classificação de sensibilidade, verificação de desclassificação e detalhes de faturação quando aplicável) 81 ; e os protocolos de tratamento de erros e escalonamento, que determinam quem é notificado e como o sistema reage perante uma violação contratual 87 . No plano da padronização industrial, o setor convergiu decisivamente em torno do Open Data Contract Standard (ODCS), atualmente na versão v3.1.0, mantido pelo projeto Bitol (uma iniciativa conjunta do AIDA User Group e da Linux Foundation AI & Data, originada a partir da especificação aberta pela PayPal) 89 . Num marco importante de consolidação tecnológica, os criadores da Data Contract Specification (v1.2.1) descontinuaram formalmente a sua especificação própria para unificar esforços em torno do ODCS v3.1.0, disponibilizando ferramentas de migração direta através da interface de linha de comandos datacontract-cli (datacontract export --format odcs) 90 .

A curadoria através de contratos de dados só é eficaz quando o contrato deixa de ser documentação passiva e é embutido diretamente nos fluxos de integração contínua (CI/CD) e de orquestração de dados (ETL/ELT) 86 . Ferramentas como o datacontract-cli e plataformas de metadados ativos (OpenMetadata v2.0, Collate) leem o ficheiro YAML do contrato, conectam-se aos servidores de produção (suportando nativamente BigQuery, Snowflake,

*[página 18 do PDF](../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf#page=18)*

Databricks, ClickHouse, Redshift, Postgres, Oracle, SQL Server, Kafka, Pub/Sub, Kinesis, S3, Azure, Glue, SFTP e Trino) e traduzem as regras contratuais em testes executáveis através de motores de validação como Great Expectations, dbt tests, Soda Core, Apache Deequ e Kafka Schema Registry 84 . Se uma equipa produtora tentar submeter uma alteração de código que introduza uma modificação destrutiva de esquema (breaking change) ou se um lote de dados violar os limiares de qualidade acordados, o portão de validação bloqueia automaticamente a implementação no CI/CD, coloca os registos inválidos em quarentena e emite alertas imediatos antes que os sistemas consumidores ou os modelos de IA sejam contaminados 86 .

<table>
<tr><th>Camada /</th><th>Paradigma /</th><th>Função Primária</th><th>Mecanismos de</th></tr>
<tr><td>Componente</td><td>Tecnologia de</td><td>na Curadoria de</td><td>Operacionalização</td></tr>
<tr><td></td><td>Referência</td><td>Dados</td><td>e Ferramentas</td></tr>
<tr><td>Modelo</td><td>Data Mesh 77</td><td>Descentralização</td><td>Equipas de domínio</td></tr>
<tr><td>Organizacional e</td><td></td><td>da propriedade</td><td>autónomas, Open</td></tr>
<tr><td>Sociotécnico</td><td></td><td>para os domínios</td><td>Data Product</td></tr>
<tr><td></td><td></td><td>de negócio; limpeza</td><td>Standard, Data</td></tr>
<tr><td></td><td></td><td>de dados na origem</td><td>Product Canvas e</td></tr>
<tr><td></td><td></td><td>e publicação de</td><td>governação</td></tr>
<tr><td></td><td></td><td>Data Products 80</td><td>computacional</td></tr>
<tr><td></td><td></td><td></td><td>federada 81 .</td></tr>
<tr><td>Arquitetura de</td><td>Data Fabric e</td><td>Centralização da</td><td>DataHub,</td></tr>
<tr><td>Integração e</td><td>Metadados Ativos 77</td><td>inteligência,</td><td>OpenMetadata,</td></tr>
<tr><td>Inteligência</td><td></td><td>descoberta</td><td>Collibra, Collate e</td></tr>
<tr><td></td><td></td><td>semântica, rastreio</td><td>rastreio de eventos</td></tr>
<tr><td></td><td></td><td>de linhagem de</td><td>de linhagem via</td></tr>
<tr><td></td><td></td><td>ponta a ponta e</td><td>OpenLineage e</td></tr>
<tr><td></td><td></td><td>auditoria de</td><td>Marquez 83 .</td></tr>
<tr><td></td><td></td><td>governação 80 .</td><td></td></tr>
<tr><td>Plataforma de</td><td>Data Lakehouse 78</td><td>Armazenamento</td><td>Tabelas Apache</td></tr>
<tr><td>Armazenamento e</td><td></td><td>transacional</td><td>Iceberg sobre</td></tr>
<tr><td>Computação</td><td></td><td>unificado e</td><td>S3/MinIO,</td></tr>
<tr><td></td><td></td><td>escalável para</td><td>processadas via</td></tr>
<tr><td></td><td></td><td>dados analíticos</td><td>Databricks,</td></tr>
<tr><td></td><td></td><td>estruturados e não</td><td>Snowflake,</td></tr>
<tr><td></td><td></td><td>estruturados 78 .</td><td>BigQuery, Trino ou</td></tr>
<tr><td></td><td></td><td></td><td>ClickHouse 81 .</td></tr>
<tr><td>Interface de</td><td>Contratos de</td><td>Acordo legível por</td><td>Bitol ODCS v3.1.0,</td></tr>
<tr><td>Governação e</td><td>Dados (Data</td><td>máquina que</td><td>datacontract-cli,</td></tr>
</table>

*[página 19 do PDF](../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf#page=19)*

<table>
<tr><th>Qualidade</th><th>Contracts — ODCS</th><th>garante esquema,</th><th>Protobuf/Avro,</th></tr>
<tr><td></td><td>v3.1.0) 89</td><td>semântica, SLAs</td><td>validados em CI/CD</td></tr>
<tr><td></td><td></td><td>(frescura,</td><td>via Great</td></tr>
<tr><td></td><td></td><td>disponibilidade) e</td><td>Expectations, dbt</td></tr>
<tr><td></td><td></td><td>limiares de</td><td>tests, Soda Core,</td></tr>
<tr><td></td><td></td><td>qualidade entre</td><td>Deequ e Kafka</td></tr>
<tr><td></td><td></td><td>produtores e</td><td>Schema Registry 87 .</td></tr>
<tr><td></td><td></td><td>consumidores 86 .</td><td></td></tr>
</table>

## Conclusões e Diretrizes Estratégicas de

## Implementação

A análise transversal do estado da arte demonstra que a curadoria de dados deixou de ser uma etapa preliminar de higiene informática para se tornar o núcleo determinístico do desempenho, da eficiência económica e da fiabilidade da inteligência artificial moderna 2 . No domínio do pré-treino em escala web, a substituição da escala bruta pela densidade informacional e semântica tornou-se imperativa, visto que o aumento indiscriminado do volume de tokens ou imagens sem curadoria rigorosa é computacionalmente contraproducente 5 . A adoção de pipelines em cascata — combinando deduplicação difusa acelerada por GPU via MinHash+LSH com deduplicação semântica baseada em embeddings (SemDeDup) e classificadores neuronais de densidade pedagógica (como na metodologia FineWeb-Edu) — permite podar até 50% do volume de dados web, reduzindo em quase 90% o custo direto de pré-processamento e duplicando a velocidade de convergência dos modelos 5 .

Em paralelo, nos cenários de visão computacional e aprendizagem multimodal, os pipelines lineares estáticos devem dar lugar a arquiteturas em ciclo fechado orientadas por agentes (Agentic Data Curation) e a mecanismos de seleção conjunta 46 . A integração de indexação vetorial comprimida (FAISS IndexIVFPQ) para aprendizagem ativa em escala de mil milhões de vetores, síntese generativa guiada por linguagem para cobrir lacunas de distribuição na cauda longa e anotação por consenso de múltiplos modelos fundacionais (Soft/Weighted-NMS), aliada à seleção conjunta de lotes (Joint Example Selection) e à curadoria online guiada por contribuições marginais (DetGain), maximiza o ganho informacional por cada época de treino 46 . Em aplicações supervisionadas, clínicas e empresariais, a evidência empírica dita igualmente a institucionalização da auditoria de rótulos antes de qualquer alteração arquitetural, dado que o ruído de anotação domina o erro de generalização 49 . Antes de escalar a complexidade de um modelo, as equipas de engenharia devem implementar diagnósticos sistemáticos de incerteza aleatória via Confident Learning (Cleanlab) ou, em regimes de elevado ruído sem referencial absoluto, esquemas de adjudicação em comité durante o treino (EBLA), combinados com auditoria em espaços de representação isolados para prevenir ataques adversariais de label-flipping 49 .

Por outro lado, a gestão de ecossistemas generativos exige um controlo estrito da proporção sintética e mecanismos ativos de prevenção contra o colapso de modelos e de proteção de privacidade. Embora a geração sintética estruturada (Cosmopedia, WRAP) seja indispensável

*[página 20 do PDF](../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf#page=20)*

para expandir domínios escassos 33 , a ingestão recursiva não filtrada de dados gerados por IA conduz inevitavelmente à perda de variância nas caudas da distribuição e ao colapso funcional do modelo 66 . A governação de conjuntos de treino deve, por conseguinte, garantir a preservação permanente de uma fração verificada de dados de origem humana genuína (como o limiar empírico de retenção original igual ou superior a 10%), exigir verificadores automáticos sobre qualquer amostra sintética e integrar objetivos de treino conscientes da confiança (ForTIFAI, Neon), articulados com algoritmos de Machine Unlearning para assegurar a conformidade contínua com o direito ao esquecimento do RGPD 66 .

Por fim, no plano da infraestrutura empresarial, a sustentabilidade de todas estas práticas algorítmicas repousa sobre uma governação preventiva contract-first suportada por metadados ativos 80 . Independentemente de a organização operar numa estrutura sociotécnica descentralizada (Data Mesh) ou centralizada, a adoção do padrão Open Data Contract Standard (ODCS v3.1.0) e a integração de contratos de dados executáveis diretamente nos portões de validação de CI/CD — articuladas com um plano de inteligência Data Fabric (OpenMetadata, DataHub, OpenLineage) sobre armazenamento físico Data Lakehouse (Apache Iceberg) — asseguram que anomalias de esquema, deriva semântica e quebras de SLA sejam intercetadas e colocadas em quarentena na origem, impedindo a propagação de falhas em cascata pelos sistemas analíticos e modelos de inteligência artificial 78 .

## Referências citadas

1. [2303.10158] Data-centric Artificial Intelligence: A Survey - arXiv, https://arxiv.org/abs/2303.10158  
2. Data-centric Artificial Intelligence: A Survey - Semantic Scholar, https://www.semanticscholar.org/paper/Data-centric-Artificial-Intelligence%3A-A -Survey-Zha-Bhat/12c6be503e4e5b7c9cb1810152d4364f26628a8d  
3. Data-centric Artificial Intelligence: A Survey - arXiv, https://arxiv.org/pdf/2303.10158  
4. The Principles of Data-Centric AI - arXiv, https://arxiv.org/pdf/2211.14611  
5. The FineWeb Datasets: Decanting the Web for the Finest Text Data, https://arxiv.org/html/2406.17557v1  
6. Data-centric Artificial Intelligence: A Survey - alphaXiv, https://www.alphaxiv.org/abs/2303.10158  
7. Towards Data-Centric AI: A Comprehensive Survey of Traditional, https://arxiv.org/html/2501.10555v1  
8. [2501.10555] Towards Data-Centric AI: A Comprehensive Survey of, https://arxiv.org/abs/2501.10555  
9. Data Quality in Edge Machine Learning: A State-of-the-Art Survey, https://arxiv.org/abs/2406.02600  
10. Machine Learning Data Practices through a Data Curation Lens - arXiv, https://arxiv.org/html/2405.02703v1  
11. (PDF) Data-Centric AI: A Systematic Review of Methods, Challenges, https://www.researchgate.net/publication/391989884\_Data-Centric\_AI\_A\_System

*[página 21 do PDF](../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf#page=21)*

atic\_Review\_of\_Methods\_Challenges\_and\_Future\_Directions  
12. arXiv:2403.01832v1 [cs.AI] 4 Mar 2024, https://arxiv.org/pdf/2403.01832  
13. README.md - FineWeb - Hugging Face, https://huggingface.co/datasets/HuggingFaceFW/fineweb/blob/7576eba8ceab616 c52d8cde7276e04bde591c470/README.md  
14. Olmo 3: Fully Open-Source LLM from AI2 (Models, Data, & Code), https://www.digitalocean.com/community/tutorials/olmo-3-allen-ai-open-sourcellm  
15. (PDF) The FineWeb Datasets: Decanting the Web for the Finest Text, https://www.researchgate.net/publication/381704286\_The\_FineWeb\_Datasets\_De canting\_the\_Web\_for\_the\_Finest\_Text\_Data\_at\_Scale  
16. Dolma: an Open Corpus of Three Trillion Tokens for Language, https://www.semanticscholar.org/paper/Dolma%3A-an-Open-Corpus-of-Three-T rillion-Tokens-for-Soldaini-Kinney/ad1bb59e3e18a0dd8503c3961d6074f162baf71 0  
17. Dolma: an Open Corpus of Three Trillion Tokens for Language, https://arxiv.org/html/2402.00159v2  
18. Deduplication | NeMo Curator - NVIDIA Documentation, https://docs.nvidia.com/nemo/curator/curate-text/process-data/deduplication  
19. nemo-curator - PyPI, https://pypi.org/project/nemo-curator/0.8.0rc2.dev0/  
20. FineWeb: decanting the web for the finest text data at scale, https://huggingface.co/spaces/HuggingFaceFW/blogpost-fineweb-v1  
21. AI-Research-SKILLs/05-data-processing/nemo-curator ... - GitHub, https://github.com/zechenzhangAGI/AI-research-SKILLs/blob/main/05-data-proc essing/nemo-curator/SKILL.md  
22. NeMo Curator - GPU-Accelerated Data Curation | Get Claude Skills, https://www.getclaudeskills.com/skills/nemo-curator-nousresearch  
23. nvidia/nemocurator-fineweb-nemotron-4-edu-classifier - Hugging Face, https://huggingface.co/nvidia/nemocurator-fineweb-nemotron-4-edu-classifier  
24. README.md · HuggingFaceFW/fineweb-2 at, https://huggingface.co/datasets/HuggingFaceFW/fineweb-2/blob/49f919513dadd ad9c043f6edcebe79eb6f9149b6/README.md  
25. FineWeb2 - Dataset details - ModelScope, https://www.modelscope.cn/datasets/HuggingFaceFW/fineweb-2  
26. 1Introduction - arXiv, https://arxiv.org/html/2502.10361v1  
27. Dolma v1 - 6 20240131 | PDF - Scribd, https://www.scribd.com/document/709905304/dolma-v1-6-20240131  
28. Olmo 3 - arXiv, https://arxiv.org/html/2512.13961v2  
29. Olmo 3: Charting a path through the model flow to lead open-source AI, https://allenai.org/blog/olmo3  
30. Model Performance Begins with Data - MarkTechPost, https://www.marktechpost.com/2025/04/16/model-performance-begins-with-da ta-researchers-from-ai2-release-datadecide-a-benchmark-suite-to-understand -pretraining-data-impact-across-30k-llm-checkpoints/  
31. Data Curation — NVIDIA NeMo Framework User Guide,

*[página 22 do PDF](../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf#page=22)*

https://docs.nvidia.com/nemo-framework/user-guide/24.07/datacuration/index.ht ml

32. SemDeDup: Data-efficient learning at web-scale through semantic, https://www.alphaxiv.org/abs/2303.09540  
33. Data-efficient learning at web-scale through semantic deduplication, https://www.semanticscholar.org/paper/SemDeDup%3A-Data-efficient-learningat-web-scale-Abbas-Tirumala/638b08154fbb71fd34db2aae6cb40045577fe0de  
34. Deduplication Concepts | NeMo Curator - NVIDIA Documentation, https://docs.nvidia.com/nemo/curator/about/concepts/deduplication  
35. Semantic Deduplication | NeMo Curator - NVIDIA Documentation, https://docs.nvidia.com/nemo/curator/curate-text/process-data/deduplication/se mdedup  
36. Quality Assessment and Filtering | NeMo Curator, https://docs.nvidia.com/nemo/curator/curate-text/process-data/quality-assessme nt  
37. Nemo Curator (Grade A) - Claude Skill - Skills Directory, https://www.skillsdirectory.com/skills/kalarislabs-nemo-curator  
38. SemDeDup: Data-efficient learning at web-scale through semantic, https://arxiv.org/abs/2303.09540  
39. SemDeDup: Data-efficient learning at web-scale through semantic, https://arxiv.org/html/2303.09540v3  
40. Byte-Exact Deduplication in Retrieval-Augmented Generation - arXiv, https://arxiv.org/pdf/2605.09611  
41. DataComp: In search of the next generation of multimodal datasets, https://liner.com/review/datacomp-in-search-of-the-next-generation-of-multimo dal-datasets  
42. DataComp: In search of the next generation of multimodal datasets, https://www.alphaxiv.org/abs/2304.14108  
43. Quality over Quantity: Boosting Data Efficiency Through Ensembled, https://arxiv.org/abs/2502.08211  
44. Scalable Vision Language Model Training via High Quality Data, https://arxiv.org/abs/2501.05952  
45. [2511.18870] HunyuanVideo 1.5 Technical Report - arXiv, https://arxiv.org/abs/2511.18870  
46. Data curation via joint example selection further accelerates ... - arXiv, https://arxiv.org/abs/2406.17711  
47. A Survey on Data Curation for Visual Contrastive Learning - arXiv, https://arxiv.org/abs/2502.08134  
48. Labeling Copilot: A Deep Research Agent for Automated Data, https://arxiv.org/html/2509.22631v1  
49. Confident Learning: Estimating Uncertainty in Dataset Labels, https://www.researchgate.net/publication/350909446\_Confident\_Learning\_Estim ating\_Uncertainty\_in\_Dataset\_Labels  
50. Lecture 2 - Confident Learning and Label Errors, https://dcai.csail.mit.edu/2024/label-errors/label-errors.pdf

*[página 23 do PDF](../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf#page=23)*

51. Confident Learning for Machines and Humans Curtis George Northcutt, https://www.curtisnorthcutt.com/resources/pdf/northcutt-confident-learning-for -machines-and-humans.pdf  
52. classification - cleanlab, https://docs.cleanlab.ai/v2.0.0/cleanlab/classification.html  
53. Cleanlab's open-source library is the standard data-centric AI, https://github.com/cleanlab/cleanlab  
54. Cleanlab: Data-Centric AI for Automated Data Quality and Label, https://www.onegen.ai/project/integrating-cleanlab-a-comprehensive-guide-todata-cleaning-and-model-compatibility/  
55. Label Cleaning in Multimodal Public Retinal Image Datasets, https://assets-eu.researchsquare.com/files/rs-10775714/v1/fbdad34f-3725-433ca00f-0a3d6dbe05ad.pdf  
56. Ensemble‐based label adjudication (EBLA): A method for validating, https://pmc.ncbi.nlm.nih.gov/articles/PMC13653038/  
57. [2511.14197] Online Data Curation for Object Detection via Marginal, https://arxiv.org/abs/2511.14197  
58. README.md · HuggingFaceTB/cosmopedia at, https://huggingface.co/datasets/HuggingFaceTB/cosmopedia/blame/968b13cef01 f652da4bcd79ccdb181eca5c5fd65/README.md  
59. Cosmopedia: how to create large-scale synthetic data for pre-training, https://huggingface.co/blog/cosmopedia  
60. AI Models Collapse When Trained on Recursively Generated Data, https://arxiv.org/html/2410.12954v2  
61. HuggingFaceTB/cosmopedia · Datasets at Hugging Face, https://huggingface.co/datasets/HuggingFaceTB/cosmopedia  
62. README.md · HuggingFaceTB/smollm-corpus at, https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus/blob/3ba9d6057 74198c5868892d7a8deda78031a781f/README.md  
63. On the Diversity of Synthetic Data and its Impact on Training Large, https://arxiv.org/html/2410.15226  
64. Cosmopedia: Redefining the synthetic data landscape with ... - IndiaAI, https://indiaai.gov.in/article/cosmopedia-redefining-the-synthetic-data-landscap e-with-the-largest-open-dataset  
65. Papers Explained 175: Cosmopedia - Ritvik Rastogi, https://ritvik19.medium.com/papers-explained-175-cosmopedia-5f7e81c76d14  
66. AI models collapse when trained on recursively generated data, https://d-nb.info/1344576133/34  
67. (PDF) AI models collapse when trained on recursively generated data, https://www.researchgate.net/publication/382526401\_AI\_models\_collapse\_when trained\_on\_recursively\_generated\_data  
68. AI models collapse when trained on recursively generated data, https://www.scienceopen.com/document?vid=5f8bdb26-74ea-49ae-b558-08bc8 fe69772  
69. AI models collapse when trained on recursively generated data, https://www.semanticscholar.org/paper/AI-models-collapse-when-trained-on-re

*[página 24 do PDF](../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf#page=24)*

cursively-data-Shumailov-Shumaylov/603d3f90fc40f79ff51258f0295de3ec5107f 73e  
70. AI models collapse when trained on recursively generated data, https://www.repository.cam.ac.uk/items/ebe181ad-bf85-4fed-bf74-3812a17bded 0  
71. AI models collapse when trained on recursively generated data, https://pubmed.ncbi.nlm.nih.gov/39048682/  
72. AI models collapse when trained on recursively generated data, https://www.research.ed.ac.uk/en/publications/ai-models-collapse-when-trainedon-recursively-generated-data/  
73. Quantization-Induced Recovery Attacks in Machine Unlearning, https://researchportal.murdoch.edu.au/view/pdfCoverPage?instCode=61MUN\_IN ST&filePid=13195183460007891&download=true  
74. Olga Ovcharenko | alphaXiv, https://www.alphaxiv.org/@olga-ovcharenko  
75. (PDF) Machine Unlearning - ResearchGate, https://www.researchgate.net/publication/337855762\_Machine\_Unlearning  
76. Machine Learners Should Acknowledge the Legal Implications of, https://arxiv.org/html/2503.01630v1  
77. Data Mesh vs Data Fabric: Which Architecture Should You, https://dataworkers.io/resources/data-mesh-vs-data-fabric/  
78. Data Mesh vs. Data Fabric vs. Lakehouse: What Makes Sense, https://goldright.com/blogs/data-mesh-vs-data-fabric-vs-data-lakehouse  
79. Data Mesh vs Data Fabric: Differences and When to Use Each, https://standarity.com/blog/data-mesh-vs-data-fabric  
80. Data Fabric vs. Data Mesh: 2026 Guide to Modern Data | Alation, https://www.alation.com/blog/data-mesh-vs-data-fabric/  
81. Data Mesh Architecture, https://www.datamesh-architecture.com/  
82. Data Fabric vs Data Mesh: Which Architecture Wins in 2026?, https://promethium.ai/guides/data-fabric-vs-data-mesh-architecture-compariso n-2026/  
83. Data Lakehouse Knowledge Base | Glossary of Iceberg, https://datalakehousehub.com/knowledgebase/  
84. Data Contracts - OpenMetadata Documentation, https://docs.open-metadata.org/v2.0.x/how-to-guides/data-contracts  
85. Collate Data Contracts, https://docs.getcollate.io/how-to-guides/data-contracts  
86. Data Contracts in Data Mesh: Architecture and Governance, https://www.ovaledge.com/blog/data-contract-in-data-mesh  
87. Standardizing Data Quality with Data Contracts in a Data Mesh, https://medium.com/@aditi.sharmash89/standardizing-data-quality-with-data-co ntracts-in-a-data-mesh-54306cf5b9a6  
88. Data Contracts in Data Mesh: A Systematic Gray Literature Review, https://www.researchgate.net/publication/393173581\_Data\_Contracts\_in\_Data\_M esh\_A\_Systematic\_Gray\_Literature\_Review  
89. Data Contracts Explained: Improve Data Quality & Governance, https://www.thoughtspot.com/data-trends/data-governance/data-contracts

*[página 25 do PDF](../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf#page=25)*

90. The Data Contract Specification Repository - GitHub, https://github.com/datacontract/datacontract-specification  
91. The state of data mesh in 2026: From hype to hard-won maturity, https://www.thoughtworks.com/insights/blog/data-strategy/the-state-of-data-m esh-in-2026-from-hype-to-hard-won-maturity
