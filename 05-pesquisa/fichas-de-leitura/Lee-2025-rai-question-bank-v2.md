---
titulo: "Ficha de leitura: Lee et al. (2025), Responsible AI Question Bank (v2 do arXiv)"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Lee et al. (2025), Responsible AI Question Bank (v2 do arXiv)"
description: "Banco hierárquico de perguntas de avaliação de risco de IA, organizado nos oito princípios éticos australianos, com mapeamento para fases do ciclo de vida, para o AI Act e para a ISO/IEC 42001;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2408.11820v2"
  - resource: "https://doi.org/10.1145/3790096"
  - resource: ../referencias-md/Lee-2025-rai-question-bank-v2.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Lee et al. (2025), Responsible AI Question Bank (v2 do arXiv)

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2408.11820v2](https://arxiv.org/pdf/2408.11820v2) · **DOI:** [https://doi.org/10.1145/3790096](https://doi.org/10.1145/3790096) · **Página do artigo:** [https://arxiv.org/abs/2408.11820](https://arxiv.org/abs/2408.11820)
>
> **Texto extraído:** [`referencias-md/Lee-2025-rai-question-bank-v2.md`](../referencias-md/Lee-2025-rai-question-bank-v2.md) (marker-fast; 34 páginas, 24 tabelas, 8 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Lee-2025-rai-question-bank-v2.pdf`, SHA-256 `36c0633bce91…`
>
> **Palavras-chave** declaradas pelo artigo: responsible AI; AI safety; artificial intelligence; AI ethics; risk assessment; question bank; arXiv cs.CY · inferidas da leitura: fairness; transparency; accountability; EU AI Act; Systematic Literature Review; Compliance with Regulations; Deep Dive Assessment; Human-centred Values; contestability
<!-- estudo:fim -->

Banco hierárquico de perguntas de avaliação de risco de IA, organizado nos oito princípios éticos australianos, com mapeamento para fases do ciclo de vida, para o AI Act e para a ISO/IEC 42001; está na proposta como a referência "R4" (passo 2 do método de elicitação: levantar riscos) e como o único trabalho do conjunto que chega a tratar de agentes baseados em modelos de fundação, ainda que não de RAG.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Responsible AI Question Bank: A Comprehensive Tool for AI Risk Assessment*. Sung Une Lee, Harsha Perera, Yue Liu, Boming Xia, Qinghua Lu, Liming Zhu, Olivier Salvado e Jon Whittle (Data61, CSIRO). Cópia local: arXiv v2, 22/01/2025, 34 páginas. A versão publicada tem **outro título**: *Responsible AI Question Bank for Risk Assessment*, *ACM Computing Surveys* 58(9), 25/02/2026 | `[V]` PDF p. 1; Crossref (10.1145/3790096) |
| Link (DOI, arXiv ou página oficial) | [arXiv 2408.11820](https://arxiv.org/abs/2408.11820) (v2); [DOI 10.1145/3790096](https://doi.org/10.1145/3790096) (versão publicada) | `[V]` arXiv (v2 atualizada em 22/01/2025) e Crossref, 2026-11-13 |
| PDF local | [PDF original](https://arxiv.org/pdf/2408.11820v2) (cópia local, fora do git: `05-pesquisa/referencias-pdf/Lee-2025-rai-question-bank-v2.pdf`) (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | A cópia é **preprint v2**. A versão do periódico, posterior, **não** foi lida (e pode ter números diferentes) | `[V]` / `[NV]` |

## 2. O que foi avaliado

O trabalho entrega um **instrumento** (o banco de perguntas) e o testa por viabilidade e aplicabilidade em dois estudos de caso; **não** mede a eficácia do banco contra alguma referência. O método tem cinco fases entre 2022 e 2024 (Fig. 1, p. 5) `[V]`:

1. Revisão sistemática e mapeamento de frameworks de avaliação de risco de IA: 16 frameworks mapeados; cinco escolhidos como base (NIST AI RMF, ALTAI da UE, avaliação de impacto algorítmico do Canadá, framework de garantia de IA de Nova Gales do Sul e guia de avaliação de impacto da Microsoft), por reconhecimento global, presença de perguntas de risco e diversidade de região e de empresa (pp. 2-5) `[V]`.
2. Desenvolvimento do banco: extração de 382 perguntas, consolidação em 293, categorização pelos oito princípios e organização em três níveis por árvore de decisão (p. 5) `[V]`.
3. **Estudo de caso I:** oito projetos de IA de uma organização de pesquisa nacional australiana (PR1 a PR8), duas rodadas de entrevistas em 2023 (a primeira em janeiro e fevereiro, com 1,5 hora por sessão, e foco nas perguntas de níveis 1 e 2; a segunda, meses depois, nas de nível 3), com 3 a 5 perguntas por princípio e matriz de risco 3x3 (pp. 5, 13-14) `[V]`.
4. Melhoria do banco com o *feedback* e inclusão do AI Act e da ISO/IEC 42001 (p. 6) `[V]`.
5. **Estudo de caso II:** a construção do framework ESG-AI para investidores, com oficinas iterativas com investidores e especialistas, 28 empresas engajadas e 42 subperguntas selecionadas e adaptadas (pp. 6 e 14-15) `[V]`.

Duas ressalvas dos próprios autores sobre o escopo: as perguntas são sobretudo de sim ou não, o que arrisca uma mentalidade de marcar caixas, e a medição de qualidade não é o foco principal do trabalho (p. 2) `[V]`.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 16 e 5 | Frameworks mapeados e frameworks escolhidos como base | Mapeamento anterior (Xia et al.) | pp. 2-3 e 5 `[V]` |
| 382 → 293 | Perguntas extraídas dos cinco frameworks e perguntas após remover sobreposições | Fase 2 | p. 5 `[V]` |
| 245, 26 e 65 | Perguntas, categorias de risco e subcategorias da versão atual do banco, que descende de sete frameworks (cinco mais AI Act e ISO) | Versão atual | pp. 6-8 `[V]` |
| 4 a 57 | Número de perguntas por princípio: o menor é contestabilidade (4); o maior, accountability (57); cada princípio tem de 2 a 5 categorias | | p. 8 `[V]` |
| 25 e 10; 30 e 22 | Requisitos extraídos do AI Act e **perguntas novas** acrescentadas (10); requisitos extraídos da ISO/IEC 42001 e perguntas novas (22) | Após remover sobreposições | p. 6 `[V]` |
| 8 projetos | Estudo de caso I: projetos avaliados por entrevista | Pesquisa científica, estágio inicial | pp. 5 e 13 `[V]` |
| 42 | Subperguntas do banco usadas na avaliação aprofundada do framework ESG-AI, em 12 temas de ESG | Estudo de caso II | p. 15 `[V]` |
| 21 | Perguntas usadas no cálculo simples de conformidade com o AI Act para IA de alto risco (cada resposta pesa 1; completa = 21; parcial acima de um limiar T) | Exemplo de uso | p. 17 `[V]` |
| 13 e 8 | Perguntas para os cinco "plugins" de IA responsável de um agente baseado em modelo de fundação (Tabela 4) e para requisitos de verificação do **provedor** do modelo de fundação (Tabela 5) | Exemplo de uso | pp. 18-19 `[V]` |
| 23 veículos de mídia; mais de 1000 e cerca de 100 downloads | Alcance do framework ESG-AI nas primeiras 24 horas e na primeira semana (relatório; kit de ferramentas) | Indicador de **interesse**, não de eficácia | p. 15 `[V]` |

Resultados qualitativos do caso I: accountability foi o princípio com mais risco médio ou alto combinado (falta de documentação de responsabilidade e de rastreabilidade); transparência e explicabilidade também tiveram risco relevante; valores centrados no humano, bem-estar e contestabilidade tiveram risco relativamente baixo (p. 14) `[V]`. Os autores relatam que as perguntas fizeram os entrevistados considerar riscos antes não pensados, com um exemplo de um projeto de descoberta de fármacos (pp. 13-14) `[V]`.

## 4. O que é comparado

Não há comparação entre condições nem linha de base: o caso I aplica o banco em oito projetos e relata o que se encontrou; o caso II incorpora o banco a um framework de terceiros e relata iterações de uso `[V]`. O que **não** muda é o instrumento (as perguntas), e o que varia é o projeto e o público (oito projetos de uma mesma organização, hierarquia plana; investidores e especialistas de ESG) `[V]` p. 14.

## 5. Limites declarados pelos autores

- Em estágios iniciais de projeto, o grau de entendimento de acurácia do modelo é limitado, o que atrapalha a avaliação (p. 14) `[V]`.
- A qualidade da entrevista depende do entrevistado; na organização estudada a hierarquia era plana e líderes sabiam responder a perguntas de todos os níveis, o que pode não valer em projetos comerciais ou de código aberto (p. 14) `[V]`.
- O número de perguntas pareceu excessivo para o nível de completude exigido; subconjuntos poderiam bastar para sistemas de menor risco (p. 14) `[V]`.
- As instruções para avaliar a **qualidade da evidência** das respostas ainda não foram aplicadas ao banco inteiro (p. 15) `[V]`.
- Próximos passos declarados: ampliar profundidade e abrangência do banco e incluir mais instruções de avaliação e métricas de qualidade (p. 20) `[V]`.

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

- Tipo: método ou sistema. Abordagem: não se aplica.

O estudo apresenta o RAI Question Bank, um banco de 245 perguntas de avaliação de risco de IA organizado em oito princípios de ética, construído a partir de uma revisão sistemática e de frameworks existentes. O banco é testado em dois estudos de caso: oito projetos de pesquisa e o framework ESG-AI para investidores.

### Conclusões do estudo

- O banco é apresentado como um recurso central e uma ferramenta para organizações, com abordagem estruturada de avaliação de risco. (p. 20: «In conclusion, the RAI Question Bank offers valuable insights and serves as a knowledge base, functioning as a core resource and tool for organizations, while promoting a thorough and structured approach to risk»)
- Os autores planejam acrescentar ao banco instruções de avaliação e métricas de qualidade. (p. 20: «While the current version of the RAI Question Bank is comprehensive, we have a plan for further enhancement, particularly in integrating more assessment instructions and quality metrics to support evaluators.»)

### Subpergunta 1: tarefas e automação

- Quem responde escolhe a resposta com uma métrica binária simples, conforme a própria situação. (p. 17: «Users can provide answers to the questions using a simple binary metric based on their situation.»)
- Um pesquisador extraiu os requisitos de regulações e normas; três revisaram e validaram o resultado. (p. 6: «One researcher initially scrutinized these regulations and standards, extracting and enumerating requirements to be used for potential risk questions. Three researchers then reviewed and validated the results.»)

### Subpergunta 2: arquiteturas

- A hierarquia do banco foi montada com uma árvore de decisão, organizando as perguntas em níveis. (p. 5: «We structured the hierarchy of our question bank using a decision tree \[38\], organizing questions based on their levels»)
- Segundo o texto, outro trabalho propôs padrões de projeto de agentes de IA em 2023; o estudo adotou deles cinco componentes de plugins de RAI. (p. 18: «We have adopted RAI plugins from the AI agent design patterns proposed in 2023 \[97\]. RAI plugins comprises five agent components: Continuous risk assessor, Black box recorder, Explainer,»)

### Subpergunta 3: papel das pessoas

- As perguntas do nível mais alto se destinam a decisores de alto nível, como C-levels ou gerentes seniores. (p. 8: «These questions are primarily intended for high-level decision-makers such as C-levels or senior managers.»)
- As perguntas do nível intermediário se destinam a gerentes e membros de equipe com papéis específicos em projetos de IA. (p. 8: «These questions target managers and individuals (e.g., team members) with specific roles in overseeing AI-related projects.»)
- No contexto do estudo, líderes de projeto e de pacote de trabalho, que também eram pesquisadores, podiam responder a todas as perguntas de nível 1 a 3. (p. 14: «project leads and work package leads, who were also researchers, had comprehensive knowledge of their projects. Therefore, they were able to answer all the question from level 1 to 3.»)

### Subpergunta 4: qualidade e proveniência

- Segundo o próprio estudo, o banco se apoia principalmente em perguntas sim/não, o que pode criar mentalidade de checklist se não for bem gerido. (p. 2: «Although the RAI Question Bank relies primarily on yes/no questions, which risk fostering a checkbox mentality (i.e., the presence of low-quality artifacts or processes) if not carefully managed»)
- Doze perguntas tratam de identificar viés nos dados de treino e nos modelos de IA. (p. 10: «Bias identification encompasses 12 questions to support identification of bias in training data and AI models»)
- Os mecanismos de auditabilidade permitem rastrear e verificar as decisões do sistema de IA. (p. 13: «Auditability ensures that AI systems are designed with mechanisms that allow for comprehensive audits, enabling stakeholders to trace and verify decisions made by the AI»)

### Subpergunta 5: avaliação

- Nos projetos de caso, os autores afirmam que a estrutura se mostrou eficaz para encontrar riscos potenciais em projetos diversos. (p. 13: «The question bank’s structured approach, combining high-level principles with the different-level questions, has proven to be effective in uncovering potential risks across diverse AI projects.»)
- Os autores afirmam que o banco se integrou a fluxos tradicionais de gestão de risco sem grandes ajustes. (p. 14: «showing that it integrates smoothly into traditional risk workflows without requiring significant adjustments.»)
- Um retorno dos projetos foi que o número de perguntas às vezes parecia excessivo para o nível de completude necessário. (p. 14: «the number of questions in the RAI Question Bank sometimes seemed excessive relative to the level of completeness needed for the assessment.»)

### Subpergunta 6: lacunas

- Segundo os autores, os frameworks são em geral independentes de domínio, mas não orientam bem sua adaptação a contextos diferentes. (p. 2: «While frameworks are generally domain-agnostic and consider the entire lifecycle of AI systems, they lack clear guidance on adapting them to diverse contexts.»)
- Os autores dizem que os frameworks de RAI costumam focar em aspectos específicos e não cobrir a natureza integral dos princípios. (p. 2: «Existing RAI frameworks often focus on specific aspects, failing to address the holistic nature of RAI principles.»)
- Segundo os autores, a maioria dos frameworks de RAI não trata explicitamente da contestabilidade. (p. 12: «Most existing RAI frameworks do not explicitly address or include this principle.»)

### O que foi medido

- tamanho do banco: categorias, subcategorias e perguntas: 26 categorias, 65 subcategorias e 245 perguntas (versão atual; oito princípios de ética; derivado de sete frameworks) (p. 8: «As shown in Table 1, the RAI Question Bank comprises 26 categories, 65 sub-categories, and 245 questions, derived from seven source frameworks.»)
- perguntas acrescentadas a partir do EU AI Act: 10 perguntas novas, a partir de 25 requisitos identificados (requisitos do EU AI Act; extraídos por um pesquisador e validados por três) (p. 6: «As a result, we identified 25 requirements from the EU AI Act, ultimately adding 10 new questions to the RAI Question Bank after removing overlaps»)
- estudo de caso I: avaliação de riscos em projetos de IA: 8 projetos avaliados (PR1 a PR8), em entrevistas com as equipes (projetos de pesquisa de uma organização nacional de pesquisa da Austrália) (p. 13: «We have evaluated the ethical risks associated with eight AI projects, designated PR1 to PR8, within a national research organization in Australia.»)
- estudo de caso II: empresas consultadas e perguntas por empresa: 28 empresas; 5 a 10 perguntas selecionadas por empresa (empresas que usam ou desenvolvem IA, no projeto ESG-AI) (p. 6: «engaged 28 companies using and developing AI. Considering the companies’ characteristics and contexts, we selected and customized 5-10 questions for the interviews.»)

### Antes e depois dos LLMs

- Depois do ChatGPT e de outros grandes modelos de linguagem, a IA ganhou muita popularidade. (p. 1: «Since the emergence of ChatGPT and other large language models, Artificial Intelligence (AI) has seen a surge in popularity in recent years.»)
- Os modelos de linguagem de grande porte e a IA generativa trazem desafios maiores de complexidade, escala e mau uso. (p. 3: «Advanced AI, including generative AI and foundation models (e.g., large language models (LLMs) such as GPT-4), presents significant challenges due to its complexity, scale, and potential for misuse»)
- Segundo o texto, o governo de NSW passou a classificar soluções de IA generativa como de "risco elevado", com avaliações mais estritas. (p. 4: «Recently, the AU NSW Government updated its Artificial Intelligence Assessment Framework \[20\]. The revised framework, formerly known as the NSW Artificial Intelligence Assurance Framework, now categorizes generative …»)

### Limites

- O próprio estudo diz que métricas de qualidade e medição não são o foco principal. (p. 2: «Quality metrics and measurement are not the primary focus of this study.»)
- A abordagem de evidências e instruções de avaliação não foi aplicada a todo o banco, por causa do seu tamanho. (p. 15: «Due to the large scale of the RAI Question Bank, this approach has not yet been applied to the entire question set.»)
- Os resultados das entrevistas podem não valer em projetos comerciais ou de código aberto, onde cada pessoa conhece só o seu papel. (p. 14: «However, we acknowledge that this may not be the case in many commercial or open-source collaborative projects, where individuals may only have knowledge specific to their roles.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
