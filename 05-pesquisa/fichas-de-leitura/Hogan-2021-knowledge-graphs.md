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
> **Palavras-chave** declaradas pelo artigo: arXiv cs.AI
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

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
