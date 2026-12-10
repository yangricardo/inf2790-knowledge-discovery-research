---
titulo: "Síntese preliminar dos estudos já reunidos"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-12-10
responsavel: assistente (inteligência artificial); revisão superficial do grupo
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Síntese preliminar dos estudos já reunidos"
description: "Pergunta do estudo: como a transição do período pré-LLM para o pós-LLM modifica a gestão do ciclo de curadoria de dados e descoberta de conhecimento em sistemas de apoio à decisão? O corte adotado é…"
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: 0c98421
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Síntese preliminar dos estudos já reunidos

**Gerada por inteligência artificial, com revisão apenas superficial do grupo (leitura por alto, sem conferência na fonte) e fora do protocolo da revisão.** Serve para orientar a triagem e a extração, e não para responder à pergunta do estudo. Um dos guias lidos recomenda não usar modelos de linguagem de grande porte (LLMs) para sintetizar achados entre estudos em revisões formais ([RAISE 3: escolher e usar, 2026](fichas-de-leitura/Thomas-2025-raise-escolher-usar.md), p. 4 e 10) `[V]`. Este texto não é uma revisão formal nem pode fazer as vezes de uma.

Pergunta do estudo: *como a transição do período pré-LLM para o pós-LLM modifica a gestão do ciclo de curadoria de dados e descoberta de conhecimento em sistemas de apoio à decisão?* O corte adotado é o ano de publicação (no caso de artigos com versão antecipada, o ano usado nas referências do artigo): até 2022 e de 2023 em diante.

## 1. O que foi lido e como

Os 26 trabalhos citados pela nota interna, obtidos depois, estão à parte, na [seção 9](#9-acréscimo-os-26-trabalhos-citados-pela-nota-interna).

| Item | Como foi |
|---|---|
| Estudos | 68: 36 estudos da base que o artigo já citava, as partes 2 e 3 do guia RAISE, a tese de Medeiros e outros 29 escolhidos pelos metadados (curadoria e qualidade; metadados e proveniência; ontologias e grafos; LLMs sobre dados) |
| Leitura | texto inteiro, por um modelo menor (Claude Haiku), com um [pré-prompt testado antes](recursos-de-ia/prompt-de-extracao.md) |
| Extração | 1.921 itens, cada um com trecho literal e página; uma rotina achou todos os trechos nas páginas ditas ([dados](sintese-preliminar-extracao.json)) |
| Releitura | o que as seções 4 a 6 afirmam sobre cada estudo foi relido na página pelo assistente, e não por uma pessoa |

No piloto, o modelo menor recuperou 29 de 39 pontos anotados antes à mão: cerca de um em cada quatro pode ter ficado de fora `[V]`. Nas citações, `p.` é a página do arquivo lido, que pode diferir da numeração impressa.

## 2. O que o mapeamento das palavras-chave mostrou

Estes números são do corpus das buscas (8.729 obras **antes da triagem**), e não dos 68 estudos. Estão descritos no [artigo](publicacoes/README.md) e na [análise do corpus](buscas/analise-do-corpus.md) `[V]`.

- 7.479 obras (85,7%) são de 2023 em diante.
- Palavras-chave de autor só vêm do Scopus (2.235 obras, 26% do corpus). Entre essas obras, *large language model* aparece em 36%, *knowledge graph* em 21% e *retrieval augmented generation* em 12%: são os próprios termos buscados.
- Ao longo do tempo, *large language model* passa de 2% (2023) a 40% (2024); *ontology* cai de 23% (2012 a 2019) a 4% (2026 e 2027); *entity linking*, de cerca de 11% para 1%.
- Na contagem de palavras no Voyant Tools há três ondas (ontologias, depois grafos de conhecimento, depois LLMs). Em 2026, *evidence* triplica (12,4 para 36,4 por dez mil palavras) e *provenance* volta a subir (9,3), abaixo do valor de 2012 a 2019 (17,5). *Curation* é palavra rara.

Leitura `[I]`: o vocabulário do que as fórmulas alcançam se deslocou. Parte disso pode vir das próprias fórmulas.

## 3. O conjunto lido

| Tipo | Até 2022 | 2023 em diante |
|---|---|---|
| avaliação empírica | 2 | 11 |
| método ou sistema | 9 | 16 |
| levantamento | 4 | 8 |
| guia ou norma | 9 | 4 |
| posição ou ensaio | 3 | 1 |
| tese ou relatório | 0 | 1 |
| **Total** | **27** | **41** |

| Abordagem | Até 2022 | 2023 em diante |
|---|---|---|
| sem LLM | 11 | 2 |
| com LLM | 0 | 27 |
| compara os dois | 1 | 10 |
| não se aplica | 15 | 2 |
| **Total** | **27** | **41** |

Rótulos automáticos `[I]`.

Os dois períodos **não são comparáveis diretamente** `[I]`: até 2022 predominam guias, métodos e posições; depois, métodos e avaliações com LLMs. O corte pelo ano também mistura abordagens: [Narayan et al., 2022](fichas-de-leitura/Narayan-2022-modelos-fundacao-dados.md) já usa um LLM, e há estudos posteriores sem LLM, como [Kinney et al., 2023](fichas-de-leitura/Kinney-2023-semantic-scholar.md) `[V]`.

## 4. Síntese por subpergunta

### 4.1 Como a transição modifica as tarefas e a automação?

**Até 2022**

- O processo de descoberta de conhecimento em bases de dados (KDD) é descrito como interativo e iterativo, com limpeza e pré-processamento entre as etapas ([Fayyad et al., 1996](fichas-de-leitura/Fayyad-1996-kdd.md), p. 6) `[V]`.
- As ferramentas de limpeza cobriam parte do problema e pediam muito esforço manual ou programação ([Rahm e Do, 2000](fichas-de-leitura/RahmDo-2000-data-cleaning.md), p. 10). Em 2022, um levantamento de ferramentas de qualidade ainda aponta como automatizáveis na prática a padronização de dados de clientes, a deduplicação e o pareamento ([Ehrlinger e Wöß, 2022](fichas-de-leitura/Ehrlinger-2022-data-quality-tools.md), p. 4) `[V]`.
- Já se automatizavam a inferência de um esquema básico dos dados ([Breck et al., 2019](fichas-de-leitura/Breck-2019-data-validation-ml.md), p. 5), a sugestão de restrições para uma pessoa escolher ([Schelter et al., 2018](fichas-de-leitura/Schelter-2018-deequ.md), p. 6) e a priorização na triagem de estudos, com economia média simulada de 83% a 95% de revocação ([van de Schoot et al., 2021](fichas-de-leitura/Vandeschoot-2021-asreview.md), p. 6) `[V]`.
- Extrair de textos, com precisão e cobertura, o que alimenta um grafo de conhecimento era um desafio não trivial ([Hogan et al., 2021](fichas-de-leitura/Hogan-2021-knowledge-graphs.md), p. 51) `[V]`.

**De 2023 em diante** (com um precursor de 2022)

- LLMs passam a ser usados em tarefas que pedem julgamento sobre o sentido: apontar erros semânticos na limpeza ([Zhang et al., 2025](fichas-de-leitura/Zhang-2025-cocoon-limpeza-llm.md), p. 1), escrever regras de qualidade a partir de um registro errado ([Glock et al., 2026](fichas-de-leitura/Glock-2026-ledqer-regras-llm.md), p. 1), redigir perguntas de competência e ontologias ([Alharbi et al., 2026](fichas-de-leitura/Alharbi-2025-competency-question-elicitation.md); [Lippolis et al., 2025](fichas-de-leitura/Lippolis-2025-ontology-generation-llm.md)), triar e extrair em revisões ([Khraisha et al., 2024](fichas-de-leitura/Khraisha-2024-llm-revisao.md)) e responder perguntas sobre bancos de dados em linguagem natural ([Sequeda et al., 2024](fichas-de-leitura/Sequeda-2023-kg-enterprise-sql.md); [Biswal et al., 2024](fichas-de-leitura/Biswal-2024-tag.md)) `[V]`.
- O desempenho é desigual entre tarefas e dentro delas `[V]`:
  - em ontologias, o GPT-4 modelou bem 0,91 e 0,84 das perguntas de competência isoladas, conforme a técnica, mas 0 e 0,66 das complexas ([Lippolis et al., 2025](fichas-de-leitura/Lippolis-2025-ontology-generation-llm.md), p. 12); num experimento com 26 ontologias, a descoberta da hierarquia de conceitos foi a dificuldade dominante, com medida F1 (média harmônica de precisão e revocação) de um só dígito em alguns domínios, embora num teste diagnóstico pequeno vários modelos tenham chegado a cerca de 70% a 75% na hierarquia e ficado em 15% a 18% nas demais relações ([Babaei Giglou et al., 2026](fichas-de-leitura/BabaeiGiglou-2026-ontolearner.md), p. 19 e 23);
  - em revisões, descontados o acaso e o desbalanceamento, o GPT-4 muitas vezes ficou bem abaixo das pessoas, e quase igual a elas na triagem de texto completo com instruções muito confiáveis ([Khraisha et al., 2024](fichas-de-leitura/Khraisha-2024-llm-revisao.md), p. 1 e 6);
  - em consultas que pedem conhecimento além do banco, os métodos usuais acertaram no máximo 20% ([Biswal et al., 2024](fichas-de-leitura/Biswal-2024-tag.md), p. 1).
- Dois sistemas de literatura científica relatam superar especialistas em tarefas específicas ([Skarlinski et al., 2024](fichas-de-leitura/Skarlinski-2024-paperqa2.md), p. 9; [Asai et al., 2026](fichas-de-leitura/Asai-2026-openscholar.md), p. 6); são resultados dos próprios autores `[V]`.

**Leitura** `[I]`: o que os textos sustentam é uma mudança de **alcance** (o que se tenta automatizar), e não que as tarefas estejam resolvidas.

### 4.2 Que arquiteturas passaram a sustentar o ciclo, e o que orienta a escolha?

**Até 2022**

- Nenhuma ferramenta de detecção de erros dominou; foi preciso combiná-las ([Abedjan et al., 2016](fichas-de-leitura/Abedjan-2016-detecting-data-errors.md), p. 11) `[V]`.
- Em pipelines de aprendizado de máquina, o esquema dos dados é tratado como artefato versionado, no mesmo nível do código ([Breck et al., 2019](fichas-de-leitura/Breck-2019-data-validation-ml.md), p. 5) `[V]`.
- Em grafos de conhecimento, regras dedutivas e representações vetoriais aparecem como complementares ([Hogan et al., 2021](fichas-de-leitura/Hogan-2021-knowledge-graphs.md), p. 43) `[V]`.

**De 2023 em diante**

- A geração aumentada por recuperação (RAG) é descrita em três paradigmas sucessivos ([Gao et al., 2023](fichas-de-leitura/Gao-2023-rag-levantamento.md), p. 16). A busca vetorial não atende perguntas sobre o conjunto inteiro de textos; o resumo global, com índice em grafo ou direto sobre os trechos, a supera em abrangência e diversidade, julgadas por um LLM em dois acervos, mas responde de forma menos direta ([Edge et al., 2024](fichas-de-leitura/Edge-2024-graphrag.md), p. 2 e 9) `[V]`.
- Um desenho se repete: o LLM gera ou interpreta, e um componente explícito verifica ou restringe `[I]`. Exemplos `[V]`:
  - checagem determinística das consultas pela ontologia, com reparo pelo LLM: 72,55% de acerto, contra 54,2% do mesmo pedido sem a checagem em trabalho anterior dos autores (42,88% antes dos reparos; [Allemang e Sequeda, 2024](fichas-de-leitura/Allemang-2024-ontologies-to-the-rescue.md), p. 11-12);
  - camada semântica governada, com validação: nenhuma violação da regra de acesso por linha, contra 35% a 78% nos três sistemas que não receberam a regra, em 100 perguntas sobre dados sintéticos ([Pillai, 2026](fichas-de-leitura/Pillai-2026-ground.md), p. 11);
  - ancoragem em ontologias: ao associar 100 termos da Gene Ontology aos identificadores com o GPT-3.5-turbo, 98 certos, contra 3 sem ela ([Caufield et al., 2024](fichas-de-leitura/Caufield-2023-spires.md), p. 9);
  - filtros sobre as regras geradas ([Glock et al., 2026](fichas-de-leitura/Glock-2026-ledqer-regras-llm.md), p. 2) e limpeza executada como consultas ao banco ([Zhang et al., 2025](fichas-de-leitura/Zhang-2025-cocoon-limpeza-llm.md), p. 2);
  - raciocínio simbólico primeiro, e LLM só no que fica em aberto ([Medeiros, 2026](fichas-de-leitura/Medeiros-2026-tese-construcao-exploracao-conhecimento.md), p. 89).
- A estrutura ajuda e não basta `[V]`: perguntas sobre um banco acertaram três vezes mais por um grafo de conhecimento (54,2% contra 16,7%; [Sequeda et al., 2024](fichas-de-leitura/Sequeda-2023-kg-enterprise-sql.md), p. 9); já grafos guiados por ontologia sem trechos de texto acertaram 15% e 20% das perguntas, contra 90% com os trechos, num teste de 20 perguntas ([Cruz et al., 2025](fichas-de-leitura/Cruz-2025-ontology-learning-kg-rag.md), p. 8).
- Em agentes `[V]`: nos onze sistemas de código que um estudo leu, nenhum usa um arcabouço genérico de agentes nem recupera código por representações vetoriais ([Barbaste et al., 2026](fichas-de-leitura/Barbaste-2026-harness.md), p. 2); pacotes de instruções curados (*skills*) elevaram a taxa de sucesso em 16,6 pontos em média, mas pioraram 13 de 87 tarefas ([Li et al., 2026](fichas-de-leitura/Li-2026-skillsbench.md), p. 7 e 29), e o ganho se perde quando o agente precisa achá-los numa coleção grande ([Liu et al., 2026](fichas-de-leitura/Liu-2026-skills-na-pratica.md), p. 1).

**O que orienta a escolha** `[I]`: o tipo de pergunta (local ou sobre o todo), o que precisa ser **garantido** (regra de acesso, fórmula de uma métrica), o custo (cerca de 5 vezes os *tokens* do modelo direto num caso; [Pillai, 2026](fichas-de-leitura/Pillai-2026-ground.md), p. 12) e a existência de uma ontologia do domínio ([Sharma et al., 2025](fichas-de-leitura/Sharma-2024-og-rag.md), p. 5).

### 4.3 Que papel cabe às pessoas?

**Até 2022**

- A pessoa decide ao longo do processo ([Fayyad et al., 1996](fichas-de-leitura/Fayyad-1996-kdd.md), p. 6); quase todas as ferramentas práticas de limpeza dependem dela para conferir erros, escrever regras ou dar retorno ([Abedjan et al., 2016](fichas-de-leitura/Abedjan-2016-detecting-data-errors.md), p. 2); especialistas são a principal fonte de uma ontologia ([Falbo, 2014](fichas-de-leitura/Falbo-2014-sabio.md), p. 9); a criação da ficha que documenta um conjunto de dados não é pensada para ser automatizada ([Gebru et al., 2021](fichas-de-leitura/Gebru-2021-datasheets.md), p. 3) `[V]`.

**De 2023 em diante**

- Os estudos pedem que a pessoa revise o que o modelo propõe: perguntas de competência ([Alharbi et al., 2026](fichas-de-leitura/Alharbi-2025-competency-question-elicitation.md), p. 15), fatos antes de entrarem numa base ([Caufield et al., 2024](fichas-de-leitura/Caufield-2023-spires.md), p. 11), rascunhos de ontologia ([Lippolis et al., 2025](fichas-de-leitura/Lippolis-2025-ontology-generation-llm.md), p. 14) e alternativas de decisão com a evidência à vista ([Medeiros, 2026](fichas-de-leitura/Medeiros-2026-tese-construcao-exploracao-conhecimento.md), p. 189-190) `[V]`.
- Em síntese de evidências, a responsabilidade continua de quem a assina ([Flemyng et al., 2025](fichas-de-leitura/Flemyng-2025-posicao-ia-sintese.md), p. 4; [RAISE 1: recomendações, 2026](fichas-de-leitura/Thomas-2025-raise-recomendacoes.md), p. 19) `[V]`.
- A revisão pode ser rasa na prática: num caso, parte das avaliações do modelo foi confirmada uma a uma, e outra, aprovada em bloco depois de dez itens, com a validação mais funda deixada para outra etapa, não descrita; o esforço da conferência não foi medido ([Lämmel, 2026](fichas-de-leitura/Lammel-2026-coater.md), p. 6 e 8) `[V]`.
- Antes dos LLMs generativos, já havia a advertência de que a maior parte da evidência indica que as pessoas não conseguem supervisionar algoritmos como as políticas de governo supõem ([Green, 2022](fichas-de-leitura/Green-2022-supervisao-humana.md), p. 16) `[V]`.

**Leitura** `[I]`: o papel se desloca de executar para revisar e responder. Poucos dos estudos lidos medem se a revisão funciona.

### 4.4 Como mudam as exigências e os controles de qualidade e proveniência?

**Até 2022**

- Os princípios FAIR (dados localizáveis, acessíveis, interoperáveis e reutilizáveis) pedem proveniência detalhada ([Wilkinson et al., 2016](fichas-de-leitura/Wilkinson-2016-fair.md), p. 4) `[V]`.
- Dados que mudam continuam citáveis com versões, data e hora, consultas guardadas e um resumo criptográfico (*hash*) do resultado ([Rauber et al., 2016](fichas-de-leitura/Rauber-2016-citacao-dados-dinamicos.md), p. 1 e 5) `[V]`.
- Fora completude e unicidade por atributo, as ferramentas não convergem sobre as dimensões de qualidade ([Ehrlinger e Wöß, 2022](fichas-de-leitura/Ehrlinger-2022-data-quality-tools.md), p. 27) `[V]`.

**De 2023 em diante**, somam-se exigências `[I]`:

- **conferir o que o modelo afirma:** citações inventadas em 55% (GPT-3.5) e 18% (GPT-4) num estudo ([Walters e Wilder, 2023](fichas-de-leitura/Walters-2023-citacoes-fabricadas.md), p. 4), e em 78% a 90% (GPT-4o) em outra medida ([Asai et al., 2026](fichas-de-leitura/Asai-2026-openscholar.md), p. 1); a fluência torna o erro mais difícil de ver ([Ji et al., 2023](fichas-de-leitura/Ji-2023-alucinacao.md), p. 36) `[V]`;
- **saber se o dado foi gerado por modelo:** treinar sem critério com conteúdo gerado degrada os modelos, e não está claro como rastrear esse conteúdo em escala ([Shumailov et al., 2024](fichas-de-leitura/Shumailov-2024-colapso-modelos.md), p. 1 e 5) `[V]`;
- **acompanhar a fonte dentro do RAG:** dados desatualizados podem ficar na base vetorial depois de o documento mudar, e os problemas de qualidade se concentram na extração (16 entrevistas em duas empresas; [Müller et al., 2025](fichas-de-leitura/Muller-2025-data-quality-rag.md), p. 14) `[V]`;
- **separar o estabelecido do inferido:** o que o LLM completa não altera a proveniência do que foi derivado da evidência ([Medeiros, 2026](fichas-de-leitura/Medeiros-2026-tese-construcao-exploracao-conhecimento.md), p. 139); explicações e graus de confiança do modelo são evidência a revisar, não garantia ([Lämmel, 2026](fichas-de-leitura/Lammel-2026-coater.md), p. 8); a resposta leva junto a consulta, as definições e os filtros ([Pillai, 2026](fichas-de-leitura/Pillai-2026-ground.md), p. 17) `[V]`;
- **vigiar as extensões dos agentes:** 26,1% de 31.132 *skills* tinham algum padrão potencialmente perigoso, número que mistura má intenção, descuido e casos ambíguos ([Liu et al., 2026](fichas-de-leitura/Liu-2026-seguranca-skills.md), p. 9 e 12) `[V]`.

### 4.5 Como as soluções são avaliadas, e com que evidência?

**Até 2022**

- Ontologias são testadas pelas perguntas de competência ([Noy e McGuinness, 2001](fichas-de-leitura/Noy-2001-ontology-development-101.md), p. 5; [Falbo, 2014](fichas-de-leitura/Falbo-2014-sabio.md), p. 8) `[V]`.
- Num estudo de 2016, a maioria das ferramentas de detecção de erros se saiu muito melhor numa base sintética que numa das bases reais ([Abedjan et al., 2016](fichas-de-leitura/Abedjan-2016-detecting-data-errors.md), p. 8) `[V]`.
- A priorização na triagem é avaliada em revisões já concluídas, por validação cruzada ([Ouzzani et al., 2016](fichas-de-leitura/Ouzzani-2016-rayyan.md), p. 5) ou por simulação ([van de Schoot et al., 2021](fichas-de-leitura/Vandeschoot-2021-asreview.md), p. 6) `[V]`.

**De 2023 em diante**

- Para RAG não havia, em 2023, métrica madura nem padrão ([Gao et al., 2023](fichas-de-leitura/Gao-2023-rag-levantamento.md), p. 14) `[V]`.
- Usar um LLM como juiz é comum ([Tan et al., 2024](fichas-de-leitura/Tan-2024-llm-anotacao.md), p. 6). A conferência do juiz costuma ser pequena: 60 pares num caso ([Mo et al., 2025](fichas-de-leitura/Mo-2025-kggen.md), p. 5) e 12 julgamentos, usados para ajustar a instrução, em outro ([Alharbi et al., 2026](fichas-de-leitura/Alharbi-2025-competency-question-elicitation.md), p. 6) `[V]`.
- Os riscos citados incluem sobreposição entre os dados de teste e os de treino ([RAISE 2: construir e avaliar, 2026](fichas-de-leitura/Thomas-2025-raise-construir-avaliar.md), p. 18; [Lippolis et al., 2025](fichas-de-leitura/Lippolis-2025-domain-specific-ontology-generation.md), p. 7), métricas aplicadas de formas diferentes ([RAISE 2: construir e avaliar, 2026](fichas-de-leitura/Thomas-2025-raise-construir-avaliar.md), p. 22) e avaliações poucas, pequenas e difíceis de somar ([RAISE 3: escolher e usar, 2026](fichas-de-leitura/Thomas-2025-raise-escolher-usar.md), p. 3) `[V]`.
- O que se mede nem sempre é o que se quer: cobrir mais casos com evidência não é acertar mais ([Medeiros, 2026](fichas-de-leitura/Medeiros-2026-tese-construcao-exploracao-conhecimento.md), p. 142), e avaliadores podem ter julgado mais a escrita que a exatidão ([Asai et al., 2026](fichas-de-leitura/Asai-2026-openscholar.md), p. 6) `[V]`.

### 4.6 Que lacunas permanecem ou surgem?

**Permanecem** `[I]`

- Automatizar várias tarefas em conjunto segue pouco explorado ([Zha et al., 2025](fichas-de-leitura/Zha-2025-ia-centrada-dados.md), p. 28); a triagem automatizada cobre uma etapa de um processo maior ([van de Schoot et al., 2021](fichas-de-leitura/Vandeschoot-2021-asreview.md), p. 7).
- Apesar de décadas de pesquisa, falta um entendimento comum sobre como medir a qualidade (registro de 2022) ([Ehrlinger e Wöß, 2022](fichas-de-leitura/Ehrlinger-2022-data-quality-tools.md), p. 27).

**Surgem ou ficam mais agudas** `[I]`

- O efeito sobre a **qualidade das decisões** não foi medido; seria preciso acompanhá-las no tempo ([Medeiros, 2026](fichas-de-leitura/Medeiros-2026-tese-construcao-exploracao-conhecimento.md), p. 192). Na leitura, não apareceu estudo que o meça.
- A evolução e o versionamento do que o LLM constrói não foram investigados no caso da tese ([Medeiros, 2026](fichas-de-leitura/Medeiros-2026-tese-construcao-exploracao-conhecimento.md), p. 192).
- O esforço humano de conferência é pouco medido ([Lämmel, 2026](fichas-de-leitura/Lammel-2026-coater.md), p. 8).
- A transferência para outras línguas e domínios é incerta ([Khraisha et al., 2024](fichas-de-leitura/Khraisha-2024-llm-revisao.md), p. 6; [RAISE 2: construir e avaliar, 2026](fichas-de-leitura/Thomas-2025-raise-construir-avaliar.md), p. 12 e 15).
- Fica sem resposta quanto acerto basta para uma organização ([Sequeda et al., 2024](fichas-de-leitura/Sequeda-2023-kg-enterprise-sql.md), p. 17).

## 5. Comparações diretas com abordagens anteriores

São o que há de mais próximo da pergunta do estudo: a mesma tarefa, com e sem LLM. A lista vem da leitura automática e pode estar incompleta `[I]`.

| Estudo | Tarefa e comparação | Resultado relatado | Ressalva |
|---|---|---|---|
| [Narayan et al., 2022](fichas-de-leitura/Narayan-2022-modelos-fundacao-dados.md) | cinco tarefas de dados: LLM com poucos exemplos contra o estado da arte | estado da arte em 11 bases (p. 4) | exemplos escolhidos à mão |
| [Feng et al., 2024](fichas-de-leitura/Feng-2024-kgc-ontologia-wikidata.md) | construção de grafo contra métodos anteriores | supera todos em duas de três bases com o esquema restrito (p. 6) | na terceira fica abaixo do método sem LLM; sem a restrição, cai de 0,73 para 0,58 numa base |
| [Mo et al., 2025](fichas-de-leitura/Mo-2025-kggen.md) | extração de grafo contra extração aberta de informação, sem LLM | 66,07% contra 29,84% dos fatos (p. 7) | base de teste própria, julgada por LLM |
| [Zhang et al., 2025](fichas-de-leitura/Zhang-2025-cocoon-limpeza-llm.md) | limpeza de dados contra quatro sistemas | maior F1 em quatro de cinco bases (p. 3) | a conferência humana prevista foi pulada |
| [Caufield et al., 2024](fichas-de-leitura/Caufield-2023-spires.md) | extração de relações, sem treino, contra 18 equipes de um desafio anterior | pouco abaixo da média (p. 10) | as equipes provavelmente treinaram para a tarefa |
| [Alharbi et al., 2026](fichas-de-leitura/Alharbi-2025-competency-question-elicitation.md) | perguntas de competência: à mão, por padrões e por LLM | as feitas à mão foram as mais adequadas, e as por padrões, as menos (p. 10 e 16) | uma só história de usuário |
| [Liu et al., 2026](fichas-de-leitura/Liu-2026-seguranca-skills.md) | detecção de *skills* inseguras: com LLM contra analisadores estáticos | o detector próprio, com regras e LLM, acha mais ameaças próprias de *skills*; os de uso geral igualam ou superam em padrões de cadeia de suprimentos (p. 18) | não isola o efeito do LLM; 100 *skills*; tarefa de segurança |

Leitura `[I]`: o método com LLM leva vantagem em parte das comparações, e não em todas; as condições diferem (exemplos escolhidos, conferência pulada, juiz automático). Nenhuma compara o ciclo inteiro, nem o efeito sobre decisões.

## 6. Onde os estudos divergem

| Ponto | De um lado | De outro |
|---|---|---|
| A supervisão humana protege? | um posicionamento conjunto e recomendações em minuta a pedem, e a responsabilidade fica com a pessoa ([Flemyng et al., 2025](fichas-de-leitura/Flemyng-2025-posicao-ia-sintese.md); [RAISE 1: recomendações, 2026](fichas-de-leitura/Thomas-2025-raise-recomendacoes.md)) | a evidência indica que não é exercida como se supõe ([Green, 2022](fichas-de-leitura/Green-2022-supervisao-humana.md), sobre algoritmos de governo) |
| LLM pode sintetizar literatura? | sistemas relatam desempenho igual ou superior ao de especialistas em tarefas específicas ([Skarlinski et al., 2024](fichas-de-leitura/Skarlinski-2024-paperqa2.md); [Asai et al., 2026](fichas-de-leitura/Asai-2026-openscholar.md)) | não deve em revisões formais ([RAISE 3: escolher e usar, 2026](fichas-de-leitura/Thomas-2025-raise-escolher-usar.md), p. 10-11) |
| Recuperar basta? | RAG é remédio comum contra alucinação ([Ji et al., 2023](fichas-de-leitura/Ji-2023-alucinacao.md), p. 39) | é preciso computar sobre os dados ([Biswal et al., 2024](fichas-de-leitura/Biswal-2024-tag.md)) ou impor regras ([Pillai, 2026](fichas-de-leitura/Pillai-2026-ground.md)) |
| A ontologia garante? | melhora o acerto ([Sequeda et al., 2024](fichas-de-leitura/Sequeda-2023-kg-enterprise-sql.md); [Allemang e Sequeda, 2024](fichas-de-leitura/Allemang-2024-ontologies-to-the-rescue.md)) | restringir a geração a uma ontologia de referência não garante a validade semântica: um caso em quatro contratos ([Medeiros, 2026](fichas-de-leitura/Medeiros-2026-tese-construcao-exploracao-conhecimento.md), pp. 111–112 e 114) |

As linhas confrontam textos com tarefas, domínios e métodos diferentes: são pontos a examinar, e não contradições demonstradas `[I]`.

## 7. O que a revisão deve testar

Hipóteses `[H]`, a conferir na triagem e na extração:

1. A mudança principal é de alcance: mais tarefas sobre texto e julgamento de sentido entram na automação.
2. Arquiteturas com verificação explícita são mais confiáveis que o LLM sozinho.
3. O papel humano passa a revisar e responder, sem evidência suficiente de que a revisão funcione.
4. A proveniência passa a abranger o que o modelo inferiu e as fontes usadas em cada resposta.
5. A avaliação se fragmenta (bases próprias, juiz automático), o que dificulta comparar os períodos.

## 8. Limites desta síntese

- A seleção não é sistemática: os 68 vêm de uma base montada por exploração, e os 29 acrescentados foram escolhidos pelo assistente pelos metadados.
- O corpus das buscas não foi triado; nada aqui descreve "a literatura".
- A extração é de um modelo menor; a releitura, de outro modelo; nenhuma pessoa conferiu.
- Os tipos e as marcas da matriz abaixo são rótulos automáticos, sem releitura.
- Parte dos estudos é de *preprints*, sem revisão por pares; a tese não está publicada.
- A síntese reproduz o enquadramento das seis subperguntas, que o grupo ainda vai revisar.

## 9. Acréscimo: os 26 trabalhos citados pela nota interna

Obtidos em 08/12/2026, depois do fecho do artigo: **não entram nos números das seções 1 a 8 nem no artigo**. São os trabalhos citados pela [nota interna sobre curadoria](fichas-de-leitura/Interno-2026-curadoria-de-dados-moderna.md) que se conseguiu baixar (25 do arXiv e um do Research Square), lidos com o mesmo modelo e o mesmo pré-prompt: 797 itens, todos com o trecho achado na página `[V]`. Eles ainda não têm ficha de leitura. O que mostram os gráficos e diagramas deles está em [figuras das fontes da nota](figuras-das-fontes-da-nota.md).

| Assunto (agrupamento do assistente) | Trabalhos |
|---|--:|
| Curadoria de dados para treinar modelos | 12 |
| IA centrada em dados e práticas de curadoria | 5 |
| Rótulos e seleção de amostras | 4 |
| Desaprendizagem e dados pessoais | 3 |
| Dados sintéticos e colapso de modelos | 1 |
| Deduplicação em geração com recuperação (RAG) | 1 |

**O que isso diz sobre o conjunto** `[I]`: quase metade trata de preparar dados para **treinar** modelos. A pergunta deste estudo é sobre o ciclo de curadoria que **apoia decisões**. Servem para comparar técnicas, e não para responder à pergunta. Nenhum dos 26 avalia esse ciclo inteiro num sistema de apoio à decisão, nem o compara antes e depois dos LLMs.

### O que acrescentam, por subpergunta

**1. Tarefas e automação**

- No pré-treino, a curadoria é um encadeamento automático de filtragem, deduplicação e mistura de fontes ([Soldaini et al., 2024](referencias-md/Soldaini-2024-dolma.md), p. 4 e 6).
- Um LLM anotou a qualidade educativa de 460 mil páginas, e as anotações viraram um filtro ([Penedo et al., 2024](referencias-md/Penedo-2024-fineweb.md), p. 8).
- Um agente que descobre, sintetiza e rotula dados é proposto em dois modos, autônomo ou guiado por uma pessoa ([Ganguly et al., 2025](referencias-md/Ganguly-2025-labeling-copilot.md), p. 2).

**2. Arquiteturas**

- Há duas escolhas diferentes para filtrar qualidade: o Dolma combina regras e cita argumentos contra filtros baseados em modelos ([Soldaini et al., 2024](referencias-md/Soldaini-2024-dolma.md), p. 5); o FineWeb-Edu usa um classificador ([Penedo et al., 2024](referencias-md/Penedo-2024-fineweb.md), p. 8).
- O custo pesa: com poucos recursos, um classificador leve é apontado como alternativa a representações de um modelo maior ([Messmer et al., 2025](referencias-md/Messmer-2025-selecao-multilingue.md), p. 7).

**3. Papel das pessoas** (só 18 dos 26 têm algum achado)

- Um levantamento sobre dados tabulares recomenda sistemas híbridos, com pessoas no ciclo ([Wang et al., 2025](referencias-md/Wang-2025-data-centric-ai-levantamento.md), p. 28 e 29).
- Na correção de rótulos de imagens de retina, a ferramenta reduziu a revisão manual ao escolher o que os especialistas olham, e os autores recomendam adjudicação estruturada, e não um revisor só ([Chen et al., 2026](referencias-md/Chen-2026-rotulos-retina.md), p. 6; pré-publicação).

**4. Qualidade e proveniência**

- Pesquisadores de aprendizado de máquina têm dificuldade de aplicar princípios de curadoria, na avaliação de 25 conjuntos de dados ([Bhardwaj et al., 2024](referencias-md/Bhardwaj-2024-praticas-curadoria-ml.md), p. 1).
- Cada rodada de limpeza deve ficar documentada em metadados, defende um ensaio ([Park et al., 2024](referencias-md/Park-2024-data-centric-modelo.md), p. 5).
- Apagar dados de um modelo pode não resistir à implantação: a redução para 4 bits trouxe de volta parte do conteúdo esquecido nos quatro métodos que tinham conseguido esquecer; outros três não esqueceram nem antes dela. Os autores falam em sete métodos ([Khan e Sohel, 2026](referencias-md/Khan-2026-durableun.md), p. 4 e 9; pré-publicação).
- Alguns LLMs podem ser, eles mesmos, dados pessoais, argumenta um ensaio ([Nolte et al., 2025](referencias-md/Nolte-2025-implicacoes-legais.md), p. 1).
- A deduplicação byte a byte preserva a origem de cada trecho e serviria a decisões auditáveis; o autor declara não ter medido isso ([Schelpe, 2026](referencias-md/Schelpe-2026-deduplicacao-rag.md), p. 22; pré-publicação assinada por uma empresa).

**5. Avaliação**

- Menos pode generalizar melhor: em pares de imagem e texto, conjuntos menores e mais filtrados podem superar conjuntos maiores da mesma origem ([Gadre et al., 2023](referencias-md/Gadre-2023-datacomp.md), p. 2).
- O ganho depende do acervo: a deduplicação tem efeito mínimo em avaliações limpas e poupa muito contexto em produção, onde há repetição ([Schelpe, 2026](referencias-md/Schelpe-2026-deduplicacao-rag.md), p. 24).
- O alcance anunciado pode ser maior que o medido: o conjunto cobre 20 línguas, com o português, mas os experimentos usaram cinco, sem ele ([Messmer et al., 2025](referencias-md/Messmer-2025-selecao-multilingue.md), p. 1 e 2).

**6. Lacunas**

- Várias questões de qualidade de dados seguem abertas, mais ainda no aprendizado federado ([Belgoumri et al., 2024](referencias-md/Belgoumri-2024-qualidade-edge-ml.md), p. 21).
- O colapso de modelos treinados com dados sintéticos pode ser um efeito estatístico, talvez inevitável, e falta testar outras distribuições ([Borji, 2024](referencias-md/Borji-2024-nota-colapso.md), p. 1 e 4).

### Matriz dos 26

Tipo e abordagem como o modelo menor classificou; as marcas valem como no anexo.

| Trabalho | Tipo | Abordagem | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|---|
| [Bourtoule et al., 2019](referencias-md/Bourtoule-2019-machine-unlearning.md) | método ou sistema | sem LLM | x | x | x | x | x | x |
| [Northcutt et al., 2019](referencias-md/Northcutt-2019-confident-learning.md) | método ou sistema | sem LLM | x | x | x | x | x | x |
| [Jarrahi et al., 2022](referencias-md/Jarrahi-2022-principios-data-centric-ai.md) | posição ou ensaio | não se aplica | x | x | x | x | x | x |
| [Abbas et al., 2023](referencias-md/Abbas-2023-semdedup.md) | método ou sistema | com LLM | x | x |  | x | x | x |
| [Gadre et al., 2023](referencias-md/Gadre-2023-datacomp.md) | método ou sistema | sem LLM | x | x | x | x | x | x |
| [Belgoumri et al., 2024](referencias-md/Belgoumri-2024-qualidade-edge-ml.md) | levantamento | não se aplica | x | x |  | x | x | x |
| [Bhardwaj et al., 2024](referencias-md/Bhardwaj-2024-praticas-curadoria-ml.md) | método ou sistema | não se aplica | x |  | x | x | x | x |
| [Borji, 2024](referencias-md/Borji-2024-nota-colapso.md) | posição ou ensaio | sem LLM |  |  |  | x | x | x |
| [Chen et al., 2024](referencias-md/Chen-2024-diversidade-sinteticos.md) | método ou sistema | compara os dois | x | x |  | x | x | x |
| [Evans et al., 2024](referencias-md/Evans-2024-selecao-conjunta.md) | método ou sistema | sem LLM | x | x |  | x | x | x |
| [Park et al., 2024](referencias-md/Park-2024-data-centric-modelo.md) | posição ou ensaio | não se aplica | x | x |  | x | x | x |
| [Penedo et al., 2024](referencias-md/Penedo-2024-fineweb.md) | método ou sistema | compara os dois | x | x | x | x | x | x |
| [Soldaini et al., 2024](referencias-md/Soldaini-2024-dolma.md) | método ou sistema | sem LLM | x | x | x | x | x | x |
| [Desai et al., 2025](referencias-md/Desai-2025-curadoria-contrastiva.md) | levantamento | sem LLM | x | x | x | x |  | x |
| [Dong et al., 2025](referencias-md/Dong-2025-curadoria-vlm.md) | método ou sistema | com LLM | x | x | x | x | x | x |
| [Ganguly et al., 2025](referencias-md/Ganguly-2025-labeling-copilot.md) | método ou sistema | com LLM | x | x | x | x | x | x |
| [Messmer et al., 2025](referencias-md/Messmer-2025-selecao-multilingue.md) | método ou sistema | compara os dois | x | x | x | x | x | x |
| [Nolte et al., 2025](referencias-md/Nolte-2025-implicacoes-legais.md) | posição ou ensaio | com LLM | x | x | x | x | x | x |
| [Team Olmo, 2025](referencias-md/Olmo-2025-olmo3.md) | tese ou relatório | com LLM | x | x | x | x | x | x |
| [Sun et al., 2025](referencias-md/Sun-2025-curadoria-deteccao.md) | método ou sistema | sem LLM | x | x |  | x | x | x |
| [Wang et al., 2025](referencias-md/Wang-2025-data-centric-ai-levantamento.md) | levantamento | compara os dois | x | x | x | x | x | x |
| [Wu et al., 2025](referencias-md/Wu-2025-hunyuanvideo.md) | tese ou relatório | com LLM | x | x | x | x | x | x |
| [Xu et al., 2025](referencias-md/Xu-2025-curadoria-multimodal.md) | método ou sistema | sem LLM | x | x | x | x | x | x |
| [Chen et al., 2026](referencias-md/Chen-2026-rotulos-retina.md) | avaliação empírica | sem LLM | x | x | x | x | x | x |
| [Khan e Sohel, 2026](referencias-md/Khan-2026-durableun.md) | avaliação empírica | com LLM |  | x |  | x | x | x |
| [Schelpe, 2026](referencias-md/Schelpe-2026-deduplicacao-rag.md) | avaliação empírica | sem LLM | x | x | x | x | x | x |

## Anexo: matriz dos 68 estudos

Tipo e abordagem como o modelo menor classificou. As colunas 1 a 6 marcam as subperguntas para as quais a extração achou algo, relevante ou não.

| Estudo | Tipo | Abordagem | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|---|
| [Fayyad et al., 1996](fichas-de-leitura/Fayyad-1996-kdd.md) | levantamento | não se aplica | x | x | x | x | x | x |
| [Rahm e Do, 2000](fichas-de-leitura/RahmDo-2000-data-cleaning.md) | levantamento | sem LLM | x | x | x | x | x | x |
| [Noy e McGuinness, 2001](fichas-de-leitura/Noy-2001-ontology-development-101.md) | guia ou norma | sem LLM | x | x | x | x | x | x |
| [Higgins, 2008](fichas-de-leitura/Higgins-2008-ciclo-curadoria-dcc.md) | guia ou norma | não se aplica | x | x | x | x |  | x |
| [van Eck e Waltman, 2010](fichas-de-leitura/VanEck-2010-vosviewer.md) | método ou sistema | não se aplica | x | x |  | x | x | x |
| [Falbo, 2014](fichas-de-leitura/Falbo-2014-sabio.md) | método ou sistema | não se aplica | x | x | x | x | x | x |
| [Sculley et al., 2015](fichas-de-leitura/Sculley-2015-divida-tecnica-ml.md) | posição ou ensaio | não se aplica | x | x | x | x | x | x |
| [Abedjan et al., 2016](fichas-de-leitura/Abedjan-2016-detecting-data-errors.md) | avaliação empírica | sem LLM | x | x | x | x | x | x |
| [Ouzzani et al., 2016](fichas-de-leitura/Ouzzani-2016-rayyan.md) | método ou sistema | sem LLM | x | x | x | x | x | x |
| [Rauber et al., 2016](fichas-de-leitura/Rauber-2016-citacao-dados-dinamicos.md) | guia ou norma | não se aplica | x | x | x | x | x | x |
| [Wilkinson et al., 2016](fichas-de-leitura/Wilkinson-2016-fair.md) | posição ou ensaio | não se aplica | x | x | x | x |  | x |
| [McInnes et al., 2017](fichas-de-leitura/McInnes-2017-hdbscan.md) | método ou sistema | sem LLM | x | x |  |  |  |  |
| [Schelter et al., 2018](fichas-de-leitura/Schelter-2018-deequ.md) | método ou sistema | sem LLM | x | x | x | x | x | x |
| [Tricco et al., 2018](fichas-de-leitura/Tricco-2018-prisma-scr.md) | guia ou norma | não se aplica |  |  | x | x | x | x |
| [Breck et al., 2019](fichas-de-leitura/Breck-2019-data-validation-ml.md) | método ou sistema | sem LLM | x | x | x | x | x | x |
| [Reimers e Gurevych, 2019](fichas-de-leitura/Reimers-2019-sentence-bert.md) | método ou sistema | sem LLM | x | x |  | x | x | x |
| [Garijo e Poveda-Villalón, 2020](fichas-de-leitura/Garijo-2020-fair-vocabularios.md) | guia ou norma | não se aplica | x | x | x | x |  | x |
| [Gebru et al., 2021](fichas-de-leitura/Gebru-2021-datasheets.md) | guia ou norma | não se aplica | x |  | x | x | x | x |
| [Hogan et al., 2021](fichas-de-leitura/Hogan-2021-knowledge-graphs.md) | levantamento | sem LLM | x | x | x | x | x | x |
| [Page et al., 2021](fichas-de-leitura/Page-2021-prisma-2020.md) | guia ou norma | não se aplica | x |  | x | x | x | x |
| [Rethlefsen et al., 2021](fichas-de-leitura/Rethlefsen-2021-prisma-s.md) | guia ou norma | não se aplica | x |  | x | x | x | x |
| [van de Schoot et al., 2021](fichas-de-leitura/Vandeschoot-2021-asreview.md) | método ou sistema | sem LLM | x | x | x | x | x | x |
| [Ehrlinger e Wöß, 2022](fichas-de-leitura/Ehrlinger-2022-data-quality-tools.md) | levantamento | não se aplica | x | x | x | x | x | x |
| [Green, 2022](fichas-de-leitura/Green-2022-supervisao-humana.md) | posição ou ensaio | não se aplica | x | x | x | x | x | x |
| [Kitchenham et al., 2022](fichas-de-leitura/Kitchenham-2022-segress.md) | guia ou norma | não se aplica |  |  | x | x | x | x |
| [Narayan et al., 2022](fichas-de-leitura/Narayan-2022-modelos-fundacao-dados.md) | avaliação empírica | compara os dois | x | x | x | x | x | x |
| [Priem et al., 2022](fichas-de-leitura/Priem-2022-openalex.md) | método ou sistema | sem LLM | x | x |  | x | x | x |
| [Babaei Giglou et al., 2023](fichas-de-leitura/BabaeiGiglou-2023-llms4ol.md) | avaliação empírica | com LLM | x | x | x |  | x |  |
| [Gao et al., 2023](fichas-de-leitura/Gao-2023-rag-levantamento.md) | levantamento | com LLM | x | x |  | x | x | x |
| [Ji et al., 2023](fichas-de-leitura/Ji-2023-alucinacao.md) | levantamento | compara os dois | x | x | x | x | x | x |
| [Kinney et al., 2023](fichas-de-leitura/Kinney-2023-semantic-scholar.md) | método ou sistema | sem LLM | x | x | x | x | x | x |
| [Walters e Wilder, 2023](fichas-de-leitura/Walters-2023-citacoes-fabricadas.md) | avaliação empírica | com LLM | x | x | x | x | x | x |
| [Aguiar e Souza, 2024](fichas-de-leitura/Aguiar-2024-sabiox-guia.md) | guia ou norma | sem LLM | x | x | x | x | x | x |
| [Allemang e Sequeda, 2024](fichas-de-leitura/Allemang-2024-ontologies-to-the-rescue.md) | método ou sistema | com LLM | x | x |  | x | x | x |
| [Biswal et al., 2024](fichas-de-leitura/Biswal-2024-tag.md) | método ou sistema | com LLM | x | x | x | x | x | x |
| [Caufield et al., 2024](fichas-de-leitura/Caufield-2023-spires.md) | método ou sistema | com LLM | x | x | x | x | x | x |
| [Edge et al., 2024](fichas-de-leitura/Edge-2024-graphrag.md) | método ou sistema | com LLM | x | x |  | x | x | x |
| [Feng et al., 2024](fichas-de-leitura/Feng-2024-kgc-ontologia-wikidata.md) | método ou sistema | compara os dois | x | x | x | x | x | x |
| [Khraisha et al., 2024](fichas-de-leitura/Khraisha-2024-llm-revisao.md) | avaliação empírica | com LLM | x | x | x | x | x | x |
| [Li et al., 2024](fichas-de-leitura/Li-2024-llm-gerencia-dados.md) | levantamento | com LLM | x | x | x | x |  | x |
| [Pan et al., 2024](fichas-de-leitura/Pan-2024-llm-grafos.md) | levantamento | com LLM | x | x | x | x |  | x |
| [Sequeda et al., 2024](fichas-de-leitura/Sequeda-2023-kg-enterprise-sql.md) | avaliação empírica | com LLM | x | x | x | x | x | x |
| [Shumailov et al., 2024](fichas-de-leitura/Shumailov-2024-colapso-modelos.md) | avaliação empírica | com LLM |  | x |  | x | x | x |
| [Skarlinski et al., 2024](fichas-de-leitura/Skarlinski-2024-paperqa2.md) | método ou sistema | com LLM | x | x | x | x | x | x |
| [Tan et al., 2024](fichas-de-leitura/Tan-2024-llm-anotacao.md) | levantamento | com LLM | x | x | x | x | x | x |
| [Cruz et al., 2025](fichas-de-leitura/Cruz-2025-ontology-learning-kg-rag.md) | avaliação empírica | com LLM | x | x | x | x | x | x |
| [Flemyng et al., 2025](fichas-de-leitura/Flemyng-2025-posicao-ia-sintese.md) | posição ou ensaio | não se aplica | x |  | x | x | x | x |
| [Lippolis et al., 2025](fichas-de-leitura/Lippolis-2025-domain-specific-ontology-generation.md) | avaliação empírica | com LLM | x | x | x | x | x | x |
| [Lippolis et al., 2025](fichas-de-leitura/Lippolis-2025-ontology-generation-llm.md) | método ou sistema | com LLM | x | x | x | x | x | x |
| [Mo et al., 2025](fichas-de-leitura/Mo-2025-kggen.md) | método ou sistema | compara os dois | x | x | x | x | x | x |
| [Müller et al., 2025](fichas-de-leitura/Muller-2025-data-quality-rag.md) | levantamento | com LLM | x | x | x | x | x | x |
| [Sharma et al., 2025](fichas-de-leitura/Sharma-2024-og-rag.md) | método ou sistema | com LLM | x | x | x | x | x | x |
| [Zha et al., 2025](fichas-de-leitura/Zha-2025-ia-centrada-dados.md) | levantamento | compara os dois | x | x | x | x | x | x |
| [Zhang et al., 2025](fichas-de-leitura/Zhang-2025-cocoon-limpeza-llm.md) | método ou sistema | compara os dois | x | x | x | x | x | x |
| [Alharbi et al., 2026](fichas-de-leitura/Alharbi-2025-competency-question-elicitation.md) | avaliação empírica | compara os dois | x | x | x | x | x | x |
| [Asai et al., 2026](fichas-de-leitura/Asai-2026-openscholar.md) | método ou sistema | com LLM | x | x | x | x | x | x |
| [Babaei Giglou et al., 2026](fichas-de-leitura/BabaeiGiglou-2026-ontolearner.md) | método ou sistema | compara os dois | x | x | x | x | x | x |
| [Barbaste et al., 2026](fichas-de-leitura/Barbaste-2026-harness.md) | levantamento | com LLM | x | x | x | x | x | x |
| [Glock et al., 2026](fichas-de-leitura/Glock-2026-ledqer-regras-llm.md) | método ou sistema | com LLM | x | x | x | x | x | x |
| [Lämmel, 2026](fichas-de-leitura/Lammel-2026-coater.md) | método ou sistema | com LLM | x | x | x | x | x | x |
| [Li et al., 2026](fichas-de-leitura/Li-2026-skillsbench.md) | avaliação empírica | com LLM | x | x | x | x | x | x |
| [Liu et al., 2026](fichas-de-leitura/Liu-2026-seguranca-skills.md) | avaliação empírica | compara os dois | x | x | x | x | x | x |
| [Liu et al., 2026](fichas-de-leitura/Liu-2026-skills-na-pratica.md) | avaliação empírica | com LLM | x | x |  | x | x | x |
| [Medeiros, 2026](fichas-de-leitura/Medeiros-2026-tese-construcao-exploracao-conhecimento.md) | tese ou relatório | com LLM | x | x | x | x | x | x |
| [Pillai, 2026](fichas-de-leitura/Pillai-2026-ground.md) | método ou sistema | com LLM | x | x | x | x | x | x |
| [RAISE 2: construir e avaliar, 2026](fichas-de-leitura/Thomas-2025-raise-construir-avaliar.md) | guia ou norma | compara os dois | x | x | x | x | x | x |
| [RAISE 3: escolher e usar, 2026](fichas-de-leitura/Thomas-2025-raise-escolher-usar.md) | guia ou norma | compara os dois | x | x | x | x | x | x |
| [RAISE 1: recomendações, 2026](fichas-de-leitura/Thomas-2025-raise-recomendacoes.md) | guia ou norma | não se aplica | x | x | x | x | x | x |

## Veja também

- [Pesquisa](README.md)
- [Fichas de leitura](fichas-de-leitura/README.md)
- [Pré-prompt de extração](recursos-de-ia/prompt-de-extracao.md)
