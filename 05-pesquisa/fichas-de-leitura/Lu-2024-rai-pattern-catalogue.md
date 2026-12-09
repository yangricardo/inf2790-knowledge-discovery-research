---
titulo: "Ficha de leitura: Lu et al. (2024), Responsible AI Pattern Catalogue (revisão multivocal)"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Lu et al. (2024), Responsible AI Pattern Catalogue (revisão multivocal)"
description: "Catálogo de padrões de IA responsável (governança, processo e produto) extraído de uma revisão multivocal da literatura acadêmica e cinzenta;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2209.04963"
  - resource: "https://doi.org/10.1145/3626234"
  - resource: ../referencias-md/Lu-2024-rai-pattern-catalogue.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Lu et al. (2024), Responsible AI Pattern Catalogue (revisão multivocal)

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2209.04963](https://arxiv.org/pdf/2209.04963) · **DOI:** [https://doi.org/10.1145/3626234](https://doi.org/10.1145/3626234) · **Página do artigo:** [https://arxiv.org/abs/2209.04963](https://arxiv.org/abs/2209.04963)
>
> **Texto extraído:** [`referencias-md/Lu-2024-rai-pattern-catalogue.md`](../referencias-md/Lu-2024-rai-pattern-catalogue.md) (marker-fast; 32 páginas, 8 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Lu-2024-rai-pattern-catalogue.pdf`, SHA-256 `22d11ed3ce5e…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.AI · inferidas da leitura: Multivocal Literature Review; best practices; trustworthy process patterns; product patterns; multi-level governance patterns; Ethical risk assessment; Regulatory sandbox; RAI maturity model
<!-- estudo:fim -->

Catálogo de padrões de IA responsável (governança, processo e produto) extraído de uma revisão multivocal da literatura acadêmica e cinzenta; está na proposta como fonte de padrões de projeto (modo de IA, registro de decisões, coversionamento) e, no slide de engenharia de software para IA responsável, como o trabalho que cobre o ciclo inteiro mas sem validação industrial e sem padrões específicos de LLM ou RAG. A cópia local é o **preprint v4 (2023)**; não confundir com o roteiro de 2022 ([ficha própria](Lu-2022-roadmap-se-responsible-ai.md)).

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Responsible AI Pattern Catalogue: A Collection of Best Practices for AI Governance and Engineering*. Qinghua Lu, Liming Zhu, Xiwei Xu, Jon Whittle, Didar Zowghi e Aurelie Jacquet (Data61, CSIRO). *ACM Computing Surveys* 56(7), pp. 1-35, 2024. A cópia local traz `arXiv:2209.04963v4`, 28/09/2023, e a data de 29/09/2023 no cabeçalho | `[V]` PDF p. 1; Crossref (10.1145/3626234, publicado em 09/04/2024) |
| Link (DOI, arXiv ou página oficial) | [DOI 10.1145/3626234](https://doi.org/10.1145/3626234); [arXiv 2209.04963](https://arxiv.org/abs/2209.04963). O catálogo completo está numa página da CSIRO citada no PDF (p. 2, nota 4); não acessei | `[V]` Crossref e arXiv (título e data da v4 conferidos em 2026-11-13); página CSIRO `[NV]` |
| PDF local | [PDF original](https://arxiv.org/pdf/2209.04963) (cópia local, fora do git: `05-pesquisa/referencias-pdf/Lu-2024-rai-pattern-catalogue.pdf`) (32 páginas; sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | Versão publicada: revisada por pares (periódico). Cópia lida: **preprint v4**. Se a versão do periódico difere da v4 (número de padrões, seções, conclusão), não verifiquei | `[V]` para a v4; diferença com a versão publicada `[NV]` |

## 2. O que foi avaliado

Não há experimento nem estudo de caso. O trabalho é uma **revisão multivocal** (academia mais literatura cinzenta) para responder a uma só pergunta, sobre quais soluções de IA responsável podem ser identificadas (p. 2) `[V]`. Segue o guia de Kitchenham para a parte acadêmica e o de Garousi e colegas para a cinzenta (p. 3) `[V]`.

- **Fontes:** ACM Digital Library, IEEE Xplore, ScienceDirect, SpringerLink e Google Scholar para a academia; Google para a literatura cinzenta; busca até 31/07/2022 (p. 4) `[V]`. Os termos de busca combinam "AI", "responsible" (e sinônimos derivados dos oito princípios éticos australianos) e "solution" (Tabela 1, p. 4) `[V]`.
- **Critérios:** entram artigos ou materiais que apresentam solução de governança, processo ou projeto, ou ferramenta; saem os que só discutem princípios de alto nível, só técnicas de algoritmo, textos fora do inglês, versões de conferência com extensão em periódico e teses, tutoriais, editoriais e livros (p. 4) `[V]`.
- **Seleção:** um pesquisador fez a triagem de título, resumo e texto completo; outro avaliou uma amostra aleatória dos selecionados para checar a consistência (p. 26) `[V]`.
- **Síntese:** cada padrão é descrito em contexto, problema, solução, benefícios, desvantagens, padrões relacionados e usos conhecidos; os usos conhecidos vêm da extração e de busca manual adicional (p. 4) `[V]`. Os padrões são agrupados em três categorias: governança, processo e produto (p. 4 e Fig. 1, p. 2) `[V]`.
- **Sem métrica, sem modelos, sem execuções.** Não há medida de eficácia do catálogo.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 4470 e 2595 | Itens **acadêmicos** (4470) e **cinzentos** (2595) recuperados pela busca por palavras-chave | Antes de qualquer triagem. O texto extraído do PDF troca os dois números; li a Fig. 2 na imagem | Fig. 2, p. 3 `[V]` |
| 308 e 95 | Itens acadêmicos e cinzentos que passaram na triagem por título e resumo | Candidatos à leitura estendida | Fig. 2, p. 3 `[V]` |
| 205 e 69 | Itens acadêmicos e cinzentos **finalmente selecionados** (após leitura estendida, avaliação de qualidade e *snowballing*) | Base do catálogo | p. 4 (texto) e Fig. 2, p. 3 `[V]` |
| 13 ferramentas contadas como 1 item | Na literatura cinzenta, as 13 soluções da Microsoft entram como **um** item, de modo que os 69 não são 69 documentos distintos | Regra de contagem | p. 4 `[V]` |
| 3 grupos | Governança (indústria, organização e equipe), processo (requisitos, projeto, implementação, teste e operação) e produto (cadeia de suprimentos, sistema e infraestrutura de operação) | Estrutura do catálogo | Fig. 1, p. 2; Fig. 4, p. 6; Fig. 5, p. 14; Fig. 6, p. 19 `[V]` |
| 25 e 21 cartas | Tamanho de dois kits de terceiros citados na seção de requisitos: o guia de elicitação de requisitos éticos (25 cartas) e o ECCOLA (21 cartas em 8 temas) | Exemplos de ferramenta, não resultado do artigo | p. 15 `[V]` |

O artigo **não declara o total de padrões** nem mede qualquer desempenho `[V]` (a contagem de seções está em 8, como `[I]`).

## 4. O que é comparado

Nada é comparado empiricamente: não há condição, linha de base nem *ablation*. O catálogo apresenta, por padrão, benefícios e desvantagens em texto (por exemplo, as cartas de histórias de usuário éticas dão rastreabilidade, mas são difíceis de escalar em projetos grandes, pp. 14-15) `[V]`. O que "não muda" (o domínio de aplicação) não se aplica: os exemplos citados são de veículos autônomos, visão computacional e ferramentas de nuvem, não de perguntas e respostas sobre dados `[I]`, pela leitura dos exemplos nas pp. 16-25.

## 5. Limites declarados pelos autores

- Validade externa: "IA responsável" tem definição frouxa e muitos termos intercambiáveis; mitigado incluindo todos os sinônimos e os oito princípios na busca (p. 26) `[V]`.
- Validade interna: busca com palavras-chave definidas, *snowballing* e dupla checagem por amostra da triagem (p. 26) `[V]`.
- **Validação futura:** a conclusão diz que estão construindo um banco de perguntas e uma ferramenta de avaliação de risco que usarão o catálogo como fonte de conhecimento, e que **planejam validar utilidade, usabilidade e eficácia do catálogo em projetos industriais** (p. 26) `[V]`. Ou seja, a validação ainda não foi feita no texto lido.
- As iniciativas existentes de orientação (guias, perguntas, listas de conferência, modelos de documentação) são descritas pelos autores como conjuntos ad hoc de lembretes (p. 2) `[V]`; o catálogo se propõe a ser mais estruturado, sem comparar as duas coisas.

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

- Tipo: levantamento. Abordagem: não se aplica.

Faz uma revisão multivocal de 205 itens acadêmicos e 69 cinzentos sobre IA responsável e organiza um catálogo de padrões de governança, processo e produto para o ciclo de vida de sistemas de IA. O material são publicações científicas e textos de praticantes (governos, organizações e empresas), com buscas até julho de 2022.

### Conclusões do estudo

- O catálogo oferece orientação sistêmica e acionável para as partes interessadas, com análise de consequências e usos conhecidos. (p. 26: «These patterns offer a systematic and actionable system-level guidance with consequence analysis and well-known uses for AI system stakeholders to reference during the governance and development processes.»)
- Recomenda usar padrões de produto junto com padrões de processo e de governança, que os complementam. (p. 4: «Not only should you use product patterns to enforce responsible AI principles directly in the product and verify/validate the product, but you should also use process and governance patterns to complement it further.»)
- Os autores planejam validar a utilidade, a usabilidade e a eficácia do catálogo e das ferramentas em projetos industriais. (p. 26: «We also plan to validate the utility, usability and effectiveness of the pattern catalogue and the supporting tools in industrial projects.»)

### Subpergunta 1: tarefas e automação

- Diz que o ciclo de dados tem fases de coleta, limpeza, preparação, validação, análise e encerramento, mas os requisitos de dados costumam se concentrar na análise. (p. 14: «The lifecycle of data consists of several phases, including data collection, cleaning, preparation, validation, analysis, and termination. Unfortunately, the scope of data requirements \[18, 62\] often focuses on the data …»)
- Diz que o pipeline de modelos de IA é uma sequência de etapas automáticas, como coleta, limpeza, engenharia de atributos, treino e avaliação. (p. 15: «The AI model pipeline usually comprises of a sequence of automatic steps including data collection, data cleaning, feature engineering, model training, and model evaluation.»)

### Subpergunta 2: arquiteturas

- Diz que a arquitetura de um ecossistema de IA tem três camadas: cadeia de suprimento de software de IA, sistema de IA e infraestrutura de operação. (p. 15: «The architecture of an AI ecosystem consists of three layers: AI software supply chain, AI system, and operation infrastructure.»)
- Diz que uma solução baseada em heurísticas pode ser mais fácil e barata de desenvolver, e funcionar melhor que uma baseada em IA quanto a previsibilidade e transparência. (p. 13: «Oftentimes, a heuristic-based design may be easier and cheaper to develop and may work better than an AI-based design in terms of predictability and transparency.»)
- Diz que os padrões se organizam em três grupos: governança em vários níveis, processos confiáveis e produtos com responsabilidade por design. (p. 1: «The Responsible AI Pattern Catalogue classifies the patterns into three groups: multi-level governance patterns, trustworthy process patterns, and responsible-AI-by-design product patterns.»)

### Subpergunta 3: papel das pessoas

- Diz que usuários de IA, que decidem com apoio do sistema, podem fazer supervisão adicional como humanos no ciclo. (p. 5: «AI users: who use an AI solution to make decisions that may impact on a subject, e.g., a loan officer or a gov employee. AI users may exercise additional RAI oversight as the human-in-the-loop.»)
- Diz que a alta gestão deve estabelecer a estrutura de governança de IA responsável na organização. (p. 6: «Management teams: individuals at the higher level of an organization who are responsible for establishing RAI governance structure in the organization»)
- Diz que o comitê de ética dá retorno ao projeto, mas pode não ter especialidade para analisar um caso específico, o que pode causar problemas de viés. (p. 9: «The ethics committee provides feedback and guidance to the project team after reviewing the proposal. However, the committee might not have the expertise to review a particular case, which might cause bias issues.»)

### Subpergunta 4: qualidade e proveniência

- Diz que o controle de versões em vários níveis dá rastreabilidade e responsabilização de ponta a ponta, mas tem custo adicional de desenvolvimento. (p. 18: «Multi-level co-versioning provides end-to-end traceability and accountability throughout the whole lifecycle of AI systems, but the collection and documentation of co-versioning information incur additional development …»)
- Diz que a lista de materiais de software de IA permite identificar vulnerabilidades mais rápido, mas precisa de atualização frequente. (p. 10: «RAI software bill of materials enables faster vulnerability identification but may need to be updated frequently since AI systems may evolve over time.»)
- Segundo o texto, outro trabalho aponta que a avaliação de risco ética costuma ser pontual e feita com julgamento subjetivo. (p. 10: «Although ethical risk assessment has the potential to prevent majority of incidents and increase awareness of RAI, it is often a one-off type of risk assessment with subjective judgement on measurement \[42\].»)

### Subpergunta 5: avaliação

- Na revisão, um pesquisador fez a triagem de títulos, resumos e textos completos, e outro conferiu uma amostra aleatória das decisões de inclusão e exclusão. (p. 26: «To address the bias, one researcher performed the screening of titles, abstracts and full-texts. The other researcher evaluated a random sample of the selected studies after screening to check the consistency of their …»)
- Diz que, para reduzir o risco de deixar estudos de fora, a busca usou termos definidos e snowballing (busca nas referências dos estudos). (p. 26: «To mitigate the threat of not finding all relevant studies, we performed a rigorous search using defined keywords and executed snowballing that allows us to recover the missing studies from the literature.»)

### Subpergunta 6: lacunas

- Segundo o texto, os guias existentes sobre IA responsável são conjuntos ad hoc de perguntas e listas, que deixam a solução para o praticante. (p. 2: «Those efforts tend to be ad-hoc sets of more detailed prompts for practitioners to think about all the issues and come up with their own solutions.»)
- Diz que, na prática, a equipe costuma seguir um princípio e sobrescrever os outros, em vez de equilibrar os trade-offs com padrões. (p. 14: «The current practice to deal with the trade-offs is usually the developers following one principle while overwriting the others rather than building balanced trade-offs through patterns.»)
- Diz que faltam trabalhos sobre transparência, responsabilização, contestabilidade, valores humanos e bem-estar, sobretudo na perspectiva de sistema. (p. 25: «More work is needed on transparency, accountability, contestability, human-centered values, and human, societal, and environmental wellbeing, particularly from a system perspective.»)

### O que foi medido

- número de itens incluídos na revisão multivocal (acadêmicos e cinzentos): 205 academic items and 69 grey items (revisão de 2022, buscas até 31 de julho de 2022; cinco bases acadêmicas e busca web para a literatura cinzenta) (p. 4: «We finally identified 205 academic items and 69 grey items for the MLR.»)

### Limites

- A definição de IA responsável é frouxa, com muitos termos que se referem às mesmas tecnologias emergentes. (p. 26: «External Validity - First, ”responsible AI” is loosely defined with many terms that refer to emerging technologies in this area.»)
- Só uma amostra aleatória das decisões de triagem foi conferida por outro pesquisador. (p. 26: «The other researcher evaluated a random sample of the selected studies after screening to check the consistency of their inclusion/exclusion decisions.»)
- Muitas soluções foram pensadas para um só princípio de ética, e o texto só afirma que elas podem ser estendidas a padrões. (p. 26: «Another issue is that many solutions were initially designed only for addressing one of the AI ethics principles but could be identified as a pattern and extended to implement responsible AI.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
