---
titulo: Ficha de leitura: Barredo Arrieta et al. (2020), XAI e o caminho para uma IA responsável
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Barredo Arrieta et al. (2020), XAI e o caminho para uma IA responsável"
description: "Grande revisão sobre IA explicável (XAI) cuja última seção propõe \"IA responsável\" como metodologia organizacional. A proposta usa só essa definição curta, não o corpo do artigo."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/1910.10045"
  - resource: "https://doi.org/10.1016/j.inffus.2019.12.012"
  - resource: ../referencias-md/BarredoArrieta-2020-xai-responsible-ai.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Barredo Arrieta et al. (2020), XAI e o caminho para uma IA responsável

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/1910.10045](https://arxiv.org/pdf/1910.10045) · **DOI:** [https://doi.org/10.1016/j.inffus.2019.12.012](https://doi.org/10.1016/j.inffus.2019.12.012) · **Página do artigo:** [https://arxiv.org/abs/1910.10045](https://arxiv.org/abs/1910.10045)
>
> **Texto extraído:** [`referencias-md/BarredoArrieta-2020-xai-responsible-ai.md`](../referencias-md/BarredoArrieta-2020-xai-responsible-ai.md) (marker-fast; 72 páginas, 12 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/BarredoArrieta-2020-xai-responsible-ai.pdf`, SHA-256 `02482b1fd966…`
>
> **Palavras-chave** declaradas pelo artigo: Explainable Artificial Intelligence; Machine Learning; Deep Learning; Data Fusion; Interpretability; Comprehensibility; Transparency; Privacy; Fairness; Accountability; Responsible Artificial Intelligence; arXiv cs.AI · inferidas da leitura: XAI; Decision Trees; Rule-based Learning; Support Vector Machines; Convolutional Neural Networks; Recurrent Neural Networks; Bayesian Models; Post-hoc Explainability Techniques
<!-- estudo:fim -->

Grande revisão sobre IA explicável (XAI) cuja última seção propõe "IA responsável" como metodologia organizacional. A proposta usa **só** essa definição curta, não o corpo do artigo.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Explainable Artificial Intelligence (XAI): Concepts, taxonomies, opportunities and challenges toward responsible AI*. Alejandro Barredo Arrieta, Natalia Díaz-Rodríguez, Javier Del Ser, Adrien Bennetot, Siham Tabik, Alberto Barbado, Salvador Garcia, Sergio Gil-Lopez, Daniel Molina, Richard Benjamins, Raja Chatila, Francisco Herrera. *Information Fusion* 58:82-115, jun. 2020 | `[V]` PDF p. 1; Crossref |
| Link (DOI, arXiv ou página oficial) | [DOI 10.1016/j.inffus.2019.12.012](https://doi.org/10.1016/j.inffus.2019.12.012); [arXiv 1910.10045](https://arxiv.org/abs/1910.10045) | `[V]` Crossref e API do arXiv, 2026-11-13 |
| PDF local | `../referencias-pdf/BarredoArrieta-2020-xai-responsible-ai.pdf` (sha256 no INDEX): arXiv v2 de 26/12/2019, 72 páginas ("Preprint submitted to Information Fusion"); a paginação do periódico pode diferir | `[V]` |
| Estado da evidência | Artigo de periódico revisado por pares; cópia local é preprint. Revisão de literatura, sem experimento | `[V]` |

## 2. O que foi avaliado

- **Tarefa:** esclarecer conceitos de explicabilidade e organizar a literatura em duas taxonomias: modelos de ML transparentes ou com explicação posterior, e métodos para aprendizado profundo (pp. 3-4). Cerca de 400 contribuições (p. 3). `[V]`
- **Parte que interessa à proposta:** a Seção 6, "Toward Responsible AI" (pp. 36-46): princípios de IA (6.1), justiça e *accountability* (6.2), privacidade e fusão de dados (6.3) e implementação de princípios numa organização (6.4, p. 45). Ocupa 11 de 72 páginas. `[V]`
- **Sem experimento:** o artigo é uma revisão e um ponto de vista; não há base de dados, modelo avaliado nem métrica de IA responsável.
- **Pré-LLM:** texto de 2019.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| cerca de 400 | Contribuições da literatura de XAI analisadas e organizadas nas duas taxonomias | Revisão feita até dez. de 2019 | p. 3 |
| 28 de 32; 26 de 28 | Guias de princípios de IA que citam XAI; entre esses 28, os que citam também justiça. **Não são resultado dos autores:** vêm do mapa de princípios de Fjeld *et al.* (2019) | Terceiros | pp. 37 e 39 |
| 5 | Princípios de uma empresa (Telefónica) usados como exemplo: IA justa; transparente e explicável; centrada no humano; privacidade e segurança por projeto; extensão a terceiros | Exemplo de uma organização | pp. 36-37 |
| 6 | Princípios da Comissão Europeia para IA confiável | Exemplo | p. 37 |
| 5 ingredientes | Metodologia de implantação organizacional: princípios, treinamento, questionário de impacto, ferramentas, modelo de governança | Proposta dos autores, baseada no trabalho de Benjamins *et al.* | p. 45 |

## 4. O que é comparado

Nada é comparado empiricamente em IA responsável. Na Seção 6.4 os autores distinguem dois modelos de governança: comitês que revisam e aprovam, e autorresponsabilidade dos funcionários; e dizem que, por causa da agilidade, parece mais sensato concentrar-se em conscientização e responsabilidade individual e usar comitês só em questões específicas e importantes (p. 45). `[V]` É opinião dos autores, não resultado.

## 5. Limites declarados pelos autores

- Reconhecem que há muito menos experiência sobre **como** implementar os princípios do que sobre declará-los (p. 45) `[V]`.
- Dizem que a XAI sozinha não basta para uma IA responsável e que privacidade e justiça precisam ser tratadas junto (p. 36) `[V]`. Não há seção de limites para a Seção 6.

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

- Tipo: levantamento. Abordagem: sem LLM.
- Não trata de: tarefas e automação.

O estudo é um levantamento sobre explicabilidade em IA (XAI), com cerca de 400 contribuições organizadas em duas taxonomias: modelos transparentes e técnicas pós-hoc, incluindo aprendizado profundo. Esta parte (páginas 1 a 38) propõe uma definição de explicabilidade centrada no público e leva a discussão à IA responsável, com equidade, responsabilização e privacidade.

### Conclusões do estudo

- A proposta do estudo é a IA responsável: uma metodologia para implantar IA em organizações reais com equidade, explicabilidade e responsabilização no centro. (p. 1: «Our prospects lead toward the concept of Responsible Artificial Intelligence, namely, a methodology for the large-scale implementation of AI methods in real organizations with fairness, model explainability and …»)
- Para o texto, a XAI não basta sozinha: uma implementação responsável de IA exige também outros princípios, como privacidade e equidade. (p. 36: «Should a responsible implementation and use of AI models be sought in practice, it is our firm claim that XAI does not suffice on its own.»)
- O texto prevê que as diretrizes de explicabilidade sejam complementadas por estudos metodológicos futuros, rumo a um uso mais responsável da IA. (p. 36: «We foresee that the set of guidelines proposed in \[383\] and summarized above will be complemented and enriched further by future methodological studies, ultimately heading to a more responsible use of AI.»)
- Os autores concluem que a interpretabilidade do modelo deve ser tratada junto com privacidade, confidencialidade do modelo, equidade e responsabilização. (p. 46: «It is our vision that model interpretability must be addressed jointly with requirements and constraints related to data privacy, model confidentiality, fairness and accountability.»)
- Os autores afirmam que a implantação responsável de IA só será garantida se esses princípios forem estudados em conjunto. (p. 46: «A responsible implementation and use of AI methods in organizations and institutions worldwide will be only guaranteed if all these AI principles are studied jointly.»)
- Para implantar princípios de IA numa organização, é preciso operacionalizar as partes específicas de IA e aproveitar os processos que já existem para princípios genéricos. (p. 45: «When it comes to implement the AI Principles into an organization, it is important to operationalize the AI-specific parts and, at the same time, leverage the processes already existing for the more generic principles.»)

### Subpergunta 2: arquiteturas

- A literatura separa modelos interpretáveis por desenho de modelos que só podem ser explicados por técnicas externas de XAI. (p. 10: «The literature makes a clear distinction among models that are interpretable by design, and those that can be explained by means of external XAI techniques.»)
- Para modelos que não são interpretáveis por desenho, o texto lista seis tipos de explicação pós-hoc: textuais, visuais, locais, por exemplo, por simplificação e por relevância de atributos. (p. 11: «Post-hoc explainability targets models that are not readily interpretable by design by resorting to diverse means to enhance their interpretability, such as text explanations, visual explanations, local explanations, …»)
- Para redes neurais profundas, explicações locais e de relevância de atributos pós-hoc estão cada vez mais entre os métodos mais adotados. (p. 23: «Post-hoc local explanations and feature relevance techniques are increasingly the most adopted methods for explaining DNNs.»)
- Segundo o texto, outro trabalho (\[383\]) recomenda considerar primeiro modelos interpretáveis padrão antes de métodos sofisticados e opacos. (p. 35: «It is in the confluence of these three design drivers where the guidelines postulated in \[383\] (and other studies in this same line of thinking \[384\]) recommend first the consideration of standard interpretable models …»)
- As técnicas de pré-processamento atuam antes do treino do modelo, para remover o viés logo no início do aprendizado. (p. 39: «Pre-processing: these groups of techniques are applied before the ML model is trained, looking to remove the bias at the first step of the learning process.»)
- Segundo o texto, outros trabalhos mostram que propostas de XAI podem ser usadas para detectar viés. (p. 39: «The literature also exploses that XAI proposals can be used for bias detection.»)
- Segundo o texto, outro trabalho propõe uma abordagem fair-by-design, que gera modelos com menos viés e regras compreensíveis como explicação. (p. 39: «Another example is \[399\], where the authors propose a fair-by-design approach in order to develop ML models that jointly have less bias and include as explanations human comprehensible rules.»)
- O texto sugere que técnicas de XAI, como o SHAP, poderiam gerar resultados contrafactuais que explicam decisões com variáveis protegidas e não protegidas. (p. 39: «Similarly, XAI techniques such as SHAP \[224\] could be used to generate counterfactual outcomes explaining the decisions of a ML model when fed with protected and unprotected variables.»)

### Subpergunta 3: papel das pessoas

- A explicabilidade está ligada a um público: um mesmo modelo pode cair em categorias diferentes conforme quem o interpreta. (p. 13: «However, as stated in Section 2, explainability is linked to a certain audience, which makes a model fall under both categories depending who is to interpret it.»)
- Segundo o texto, outro trabalho (\[24\]) afirma que um modelo verdadeiramente explicável não deixa a geração da explicação para o usuário. (p. 32: «As stated in \[24\], a truly explainable model should not leave explanation generation to the users as different explanations may be deduced depending on their background knowledge.»)
- O texto afirma que, diante de vários critérios, é preciso ter o humano no circuito ao definir diretrizes de implementação e explicação de sistemas de IA. (p. 35: «Given the confluence of multiple criteria and the need for having the human in the loop, some attempts at establishing the procedural guidelines to implement and explain AI systems have been recently contributed.»)
- Segundo o texto, a inteligibilidade não precisa estar no mesmo nível para um especialista, um formulador de políticas e um usuário sem conhecimento de ML. (p. 32: «Whether the observer is an expert in the field, a policy-maker or a user without machine learning knowledge, intelligibility does not have to be at the same level in order to provide the audience an understanding»)
- Os autores preferem focar em conscientização e responsabilidade dos funcionários, e usar comitês só em questões específicas e importantes. (p. 45: «While both are possible, given the fact that agility is key for being successful in the digital world, it seems wiser to focus on awareness and employee responsibility, and only use committees when there are specific, …»)
- Segundo o texto, as diretrizes da Comissão Europeia dizem que quem decide deve responder pela forma como o trade-off é feito. (p. 40: «The decision maker must be accountable for the manner in which the appropriate trade-off is being made»)

### Subpergunta 4: qualidade e proveniência

- O texto diz que a explicabilidade ajuda a detectar viés nos dados de treino e, assim, a corrigi-lo. (p. 2: «Interpretability helps ensure impartiality in decision-making, i.e. to detect, and consequently, correct from bias in the training dataset.»)
- Segundo o texto, outro trabalho (\[392\]) organiza em uma lista as fontes de viés da IA. (p. 38: «The sources for bias, as indicated in \[392\], can be traced to:»)
- Segundo o texto, outro trabalho (\[393\]) propõe três critérios de equidade de grupo para ML supervisionado quando há um atributo sensível. (p. 38: «For supervised ML, \[393\] presents a framework that uses three criteria to evaluate group fairness when there is a sensitive feature present within the dataset»)
- Segundo o texto, outro trabalho (\[356\]) mostra que o conhecimento de um modelo confidencial pode ser comprometido só com acesso a entradas e saídas. (p. 33: «The knowledge synthesized in the model built might be considered to be confidential, and it may be compromised even by providing only input and output access \[356\].»)
- Segundo o texto, as diretrizes da Comissão Europeia pedem auditabilidade, com avaliação de algoritmos, dados e processos de design, preservando a propriedade intelectual. (p. 40: «Auditability: it includes the assessment of algorithms, data and design processes, but preserving the intellectual property related to the AI systems.»)
- Segundo o texto, as diretrizes da Comissão Europeia dizem que sistemas que afetam direitos fundamentais devem sempre ser auditados por um terceiro externo. (p. 40: «When the AI system affects fundamental rights, including safety-critical applications, it should always be audited by an»)
- Segundo o texto, os dados coletados podem conter vieses, imprecisões e erros, que devem ser tratados antes do treino de qualquer modelo. (p. 43: «However, sometimes the data collected contains socially constructed biases, inaccuracies, errors and mistakes. This should be tackled before training any model with the data collected.»)

### Subpergunta 5: avaliação

- O texto afirma que faltam métricas mais quantificáveis e gerais de XAI, que dêem suporte aos procedimentos de medição já propostos. (p. 31: «more quantifiable, general XAI metrics are really needed to support the existing measurement procedures and tools proposed by the community.»)
- O texto diz que medidas de XAI deveriam avaliar a bondade, a utilidade e a satisfação das explicações, e a melhora do modelo mental do público. (p. 31: «In general, XAI measurements should evaluate the goodness, usefulness and satisfaction of explanations, the improvement of the mental model of the audience induced by model explanations»)
- O texto diz que ainda falta definir métricas gerais para avaliar a qualidade das abordagens de XAI, desafio que deve ser tratado nos próximos anos. (p. 6: «The derivation of general metrics to assess the quality of XAI approaches remain as an open challenge that should be under the spotlight of the field in forthcoming years.»)
- Segundo o texto, outro trabalho (\[61\]) mostrou que métodos de explicação para redes profundas não produzem a explicação teoricamente correta. (p. 24: «Similarly, the authors in \[61\] analyzed the correctness of current feature relevance explanation approaches designed for Deep Neural Networks, e,g., DeConvNet, Guided BackProp and LRP, on simple linear neural networks. …»)
- Segundo o texto, outro trabalho (um levantamento de princípios de IA) mostra que 26 dos 28 princípios que tratam de XAI também tratam de equidade. (p. 39: «For instance, the survey in \[385\] evinces that 26 out of the 28 AI principles that deal with XAI, also talk about fairness explicitly.»)
- Segundo o texto, outro trabalho gera explicações e reduz viés, com demonstração no caso de reincidência com o conjunto COMPAS. (p. 40: «The proposal then includes an algorithm that both generates explanations and reduces bias, as it is demonstrated for the use case of recidivism using the Correctional Offender Management Profiling for Alternative …»)

### Subpergunta 6: lacunas

- O texto diz que não se tratou de preocupações de confidencialidade ligadas à XAI. (p. 33: «Nothing has been said about confidentiality concerns linked to XAI.»)
- O texto diz que a XAI ainda não tem terminologia padronizada, por ser um campo jovem. (p. 32: «As XAI is a relatively young field, the community does not have a standardized terminology yet.»)
- O texto aponta como desafio final tornar as explicações de métodos de DL acessíveis à sociedade, a formuladores de políticas e ao direito. (p. 33: «A final challenge XAI methods for DL need to address is providing explanations that are accessible for society, policy makers and the law as a whole.»)
- O texto diz que uma série de desafios de XAI ainda não é tratada de forma suficiente. (p. 4: «We enumerate a series of challenges of XAI that still remain insufficiently addressed to date.»)
- Segundo os autores, a combinação de XAI com fusão de dados é uma área pouco explorada na corrente principal de pesquisa. (p. 41: «As we will later, despite its relevance in the context of Responsible AI, the confluence between XAI and data fusion is an uncharted research area in the current research mainstream.»)
- Fusão de dados, privacidade e explicabilidade de modelos ainda não foram analisadas em conjunto. (p. 44: «Data fusion, privacy and model explainability are concepts that have not been analysed together so far.»)
- Segundo os autores, há preocupações não resolvidas e ressalvas que exigem mais estudo da comunidade. (p. 44: «From the above discussion it is clear that there are unsolved concerns and caveats that demand further study by the community in forthcoming times.»)

### O que foi medido

- número de contribuições de XAI e conceitos relacionados revisadas no levantamento: aproximadamente 400 (literatura publicada até a data da revisão, organizada em duas taxonomias) (p. 3: «We thoroughly analyze the literature on XAI and related concepts published to date, covering approximately 400 contributions arranged into two different taxonomies.»)
- número de diretrizes de princípios de IA que incluem XAI explicitamente (resultado citado de outra revisão, \[385\]): 28 de 32 (32 diretrizes de princípios de IA analisadas na revisão citada) (p. 37: «In fact, the overview for these principles introduced before \[385\], indicates that 28 out of the 32 AI principles guides covered in the analysis, explicitly include XAI as a crucial component.»)
- proporção de estimativas corretas de desfechos, com probabilidades e com frequências naturais (tarefa de comunicação estatística a usuários): 10% dos casos com probabilidades; 46% com frequências naturais (usuários do estudo citado (\[178\])) (p. 14: «For instance, the work in \[178\] shows that the usage of probabilities to communicate the results, implied that the users where able to estimate the outcomes correctly in 10% of the cases, as opposed to 46% of the cases …»)
- Segundo o texto, outro trabalho (levantamento citado): princípios de IA que tratam de XAI e também de equidade: 26 de 28 (princípios de IA sobre XAI, conforme o levantamento citado no texto) (p. 39: «For instance, the survey in \[385\] evinces that 26 out of the 28 AI principles that deal with XAI, also talk about fairness explicitly.»)

### Limites

- O levantamento não propõe um conjunto de métricas para avaliar XAI; esse trabalho cabe à comunidade, antes de se aceitar o conceito amplo de explicabilidade. (p. 31: «This survey does not tackle the problem of designing such a suite of metrics, since such a task should be approached by the community as a whole prior acceptance of the broader concept of explainability»)
- O próprio texto reconhece que sua concepção de explicabilidade pode não estar completa. (p. 31: «The concept portrayed in this survey might not be complete but as it stands, allows for a first common ground and reference point to sustain a profitable discussion in this matter.»)
- O ganho de interpretabilidade trazido por abordagens XAI pode não ser fácil de quantificar, problema que o texto diz continuar sem solução. (p. 6: «An underlying problem that remains unsolved is that the interpretability gain provided by such XAI approaches may not be straightforward to quantify»)
- O texto diz que a análise se aprofunda em modelos de aprendizado profundo, devido à predominância de trabalhos sobre eles. (p. 46: «Given the prevalence of contributions dealing with the explainability of Deep Learning models, we have inspected in depth the literature dealing with this family of models»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
