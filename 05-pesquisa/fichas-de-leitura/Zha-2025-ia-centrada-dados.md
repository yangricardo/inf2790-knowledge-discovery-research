---
titulo: "Ficha de leitura: Zha et al. (2025), levantamento sobre inteligência artificial centrada em dados"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: fichas de leitura
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Zha et al. (2025), levantamento sobre inteligência artificial centrada em dados"
description: "Levantamento sobre a inteligência artificial (IA) centrada em dados, que organiza as tarefas de criar e manter dados por objetivo, grau de automação e participação humana;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2303.10158"
  - resource: "https://doi.org/10.1145/3711118"
  - resource: ../referencias-md/Zha-2025-ia-centrada-dados.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Zha et al. (2025), levantamento sobre inteligência artificial centrada em dados

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2303.10158](https://arxiv.org/pdf/2303.10158) · **DOI:** [https://doi.org/10.1145/3711118](https://doi.org/10.1145/3711118) · **Página do artigo:** [https://arxiv.org/abs/2303.10158](https://arxiv.org/abs/2303.10158)
>
> **Texto extraído:** [`referencias-md/Zha-2025-ia-centrada-dados.md`](../referencias-md/Zha-2025-ia-centrada-dados.md) (marker-fast; 39 páginas, 11 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Zha-2025-ia-centrada-dados.pdf`, SHA-256 `559d609b1172…`
>
> **Palavras-chave** declaradas pelo artigo: Artificial intelligence; machine learning; data-centric AI; arXiv cs.LG · inferidas da leitura: dados de treino; dados de inferência; manutenção de dados; níveis de automação; participação humana; qualidade de dados; benchmarks de dados; rotulagem de dados; engenharia de prompt
>
> **Contribuição para a pesquisa:** A partir do texto extraído (pré-publicação v3, 2023): taxonomia das tarefas de criar e manter dados para IA, com nível de automação e participação humana, e uma lista de 36 benchmarks. Não mede métodos, descreve a busca só para os benchmarks, trata LLMs de passagem e não aborda proveniência nem descoberta de conhecimento. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Levantamento sobre a inteligência artificial (IA) centrada em dados, que organiza as tarefas de criar e manter dados por objetivo, grau de automação e participação humana; está na pesquisa como a referência da fundamentação do artigo para essa abordagem.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Data-centric Artificial Intelligence: A Survey*. Daochen Zha, Zaid Pervaiz Bhat, Kwei-Herng Lai, Fan Yang, Zhimeng Jiang, Shaochen Zhong e Xia Hu (universidades Rice e Texas A&M). A cópia local é a **pré-publicação arXiv v3, de 11/06/2023**, em modelo da ACM com identificador provisório. A bibliografia do artigo cita *ACM Computing Surveys*, 2025, versão que não foi lida | `[V]` PDF p. 1; `[NV]` (veículo, ano e equivalência de texto) |
| Link (DOI, arXiv ou página oficial) | [arXiv 2303.10158](https://arxiv.org/abs/2303.10158); DOI (identificador de objeto digital) [10.1145/3711118](https://doi.org/10.1145/3711118), não impresso no PDF e não aberto | `[V]` (arXiv); `[NV]` (DOI) |
| PDF local | `05-pesquisa/referencias-pdf/Zha-2025-ia-centrada-dados.pdf` (fora do git), 39 páginas, SHA-256 `559d609b1172…` | `[V]` |
| Licença | O PDF traz o aviso de direitos da ACM (*Association for Computing Machinery*), © 2023: cópia sem taxa para uso pessoal ou em sala, sob condições; os termos da versão publicada não foram conferidos | `[V]` p. 1; `[NV]` |
| Estado da evidência | Revisão narrativa com análise de uma lista de conjuntos de avaliação (*benchmarks*). Sem experimento próprio. O método de busca é descrito só para os *benchmarks* | `[V]` p. 25; `[V]` (ausência no restante) |
| Leitura | Corpo do texto lido nas pp. 1 a 29. A lista de referências (pp. 29 a 39) não foi lida | `[V]` |

## 2. O que foi avaliado

Não há medida de método algum. O trabalho organiza a literatura e conta *benchmarks*.

- **Definição.** IA centrada em dados é um quadro para desenvolver, iterar e manter dados para sistemas de IA. `[V]` p. 4.
- **Perguntas.** Quais tarefas tornam a IA centrada em dados; por que automatizar; quando a participação humana é essencial; qual o estágio atual. `[V]` p. 3.
- **Taxonomia por objetivo.** (1) Dados de treino: coleta, rotulagem, preparação, redução e aumento. (2) Dados de inferência: avaliação dentro da distribuição, fora da distribuição e engenharia de *prompt*. (3) Manutenção: compreensão, garantia de qualidade, armazenamento e recuperação. `[V]` pp. 5-6.
- **Automação.** Três níveis: programática, baseada em aprendizado e de fluxo inteiro (*pipeline*). `[V]` pp. 6-7.
- **Participação humana.** Três graus: total, parcial e mínima. `[V]` p. 7.

## 3. Os números e o que cada um mede

Todos os números próprios descrevem a lista de *benchmarks* que os autores juntaram, não o desempenho de métodos.

- *Benchmarks* coletados: 36, dos quais 23 com código aberto. `[V]` p. 25.
- Por área: IA 17, bancos de dados 9, computação gráfica 3, biomedicina 3, interação humano-computador 2, segurança 1, saúde 1. `[V]` p. 26.
- Por modalidade, segundo o texto: tabular 25, imagem 15, série temporal 7, texto 6, áudio 6, grafo 2. A tabela da mesma página dá outro total para texto (seção 8). `[V]` p. 26.
- Por objetivo: dados de treino 22, dados de avaliação 5, manutenção 8. `[V]` p. 26.
- Número de outra fonte: a preparação ocupa cerca de 80% do trabalho de cientistas de dados, segundo uma pesquisa publicada na Forbes e citada pelos autores. `[D]` p. 12.

### Figuras e tabelas em imagem (lidas na imagem)

A extração não gerou imagens deste PDF. As tabelas saíram como texto; na Tabela 5, as marcas de código aberto saíram embaralhadas no texto extraído e foram conferidas no PDF (p. 26).

## 4. O que é comparado

As comparações são qualitativas.

- A taxonomia por objetivo contra a lista plana de seis tarefas do *benchmark* DataPerf, que os autores consideram parcial. `[V]` p. 5.
- Dentro de cada tarefa, métodos programáticos, baseados em aprendizado e de fluxo inteiro, e métodos com mais ou menos participação humana. `[V]` pp. 6-7.
- Na integração de dados, os autores opõem as soluções tradicionais por regras, que não escalam, ao uso recente de aprendizado de máquina. `[V]` p. 9.
- Qualidade: métricas objetivas (como exatidão, atualidade, consistência e completude) e subjetivas (como confiabilidade, compreensibilidade e acessibilidade). `[V]` p. 23.

## 5. Limites

Declarados pelos autores:

- Não é possível incluir todos os aspectos da área. `[V]` p. 27.
- A automação conjunta de várias tarefas segue pouco explorada. `[V]` p. 28.
- Faltam *benchmarks* unificados; os existentes tratam de tarefas específicas. `[V]` pp. 28-29.
- A pesquisa se concentra em dados tabulares e imagens; outras modalidades pedem mais estudo. `[V]` p. 28.
- Escolher a métrica de qualidade depende do domínio, e melhorar a qualidade é trabalhoso e pode exigir pessoas. `[V]` p. 24.

Achados por nós:

- A busca descrita vale só para os *benchmarks*: Google Scholar, filtro manual e corte por citações e reputação do veículo. Não há período, contagem de resultados nem segundo avaliador. `[I]`
- O texto é anterior à difusão dos agentes baseados em LLM (*large language model*, grande modelo de linguagem); os modelos de fundação aparecem na motivação, na engenharia de *prompt* e na discussão. `[I]`
- Não achamos no corpo do texto os termos *provenance*, *lineage* nem *data governance*. `[V]` (busca nas pp. 1 a 29).

## 6. O que o projeto usa

O contexto da pesquisa ainda não registra pilares, diferenciais, lacunas nem oportunidades; o estudo entra como linha de base. `[I]` A ligação abaixo é com as perguntas do artigo.

| Pergunta do artigo (tema) | O que o estudo dá | O que não dá |
|---|---|---|
| Como a passagem ao período pós-LLM muda o ciclo de curadoria e descoberta | Um retrato de meados de 2023 e a hipótese dos autores de que modelos de fundação podem mudar o que se entende por dado (pp. 27-28) | Medida dessa mudança `[I]` |
| Tarefas e automação por etapa do ciclo | Taxonomia de tarefas com nível de automação por método | Ciclo de curadoria no sentido arquivístico: preservação, descrição, descarte `[I]` |
| Papel humano | Pessoas são necessárias na maioria das tarefas de rotulagem e em várias de inferência (p. 27) | Quanto esforço ou que erro humano `[I]` |
| Controles de qualidade e proveniência | Métricas de qualidade e estratégias de melhoria (pp. 23-24) | Proveniência e rastreabilidade `[I]` |
| Como as soluções são avaliadas | Lista de *benchmarks* que avaliam o dado, e não o modelo (p. 26) | Comparação de resultados entre eles `[I]` |
| Lacunas que restam | Automação entre tarefas, dados e modelo projetados juntos, redução de viés, outras modalidades, *benchmarks* (pp. 28-29) | Lacunas de descoberta de conhecimento ou de apoio à decisão `[I]` |

Na distinção do grupo entre curadoria (governa os dados) e descoberta (transforma a base em conhecimento útil), a manutenção de dados é a parte mais próxima da curadoria; a descoberta de conhecimento não é tratada com esse nome. `[I]`

No artigo: a fundamentação diz que a abordagem tem levantamento próprio, o que o resumo e a introdução sustentam. `[V]` p. 1.

## 7. O que não podemos afirmar

- **Eficácia:** o levantamento não mostra, com medida própria, que focar nos dados melhora um sistema; os exemplos de ganho são relatos de terceiros. `[I]`
- **LLMs na gestão de dados:** não podemos citá-lo como levantamento sobre esse tema; o foco são dados para IA. `[I]`
- **Texto em português ou documentos:** a análise não separa idiomas; texto é uma modalidade menor entre os *benchmarks* listados. `[I]`
- **Distribuição da pesquisa:** as contagens são de 36 *benchmarks* escolhidos à mão, não da literatura da área. `[V]` pp. 25-26.
- **O número de 80%:** é de segunda mão; não conferimos a fonte. `[NV]`
- **"Primeiro levantamento abrangente":** é afirmação dos próprios autores. `[D]` p. 1.

## 8. Cálculos e leituras nossas (`[I]`)

- Recontagem nossa da Tabela 5 (p. 26): 36 linhas, sendo 22 de dados de treino, 5 de avaliação, 8 de manutenção e 1 unificada; 23 com código. Conferem com o texto. `[I]`
- Contamos 8 linhas com a modalidade texto, e o texto corrido diz 6. As demais modalidades (25, 15, 7, 6 de áudio e 2) conferem. `[I]`
- A soma das modalidades passa de 36 porque um *benchmark* pode ter várias. `[I]`
- Dados de treino concentram 22 de 36, cerca de 61% da lista. `[I]`

## 9. Referências cruzadas

- [Rahm e Do (2000), limpeza de dados](RahmDo-2000-data-cleaning.md) e [Abedjan (2016), detecção de erros](Abedjan-2016-detecting-data-errors.md): preparação de dados antes dos LLMs.
- [Schelter (2018), Deequ](Schelter-2018-deequ.md): verificação automática de qualidade, ligada à garantia de qualidade.
- [Pan (2024)](Pan-2024-llm-grafos.md) e [Edge (2024)](Edge-2024-graphrag.md): o lado dos modelos e dos grafos, na mesma subseção do artigo.

## 10. Para o autor reler

- Decidir qual versão citar: a bibliografia aponta *ACM Computing Surveys* 2025 e o texto lido é a pré-publicação de 2023. `[NV]` (o que mudou).
- Conferir na versão publicada a contagem de texto (6 no texto corrido, 8 linhas na tabela). `[NV]`
- A frase do artigo aparece na subseção sobre LLMs; o levantamento é sobre dados para IA em geral, e vale dizer isso ou mover a frase. `[I]`
- Se o artigo quiser apoio para "automação e papel humano por etapa", este levantamento serve melhor que na frase atual. `[I]`

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: levantamento. Abordagem: compara os dois.

O texto é um levantamento sobre IA centrada em dados, que organiza as tarefas em três metas (desenvolvimento de dados de treino, de inferência e manutenção de dados) e as classifica por nível de automação e de participação humana. Reúne 36 benchmarks de dados e os analisa em uma metanálise.

### Conclusões do estudo

- Segundo o texto, projetar e manter bem os dados torna as soluções de IA mais desejáveis na academia e na indústria. (p. 29: «We motivated the need for data-centric AI by showing how carefully designing and maintaining data can make AI solutions more desirable across academia and industry.»)
- O texto afirma que ainda há muitos desafios em aberto para a IA centrada em dados. (p. 29: «At the same time, there are still numerous challenges that need to be addressed.»)

### Subpergunta 1: tarefas e automação

- O texto define automação programática como programas que tratam os dados sozinhos, com base em heurísticas e estatísticas. (p. 7: «Programmatic automation: Using programs to deal with the data automatically. The programs are often designed based on some heuristics and statistical information.»)
- Segundo o texto, os métodos tradicionais de limpeza usam automação programática, como preencher valores ausentes com média ou mediana, e essas heurísticas podem ser imprecisas ou ineficientes. (p. 12: «Traditional methods repair data with programmatic automation, e.g., imputing missing values with mean or median \[289\] and scanning all data to find duplicates. However, such heuristics can be inaccurate or inefficient.»)
- Segundo o texto, os métodos de descoberta de conjuntos de dados reduzem o trabalho humano, que só precisa fornecer as consultas. (p. 9: «All these methods can significantly reduce human labor in dataset discovery, as humans only need to provide queries.»)
- O texto diz que a busca de pipelines é uma tendência recente que tenta encontrar automaticamente as melhores combinações de etapas. (p. 16: «Pipeline search is a recent trend that tries to automatically search for the best combinations.»)

### Subpergunta 2: arquiteturas

- Segundo o texto, a integração de dados por regras não escala, e o aprendizado de máquina a automatiza de forma mais escalável. (p. 9: «Traditional solutions rely on rule-based systems \[128, 137\], which can not scale. Recently, machine learning has been utilized to automate the data integration process in a more scalable way \[221, 222\].»)
- O texto diz que o aprendizado profundo extrai características automaticamente, o que exige menos conhecimento de domínio. (p. 13: «Deep learning, in contrast, automatically extracts features by learning the weights of neural networks, which requires less domain knowledge.»)
- Com grandes modelos de linguagem, dá para realizar uma tarefa ajustando só a entrada, mantendo o modelo fixo. (p. 20: «With the advent of large language models, it becomes feasible to accomplish a task by solely fine-tuning the input to probe knowledge from the model, while keeping the model fixed.»)
- A principal dificuldade da engenharia de prompts é a falta de um modelo de prompt universal que funcione de forma consistente. (p. 20: «The primary obstacle in prompt engineering arises from the absence of a universal prompt template that consistently performs well.»)

### Subpergunta 3: papel das pessoas

- Segundo o texto, pessoas têm um papel indispensável na rotulagem de dados, que ajuda o aprendizado a fazer as previsões desejadas. (p. 6: «For example, humans often play an indispensable role in labeling data \[284\], which helps machine learning algorithms learn to make the desired predictions.»)
- O aprendizado ativo precisa de um fluxo contínuo de informação humana para escolher as próximas consultas, ao contrário da rotulagem semissupervisionada, que exige participação humana só no início. (p. 11: «Unlike semi-supervised labeling, which requires one-time human participation in the initial stage, active learning needs a continuous supply of information from humans to adaptively select queries.»)
- O texto define participação total como humanos controlando todo o processo, com o método apenas auxiliando as decisões. (p. 7: «Full participation: Humans fully control the process. The method assists humans in making decisions.»)

### Subpergunta 4: qualidade e proveniência

- O texto diz que a avaliação de qualidade desenvolve métricas para medir a qualidade dos dados e detectar falhas e riscos. (p. 23: «Quality assessment develops evaluation metrics to measure the quality of data and detect potential flaws and risks.»)
- Medidas subjetivas de qualidade exigem participação humana total, pois costumam se basear em questionários. (p. 23: «Collecting these metrics typically requires full human participation since they are often based on questionnaires.»)
- Segundo o texto, extratores profundos de características podem ampliar o viés, e o processo de extração não é interpretável. (p. 13: «Although deep extractors could learn high-quality feature representations, the extraction process is uninterpretable and may amplify the bias in the learned representation \[240\].»)
- O texto afirma que a redução de dados pode ampliar o viés e levantar questões de equidade. (p. 14: «On the other hand, data reduction can potentially amply data bias, raising fairness concerns.»)

### Subpergunta 5: avaliação

- O texto afirma que benchmarks permitem acompanhar o progresso da pesquisa, porque avaliam métodos com métricas padronizadas. (p. 25: «Examining benchmarks is a promising approach for gaining insight into the progress of research and development in these tasks, as benchmarks comprehensively evaluate various methods based on standard and agreed-upon …»)
- Os autores notaram que muitos benchmarks consultados avaliam modelos e não dados, e por isso filtraram os artigos manualmente. (p. 25: «It is worth noting that many of the queried benchmarks evaluate models rather than data.»)
- Segundo o texto, o DataPerf avança rumo a um benchmark unificado, mas cobre apenas um número limitado de tarefas. (p. 29: «Although DataPerf \[155\] has made notable progress towards this objective, it currently supports only a limited number of tasks.»)

### Subpergunta 6: lacunas

- O texto diz que, embora as tarefas isoladas avancem, a automação conjunta de várias tarefas de IA centrada em dados segue pouco explorada. (p. 28: «While there has been significant progress in automating various individual data-centric AI tasks, joint automation across multiple tasks remains largely unexplored.»)
- O texto pede mais pesquisa para reduzir vieses nos dados de treino, sob a ótica da IA centrada em dados. (p. 28: «From a data-centric perspective, more research efforts are needed to debias data, including but limited to mitigating biases in training data»)
- A análise de benchmarks do próprio survey mostra que a maior parte dos esforços trata de dados tabulares e de imagem. (p. 28: «Based on the benchmark analysis presented in Section 6, most research efforts have been directed toward tabular and image data.»)

### O que foi medido

- número de benchmarks de dados levantados e número com código aberto: 36 benchmarks; 23 com código aberto (benchmarks de dados levantados pelo próprio survey, por busca no Google Scholar) (p. 25: «Table 5 comprises the 36 benchmarks that we collected using the above process, out of which 23 incorporate open-source codes.»)
- modalidade de dados mais frequente nos benchmarks: tabular (25), depois imagem (15), série temporal (7), texto (6) (36 benchmarks do survey) (p. 26: «The most frequently benchmarked data modality is tabular data (25), followed by image (15), time-series (7), text (6),»)
- número de benchmarks por meta (treino, avaliação e manutenção): treino 22; avaliação 5; manutenção 8 (36 benchmarks do survey) (p. 26: «Training data development has received more attention, if we measure it based on the number of benchmarks (22), compared to evaluation data development (5) and data maintenance (8).»)

### Antes e depois dos LLMs

- Com grandes modelos de linguagem, a tarefa pode ser feita ajustando só a entrada, com o modelo fixo, o que é o caso da engenharia de prompts. (p. 20: «With the advent of large language models, it becomes feasible to accomplish a task by solely fine-tuning the input to probe knowledge from the model, while keeping the model fixed.»)
- Segundo o texto, outro trabalho (o GPT-3) mudou pouco a arquitetura em relação ao GPT-2 e investiu em um conjunto de treino bem maior e de alta qualidade. (p. 4: «Compared to GPT-2 \[188\], GPT-3 \[34\] only made minor modifications in the neural architecture while spending efforts collecting a significantly larger high-quality dataset for training.»)
- Segundo o texto, outro trabalho (o ChatGPT) usa aprendizado por reforço com feedback humano para gerar dados rotulados de alta qualidade. (p. 4: «ChatGPT \[174\], a remarkably successful application of GPT-3, adopts a similar neural architecture as GPT-3 and uses a reinforcement learning from human feedback procedure \[48\] to generate high-quality labeled data for …»)

### Limites

- O próprio survey declara que não consegue cobrir todos os aspectos da IA centrada em dados. (p. 27: «However, although we have endeavored to broadly and comprehensively cover various tasks and techniques, it is impossible to include every aspect of data-centric AI.»)
- O texto declara que o DataPerf, o benchmark unificado mais avançado, suporta poucas tarefas. (p. 29: «Although DataPerf \[155\] has made notable progress towards this objective, it currently supports only a limited number of tasks.»)
- A busca de pipelines tem alto custo computacional, que cresce com o número de módulos. (p. 16: «Despite these progresses, pipeline search still faces a significant challenge due to the high computational overhead since the search algorithm often needs to try different module combinations repeatedly.»)
- Métodos de busca para aumento de dados aumentam o custo de computação e armazenamento. (p. 16: «Although search-based algorithms can identify the best strategies with trial and error, it also increases the computation and storage costs, which can be a limiting factor in some applications.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
