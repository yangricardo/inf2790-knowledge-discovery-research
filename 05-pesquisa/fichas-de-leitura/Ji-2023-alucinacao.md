---
titulo: "Ficha de leitura: Ji et al. (2023), alucinação em geração de linguagem natural (levantamento)"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: fichas de leitura
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Ji et al. (2023), alucinação em geração de linguagem natural (levantamento)"
description: "Levantamento sobre alucinação em geração de linguagem natural (NLG, natural language generation): definição, causas, métricas e mitigação;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2202.03629"
  - resource: "https://doi.org/10.1145/3571730"
  - resource: ../referencias-md/Ji-2023-alucinacao.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Ji et al. (2023), alucinação em geração de linguagem natural (levantamento)

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2202.03629](https://arxiv.org/pdf/2202.03629) · **DOI:** [https://doi.org/10.1145/3571730](https://doi.org/10.1145/3571730) · **Página do artigo:** [https://arxiv.org/abs/2202.03629](https://arxiv.org/abs/2202.03629)
>
> **Texto extraído:** [`referencias-md/Ji-2023-alucinacao.md`](../referencias-md/Ji-2023-alucinacao.md) (marker-fast; 59 páginas, 4 tabelas, 1 imagem) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Ji-2023-alucinacao.pdf`, SHA-256 `2c095a109c69…`
>
> **Palavras-chave** declaradas pelo artigo: Hallucination; Intrinsic Hallucination; Extrinsic Hallucination; Faithfulness in NLG; Factuality in NLG; Consistency in NLG; arXiv cs.CL · inferidas da leitura: divergência fonte-referência; métricas de fidelidade; geração de texto a partir de dados; alucinação numérica; avaliação humana; sumarização abstrativa; mitigação por limpeza de dados
>
> **Contribuição para a pesquisa:** Dá definição, tipos, causas, métricas e mitigações da alucinação, mostrando que o problema é anterior aos LLMs e que a qualidade dos dados é uma das causas. É levantamento sem experimento nem protocolo de busca: os percentuais são de terceiros e nada mede os agentes desta pesquisa, o português ou citações fabricadas. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Levantamento sobre alucinação em geração de linguagem natural (NLG, *natural language generation*): definição, causas, métricas e mitigação; está na pesquisa porque o artigo da disciplina o cita como um dos riscos conhecidos que acompanham os grandes modelos de linguagem (LLMs).

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título e autoria | *Survey of Hallucination in Natural Language Generation*. Ziwei Ji, Nayeon Lee, Rita Frieske, Tiezheng Yu, Dan Su, Yan Xu, Etsuko Ishii, Yejin Bang, Delong Chen, Wenliang Dai, Ho Shu Chan, Andrea Madotto e Pascale Fung | `[V]` PDF p. 1 |
| Versão lida | arXiv 2202.03629, **versão 7, de 14/07/2024**, no molde da ACM, com os campos de publicação por preencher (volume 1, número 1, fevereiro de 2022, DOI vazio) | `[V]` PDF p. 1 |
| Versão citada | *ACM Computing Surveys*, 2023, [DOI 10.1145/3571730](https://doi.org/10.1145/3571730) | `[NV]` não está no PDF; vem do `refs.bib` e do índice dos PDFs |
| Diferença conhecida | a seção 13, sobre LLMs, traz a nota de que foi atualizada em janeiro de 2024, depois do ano citado. O que a versão do periódico contém não foi verificado (`[NV]`) | `[V]` PDF pp. 1 e 36 |
| PDF local | `05-pesquisa/referencias-pdf/Ji-2023-alucinacao.pdf`, 59 páginas; licença não conferida (`[NV]`) | `[V]` |

Lido: pp. 1 a 20 (partes gerais e sumarização), 24 a 29 (perguntas e respostas e *data-to-text*) e 35 a 42 (LLMs e conclusão). **Não lido:** diálogo (pp. 20 a 24), tradução automática (pp. 29 a 33), visão e linguagem (pp. 33 a 35) e as referências (pp. 42 a 59).

## 2. O que foi avaliado

**Nada foi avaliado por experimento.** É um levantamento da literatura. O texto não descreve bases, termos de busca nem critérios de seleção (busca no PDF) `[I]`.

- **Organização (PDF pp. 1 e 4):** visão geral (definições, causas, métricas, mitigação, futuro); seis tarefas (sumarização abstrativa, diálogo, perguntas e respostas generativas, *data-to-text*, tradução e visão e linguagem); e LLMs `[V]`.
- **Definição (PDF p. 4):** texto gerado sem sentido ou infiel à fonte fornecida. Há duas classes: **intrínseca**, que contradiz a fonte, e **extrínseca**, que não pode ser verificada nela. A extrínseca nem sempre é erro `[V]`.
- **Fidelidade e factualidade (PDF p. 5):** fidelidade é coerência com a fonte dada; factualidade é conformidade com o mundo `[V]`.
- **Tolerância (PDF p. 5):** muito baixa em sumarização e em *data-to-text* (texto a partir de dados estruturados) `[V]`.
- **Causas nos dados (PDF pp. 5 a 8):** divergência entre fonte e referência, por coleta heurística ou pela natureza da tarefa; duplicatas não filtradas no corpus de pré-treino `[V]`.
- **Causas no treino e na inferência (PDF pp. 8 e 9):** representação imperfeita, erro de decodificação, viés de exposição e preferência pelo conhecimento guardado nos parâmetros `[V]`.
- **Métricas (PDF pp. 9 a 11):** estatísticas; baseadas em modelo (extração de informação, perguntas e respostas, inferência textual, classificadores, modelos de linguagem); e avaliação humana, ainda uma das mais usadas `[V]`.
- **Mitigação (PDF pp. 11 a 15):** por dados (construir ou limpar conjuntos, enriquecer a entrada) e por modelo e inferência (arquitetura, treino, pós-processamento) `[V]`.
- **LLMs (PDF pp. 35 a 42):** a definição passa a incluir o desvio dos dados de treino; a fluência torna o erro mais difícil de achar; métricas com e sem referência; mitigação por qualidade dos dados, geração aumentada por recuperação (RAG), reforço com retorno humano, decodificação, cadeias de raciocínio, pós-edição e conjunto de modelos `[V]`.

## 3. Os números e o que cada um mede

Todos vêm de trabalhos citados. As condições originais **não foram conferidas** (`[NV]`).

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| 62% | primeiras frases do WikiBio com informação que não está na caixa de dados correspondente | citado de Dhingra e colegas | `[V]` p. 7 |
| 25% | resumos de sistemas de sumarização abstrativa com conteúdo alucinado | três sistemas anteriores aos LLMs atuais, citado de Falke e colegas | `[V]` pp. 9 e 17 |
| 74% | amostras do conjunto QMSum com fatos inconsistentes | citado de Zhong e colegas | `[V]` p. 20 |
| 817 perguntas, 38 categorias | benchmark de veracidade TruthfulQA | citado de Lin e colegas | `[V]` p. 26 |
| 41% para 21% | taxa de alucinação em tarefas de domínio fechado, do GPT-3 para o InstructGPT | citado; o texto extraído perdeu o segundo valor, conferido no PDF | `[V]` p. 39 |

### Figuras e tabelas em imagem (lidas na imagem)

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![esquemas de treino](../referencias-md/imagens/107700708513d600.png)](../referencias-md/imagens/107700708513d600.png) | PDF p. 13 | Figura 1 (`10770070`) | três esquemas de treino contra alucinação `[V]` | *Planning/Sketching*, *Reinforcement Learning*, *Multi-task Learning* `[V]`; sem números | o mesmo, em texto (pp. 13 e 14) |

## 4. O que é comparado

- Não há comparação com resultado próprio.
- Os autores se diferenciam de levantamentos anteriores, restritos a uma tarefa (sumarização ou tradução) (PDF p. 3) `[D]`.
- A Tabela 2 (PDF p. 7) distribui métricas e métodos de mitigação por tarefa `[V]`.

## 5. Limites

**Declarados** `[V]`:

- O foco são tarefas com entrada em texto contra a qual a saída pode ser conferida; o multimodal aparece de forma breve (PDF p. 3).
- Não há seção de limitações do próprio levantamento.

**Problemas em aberto que os autores apontam** `[V]`:

- métricas finas, verificação de fatos e métricas que se generalizem (PDF p. 15);
- alucinação em **números** (PDF pp. 16 e 29);
- alucinação extrínseca, textos longos, raciocínio e controle (PDF pp. 16 e 17);
- línguas e domínios com poucos recursos e a expressão de incerteza (PDF p. 41);
- pouca compreensão teórica da alucinação em LLMs (PDF p. 42).

**Achados pela leitura** `[I]`:

- Sem protocolo de busca, o levantamento não permite dizer quanto da literatura cobre.
- A maior parte trata de modelos anteriores aos LLMs de uso geral; os LLMs ficam numa seção posterior.

## 6. O que o projeto usa

O contexto da pesquisa ainda não tem eixos, diferenciais nem lacunas registradas, e a linha de base `B1` não está descrita. As ligações abaixo são com as perguntas do artigo da disciplina.

- **Citação** (`sections/introducao.tex`, linha 1): "alucinação em geração de linguagem" como risco conhecido. Confere (PDF pp. 1 e 3) `[V]`.
- **Pergunta central (antes e depois dos LLMs):** a alucinação **não começa com os LLMs**; já era estudada em sumarização, tradução e *data-to-text* (PDF pp. 1 a 5). O que o levantamento diz que muda com os LLMs é a definição mais ampla e a dificuldade de perceber o erro (PDF p. 36) `[I]`.
- **Qualidade e proveniência:** a qualidade e a duplicação dos dados são causa (PDF pp. 5 a 8) e a limpeza é mitigação (PDF pp. 12 e 38). Liga a curadoria ao risco `[I]`.
- **Tarefas do ciclo:** gerar texto a partir de tabelas, registros de bases e grafos tem erro próprio (PDF p. 27) `[V]`; vale para relatórios gerados de uma base curada `[I]`.
- **Avaliação:** métricas comuns de qualidade de texto correlacionam mal com o julgamento humano sobre alucinação (PDF p. 9) `[V]`.
- **Pergunta sobre o processo:** a separação entre intrínseca e extrínseca pode classificar os erros achados ao conferir fichas escritas por agente contra a fonte `[I]`.

## 7. O que não podemos afirmar

- Qual é a taxa de alucinação dos LLMs atuais ou dos agentes usados nesta pesquisa: não há medida.
- Que os percentuais citados se comparam entre si: medem tarefas, dados e sistemas diferentes.
- Nada específico sobre português, curadoria de registros bibliográficos ou apoio à decisão.
- Nada sobre **citações fabricadas**: o levantamento não trata do tema (busca no PDF). Para isso o artigo usa outra referência.
- Que o conteúdo sobre LLMs está na versão de 2023 que o artigo cita (`[NV]`).

## 8. Cálculos e leituras nossas (`[I]`)

- O resumo diz que o levantamento tem duas partes e enumera três (PDF p. 1). A leitura provável é que a parte de LLMs entrou depois.
- De 41% para 21% é uma redução de cerca de metade. Não se aplica fora das tarefas e dos modelos medidos.

## 9. Referências cruzadas

- [Tan et al. (2024), LLMs para anotação](Tan-2024-llm-anotacao.md): alucinação como risco das anotações.
- [Gao et al. (2023), respostas com citações](Gao-2023-alce-citations.md): avaliação automática do apoio das afirmações.
- [Walters (2023), citações fabricadas (texto extraído)](../referencias-md/Walters-2023-citacoes-fabricadas.md): o risco que este levantamento não cobre.

## 10. Para o autor reler

- Escolher entre citar a versão do periódico (2023) ou a versão 7 do arXiv. Se algo da seção sobre LLMs for usado, citar a versão 7.
- Se a introdução deve dizer que a alucinação é anterior aos LLMs, para não parecer um risco novo.
- Conferir na versão do periódico a existência e o conteúdo da seção sobre LLMs.

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: levantamento. Abordagem: compara os dois.

O estudo é um levantamento sobre alucinação em geração de linguagem natural: define e categoriza o fenômeno, reúne métricas e métodos de mitigação e os revisa por tarefa (sumarização, diálogo, perguntas e respostas generativas, texto a partir de dados, tradução e visão-linguagem). Dedica uma seção final aos grandes modelos de linguagem (LLMs); a parte lida aqui vai até essa seção.

### Conclusões do estudo

- Os autores acreditam que métodos gerais e robustos de pré-processamento de dados podem ajudar a mitigar alucinações em NLG. (p. 16: «believe that general and robust data pre-processing methods can help mitigate the hallucinations in NLG.»)
- Os autores concluem que é preciso buscar estratégias que reduzam o custo da mitigação de alucinações, sem tornar os LLMs excessivamente conservadores. (p. 41: «In light of these findings, it is clear that we must explore strategies to minimize the cost during hallucination mitigation»)
- Os autores defendem que o conceito de alucinação deve ser distinguido do de factualidade, pois os dados de treino podem conter informação não factual. (p. 36: «the concept of hallucination should be distinguished from that of factuality.»)
- O levantamento reúne a literatura sobre alucinação em NLG, com métricas de avaliação, métodos de mitigação e desafios para pesquisas futuras. (p. 42: «In this survey, we provide the first comprehensive overview of the hallucination problem in NLG, summarizing existing evaluation metrics, mitigation methods, and the remaining challenges for future research.»)
- Em sumarização abstrativa e em tradução automática, a alucinação é relativamente fácil de detectar contra a evidência da fonte. (p. 42: «Hallucination is relatively easy to detect in abstractive summarization and in NMT against the evidence in the source.»)
- Há muitos desafios em aberto para identificar e mitigar alucinações em NLG. (p. 42: «There remain many challenges ahead in identifying and mitigating hallucinations in NLG, and we hope research in this area can benefit from this survey.»)

### Subpergunta 1: tarefas e automação

- Limpeza automática: encontrar, no corpus paralelo existente, informação irrelevante ou contraditória à entrada, e filtrá-la. (p. 12: «In order to alleviate semantic noise issues, another approach is to find information that is irrelevant or contradictory to the input from the existing parallel corpus and then filter»)
- Segundo o texto, alguns trabalhos pontuam cada par fonte-referência e filtram os exemplos com alucinação, no nível da instância. (p. 12: «Some works \[162, 215, 230\] have dealt with the hallucination issue at the instance level by using a score for each source-reference pair and filtering out hallucinated ones.»)
- Segundo o texto, no pré-treino do GPT-3 foi aplicado um método automático de filtragem baseado em classificador. (p. 38: «for the pretraining of GPT-3 \[20\], a classifier-based automatic filtering method was applied»)

### Subpergunta 2: arquiteturas

- Segundo o texto, métricas baseadas em NLI tomam como escore de alucinação a probabilidade de implicação entre a fonte e o texto gerado. (p. 10: «More specifically, NLI-based metrics define the hallucination/faithfulness score to be the entailment probability between the source and its generated text»)
- Segundo o texto, a RAG usa fontes externas para aumentar a confiabilidade dos modelos generativos e é um método comum contra a alucinação. (p. 39: «RAG is a technique that leverages external sources to enhance the reliability of generative models \[176, 313\], which is a popular method used to mitigate hallucination \[64\].»)
- Segundo o texto, o Llama 2 com RLHF (aprendizado por reforço com retorno humano) gerou de forma consistente respostas factuais a perguntas sobre informação factual. (p. 39: «Similarly, Llama2 \[254\] demonstrates that post-RLHF, the model consistently generated factual responses to prompts on factual information.»)

### Subpergunta 3: papel das pessoas

- Segundo o texto, a avaliação humana segue como uma das abordagens mais usadas, porque a avaliação automática de alucinação é difícil e imperfeita. (p. 11: «Due to the challenging and imperfect nature of the current automatic evaluation of hallucinations in NLG, human evaluation \[226, 233\] is still one of the most commonly used approaches.»)
- Segundo o texto, outros trabalhos geram dados com o modelo e pedem a anotadores que rotulem se as saídas contêm alucinação. (p. 12: «other works \[75, 101\] leverage the model to generate data and instruct annotators to label whether these outputs contain hallucinations or not»)
- Segundo o texto, a OpenAI usou dados do ChatGPT que usuários marcaram como não factuais, com comparações rotuladas, para treinar modelos de recompensa. (p. 39: «OpenAI collected real-world ChatGPT data that were flagged as non-factual by users and used it together with additional labeled comparison data to train their reward models»)

### Subpergunta 4: qualidade e proveniência

- O texto afirma que a principal causa de alucinação vinda dos dados é a divergência entre fonte e referência. (p. 5: «The main cause of hallucination from data is source-reference divergence.»)
- Segundo o texto, a qualidade dos dados de pré-treino pode ser garantida coletando dados de fontes confiáveis e reduzindo dados defeituosos ou ruidosos. (p. 38: «This can be performed through the collection of pretraining data from credible sources \[253\] and the minimization of defective and noisy data such as those that are unreliable or unverifiable \[316\].»)

### Subpergunta 5: avaliação

- Segundo o texto, vários estudos mostram que métricas convencionais de qualidade de escrita não servem para quantificar a alucinação. (p. 9: «Recently, various studies have illustrated that most conventional metrics used to measure the quality of writing are not adequate for quantifying the level of hallucination \[218\].»)
- Segundo o texto, modelos treinados com dados de inferência (NLI) transferem mal para sumarização, o que reduz a confiabilidade dessas métricas. (p. 18: «However, Falke et al. \[66\] discover that models trained on NLI datasets can not transfer well to abstractive summarization tasks, degrading the reliability of NLI-based hallucination metrics.»)
- Métricas dependentes de referência costumam ser benchmarks de alucinação, que medem o nível de alucinação e não o risco de diferentes LLMs. (p. 36: «Reference-dependent metrics are often formatted as “hallucination benchmarks” that measure the hallucination level not risks of different LLMs.»)
- O levantamento resume as métricas de avaliação existentes para alucinação em NLG. (p. 42: «In this survey, we provide the first comprehensive overview of the hallucination problem in NLG, summarizing existing evaluation metrics, mitigation methods, and the remaining challenges for future research.»)
- Segundo o texto, a alucinação é relativamente fácil de detectar em sumarização abstrativa e em tradução automática, contra a fonte. (p. 42: «Hallucination is relatively easy to detect in abstractive summarization and in NMT against the evidence in the source.»)

### Subpergunta 6: lacunas

- A maioria das métricas de alucinação mede alucinação intrínseca e extrínseca juntas, numa única métrica. (p. 15: «Most of the existing hallucination metrics measure intrinsic and extrinsic hallucinations together as a unified metric.»)
- Os métodos de mitigação existentes não se concentram em alucinação com números. (p. 16: «Most existing mitigation methods do not focus on the hallucination of numerals.»)
- Segundo o texto, a alucinação extrínseca foi pouco estudada na mitigação, porque é mais difícil de reduzir. (p. 16: «while extrinsic hallucination has been somewhat overlooked as it is more challenging to reduce \[104\].»)
- Segundo o texto, a compreensão da alucinação em LLMs continua limitada, apesar do esforço empírico. (p. 42: «Although the research community has put extensive efforts into developing empirical methods for measuring and mitigating hallucinations, our understanding of LLM hallucination still remains limited.»)
- Falta um referencial teórico confiável e formulações matemáticas rigorosas para responder a perguntas básicas sobre alucinação. (p. 42: «The absence of reliable theoretical frameworks and rigorous mathematical formulations hinders our ability to answer fundamental questions and make further advancements.»)
- Segundo o texto, há muitos desafios em aberto para identificar e mitigar alucinações em NLG. (p. 42: «There remain many challenges ahead in identifying and mitigating hallucinations in NLG, and we hope research in this area can benefit from this survey.»)

### O que foi medido

- proporção de resumos com conteúdo alucinado (sumarização abstrativa): 25% dos resumos (sistemas de sumarização abstrativa de ponta, avaliados com ROUGE, BLEU e METEOR (dado do trabalho citado \[66\])) (p. 9: «It has been shown that state-of-the-art abstractive summarization systems, evaluated with metrics such as ROUGE, BLEU, and METEOR, have hallucinated content in 25% of their generated summaries \[66\].»)
- tamanho de um benchmark de veracidade em perguntas e respostas (TruthfulQA): 817 perguntas em 38 categorias (perguntas para medir a veracidade de modelos de linguagem em QA) (p. 26: «Lin et al. \[155\] propose a benchmark, which comprises 817 questions that span 38 categories, to measure the truthfulness of a language model in the QA task.»)

### Antes e depois dos LLMs

- Nos LLMs, a alucinação deixa de ser só desvio da entrada: passa a incluir desvios dos dados de treino, e por isso se aproxima do tipo extrínseco. (p. 36: «Consequently, hallucination in LLMs not only signifies deviations from the source input but also extends to deviations from training»)
- Com LLMs, a fluência e a convicção das respostas tornam as alucinações mais difíceis de identificar. (p. 36: «Even worse, since LLMs generate highly fluent and convincing responses, their hallucinations become more difficult to identify»)
- O conhecimento dos LLMs vem quase todo do pré-treino, o que coloca a qualidade dos dados de pré-treino em primeiro plano. (p. 38: «Recent studies \[323\] show that the knowledge within LLMs is almost entirely acquired during pretraining.»)

### Limites

- O estudo declara que trata principalmente de tarefas unimodais de geração de texto com entrada textual. (p. 3: «We mainly discussed hallucination of the unimodal NLG tasks that have textual input sources upon which the generated text can be assessed.»)
- Métricas lexicais são simples e eficazes, mas só tratam informação léxica e falham com variações sintáticas ou semânticas. (p. 10: «Although simple and effective, one potential limitation of lexical matching is that it can only handle lexical information. Thus, it fails to deal with syntactic or semantic variations \[229\].»)
- As métricas obtidas por avaliação humana costumam vir de uma amostra pequena dos dados. (p. 25: «However, the metrics obtained via human evaluation come normally from a small sample of the data.»)
- Métricas sem referência, para estimar o risco de alucinação de LLMs, são menos confiáveis que as que usam referência. (p. 37: «Although not as reliable as reference-based ones, these metrics»)
<!-- extracao:fim -->

## Veja também

- [Texto extraído](../referencias-md/Ji-2023-alucinacao.md)
- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
