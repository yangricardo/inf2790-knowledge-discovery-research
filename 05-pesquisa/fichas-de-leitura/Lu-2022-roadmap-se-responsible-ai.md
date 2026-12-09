---
titulo: "Ficha de leitura: Lu et al. (2022), Roteiro de engenharia de software para IA responsável"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Lu et al. (2022), Roteiro de engenharia de software para IA responsável"
description: "Roteiro de pesquisa, baseado em revisão sistemática de 159 estudos, que organiza a engenharia de software para IA responsável em três perspectivas (governança, processo e sistema);"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2203.08594"
  - resource: "https://doi.org/10.1145/3522664.3528607"
  - resource: ../referencias-md/Lu-2022-roadmap-se-responsible-ai.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Lu et al. (2022), Roteiro de engenharia de software para IA responsável

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2203.08594](https://arxiv.org/pdf/2203.08594) (endereço deduzido do número arXiv; o PDF de lá pode ser outra versão) · **DOI:** [https://doi.org/10.1145/3522664.3528607](https://doi.org/10.1145/3522664.3528607) · **Página do artigo:** [https://arxiv.org/abs/2203.08594](https://arxiv.org/abs/2203.08594)
>
> **Texto extraído:** [`referencias-md/Lu-2022-roadmap-se-responsible-ai.md`](../referencias-md/Lu-2022-roadmap-se-responsible-ai.md) (marker-fast; 17 páginas, 5 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Lu-2022-roadmap-se-responsible-ai.pdf`, SHA-256 `5581fcff1878…`
>
> **Palavras-chave** declaradas pelo artigo: AI; machine learning; responsible AI; ethics; software engineering; software architecture; MLOps; DevOps; requirement engineering; arXiv cs.SE · inferidas da leitura: systematic literature review; architectural style; multi-level governance; responsible-AI-by-design; process-oriented best practices; System-Level Techniques; research roadmap; trustworthiness
<!-- estudo:fim -->

Roteiro de pesquisa, baseado em revisão sistemática de 159 estudos, que organiza a engenharia de software para IA responsável em três perspectivas (governança, processo e sistema); é a referência "R2" do método de elicitação da proposta, de onde vêm a visão do ciclo de desenvolvimento e a tabela de padrões arquiteturais. **Não é** o catálogo de padrões de 2024 ([ficha própria](Lu-2024-rai-pattern-catalogue.md)).

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Towards a Roadmap on Software Engineering for Responsible AI*. Qinghua Lu, Liming Zhu, Xiwei Xu, Jon Whittle e Zhenchang Xing (Data61, CSIRO). Versão publicada: *Proceedings of the 1st International Conference on AI Engineering: Software Engineering for AI* (CAIN 2022), 16/05/2022. Cópia local: arXiv v1, 09/03/2022 (data do PDF: 17/03/2022), 17 páginas | `[V]` PDF p. 1; Crossref (10.1145/3522664.3528607); arXiv |
| Link (DOI, arXiv ou página oficial) | [DOI 10.1145/3522664.3528607](https://doi.org/10.1145/3522664.3528607); [arXiv 2203.08594](https://arxiv.org/abs/2203.08594) | `[V]` Crossref e arXiv (consulta de 2026-11-13) |
| PDF local | [PDF original](https://arxiv.org/pdf/2203.08594) (cópia local, fora do git: `05-pesquisa/referencias-pdf/Lu-2022-roadmap-se-responsible-ai.pdf`) (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | Versão publicada em anais de conferência revisada por pares; cópia lida é **preprint v1**. Diferenças em relação à versão de CAIN: `[NV]` | `[V]` / `[NV]` |

## 2. O que foi avaliado

Uma **revisão sistemática da literatura** (SLR, guia de Kitchenham) com duas perguntas: quais princípios de IA responsável cada estudo trata e quais soluções podem ser identificadas (p. 2) `[V]`. Fontes: ACM Digital Library, IEEE Xplore, ScienceDirect, SpringerLink e Google Scholar; só entram estudos com solução concreta, não os que discutem estruturas de alto nível (p. 2) `[V]`. Os princípios usados vêm do mapeamento de Harvard (Fjeld e colegas), adaptados para sete (responsabilidade fundida em *accountability*; Fig. 3, p. 3) `[V]`.

O resultado é um **roteiro** de desafios, não uma avaliação: para cada perspectiva (governança, p. 3-5; processo, pp. 5-10; sistema, pp. 10-13), o texto descreve o estado atual e os desafios de pesquisa (seções 3.2, 4.2 e 5.2) `[V]`. Não há modelo, métrica de desempenho, execução repetida nem estudo com pessoas.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 1904 | Artigos recuperados pela busca por palavras-chave | Antes da triagem | Fig. 2, p. 2 `[V]` |
| 246 | Estudos primários tentativos após triagem por título, resumo ou leitura estendida | Antes do *snowballing* | Fig. 2, p. 2 `[V]` |
| 32 | Artigos do conjunto-semente do *snowballing* (para frente e para trás) | | Fig. 2, p. 2 `[V]` |
| 159 | **Estudos primários finais** da SLR | Base do roteiro | texto p. 2 e Fig. 2 `[V]` |
| 7 | Princípios de IA responsável usados para classificar os estudos | Adaptação do mapeamento de Harvard | Fig. 3, p. 3 `[V]` |
| 8 | Padrões arquiteturais descritos na figura-resumo: *AI mode switcher*, *ethical sandbox*, *multi-model predictor*, *federated learner*, *ethical black box*, *cross-system auditor*, *co-versioning registry* e *continuous validator* | Cada um com objetivo, usuários-alvo, fase do ciclo, princípios atendidos, mecanismo, "aplicabilidade" (alta, média ou baixa), benefícios, desvantagens e usos conhecidos | Fig. 6, p. 11 `[V]` (lida na imagem) |

A "aplicabilidade" da Fig. 6 é uma classificação qualitativa dos autores (por exemplo, alta para o *AI mode switcher*, o *co-versioning registry* e o *ethical black box*; baixa para o *cross-system auditor*); o trecho lido não explica o critério `[V]` quanto ao rótulo, `[NV]` quanto ao critério. O texto extraído do PDF embaralha as colunas da tabela; a atribuição acima foi conferida na imagem.

## 4. O que é comparado

Nada é comparado empiricamente. A Fig. 5 (p. 6) organiza **práticas por etapa do ciclo** (requisitos, projeto, implementação, verificação e validação, operação) sem testar nenhuma `[V]`. A Fig. 6 compara padrões arquiteturais **qualitativamente**, linha a linha (benefício, desvantagem, uso conhecido), sem medida `[V]`.

## 5. Limites declarados pelos autores

- Os autores dizem que as principais soluções de indústria (por exemplo, *model cards*) foram achadas pelo Google Scholar e pelo *snowballing*, e que **planejam um levantamento de indústria** que cubra o estado completo da prática (conclusão, p. 13) `[V]`.
- Não há seção de ameaças à validade `[V]` (busca por "threat" no texto extraído não encontra nada).
- Os desafios de pesquisa listados (pp. 5, 10 e 12-13) dizem, em essência, o que está faltando: por exemplo, orientação concreta de engenharia de requisitos para IA responsável (p. 10) e um catálogo de padrões para negociar conflitos entre princípios (p. 13) `[V]`. O segundo é o que o trabalho de 2024 tenta preencher `[I]`.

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
- Não trata de: avaliação.

O estudo faz uma revisão sistemática da literatura sobre engenharia de software para IA responsável, com 159 estudos primários. Com base nela, propõe um roteiro em três perspectivas: governança, processo e sistema.

### Conclusões do estudo

- Apresenta um roteiro de pesquisa em engenharia de software para IA responsável, como base para operacionalizar a IA responsável. (p. 13: «To operationalize responsible AI, we present a research roadmap on software engineering for responsible AI.»)
- Recomenda que alguns achados virem ferramentas, como a avaliação de risco ético, ou funções embutidas no produto de IA, para reduzir o risco ético. (p. 13: «Some findings could be framed as tools (e.g. ethical risk assessment) or embedded as product features of AI systems to reduce the ethical risk and unlock the market where there is»)
- Recomenda um catálogo de padrões que dê orientação concreta para projetar sistemas de IA responsável. (p. 13: «A pattern catalogue is needed to provide concrete guidance on how to design responsible AI systems.»)

### Subpergunta 1: tarefas e automação

- O texto diz que as ferramentas de apoio à IA responsável são tentativas iniciais e miram sobretudo o nível de algoritmo, não o de sistema. (p. 8: «Initial attempts have been made on responsible AI tooling support, mainly on algorithm-level rather than system-level»)
- A construção com reúso desenvolve sistemas de IA responsável com ativos de IA já existentes, de um repositório da organização ou de uma plataforma aberta. (p. 9: «Construction with reuse means to develop responsible AI systems with the use of existing AI assets, e.g. from an organizational repository or an open-source platform.»)
- A prática atual de avaliação de risco ético costuma ser pontual, feita uma vez só. (p. 10: «The current practice for ethical risk assessment is often one-off type of risk assessment»)

### Subpergunta 2: arquiteturas

- O texto lista padrões arquiteturais para IA responsável por projeto, que podem ser embutidos como funções do produto de IA. (p. 12: «Fig. 6 lists a set of architectural patterns for responsible-AI-by-design, which could be embedded as the product features of AI products.»)
- Uma forma de obter IA responsável por projeto é definir um estilo arquitetural com princípios de projeto que levem em conta os princípios éticos. (p. 13: «One way to achieve responsible-AI-by-design is to define an architectural style through a set of architectural design principles taking into account ethical principles.»)
- Coarquitetar componentes de IA e não-IA pode garantir a integração deles, pois os componentes de IA são muitas vezes experimentados por cientistas de dados sem formação em engenharia de software. (p. 11: «As the AI components are often iteratively experimented by data scientists/engineers who are not familiar with software engineering, co-architecting of the AI components and the non-AI components can ensure the seamless …»)

### Subpergunta 3: papel das pessoas

- O comitê de ética deve supervisionar todo o processo de decisão orientado por IA, e não só os sistemas de IA. (p. 4: «The ethics committee should oversee the overall AI-driven decision-making processes (not only the AI systems).»)
- Auditorias externas podem ser feitas por terceiros independentes, como uma comissão de segurança de IA, durante o desenvolvimento ou depois dele. (p. 3: «External audits could be conducted by independent third parties (such as AI Safety Commission) during the development or post-hoc.»)
- A resolução de conflitos e de trade-offs é necessária para chegar a consenso durante o desenvolvimento. (p. 5: «Conflict/trade-off resolution process is needed to achieve consensus during the development.»)
- Para garantir equidade, valores centrados no humano e bem-estar, o texto sugere equipes de desenvolvimento diversas e stakeholders envolvidos ao longo do ciclo de vida. (p. 5: «One effective way to ensure fairness, human-centred values, and HSE wellbeing in AI systems is to make the development teams diverse (e.g., gender, age, race, culture) and engage stakeholders throughout the lifecycle of …»)

### Subpergunta 4: qualidade e proveniência

- A proveniência de dados, modelo e código permite examinar a responsabilidade por papel. (p. 4: «The provenance of data, model, and code allows examining role-level accountability.»)
- Podem existir problemas de qualidade ética nas APIs, e por isso a checagem de conformidade ética delas é necessária para detectar violações. (p. 8: «There may be ethical quality issues with APIs (e.g., data privacy breaches or fairness issues). Thus, ethical compliance checking for APIs is needed to detect if any ethics violation exists.»)
- O coversionamento de dados, modelo, código e configuração registra exatamente quais conjuntos de dados e parâmetros de configuração foram usados para treinar e avaliar. (p. 10: «Data/model/code/configuration co-versioning traces exactly what datasets and configuration parameters were used to train and evaluate»)
- A trilha de auditoria ética registra cada passo do sistema de IA sob a perspectiva ética. (p. 10: «Ethical audit trail records every step of AI systems from the ethics perspective.»)

### Subpergunta 6: lacunas

- O pipeline de modelos de IA é mais experimental e tem apoio metodológico ainda limitado. (p. 10: «Given the AI model pipeline is more experimental with still limited methodological support»)
- Segundo o texto, outro trabalho focaliza o monitoramento contínuo nas saídas do sistema de IA (por exemplo, acurácia e precisão), e não nos resultados. (p. 10: «The existing work on the continuous monitoring and validation mainly focuses on the AI system outputs (e.g., performance metrics - accuracy, precision, and recall ) rather than the outcomes»)
- Há trade-offs entre requisitos funcionais e princípios éticos, e também entre alguns princípios éticos. (p. 13: «There are trade-offs between functional requirements and ethical principles or in between some of the ethics principles.»)
- A confiança do usuário pode ter uma diferença relevante em relação à confiabilidade inerente do sistema de IA. (p. 10: «A user’s trust in an AI system may have a significant gap compared to the AI system’s inherent trustworthiness»)

### O que foi medido

- número de estudos primários incluídos na revisão sistemática: 159 (revisão sobre engenharia de software para IA responsável; bases ACM, IEEE, Science Direct, Springer Link e Google Scholar) (p. 2: «A set of 159 primary studies was identified.»)

### Limites

- As principais soluções da indústria foram identificadas só pelo Google Scholar e pelo snowballing. (p. 13: «Although the major industry solutions (such as model cards) have been identified in our study through Google scholar and the snowballing process»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
