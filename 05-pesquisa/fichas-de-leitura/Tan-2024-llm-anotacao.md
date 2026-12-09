---
titulo: "Ficha de leitura: Tan et al. (2024), LLMs para anotação e síntese de dados (levantamento)"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: fichas de leitura
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Tan et al. (2024), LLMs para anotação e síntese de dados (levantamento)"
description: "Levantamento sobre o uso de grandes modelos de linguagem (LLMs) para anotar e gerar dados;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://aclanthology.org/2024.emnlp-main.54.pdf"
  - resource: "https://doi.org/10.18653/v1/2024.emnlp-main.54"
  - resource: ../referencias-md/Tan-2024-llm-anotacao.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Tan et al. (2024), LLMs para anotação e síntese de dados (levantamento)

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://aclanthology.org/2024.emnlp-main.54.pdf](https://aclanthology.org/2024.emnlp-main.54.pdf) · **DOI:** [https://doi.org/10.18653/v1/2024.emnlp-main.54](https://doi.org/10.18653/v1/2024.emnlp-main.54)
>
> **Texto extraído:** [`referencias-md/Tan-2024-llm-anotacao.md`](../referencias-md/Tan-2024-llm-anotacao.md) (marker-fast; 28 páginas, 7 tabelas, 2 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Tan-2024-llm-anotacao.pdf`, SHA-256 `148d84298fa3…`
>
> **Palavras-chave** inferidas da leitura: dados sintéticos; LLM como juiz; filtragem de anotações; coanotação humano-LLM; ajuste fino supervisionado; alinhamento de modelos; colapso de modelo
>
> **Contribuição para a pesquisa:** Organiza o uso de LLMs em anotação em geração, avaliação com filtragem e uso das anotações, e lista riscos como alucinação, viés e colapso de modelo. É levantamento sem protocolo de busca declarado e sem medida própria de qualidade; foca linguagem natural e treino de modelos, não a curadoria em apoio à decisão. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Levantamento sobre o uso de grandes modelos de linguagem (LLMs) para anotar e gerar dados; está na pesquisa porque o artigo da disciplina o cita como evidência de que LLMs passaram a ser propostos para anotação, uma das tarefas do ciclo de curadoria.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autoria, veículo e ano | Zhen Tan, Dawei Li, Song Wang, Alimohammad Beigi, Bohan Jiang, Amrita Bhattacharjee, Mansooreh Karami, Jundong Li, Lu Cheng e Huan Liu. *Large Language Models for Data Annotation and Synthesis: A Survey*. *Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing* (EMNLP), pp. 930 a 957, novembro de 2024 | `[V]` PDF p. 1 |
| Link | [DOI 10.18653/v1/2024.emnlp-main.54](https://doi.org/10.18653/v1/2024.emnlp-main.54); [ACL Anthology](https://aclanthology.org/2024.emnlp-main.54.pdf) | `[NV]` o PDF não imprime o DOI |
| PDF local | `05-pesquisa/referencias-pdf/Tan-2024-llm-anotacao.pdf`, 28 páginas | `[V]` |
| Estado da evidência | levantamento publicado em anais; os autores declaram ter usado o ChatGPT-4 para revisar trechos do texto (PDF p. 24); licença não conferida (`[NV]`) | `[V]` PDF p. 24 |

Lido: pp. 1 a 10 e o apêndice (pp. 23, 24 e a primeira tabela, p. 25). Das demais tabelas (pp. 26 a 28) só foram procurados valores. A lista de referências (pp. 10 a 22) não foi lida.

## 2. O que foi avaliado

**Nada foi avaliado por experimento.** É um levantamento que organiza a literatura.

- **Escopo (PDF p. 2):** modelos de linguagem puros; os multimodais não são cobertos em profundidade `[V]`.
- **O que chamam de anotação (PDF pp. 1 e 2):** rótulos de classe, rótulos intermediários, confiança, preferência, relações entre entidades, papéis semânticos, ordem temporal e a geração de instruções, respostas, justificativas e avaliações para treinar modelos `[V]`.
- **Modelo conceitual (PDF p. 2):** um anotador (o LLM) e um aprendiz de tarefa, que usa os dados anotados `[V]`.
- **Três eixos:**
  - geração: instrução e resposta, rótulo, justificativa, comparação aos pares, avaliação em texto e dados de domínio (PDF pp. 2 a 6) `[V]`;
  - avaliação e filtragem das anotações (PDF pp. 6 e 7) `[V]`;
  - uso: ajuste fino, alinhamento e inferência (PDF pp. 7 e 8) `[V]`.
- **Método do levantamento:** o texto não descreve bases consultadas, termos de busca, período nem critérios de inclusão (busca no PDF) `[I]`.

**Como se avalia uma anotação, segundo o levantamento** (PDF pp. 6 e 7) `[V]`:

- pessoas comparam a saída do modelo com referências ou a examinam à mão;
- métricas próprias de cada tarefa;
- comparação com rótulos de referência numa pequena amostra rotulada;
- um LLM como juiz;
- filtros por regra, por fonte externa ou pelo próprio LLM.

**Antes e depois (PDF pp. 2 e 4):** conjuntos de dados e justificativas dependiam antes de anotadores e especialistas humanos, o que limitava a escala `[V]`.

## 3. Os números e o que cada um mede

O corpo do texto (pp. 1 a 10) não traz percentual nem métrica de qualidade de anotação (busca no PDF) `[I]`. Os números abaixo vêm de trabalhos citados e **não foram conferidos na fonte original** (`[NV]`).

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| 1 billion personas | coleção usada para diversificar dados sintéticos (Persona Hub) | trabalho citado | `[V]` p. 3 |
| US$ 600 pelo conjunto | custo de anotação do Self-Instruct, com GPT-3 | tabela do apêndice | `[V]` p. 25 |
| US$ 0,74 por amostra | custo do *Tree of Thoughts*, com GPT-4 | tabela do apêndice | `[V]` p. 25 |
| US$ 0,67 por amostra | custo do RLAIF (aprendizado por reforço com avaliação de IA), com PaLM-2 | tabela do apêndice | `[V]` p. 25 |
| US$ 223,55 pelo conjunto | custo do SynthIE (dados para extração de informação), com GPT-3.5 | tabela do apêndice | `[V]` p. 26 |

### Figuras e tabelas em imagem (lidas na imagem)

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| (vetorial, sem arquivo extraído; lida na página renderizada) | PDF p. 3 | Figura 1 | taxonomia em três blocos: geração, avaliação e uso das anotações `[V]` | geração: *Instruction & Response*, *Label*, *Rationale*, *Pairwise Feedback*, *Textual Feedback*, *Domain-specific Data*; avaliação: *Evaluating* e *Filtering & Selection*; uso: *Supervised Fine-tuning*, *Alignment Tuning*, *Inference Time* `[V]` | a extração só traz fragmentos da figura |
| [![painel do Stack AI](../referencias-md/imagens/8fc8723538e72d63.png)](../referencias-md/imagens/8fc8723538e72d63.png) | PDF p. 23 | Figura 3 (`8fc87235`) | tela de um fluxo de classificação com dois passos de LLM no serviço Stack AI `[V]` | *Input*, *OpenAI*, *gpt-4*, *Output*; sem resultado de avaliação | a legenda diz que é a interface para desenhar e acompanhar o fluxo; valor baixo para a pesquisa `[I]` |
| [![anotação no UBIAI](../referencias-md/imagens/196ddbcf5dc22a98.png)](../referencias-md/imagens/196ddbcf5dc22a98.png) | PDF p. 23 | Figura 4 (`196ddbcf`) | entidades marcadas num PDF de ficha de segurança química, na ferramenta UBIAI `[V]` | rótulos *PRODUCT_NAME*, *PRODUCT_NUMBER*, *CAS_NUMBER*, *USE_CASES* | a legenda diz que é o resultado de uma anotação; valor baixo para a pesquisa `[I]` |

## 4. O que é comparado

- Não há comparação entre métodos com resultado próprio.
- O levantamento se diferencia de outros sobre LLMs, voltados a arquitetura, treino e avaliação em tarefas finais, por focar a anotação (PDF p. 2) `[V]`.

## 5. Limites

**A seção *Limitations* (PDF p. 10) trata dos limites da anotação por LLM, não do levantamento** `[V]`:

- viés de amostragem e alucinação;
- reprodução de vieses sociais;
- dependência de dados de alta qualidade, cuja curadoria é trabalhosa;
- exigência de engenharia de *prompt* e de ajuste fino;
- risco de sobreajuste e pouca generalização;
- custo computacional.

**Outros riscos apontados** `[V]`: colapso de modelos treinados com saídas de outros modelos (PDF pp. 8 e 9); alucinação nas anotações, que pede verificação automática e manual (PDF p. 9); resultados enviesados ou injustos sem julgamento humano em decisões de alto risco (PDF p. 8).

**Achados pela leitura** `[I]`:

- Sem método de busca declarado, não se sabe o que ficou de fora.
- Não há peso de evidência: pré-publicações e artigos publicados aparecem lado a lado.
- As frases favoráveis da introdução (PDF p. 1) vêm sem medida no próprio texto.

## 6. O que o projeto usa

O contexto da pesquisa ainda não tem eixos, diferenciais nem lacunas registradas, e a linha de base `B1` não está descrita. As ligações abaixo são com as perguntas do artigo da disciplina.

- **Citações** (`sections/introducao.tex`, linha 1, e `sections/fundamentacao.tex`, linha 9): o uso de LLMs em anotação e síntese de dados confere com o resumo (PDF p. 1) `[V]`.
- **Tarefas e automação por etapa:** anotação e geração de dados passam a ser propostas para o LLM (PDF pp. 2 a 6) `[V]`.
- **Papel das pessoas:** o levantamento cita a coanotação entre pessoa e LLM, que reparte o trabalho conforme a incerteza (PDF pp. 3 e 9) `[V]`.
- **Qualidade e avaliação:** os modos de avaliar e filtrar das pp. 6 e 7 são candidatos a categorias de extração do estudo `[I]`.
- **Lacunas depois dos LLMs:** colapso de modelo, alucinação e ética (PDF pp. 8 e 9) `[V]`.
- **Pergunta sobre o processo:** as fichas desta pesquisa são anotação feita por LLM. Conferir uma amostra contra rótulos humanos (procedimento descrito na p. 6) é um controle que o projeto pode aplicar `[I]`.

## 7. O que não podemos afirmar

- Que a anotação por LLM iguala ou supera a humana: o levantamento não mede.
- Que isso vale para curadoria de dados em sistemas de apoio à decisão: o foco é processamento de linguagem natural e treino de modelos.
- Que cobre dados tabulares ou grafos em profundidade: aparecem num parágrafo (PDF p. 5).
- Que vale para português: o texto só menciona anotação multilíngue de passagem (PDF p. 6).
- Que é uma revisão sistemática.
- Que os custos das tabelas valem hoje: são dos trabalhos originais, com modelos e preços daquela época.

## 8. Cálculos e leituras nossas (`[I]`)

- A palavra "síntese" no título é **geração** de dados sintéticos, não síntese de evidências. No texto em português, "síntese de dados" pode ser lido como a etapa de uma revisão que combina os dados extraídos.
- O artigo da disciplina apresenta o levantamento sob "Na gestão de dados"; o levantamento se situa em aprendizado de máquina e linguagem natural (PDF p. 2).

## 9. Referências cruzadas

- [Ji et al. (2023), alucinação em geração de linguagem](Ji-2023-alucinacao.md): definição e métricas do erro que o levantamento aponta.
- [Zheng et al. (2023), juiz LLM](Zheng-2023-llm-as-judge.md): avaliação com um LLM como juiz, medida em experimento.

## 10. Para o autor reler

- Se "síntese de dados" no artigo deve virar "geração de dados sintéticos".
- Se algum dado deste levantamento entrar em argumento sobre qualidade, buscar o estudo primário.
- A entrada `tan2024annotation` do `refs.bib` está sem as páginas 930 a 957.

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: levantamento. Abordagem: com LLM.

Levantamento sobre o uso de LLMs para gerar, avaliar e usar anotações e dados sintéticos em aprendizado de máquina e PLN, com taxonomia dos tipos de dados anotados. Reúne métodos e tabelas de trabalhos citados, sem experimento próprio.

### Conclusões do estudo

- Conclui que o uso de LLMs para anotação e síntese de dados é uma fronteira promissora, com soluções para a escassez de dados e melhora da qualidade e da eficiência do processo. (p. 9: «The exploration of LLMs for data annotation and synthesis has revealed an exciting frontier in NLP, presenting novel solutions to longstanding challenges like data scarcity, and enhancing annotation quality and process …»)
- Recomenda que estudos futuros conciliem o avanço tecnológico com as consequências sociais, o uso ético, a equidade e a transparência. (p. 8: «Future studies should harmonize technological advancements with societal consequences, including considering social implications, ensuring ethical use, promoting fairness, and maintaining transparency.»)
- Termina apontando desafios persistentes e questões em aberto para pesquisas futuras. (p. 9: «Additionally, we introduce a comprehensive categorization of techniques and compile extensive benchmark datasets to support ongoing research endeavors, concluding with an examination of persistent challenges and open …»)

### Subpergunta 1: tarefas e automação

- O levantamento examina a síntese de anotações por LLM para instrução e resposta, racionais, feedback em pares, feedback textual e outros dados de domínio específico. (p. 2: «We dive into the process of synthesizing annotations for various data types, including instruction & response, rationale, pairwise feedback, textual feedback, and other domain-specific»)
- Segundo o texto, outro trabalho usa LLMs para rotular tweets sobre a vacina contra COVID-19 e compara o desempenho com anotadores humanos. (p. 4: «Moreover, Tekumalla and Banda (2023) evaluate the utilization of LLM in labeling COVID-19 vaccine-related tweets, with the purpose of comparing performance against human annotators.»)
- Segundo o texto, outros trabalhos buscam automatizar a anotação de rótulos com apoio de LLMs. (p. 3: «Nowadays, many researchers focus on automating label annotation with the assistance of LLMs Yadav et al. (2024).»)

### Subpergunta 2: arquiteturas

- O estudo foca em LLMs avançados, como GPT-4 e LLaMA, como anotadores (modelo A). (p. 2: «Our primary focus is on utilizing advanced LLMs like GPT-4 (OpenAI, 2023) and LLaMA (Touvron et al., 2023a) as annotators (A)»)
- Segundo o texto, outro trabalho usa um interpretador de programas (program-of-thought) para executar o programa gerado e convertê-lo em uma resposta específica. (p. 8: «For example, Chen et al. (2023e) use a program interpreter in programof-thought (PoT) to execute the generated program and convert it to a specific answer.»)
- Segundo o texto, em tree-of-thought, outros trabalhos criam um avaliador de estados adicional, com prompts específicos e reaproveitando o LLM base. (p. 8: «In tree-of-thought (ToT), Hao et al. (2023); Yao et al. (2024) build an additional state evaluator by designing specific prompts and repurposing the base LLM.»)

### Subpergunta 3: papel das pessoas

- Segundo o texto, outro trabalho propõe coanotação humano-LLM de textos não estruturados em escala. (p. 3: «One interesting work from Li et al. (2023b) proposes CoAnnotating, a novel paradigm for Human- LLM co-annotation of unstructured texts at scale.»)
- Segundo o texto, outro trabalho distribui as tarefas de anotação entre humanos e LLMs com base na incerteza. (p. 9: «Li et al. (2023b) proposes the CoAnnotating framework, which uses uncertainty-guided work allocation between humans and LLMs»)
- Segundo o texto, outro trabalho propõe padrões e boas práticas para o uso confiável, reprodutível e ético de LLMs como anotadores. (p. 4: «To address the potential limitation of LLMs’ annotation, Törnberg (2024) propose a comprehensive set of standards and best practices for their reliable, reproducible, and ethical use.»)

### Subpergunta 4: qualidade e proveniência

- O texto separa a filtragem e a seleção de dados gerados por LLM em três tipos: por regras, por fonte externa e guiada por LLMs. (p. 6: «In this section, we categorize the filtering and selection methods for LLM-generated data into three types: rule-based filtering, external source utilization, and LLMs-driven selection.»)
- Segundo o texto, outros trabalhos usam a checagem da resposta de referência (ground truth parsing) para descartar racionais de CoT incorretos. (p. 6: «Ho et al. (2023); Kang et al. (2024) employ ground truth parsing to filter out incorrect CoT rationales within each candidate reasoning sample.»)
- Segundo o texto, outro trabalho detecta alucinações no nível de passagem com a validação reversa, que monta uma consulta a partir da resposta. (p. 9: «Yang et al. (2023d) addresses hallucinations in LLMs with the Reverse Validation method, detecting hallucinations at the passage level by constructing a query from the response»)
- O texto afirma que lidar com alucinações exige refinar o treinamento e validar as anotações por verificação automática e manual. (p. 9: «Addressing hallucinations requires refining the training process and implementing validation mechanisms for annotations through automated and manual verification»)

### Subpergunta 5: avaliação

- Segundo o texto, outro trabalho, o “Turking Test”, avalia se as saídas do LLM seguem as diretrizes de anotação, com anotadores humanos comparando-as. (p. 6: «The “Turking Test” by Efrat and Levy (2020), evaluates LLMs’ adherence to data annotation guidelines, with human annotators»)
- Segundo o texto, outro trabalho mede LLMs de código aberto contra rótulos anotados por humanos em tarefas como relevância e detecção de tópicos. (p. 6: «Additionally, studies such as by Alizadeh et al. (2023) measure the performance of opensource LLMs against human-annotated labels in tasks like relevance and topic detection.»)
- Segundo o texto, em conjuntos grandes, outros trabalhos comparam a qualidade das anotações do LLM com rótulos padrão-ouro de um pequeno subconjunto rotulado. (p. 6: «In scenarios requiring extensive datasets, the quality of LLMgenerated annotations is compared to gold standard labels within a small, labeled subset»)
- LLM como juiz (LLM-as-a-judge) é, segundo o texto, um método comumente usado na avaliação automática de geração. (p. 6: «LLM-as-a-judge (Wu et al., 2024c; Zheng et al., 2023b) is a commonly used method in automatic generation evaluation.»)

### Subpergunta 6: lacunas

- O texto aponta o colapso de modelo, isto é, a queda gradual de desempenho de um LLM treinado com saídas de outros LLMs, como desafio em aberto. (p. 8: «Model collapse refers to the gradual performance decrease of an LLM trained on the outputs of other LLMs»)
- O texto diz que o colapso de modelo é inevitável, porque dados gerados por LLM ocupam o ecossistema de informação. (p. 9: «It is unavoidable since LLMgenerated data is occupying the information ecosystem.»)
- O texto diz que a opacidade dos LLMs dificulta investigar as causas das alucinações. (p. 9: «Moreover, the inherent opacity of LLMs complicates efforts to investigate the causes of hallucinations.»)

### O que foi medido

- custo de anotação do conjunto de instruções (trabalho citado na tabela): $600 for entire dataset (conjunto de instruções gerado com GPT-3 (SELF-INSTRUCT)) (p. 25: «SELF-INSTRUCT: Aligning Language Models with Self-Generated Instructions\[2\] | Instruction &amp; Response | GPT-3 | $600 for entire dataset»)
- custo de anotação por amostra (trabalho citado na tabela): $0.74 per sample (amostras de rationale com GPT-4 (Tree of Thoughts)) (p. 25: «Tree of Thoughts: Deliberate Problem Solving with Large Language Models\[17\] | Rationale - Tree | GPT-4 | API Calling, $0.74 per sample»)
- custo de anotação por diálogo (trabalho citado na tabela): $0.02 per dialogue (diálogos gerados com GPT-3.5 (SODA)) (p. 26: «SODA: Million-scale Dialogue Distillation with Social Commonsense Contextualization\[18\] | Dialogue | GPT-3.5 | $0.02 per dialogue»)

### Antes e depois dos LLMs

- Os LLMs avançados, como GPT-4, Gemini e LLaMA-2, oferecem uma oportunidade promissora de revolucionar a anotação de dados. (p. 1: «Advanced LLMs such as GPT-4 (OpenAI, 2023), Gemini (Team et al., 2023), and LLaMA-2 (Touvron et al., 2023b) offer a promising opportunity to revolutionize data annotation»)
- Antes, os conjuntos de dados de PLN dependiam de anotadores humanos; com os LLMs, métodos automáticos e generativos ganharam destaque. (p. 2: «Previous NLP datasets (Li et al., 2017; Wang et al., 2018; Ouyang et al., 2022) mainly rely on human annotators to construct. Recently, with the advent of LLMs, automatic and generative methods»)
- Os LLMs tornam redundantes os papéis dos anotadores humanos, o que pode aumentar desigualdades sociais. (p. 8: «Moreover, LLMs make human annotator roles redundant, potentially increasing social disparities (Dillion et al., 2023).»)

### Limites

- Os recursos computacionais exigidos para treinar e implantar LLMs de ponta podem não estar acessíveis a todos, limitando a adoção ampla. (p. 10: «The training and deployment of state-of-the-art LLMs for data annotation require substantial computational resources, which may not be accessible to all researchers and organizations, thereby limiting widespread …»)
- Curar os conjuntos de dados de alta qualidade é trabalhoso e é um desafio de escala para a anotação com LLM. (p. 10: «But curating these datasets is labor-intensive, posing a scalability challenge for LLM-based annotation efforts.»)
- LLMs podem gerar dados incorretos ou alucinados, o que afeta a confiabilidade e a qualidade das anotações para tarefas discriminativas. (p. 10: «LLMs can display sampling bias, leading to incorrect or “hallucinated” data, impacting the reliability and quality of annotations for discriminative tasks.»)
- Há risco de sobreajuste aos dados de treino, o que limita a generalização para dados e contextos não vistos. (p. 10: «While LLMs can be powerful tools for annotation, there’s a risk of overfitting to the training data, limiting their ability to generalize to unseen data or different contexts.»)
<!-- extracao:fim -->

## Veja também

- [Texto extraído](../referencias-md/Tan-2024-llm-anotacao.md)
- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
