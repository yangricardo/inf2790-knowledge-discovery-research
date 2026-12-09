---
titulo: "Ficha de leitura: Hogan et al. (2021), Knowledge Graphs"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-08
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Hogan et al. (2021), Knowledge Graphs"
description: "Tutorial-levantamento de 135 páginas (cópia local: arXiv v6) que apresenta grafos de conhecimento e dedica quatro seções seguidas a criação e enriquecimento, avaliação de qualidade, refinamento e…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2003.02320"
  - resource: "https://doi.org/10.1145/3447772"
  - resource: ../referencias-md/Hogan-2021-knowledge-graphs.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Hogan et al. (2021), Knowledge Graphs

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2003.02320](https://arxiv.org/pdf/2003.02320) · **DOI:** [https://doi.org/10.1145/3447772](https://doi.org/10.1145/3447772) · **Página do artigo:** [https://arxiv.org/abs/2003.02320](https://arxiv.org/abs/2003.02320)
>
> **Texto extraído:** [`referencias-md/Hogan-2021-knowledge-graphs.md`](../referencias-md/Hogan-2021-knowledge-graphs.md) (marker-fast; 135 páginas, 49 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Hogan-2021-knowledge-graphs.pdf`, SHA-256 `348d06999cd5…`
>
> **Palavras-chave** declaradas pelo artigo: knowledge graph; arXiv cs.AI · inferidas da leitura: data graphs; graph neural networks; graph analytics; symbolic learning; description logics; graph query languages; centrality
<!-- estudo:fim -->

Tutorial-levantamento de 135 páginas (cópia local: arXiv v6) que apresenta grafos de conhecimento e dedica quatro seções seguidas a criação e enriquecimento, avaliação de qualidade, refinamento e publicação; está na pesquisa como descrição, anterior aos grandes modelos de linguagem (LLMs, do inglês *large language models*), de como se criavam, avaliavam, refinavam e publicavam grafos de conhecimento, e **não** como comparação de sistemas nem como evidência de efeito.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | Aidan Hogan, Eva Blomqvist, Michael Cochez, Claudia d'Amato, Gerard de Melo, Claudio Gutierrez, José Emilio Labra Gayo, Sabrina Kirrane, Sebastian Neumaier, Axel Polleres, Roberto Navigli, Axel-Cyrille Ngonga Ngomo, Sabbir M. Rashid, Anisa Rula, Lukas Schmelzeisen, Juan Sequeda, Steffen Staab e Antoine Zimmermann (18 autores). *Knowledge Graphs*. *ACM Computing Surveys* 54(4), artigo 71, 2021 | `[V]` PDF p. 1; Crossref |
| Link (DOI, arXiv ou página oficial) | [DOI 10.1145/3447772](https://doi.org/10.1145/3447772); [arXiv 2003.02320](https://arxiv.org/abs/2003.02320) | `[V]` Crossref (18 autores, publicado em 02/07/2021) |
| PDF local | `../referencias-pdf/Hogan-2021-knowledge-graphs.pdf` (sha256 no INDEX); é o **arXiv v6**, de 11/09/2021, 135 páginas | `[V]` PDF p. 1 |
| Estado da evidência | periódico com revisão por pares; a cópia local é o preprint v6, cujo texto pode diferir da versão da ACM `[NV]`; as páginas citadas são as do PDF | `[V]` |

## 2. O que foi avaliado

**Nada foi avaliado empiricamente.** É um tutorial para quem é novo no tema (PDF p. 2), com um exemplo corrente hipotético, um grafo de turismo no Chile (PDF p. 3). Não há experimento, métrica de desempenho nem comparação de sistemas; as seções 10 (grafos abertos e corporativos) e 11 (síntese e direções) são descritivas.

**Como o texto organiza o tratamento de um grafo.** O resumo e a introdução listam os métodos de **criação, enriquecimento, avaliação de qualidade, refinamento e publicação** (PDF pp. 1-3), e a estrutura do artigo reserva uma seção a cada um (PDF p. 4): criação e enriquecimento (seção 6, pp. 50-58), qualidade (seção 7, pp. 58-61), refinamento (seção 8, pp. 61-65) e publicação (seção 9, pp. 65-73) `[V]`. O texto diz que métodos eficazes de extração, enriquecimento, avaliação de qualidade e refinamento são necessários para que o grafo cresça e melhore com o tempo (PDF pp. 2-3). **A expressão "ciclo de vida do grafo" não é usada para esse conjunto**: o único uso de *life-cycle* no texto é o do método DILIGENT, para o ciclo de vida de **ontologias** (PDF p. 57). Chamar a sequência de ciclo de vida é leitura nossa `[I]`.

O que cada seção diz de relevante para o ciclo:

- **Criação e enriquecimento (PDF pp. 50-58).** O método depende dos atores, do domínio, das aplicações e das fontes; em geral convém começar de um núcleo inicial enriquecido de forma incremental (ágil ou *pay-as-you-go*) (p. 50). Pessoas contribuem, mas há erro, desacordo, viés e vandalismo; humanos também verificam, curam adições, definem mapeamentos e esquemas (p. 50). Fontes estruturadas (tabelas) são **mapeadas**, não extraídas: mapeamento direto automático ou personalizado (R2RML), e duas formas de uso, **ETL** (materializar o grafo; atualizações nas tabelas precisam ser propagadas explicitamente) ou **reescrita de consultas** (virtualizar; mantém uma só cópia dos dados), esta base do acesso a dados guiado por ontologia (pp. 54-56) `[V]`.
- **Ontologias: engenharia (PDF p. 57).** Engenharia de ontologias são metodologias com processos para construir e manter ontologias com menos esforço. As **metodologias iniciais** (referências METHONTOLOGY, Grüninger e Fox, Noy e McGuinness) eram do tipo **cascata**: requisitos e conceitualização fixados antes de implementar. Para ontologias grandes ou em evolução surgiram métodos **iterativos e ágeis**: o DILIGENT (gestão do ciclo de vida da ontologia e da evolução do conhecimento, separando mudanças locais das globais, com um processo de **revisão que autoriza a propagação** de mudanças locais ao núcleo; analogia com a manutenção do SNOMED CT), o eXtreme Design, o MOM e o SAMOD. Esses métodos têm dois elementos: **requisitos** e **padrões de projeto de ontologia** `[V]`.
- **Requisitos e teste por CQs (PDF p. 57).** Requisitos se expressam por CQs (Grüninger e Fox, 1995), complementadas por restrições e requisitos de raciocínio. **Testar** é formalizar as CQs como consultas sobre um conjunto de dados de teste e conferir se os resultados esperados são implicados; o exemplo é a CQ sobre os eventos que acontecem em Santiago: o resultado esperado não é implicado pelos dados e axiomas, o que levaria a acrescentar um axioma de transitividade da propriedade de localização `[V]`.
- **Qualidade (PDF pp. 58-61).** Qualidade é **adequação ao propósito**; avaliá-la diz para que fins o grafo pode ser usado com confiança (p. 58). Dimensões em quatro grupos (ver seção 3). A exatidão semântica é difícil de avaliar: verificação manual, confronto com várias fontes, ou validação dos processos de geração com especialistas e padrões-ouro (p. 59); completude exige conhecer um grafo ideal hipotético, comparado a padrões-ouro (p. 59) `[V]`.
- **Refinamento (PDF pp. 61-65).** Completar e corrigir o grafo local; diferentemente de criar e enriquecer, não ingere conteúdo de fontes externas (que podem servir só para verificar) (p. 61) `[V]`.
- **Publicação (PDF pp. 65-73).** Boas práticas (princípios FAIR e Linked Data, com a lista dos itens FAIR e o aviso de que os princípios precedem a implementação, pp. 65-67), protocolos de acesso (pp. 68-70) e controle de uso (licença, criptografia; pp. 70-73) `[V]`.
- **Esquema e proveniência (PDF pp. 14-15, 21).** Esquemas de validação por SHACL e ShEx (pp. 14-15); proveniência com o modelo PROV, em que entidades derivam de outras, são geradas ou usadas por atividades e atribuídas a agentes (p. 21) `[V]`.

## 3. Os números e o que cada um mede

O artigo não tem resultados; os números são **definições de métricas** e **contagens estruturais**.

| Número ou métrica | O que mede (definição) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 4 grupos, 10 dimensões de qualidade | exatidão (sintática, semântica, atualidade), cobertura (completude, representatividade), coerência (consistência, validade) e concisão (concisão, concisão representacional, compreensibilidade); há outras, dependentes de domínio | grafos | PDF pp. 58-61 (contagem de dimensões `[I]`) |
| Exatidão sintática | razão entre valores incorretos de uma propriedade e o total de valores dessa propriedade | verificável com ferramentas de validação | PDF p. 59 |
| Atualidade | frequência de atualização do grafo em relação às fontes | temporal | PDF p. 59 |
| Completude | quatro aspectos: de esquema, de propriedade (razão de valores faltantes), de população e de ligação | exige padrão-ouro | PDF p. 59 |
| Consistência | ausência de contradições lógicas; medida: número de inconsistências, por característica semântica | lógica de descrição | PDF p. 60 |
| **Validade** | ausência de **violações de restrições** (por exemplo formas de SHACL); medida: número de violações por restrição | restrições de esquema | PDF p. 60 |
| Compreensibilidade | rótulos e descrições legíveis; medida: razão de nós com rótulo e descrição, unicidade, idiomas | humana | PDF p. 61 |
| 4 princípios FAIR e 15 itens; 4 princípios de Linked Data | F, A, I, R com itens F1-F4, A1-A2 (com A1.1 e A1.2), I1-I3 e R1 (com R1.1 a R1.3); Linked Data: IRIs, HTTP, conteúdo útil, links | publicação | PDF pp. 65-67 (contagem de itens `[I]`) |

## 4. O que é comparado

- **Mapeamento de tabelas:** direto (automático, reversível) × personalizado (R2RML); **ETL** × **reescrita de consultas** (PDF pp. 55-56).
- **Metodologias de ontologia:** cascata (métodos iniciais) × iterativas e ágeis (PDF p. 57).
- **Exatidão semântica:** verificação manual × confronto entre fontes × validação por precisão do processo gerador (PDF p. 59).
- **Criação e enriquecimento × refinamento:** o primeiro ingere de fontes externas; o segundo melhora o grafo local (PDF p. 61).
- **Princípios FAIR × Linked Data:** os primeiros precedem a implementação; os segundos são uma base técnica possível (PDF p. 66).

Nenhuma dessas comparações é empírica.

## 5. Limites declarados pelos autores

- É um **tutorial** para iniciantes, sem pretensão de profundidade técnica; para cada tema indica levantamentos específicos (PDF pp. 2-3) `[V]`.
- A definição de grafo de conhecimento é contestada e o texto adota uma definição inclusiva (PDF p. 2) `[V]`.
- Avaliar exatidão semântica é difícil; completude depende de um grafo ideal desconhecido; outras dimensões de qualidade dependem do domínio, da aplicação e do modelo (PDF pp. 59, 61) `[V]`.
- Refinamento tem concentrado a atenção em completar e corrigir; outras tarefas, como concisão, são só imaginadas (PDF p. 64) `[V]`.

## 6. O que o projeto usa

- **No artigo v2, três usos.** A [fundamentação](../publicacoes/latex/artigo-outlook-v2/sections/fundamentacao.tex) cita a obra como literatura própria dos grafos de conhecimento; a tabela de afirmações registra métodos de criação, qualidade, refinamento e publicação (pp. 1-4); a tabela do grafo conceitual justifica a ligação entre ontologia e grafo de conhecimento pela p. 57. `[V]`
- **Retrato anterior aos LLMs, para tarefas e automação.** A extração a partir de texto aparece como pré-processamento, reconhecimento de entidades nomeadas, ligação de entidades e extração de relações (pp. 51-52). `[V]` É uma lista de tarefas contra a qual comparar o que trabalhos posteriores passam a um LLM. `[I]`
- **Papel das pessoas.** Pessoas contribuem diretamente, com custo alto e problemas como erro, desacordo, viés e vandalismo; também verificam e curam adições extraídas por outros meios e definem mapeamentos e esquemas (p. 50). `[V]` Há ainda um processo de revisão que autoriza levar mudanças locais ao núcleo de uma ontologia (p. 57). `[V]`
- **Qualidade e proveniência.** Qualidade é adequação ao propósito (p. 58); um grafo exato hoje pode desatualizar-se sem procedimentos que o mantenham em dia (p. 59); a proveniência pode ser descrita com o modelo PROV (p. 21). `[V]`
- **No vocabulário.** *Knowledge graph* é um dos termos da categoria de artefatos e bases de conhecimento ([metodologia](../publicacoes/latex/artigo-outlook-v2/sections/metodologia.tex)). `[V]`

## 7. O que não podemos afirmar

- Que grafos de conhecimento são melhores que outra representação ou que melhoram o apoio à decisão. As vantagens sobre o modelo relacional são argumento dos autores (p. 1), sem medida. `[D]`
- Que o texto trata da construção de grafos com LLMs. O texto extraído não traz *large language model*, GPT nem *transformer*; modelos de linguagem aparecem como técnica de representação vetorial, com word2vec e GloVe (p. 42). `[V]`
- Que os métodos descritos são exclusivos dos grafos. Parte das dimensões de qualidade é geral e vem de bancos de dados (p. 58), e os autores veem o tema como encontro de várias áreas (pp. 77-78). `[V]`
- Que é uma revisão sistemática. Os autores o chamam de tutorial (p. 2), e a leitura não achou protocolo de busca nem critério de inclusão. `[V]`
- Que o texto descreve o ciclo de curadoria que o grupo estuda, ou um "ciclo de vida do grafo": a expressão de ciclo de vida só aparece para ontologias (p. 57). `[V]`
- Que texto e paginação são os do artigo da *ACM Computing Surveys*, que o artigo v2 cita. O arquivo lido é o arXiv v6, e a versão do periódico não foi lida. `[NV]`

## 8. Cálculos e leituras nossas (`[I]`)

- O corpo do texto termina na p. 78 e as referências começam na p. 79: das 135 páginas do arquivo, 78 (58%) são o corpo; o resto são referências e apêndices. `[I]`

Leitura nossa de onde o tutorial toca cada etapa do ciclo do grupo ([metodologia](../publicacoes/latex/artigo-outlook-v2/sections/metodologia.tex)) `[I]`:

| Etapa do ciclo do grupo | Onde o tutorial trata do assunto |
|---|---|
| 0, requisitos e governança | requisitos por questões de competência (p. 57); licença e controle de uso (pp. 70-73) |
| 1, ingestão incremental | núcleo inicial enriquecido aos poucos (p. 50) |
| 2, extração e enriquecimento | criação e enriquecimento (pp. 50-58) |
| 3, deduplicação e qualidade | dimensões de qualidade (pp. 58-61); ligações de identidade (pp. 61-62) |
| 4, harmonização semântica | identidade (pp. 17-19); mapeamento de fontes (pp. 54-56) |
| 5, organização do conhecimento | modelos de grafo, esquema e raciocínio (seções 2 a 4) |
| 6, validação e proveniência | formas de validação (pp. 14-15); modelo PROV (p. 21) |
| 7, consumo e retorno | publicação e acesso (pp. 65-73); comentários de usuários como fonte (p. 50) |

- Pela tabela, o tutorial toca as oito etapas, mas como técnicas apresentadas lado a lado, não como um processo com decisões e responsáveis. `[I]`

## 9. Referências cruzadas

- [Wilkinson et al. (2016), princípios FAIR](Wilkinson-2016-fair.md): o tutorial os apresenta na seção de publicação, ao lado dos princípios de Linked Data (pp. 65-67). `[V]`
- [Noy e McGuinness (2001), Ontology Development 101](Noy-2001-ontology-development-101.md): citado entre as metodologias iniciais de engenharia de ontologias (p. 57). `[V]`
- [Falbo (2014), SABiO](Falbo-2014-sabio.md): outro método de engenharia de ontologias; a ligação é só de tema. `[I]`
- [Ehrlinger e Wöß (2022), ferramentas de qualidade de dados](Ehrlinger-2022-data-quality-tools.md): complemento possível, do lado das ferramentas, às dimensões de qualidade do tutorial. `[I]`
- [Gebru et al. (2021), Datasheets for Datasets](Gebru-2021-datasheets.md): documentam o conjunto de dados por perguntas, enquanto o tutorial descreve proveniência no próprio grafo. `[I]`

## 10. Para o autor reler

1. **Versão.** O arquivo é o arXiv:2003.02320v6, de 11/09/2021, e o `refs.bib` do artigo v2 cita a *ACM Computing Surveys*. `[V]` Pelo que o assistente lembra, a versão do periódico é bem mais curta; se for, o trecho de uma página como a 57 pode não estar nela. `[NV]`
2. **Como citar páginas.** Escrever "arXiv v6, p. N" (o número impresso coincide com a página do PDF nas páginas conferidas) ou criar no `refs.bib` uma entrada própria para a pré-publicação e usá-la onde houver página. `[I]`
3. Na fundamentação e na tabela de afirmações, "métodos próprios" é mais forte que o texto, e a lista do resumo inclui também o enriquecimento (p. 1). `[I]`
4. A contagem de dez dimensões de qualidade na seção 3 é nossa; conferir antes de citar. `[I]`
5. Para a ligação entre ontologia e grafo, a p. 2 também serve: afirmações quantificadas pedem um formalismo mais expressivo, como ontologias ou regras. `[V]`

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: levantamento. Abordagem: sem LLM.

O estudo é um tutorial que apresenta grafos de conhecimento: modelos de dados e consultas, esquema, identidade e contexto, conhecimento dedutivo (ontologias e regras) e indutivo (análise de grafos, embeddings e redes neurais). O material é a literatura da área e um exemplo hipotético de turismo no Chile, sem dados experimentais.

### Conclusões do estudo

- Em resumo, construir e usar um grafo de conhecimento abre um leque de técnicas para integrar e extrair valor de fontes de dados diversas. (p. 2: «In summary, the decision to build and use a knowledge graph opens up a range of techniques that can be brought to bear for integrating and extracting value from diverse sources of data.»)
- Para grafos com dados diversos e incompletos em grande escala, o mundo aberto (OWA) é a semântica padrão mais adequada. (p. 14: «When graphs are used to represent diverse, incomplete data at large-scale, the OWA is the most appropriate choice for a default semantics.»)
- A escolha do modelo de grafo costuma importar menos que fatores práticos, como as implementações disponíveis. (p. 7: «Often the choice of model will be secondary to other practical factors, such as the implementations available for different models, etc.»)
- Conhecimento dedutivo (regras) e indutivo (embeddings) podem se complementar, segundo o texto. (p. 43: «These works are interesting examples of how deductive and inductive forms of knowledge – in this case rules and embeddings – can interplay and complement each other»)
- O texto sugere explorar análises semanticamente invariantes, que deem o mesmo resultado em grafos equivalentes. (p. 38: «it may be of interest to explore semantically-invariant analytics that yield the same results over semantically-equivalent graphs»)
- Construir o grafo a partir de um núcleo inicial, enriquecido aos poucos a partir de outras fontes. (p. 50: «Generally speaking, however, the flexibility of knowledge graphs lends itself to starting with an initial core that can be incrementally enriched»)
- Pesquisa futura em grafos de conhecimento pode trazer avanços amplos para a sociedade, dado o crescimento de grafos abertos de qualidade crescente e da adoção empresarial. (p. 78: «Given the availability of open knowledge graphs whose quality continue to improve, as well as the growing adoption of enterprise knowledge graphs in various industries, future research on knowledge graphs has the …»)
- Recomenda-se que a pesquisa em grafos de conhecimento reúna técnicas de áreas diferentes para extrair conhecimento de fontes diversas e em grande escala. (p. 77: «Research on knowledge graphs can become a confluence of techniques arising from different areas with the common objective of maximising the knowledge»)
- A PCA pode ser adotada como heurística para aumentar o número de arestas negativas e pontuar hipóteses de forma mais sensata. (p. 135: «Hence the PCA can be adopted as a heuristic to increase the number of negative edges and apply more sensible scoring of hypotheses.»)
- Hipóteses que não deduzem algumas arestas positivas, ou que deduzem algumas negativas, ainda podem ser úteis. (p. 134: «Furthermore, hypotheses not entailing a few positive edges, or entailing a few negative edges, may still be useful.»)
- Modelos como ComplEx, SimplE e TuckER são provadamente totalmente expressivos, dada dimensionalidade suficiente. (p. 128: «On the other hand, models such as ComplEx \[526\], SimplE \[283\], and TuckER \[30\] have been proven to be fully expressive given sufficient dimensionality»)

### Subpergunta 1: tarefas e automação

- Instruídas com regras formais, as máquinas fazem deduções, muitas vezes, com precisão e escala acima da humana. (p. 24: «Once instructed in this manner, machines can (often) apply deductions with a precision, efficiency, and scale beyond human performance.»)
- Um grafo costuma ter estruturas latentes que podem ser extraídas automaticamente como esquema emergente. (p. 16: «However, a data graph will often exhibit latent structures that can be automatically extracted as an emergent schema»)
- Na análise de grafos, algoritmos conhecidos detectam comunidades ou agrupamentos e acham nós e arestas centrais. (p. 33: «there is a rich body of work on graph analytics, which uses well-known functions/algorithms to detect communities or clusters, find central nodes and edges, etc., in a graph»)
- Extrair informação de textos com precisão e cobertura é um desafio não trivial para criar ou enriquecer o grafo. (p. 51: «extracting such information with high precision and recall for the purposes of creating or enriching a knowledge graph is a non-trivial challenge»)
- Aprendizado de ontologias extrai, de forma semiautomática, informação de textos úteis à engenharia de ontologias. (p. 58: «Ontology learning, in contrast, can be used to (semi-)automatically extract information from text that is useful for the ontology engineering process»)
- Segundo o texto, outros trabalhos usam pessoas para verificar e curar adições extraídas por outros meios. (p. 50: «Humans are sometimes rather employed to verify and curate additions to a knowledge graph extracted by other means»)
- Um mapeamento direto pode ser aplicado automaticamente a tabelas e preserva a informação da fonte. (p. 55: «Although a direct mapping can be applied automatically on tabular sources of data and preserve the information of the original source»)
- Segundo o texto, outro trabalho (Noy et al.) relata que os dados de grafos empresariais costumam vir de muitas fontes, externas e internas, muitas vezes com texto. (p. 76: «(1) data are typically integrated into the knowledge graph from a variety of both external and internal sources (often involving text)»)
- Segundo o texto, outro trabalho (YAGO) aplica a canonicalização, que mapeia cada aresta e cada nó a um identificador único e remove duplicatas. (p. 74: «Refinement mechanisms employed within YAGO include canonicalisation, where each edge and node is mapped to a unique identifier and duplicate elements are removed»)
- Segundo o texto, outro trabalho (NELL) extrai desde 2010 um grafo de 120 milhões de arestas do texto de páginas web, por métodos de OIE. (p. 75: «The Never Ending Language Learning (NELL) project \[357\] has, since 2010, extracted a graph of 120 million edges from the text of web pages using OIE methods»)
- Grafos de conhecimento são geralmente incompletos, e uma das principais aplicações da mineração de hipóteses é melhorar sua completude. (p. 135: «Knowledge graphs are generally incomplete – in fact, one of the main applications of hypothesis mining is to try to improve the completeness of the knowledge graph»)
- Segundo o texto, outros sistemas (AMIE, RuLES, CARL e DL-Learner) geram candidatos de regras por refinamento ou operadores genéticos e os pontuam contra limiares. (p. 135: «Systems such as AMIE \[170\], RuLES \[241\], CARL \[406\], DL-Learner \[73\], etc., propose discrete mining that recursively generates candidate formulae through refinement/genetic operators that are then scored and checked for …»)

### Subpergunta 2: arquiteturas

- A materialização aplica as regras ao grafo de forma recursiva, acrescentando as conclusões até não haver mais nada a acrescentar. (p. 30: «Materialisation refers to the idea of applying rules recursively to a graph, adding the conclusions generated back to the graph until a fixpoint is reached and nothing more can be added.»)
- Outra estratégia usa regras para reescrever a consulta e estendê-la automaticamente, de modo a achar respostas implicadas pelas regras. (p. 31: «Another strategy is to use rules for query rewriting, which given a query, will automatically extend the query in order to find solutions entailed by a set of rules»)
- Nas lógicas de descrição (DLs) expressivas, uma estratégia comum é reduzir a implicação à satisfatibilidade, que checa se a ontologia é consistente. (p. 32: «Expressive DLs support complex entailments involving existentials, universals, counting, etc. A common strategy for deciding such entailments is to reduce entailment to satisfiability, which decides if an ontology is …»)
- Embeddings não dão resposta para nós ou arestas não vistos antes, o problema de fora do vocabulário. (p. 46: «Such approaches also suffer from the out-of-vocabulary problem, where they are unable to provide results for edges involving previously unseen nodes or edges»)
- Regras e axiomas simbólicos dão aos especialistas a chance de verificar os modelos aprendidos. (p. 46: «This further offers domain experts the opportunity to verify the models»)
- Com grafo incompleto, não é imediatamente claro como definir arestas negativas para aprender regras. (p. 47: «When dealing with an incomplete knowledge graph, it is not immediately clear how to define negative edges»)
- Segundo o texto, a mineração diferenciável de regras fica limitada, por enquanto, a regras em forma de caminho. (p. 49: «These differentiable rule mining techniques are, however, currently limited to learning path-like rules»)
- Segundo o texto, outro trabalho (Noy et al.) relata que, em grafos empresariais, representações ontológicas e de aprendizado de máquina costumam ser combinadas. (p. 76: «(5) a mix of ontological and machine learning representations are often combined or used in different situations in order to draw conclusions from the enterprise knowledge graph»)
- Linguagens como SPIN representam regras como grafos, o que permite embuti-las no próprio grafo de dados. (p. 122: «Languages such as SPIN represent rules as graphs, allowing the rules of a knowledge graph to be embedded in the data graph»)
- Usar sem restrição todos os axiomas de DL combinados torna indecidível o problema de decidir a consequência lógica (entailment) da base. (p. 123: «Unfortunately, the problem of deciding entailment for knowledge bases expressed in the DL composed of the unrestricted use of all of the axioms of Table 7 combined is undecidable»)
- Segundo o texto, outros sistemas (NeuralLP e DRUM) aprendem regras de caminho e seus escores de forma contínua, por gradiente. (p. 135: «On the other hand, systems such as NeuralLP \[569\] and DRUM \[455\] apply differentiable mining that allows for learning (path-like) rules and their scores in a more continuous fashion (e.g., using gradient descent)»)
- Segundo o texto, os modelos de embedding variam de simples, como TransE e DistMult, a mais complexos, como SME Bilinear e ConvE. (p. 128: «The embeddings listed in Table 8 vary in complexity, ranging from simple models such as TransE \[63\] and DistMult \[568\], to more complex ones, such as SME Bilinear \[192\] and ConvE \[127\].»)
- Uma vantagem dos frameworks de grafos (GPFs) é que cada passo de cálculo usa só informação local da vizinhança do nó. (p. 127: «Part of the benefit of GPFs is that only local information in the neighbourhood of the node is required for each computation step.»)

### Subpergunta 3: papel das pessoas

- Esquemas semânticos e de validação exigem que um especialista do domínio especifique explicitamente definições e restrições. (p. 16: «Both semantic and validating schemata require a domain expert to explicitly specify definitions and constraints.»)
- A utilidade de uma ontologia depende do acordo sobre o que ela define, do seu nível de detalhe e de quão ampla e consistentemente ela é adotada. (p. 25: «Like all conventions, the usefulness of an ontology depends on the level of agreement on what that ontology defines, how detailed it is, and how broadly and consistently it is adopted.»)
- Segundo o texto, outros trabalhos apontam custo alto da participação humana, e alguns grafos importantes se basearam principalmente em editores humanos. (p. 50: «Though human involvement incurs high costs \[401\], some prominent knowledge graphs have been primarily based on direct contributions from human editors»)
- Segundo o texto, a criação colaborativa tem problemas-chave que dependem de como as contribuições são pedidas. (p. 50: «Depending on how the contributions are solicited, however, the approach has a number of key drawbacks»)
- Diferente de DBpedia e YAGO, o Freebase recebia contribuições diretamente de editores humanos. (p. 74: «Unlike DBpedia and YAGO – which are mostly extracted from Wikipedia/WordNet – Freebase solicited contributions directly from human editors»)
- Na Wikidata, a edição colaborativa vale também para o esquema: usuários podem acrescentar ou alterar axiomas semânticos leves. (p. 75: «Collaborative editing is not only permitted on the data level, but also on the schema level, allowing users to add or modify lightweight semantic axioms»)

### Subpergunta 4: qualidade e proveniência

- Em dados da Web, rastrear a origem dos dados torna-se fundamental. (p. 8: «When dealing with Web data, tracking the source of data becomes of key importance»)
- Identificadores globais e únicos evitam colisões de nomes quando o grafo é estendido com dados externos. (p. 17: «To help avoid such ambiguity, first we may use globally-unique identifiers to avoid naming clashes when the knowledge graph is extended with external data»)
- Tornar o contexto explícito permite interpretar os dados sob outras perspectivas, por exemplo excluindo páginas depois apontadas com dados falsos. (p. 21: «making context explicit can allow for interpreting the data from different perspectives, such as to understand what held true in 2016, what holds true excluding webpages later found to have spurious data, etc.»)
- Os dados extraídos para o grafo inicial costumam ser incompletos e podem conter duplicatas, contradições ou erros. (p. 58: «data extracted for the initial knowledge graph will usually be incomplete, and will contain duplicate, contradictory or even incorrect»)
- Segundo o texto, avaliar imprecisão semântica é difícil; as opções são verificação manual ou checagem contra outras fontes. (p. 59: «Assessing the level of semantic inaccuracies is challenging. While one option is to apply manual verification, an automatic option may be to check the stated relation against several sources»)
- Segundo o texto, vieses podem surgir nos dados, no esquema ou no raciocínio. (p. 59: «Biases may occur in the data, in the schema, or during reasoning \[270\]»)
- Um grafo pode estar correto hoje e ficar desatualizado se não houver procedimentos de atualização. (p. 59: «a knowledge graph may be semantically accurate now, but may quickly become inaccurate (outdated) if no procedures are in place to keep it up-to-date»)
- Segundo o texto, a Wikidata é considerada fonte secundária: suas afirmações devem citar fontes primárias, mas podem entrar sem referência. (p. 75: «Like Wikipedia, Wikidata is also considered a secondary source containing claims that should reference primary sources, though claims can also be initially added without reference»)
- A Wikidata admite pontos de vista diferentes, inclusive afirmações potencialmente contraditórias, desde que referenciadas. (p. 75: «Wikidata further allows for different viewpoints in terms of potentially contradictory (referenced) claims»)
- Uma primeira abordagem de anonimização suprime e generaliza conhecimento do grafo para que indivíduos não sejam identificados. (p. 72: «A first approach to anonymisation is to suppress and generalise knowledge in a graph such that individuals cannot be identified»)
- Sob a suposição de mundo fechado (CWA), qualquer aresta não deduzida pelo grafo pode ser tomada como negativa. (p. 134: «Under CWA, any edge e not entailed by G can be considered a negative edge.»)
- Sob mundo aberto (OWA), poucas arestas negativas podem ser deduzidas, e hipóteses com muitas arestas sem sentido podem ter baixo suporte negativo. (p. 135: «Conversely, under OWA, potentially few (or no) negative edges might be entailed by the given ontologies/rules, and thus hypotheses may end up having low negative support despite entailing many edges that do not make …»)
- A PCA pode ser adotada como heurística para aumentar o número de arestas negativas e pontuar hipóteses de forma mais sensata. (p. 135: «Hence the PCA can be adopted as a heuristic to increase the number of negative edges and apply more sensible scoring of hypotheses.»)

### Subpergunta 5: avaliação

- Segundo o texto, entre os embeddings citados, TuckER tem atualmente os melhores resultados em benchmarks padrão. (p. 42: «Of these approaches, TuckER \[30\] currently provides state-of-the-art results on standard benchmarks»)
- Segundo o texto, uma forma comum de testar ontologias é transformar perguntas de competência em consultas sobre dados de teste. (p. 57: «A common way of testing ontologies (or knowledge graphs based on them) is then to formalise the CQs as queries over some test set of data»)
- Segundo o texto, serviços públicos de consulta SPARQL costumam apresentar indisponibilidade, timeouts e resultados parciais. (p. 69: «public services offering such a protocol (most often supporting SPARQL queries \[217\]) have been found to often exhibit downtimes, timeouts, partial results, slow performance»)

### Subpergunta 6: lacunas

- Falta uma síntese unificadora que descreva como os grafos de conhecimento são usados, que técnicas empregam e como se relacionam com a gestão de dados. (p. 2: «However, we have yet to see a general unifying summary that describes how knowledge graphs are being used, what techniques they employ, and how they relate to existing data management topics.»)
- Decidir a implicação entre grafos com todos os recursos de ontologia é indecidível: nenhum algoritmo finito responde sempre corretamente. (p. 30: «is undecidable: no (finite) algorithm for such entailment can exist that halts on all inputs with the correct true/false answer»)
- Falta estudar melhor o efeito dessas estratégias sobre os resultados das análises, que podem exigir validação empírica. (p. 37: «a priori and may require empirical validation. More study is required to more generally understand the effects of such strategies on the results of different analytical techniques.»)
- Os autores dizem que a combinação de análise de grafos com inferência (entailment) foi pouco explorada. (p. 38: «To the best of our knowledge, the combination of analytics and entailment has not been well-explored, leaving open interesting research questions»)
- Completar e corrigir grafos receberam a maior parte da atenção até agora no refinamento. (p. 64: «In general, however, the refinement tasks of knowledge graph completion and knowledge graph correction have received the majority of attention until now»)
- Além de completar e corrigir, caberiam outros refinamentos de qualidade, como para a succinctness; o texto apenas menciona essa possibilidade. (p. 64: «one could conceive of further refinement methods to address further quality issues of knowledge graphs, such as succinctness»)
- Na ligação de nós que se referem à mesma entidade, a eficiência é um desafio central. (p. 62: «A major challenge in this setting is efficiency, where a pairwise matching would require»)
- O texto aponta como desafios gerais em aberto a escalabilidade, sobretudo para raciocínio dedutivo e indutivo. (p. 78: «Aside from specific topics, more general challenges for knowledge graphs include scalability, particularly for deductive and inductive reasoning»)
- Os desafios dificilmente serão completamente resolvidos, mesmo com técnicas sendo propostas continuamente. (p. 78: «Though techniques are continuously being proposed to address precisely these challenges, they are unlikely to ever be completely»)
- O caso tratado é idealizado: muitas vezes não há arestas positivas separadas do conhecimento de fundo. (p. 134: «This task represents a somewhat idealised case. Often there is no set of positive edges distinct from the background knowledge itself.»)
- Na prática, as dimensões necessárias para expressividade total costumam ser impraticáveis ou indesejáveis. (p. 128: «though of course in practice the dimensions needed to reach full expressivity are often impractical/undesirable.»)
- GNNs e GPFs que usam só a vizinhança de cada nó têm expressividade limitada para distinguir nós e grafos. (p. 133: «More generally, GNNs (and indeed GPFs) relying solely on the neighbourhood of each node have limited expressivity in terms of their ability to distinguish nodes and graphs»)

### Limites

- A materialização pode ficar grande demais para ser gerida, mesmo com otimizações, a depender das regras e dos dados. (p. 30: «Although the efficiency and scalability of materialisation can be enhanced through optimisations like Rete networks \[164\], or using distributed frameworks like MapReduce \[531\], depending on the rules and the data, the …»)
- Nós existenciais são práticos, mas complicam operações sobre grafos, como comparar a estrutura de dois grafos. (p. 20: «Though existential nodes can be convenient, their presence can complicate operations on graphs, such as deciding if two data graphs have the same structure modulo existential nodes»)
- As previsões indutivas não valem com certeza: o próprio texto dá o contraexemplo de Vaduz, sem aeroporto internacional. (p. 33: «however, the predictions drawn from this pattern do not hold for certain, where (e.g.) Vaduz, the capital city of Liechtenstein, has no (international) airport serving it.»)
- Segundo o texto, os dumps servem só a casos específicos, sobretudo a quem quer manter uma cópia local completa. (p. 68: «Still, however, dumps are only suited to certain use-cases, in particular for agents that wish to maintain a»)
- O próprio texto diz que o modelo TransE pode ser simplista demais. (p. 39: «Aside from this toy example, TransE can be too simplistic»)
- A maioria das abordagens de reescrita de consultas só suporta entailments não recursivos. (p. 56: «Although most QR approaches only support non-recursive entailments expressible as a single (non-recursive) query»)
- Consultas de padrões de aresta podem levar ao cliente resultados intermediários irrelevantes. (p. 69: «the server may often need to transfer irrelevant intermediate results to the client»)
- Criptografar arestas individualmente exige tentar decifrar todas as arestas para achar todas as soluções de uma consulta. (p. 71: «A key limitation of this approach, however, is that it requires attempting to decrypt all edges to find all possible solutions»)
- Essas abordagens de anonimização protegem apenas contra atacantes que conhecem vizinhanças limitadas. (p. 72: «Both approaches only protect against attackers with knowledge of bounded neighbourhoods»)
- Garantias mais fortes de privacidade exigem mais perda de informação, e a escolha depende muito da aplicação. (p. 73: «These approaches require information loss for stronger guarantees of privacy; which to choose is thus heavily application dependent»)
- Só um subconjunto dos grafos pode ser traduzido em ontologias DL bem formadas. (p. 124: «Hence only a subset of graphs can be translated into well-formed DL ontologies»)
- Na prática, a dimensão necessária para expressividade total costuma ser impraticável ou indesejável. (p. 128: «though of course in practice the dimensions needed to reach full expressivity are often impractical/undesirable.»)
- O caso de indução de hipóteses descrito é idealizado, e muitas vezes não há arestas positivas separadas do conhecimento de fundo. (p. 134: «This task represents a somewhat idealised case. Often there is no set of positive edges distinct from the background knowledge itself.»)
- Redes neurais de grafos que usam só a vizinhança de cada nó têm expressividade limitada. (p. 133: «More generally, GNNs (and indeed GPFs) relying solely on the neighbourhood of each node have limited expressivity in terms of their ability to distinguish nodes and graphs»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
