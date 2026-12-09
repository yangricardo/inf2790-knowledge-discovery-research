---
titulo: "Ficha de leitura: Lämmel (2026), COATER, garantia contínua de ontologias por recursos externos"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Lämmel (2026), COATER, garantia contínua de ontologias por recursos externos"
description: "Método de manutenção de uma ontologia de domínio: componentes executáveis (\"setas\", arrows) comparam um recorte da ontologia com um recurso externo e devolvem, por axioma, apoio ou desafio;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2610.24322"
  - resource: ../referencias-md/Lammel-2026-coater.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Lämmel (2026), COATER, garantia contínua de ontologias por recursos externos

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2610.24322](https://arxiv.org/pdf/2610.24322) · **Página do artigo:** [https://arxiv.org/abs/2610.24322](https://arxiv.org/abs/2610.24322)
>
> **Texto extraído:** [`referencias-md/Lammel-2026-coater.md`](../referencias-md/Lammel-2026-coater.md) (marker-fast; 8 páginas, 4 tabelas, 2 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Lammel-2026-coater.pdf`, SHA-256 `030b5c283151…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.AI · inferidas da leitura: ontology assurance; ontology engineering; software language engineering; external resources; SPARQL; TBox; ABox; Wikipedia
<!-- estudo:fim -->

Método de **manutenção** de uma ontologia de domínio: componentes executáveis ("setas", *arrows*) comparam um recorte da ontologia com um recurso externo e devolvem, por axioma, apoio ou desafio; os desafios viram tarefas de revisão para pessoas ou agentes, e a cobertura por axioma resume o resultado. Está na pesquisa porque a etapa 6 do ciclo de engenharia da ontologia ("publicar e manter, reabrir o ciclo quando a fonte muda") só tinha uma frase, e porque o artigo declara como pergunta aberta justamente a que o projeto mede: a confiabilidade das avaliações e o esforço da triagem humana.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autor, veículo e ano | Lämmel, Ralf (Universidade de Koblenz). *Continuous Ontology Assurance through External Resources: An Ontology Engineering Method with a Case Study in Software Language Engineering*. Preprint arXiv v1 (cs.AI), 16/10/2026; o registro do arXiv traz o comentário "Under review" | `[V]` PDF p. 1; API do arXiv em 2026-11-14 |
| Link | [arXiv 2610.24322](https://arxiv.org/abs/2610.24322). O texto cita um pacote de reprodução em figshare (link não aberto) e o repositório da ontologia FSL (`github.com/softlang/fsl`, pasta `ekrs`, não aberto); promete um relatório técnico estendido depois da aceitação | `[V]` p. 1-2; `[NV]` quanto aos dois repositórios |
| PDF local | `../referencias-pdf/Lammel-2026-coater.pdf` (sha256 no [INDEX](../referencias-pdf/INDEX.md)); 8 páginas. A URL do alphaxiv que o autor indicou devolveu a página HTML do site, não o PDF; o PDF veio do arXiv | `[V]` |
| Estado da evidência | Preprint v1, **um autor, sem revisão por pares concluída**, 8 páginas, **0 citações** no OpenAlex em 2026-11-14 (publicado há 29 dias). Li o texto integral. É um artigo de método com um estudo de caso ilustrativo, não um experimento | `[V]` |

## 2. O que foi avaliado

**Ficha técnica.**

| Aspecto | Conteúdo | Evidência |
|---|---|---|
| Entrada | A ontologia FSL (engenharia de linguagens de software), com TBox e ABox, e um recurso externo por seta: o índice TIOBE, artigos da Wikipédia, o SWEBOK (guia de corpo de conhecimento de engenharia de software) | `[V]` p. 2-3 |
| Saída de cada seta | **Avaliações** do tipo apoio (*support*) ou desafio (*challenge*) sobre axiomas, com, opcionalmente, proposta de revisão (por delta de estado ou por operação de transformação), confiança entre 0 e 1 e explicação; os desafios viram tarefas | `[V]` §3.2, p. 4 |
| LLM | Usado nas setas da Wikipédia, do SWEBOK e da ligação à Wikipédia. **O texto não identifica o modelo, a versão nem onde roda** (busca por nomes de modelos no texto: nenhuma ocorrência) | `[V]` leitura integral |
| O que vai ao LLM | Trechos do TBox, do ABox (CSV) e da página da fonte, ou o contexto de cada entidade extraído por SPARQL; na seta de ligação, também busca na Wikipédia | `[V]` p. 2, 5 |
| Quem avaliou | A revisão humana é descrita no plural ("we"); o artigo tem um só autor. Não há segunda pessoa, concordância nem erro medido contra um gabarito | `[V]` p. 6 |

**Base.** A ontologia FSL: 600 entidades sob a política de ligação à Wikipédia; uma taxonomia de atividades de engenharia de software com 94 arestas (Figura 4, p. 3); os dez primeiros do TIOBE (p. 2).

**As setas ilustradas.** (1) *Popularidade de linguagens*: completude contra o TIOBE; (2) *Conceituação de linguagens*: LLM compara o ABox de uma linguagem com a Wikipédia (exemplo do Java); (3) *Corpo de conhecimento*: o LLM compara as subclasses de atividades com o SWEBOK; (4) *Política de ligação à Wikipédia* (seção 4), a única com números de antes e depois.

**Garantia quantificada** (pp. 4-5). Por axioma: apenas apoio, líquido positivo, líquido negativo, apenas desafio, sem cobertura. Apoios e desafios somam como números reais com sinal (apoio de 0,75 contra desafio de 0,50 dá 0,25). O nível da ontologia é uma quíntupla ⟨soc, npc, nnc, coc, mc⟩ com a contagem de axiomas em cada situação. **O artigo define a quíntupla e não a calcula para a FSL** `[V]`.

## 3. Os números e o que cada um mede

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| 10 de 10 | Linguagens do TIOBE presentes na ontologia, depois de reconciliar três nomes (C#, C++, Visual Basic) | Comparação de nomes, sem LLM | §2.1, p. 2 |
| "Mais de dois terços" | Parcela das afirmações de subclasse da taxonomia de 94 arestas apoiadas pelo SWEBOK; **não há contagem**; as demais são desafiadas | LLM, prompt parametrizado | §2.3, p. 3 |
| 405 de 600 (67,5%) | Entidades com ligação válida à Wikipédia no início: **válida** quer dizer um só artigo da Wikipédia em inglês por recurso; não diz que o artigo é adequado | Validador da política, que o texto chama de "nosso" | §4.1, p. 5 | <!-- revisar: trecho escrito para a pesquisa sobre emendas -->
| 16 / 113 / 86 | Entidades marcadas como sem ligação por escolha, sem nenhuma ligação, com ligação inválida | idem | §4.1, p. 5 |
| 287 / 204 / 109 | Avaliações do LLM: apoio, troca (*replace*) e resolução (*resolve*, quando não há ligação); somam 600 | Seta da ligação à Wikipédia | Tabela 2, p. 6 |
| 1117 | Consultas e atualizações SPARQL sintetizadas e executadas | idem | §4.4, p. 6 |
| 600 de 600 | Entidades com ligação válida **segundo a mesma política** depois do processo; 17 por escolha, 0 sem ligação, 0 inválidas | Mesmo validador | §4.5, p. 6 | <!-- revisar: trecho escrito para a pesquisa sobre emendas -->
| 244/356 contra 165/324 | Uso de `foaf:isPrimaryTopicOf` contra `foaf:page` depois e antes | idem | p. 5-6 |

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Uma imagem lida em tamanho cheio: ilustração estilizada, sem número de medida. `[V]` é o que está impresso na imagem; `[I]` é leitura nossa. O número da figura vem da legenda do texto extraído.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Fig. 1, 7aa4d653](../referencias-md/imagens/7aa4d653d4dba8d7.png)](../referencias-md/imagens/7aa4d653d4dba8d7.png) | 1 | Fig. 1, `7aa4d653` | Ilustração em perspectiva do método: recursos externos à esquerda, ontologia de domínio à direita | `[V]` Rótulos "External Resources", "Domain Ontology", "TBox" e "ABox". Cinco ícones sem rótulo no painel da esquerda (documento, banco de dados, grafo, globo e nuvem, `[I]`). Faixas de setas azuis atravessam painéis verticais e entram nas camadas "TBox" (superior) e "ABox" (inferior). `[I]` Os cinco ícones não correspondem um a um aos quatro tipos de recurso do texto | Legenda "Arrows in the COATER method" e prosa: recursos à esquerda (ontologias, páginas da Wikipédia, corpos de conhecimento e artigos), setas como componentes de revisão, ontologia à direita com TBox e ABox | <!-- revisar: trecho escrito para a pesquisa sobre emendas -->

## 4. O que é comparado

- **Antes e depois** de um processo sobre a mesma ontologia e a mesma política (405 contra 600 de 600). **Não há** condição de controle (nenhum método sem LLM, nenhuma ligação feita à mão para comparar) nem medida de erro das ligações propostas `[V]`.
- Nas setas da Wikipédia e do SWEBOK mostram-se exemplos de apoio e de desafio (Java e polimorfismo ad hoc; gerenciamento de dívida técnica), sem taxa de acerto.
- **Não muda**: a ontologia entre as setas. **Muda**: a fonte externa e o modo de extração. Nada aqui mede se uma ontologia melhor responde melhor a perguntas.

## 5. Limites declarados pelo autor

- O exemplo do TIOBE é um *hello world* muito limitado: só ABox, só completude, ancorado em igualdade de nomes e em uma correspondência de categorias assumida pelo especialista (p. 2).
- Na seta do SWEBOK, a taxonomia da ontologia é uniforme e a do SWEBOK é detalhada, então a **base semântica do alinhamento é questionável**; o tamanho do SWEBOK desafia o uso de LLM (p. 3).
- A validade da ligação "não estabelece a adequação do link" (p. 5).
- **Validação cruzada, calibração de confiança e garantia explicável** ficam em aberto (§3.4, p. 5): uma única seta de apoio pode ser otimista demais, e o excesso de confiança nos apoios ou a falta de confiança nos desafios decide entre líquido positivo e negativo.
- As explicações e confianças geradas por LLM seguem como evidência candidata para revisão, não como garantia verificada; **a confiabilidade das avaliações e o esforço da triagem humana ficam como questões para avaliação futura** (p. 8). O trabalho futuro cita medir ou otimizar o esforço de triagem ao longo do tempo (p. 8).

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

- Tipo: método ou sistema. Abordagem: com LLM.

Propõe o COATER, um método para manter revisões executáveis (arrows) que comparam partes de uma ontologia com recursos externos e registram apoios ou desafios aos axiomas. Ilustra o método com a ontologia FSL de engenharia de linguagens de software, incluindo um exercício de ligação à Wikipedia assistido por LLM.

### Conclusões do estudo

- Arrows executáveis, delimitados por recurso, apoiam ou desafiam axiomas de TBox e ABox, geram tarefas de revisão e permitem cobertura de garantia por axioma. (p. 8: «Executable, resource-scoped arrows support or challenge ABox and TBox axioms, generate revision tasks, and enable per-axiom assurance coverage»)
- Um exercício de melhoria com LLM e triagem humana elevou a conformidade com a política de ligação de 405 para 600 entidades. (p. 8: «We illustrated COATER-based improvement of assurance in an LLM-assisted, human-triaged Wikipedia-linkage exercise which raised compliance with the defined policy from 405 to 600 of 600 entities»)
- As explicações e os valores de confiança produzidos pelo LLM são evidência candidata para revisão, e não garantias verificadas de correção. (p. 8: «LLM-produced explanations and confidence values remain candidate evidence for review, not independently verified guarantees of correctness»)

### Subpergunta 1: tarefas e automação

- Na demonstração com TIOBE, depois de renomear alguns nomes, a ontologia não deixou de fora nenhuma das linguagens do recurso externo. (p. 2: «With these renamings in place, the ontology misses none of the languages retrieved from the external resource»)
- Na revisão com Wikipedia, o LLM considera todos os fatos da ontologia sobre uma linguagem, extrai fatos do artigo e avalia cada fato da ontologia. (p. 2: «The LLM considers all facts about a language in the ontology, extracts conceivable facts from Wikipedia, and assesses each ontology fact»)
- A ontologia foi alterada por consultas e atualizações Sparql geradas automaticamente. (p. 6: «automatically synthesized Sparql queries/updates were performed, resulting in an ontology with improved Wikipedia linkage»)
- Vários aspectos das avaliações feitas por LLM são verificáveis por algoritmo e viram componentes auxiliares do arrow de ligação à Wikipedia. (p. 6: «Several aspects of the LLM-based assessments and accompanying ontology revision proposals are algorithmically checkable and implemented as companion components of the Wikipedia-linkage arrow»)

### Subpergunta 2: arquiteturas

- Cada arrow compara uma parte delimitada da ontologia com um recurso externo e registra apoios ou desafios aos seus axiomas. (p. 1: «Each arrow compares a scoped part of an ontology with a relevant resource and reports support or challenges to its axioms»)
- Em um arrow, o LLM foi incumbido de devolver as avaliações diretamente. (p. 4: «For example, the arrow in Sec. 2.2 tasked an LLM with returning assessments directly»)
- A subontologia pode ser derivada por computação, por exemplo por consulta SPARQL ou por expressão DL. (p. 4: «The sub-ontology can be derived computationally, for example, by a SPARQL query or a DL expression»)
- Segundo o texto, outra ferramenta, o OnToology, automatiza atividades de engenharia de ontologias em fluxos de repositório. (p. 8: «OnToology automates ontology engineering support activities in repository workflows»)

### Subpergunta 3: papel das pessoas

- Um engenheiro de ontologias pode descartar o desafio ou refinar a ontologia para distinguir método de sobrecarga de operador. (p. 3: «An ontology engineer may dismiss the challenge or refine the ontology to distinguish method from operator overloading»)
- Um desafio é melhor tratado como tarefa, que pode ser resolvida de várias formas, inclusive por um humano. (p. 2: «Such a challenge is best viewed as a task that can be handled in several ways»)
- Todas as substituições propostas pelas avaliações (replace) foram confirmadas por um humano. (p. 6: «All replacements were confirmed by the human in the loop»)
- Os casos resolve foram revisados por amostra, com os 10 primeiros conferidos e depois o pacote inteiro aprovado; a validação mais profunda foi delegada a outro arrow. (p. 6: «We reviewed the first 10 assessments and then confirmed the entire package, delegating more in-depth relevance/suitability validation to another COATER arrow»)

### Subpergunta 4: qualidade e proveniência

- A garantia é quantificada por cobertura por axioma, por analogia à cobertura em testes de software. (p. 4: «We quantify assurance similarly to coverage in software testing: namely, by measuring to what extent and in what way the ontology in a given process state is covered by arrows»)
- Afirmar garantia total com base em um único arrow de apoio pode ser otimista, e por isso se propõe validação cruzada. (p. 5: «Claiming full assurance based on a single supportive arrow may be optimistic, depending on the axiom type, the quality of the knowledge resource, and the arrow implementation»)
- Quem revisa deve atentar para excesso de confiança nos apoios e pouca confiança nos desafios. (p. 5: «Ontology engineers must be particularly alert to overconfidence in supports and underconfidence in challenges»)

### Subpergunta 5: avaliação

- O validador da política mostrou espaço para melhoria: cerca de um terço das entidades não tinha ligação válida antes da intervenção. (p. 5: «The numbers clearly leave room for assurance improvement: one third of the entities are not validly linked»)
- Depois da intervenção, o validador reporta todas as 600 entidades da política com ligação válida. (p. 6: «All 600 entities under the policy have valid linkage»)
- Os autores concluem que a avaliação com LLM, a aprovação humana e a modificação por Sparql tornaram a ontologia plenamente satisfatória para a política. (p. 6: «Thus, LLM-based linkage assessment, human-in-the-loop proposal approval, and Sparql-based ontology modification result in a fully satisfactory ontology with respect to the Wikipedia Linkage Policy»)
- Na revisão de subclasses da ontologia, mais de dois terços das afirmações foram apoiadas e o restante foi desafiado. (p. 3: «More than two thirds of the ontology subclassing claims are supported; the remaining ones are challenged»)

### Subpergunta 6: lacunas

- Ficam em aberto a confiabilidade das avaliações e o esforço da triagem humana. (p. 8: «The present case study illustrates this process; the reliability of assessments and the effort required for human triage remain questions for further evaluation»)
- Trabalhos futuros incluem ferramentas de processo, visualização da cobertura, validação cruzada dos arrows e medição do esforço de triagem humana. (p. 8: «Future work is concerned with advanced process tooling, visualisation of coverage (assurance), cross-validation of arrows, and measurement or optimization of human triage effort over time»)
- A correspondência com o TIOBE depende da igualdade de nomes e do julgamento de especialistas sobre as categorias de linguagem. (p. 2: «We bet on name equality and similarity; we also rely on expert insight on the assumed correspondence of language categories»)

### O que foi medido

- entidades com ligação válida à Wikipedia depois da intervenção: todas as 600 entidades (600 entidades da ontologia FSL sob a política de ligação) (p. 6: «All 600 entities under the policy have valid linkage»)
- afirmações de subclasse de atividades de engenharia de software apoiadas pela revisão: mais de dois terços (subclasses de atividades na ontologia FSL, revisadas contra a SWEBOK) (p. 3: «More than two thirds of the ontology subclassing claims are supported; the remaining ones are challenged»)
- entidades sem ligação válida antes da intervenção: cerca de um terço (entidades da política de ligação da ontologia FSL) (p. 5: «The numbers clearly leave room for assurance improvement: one third of the entities are not validly linked»)

### Antes e depois dos LLMs

- Segundo o texto, outro trabalho (OE-Assist) passou a avaliar ontologias com LLM, com verificação automática e humana de perguntas de competência. (p. 8: «Recent LLM-assisted ontology evaluation includes OE-Assist, which investigates automated and humanassisted verification of competency questions»)
- Na revisão por Wikipedia, passa-se a usar um LLM para consultar a Wikipedia como recurso externo de revisão da ontologia. (p. 2: «We leverage now an LLM to consult Wikipedia as an external knowledge resource for ontology review»)

### Limites

- A correspondência de nomes e categorias é a base da revisão, e depende de julgamento de especialistas. (p. 2: «We bet on name equality and similarity; we also rely on expert insight on the assumed correspondence of language categories»)
- Não foram incluídos resultados explícitos de extração de conhecimento, o que limita a validação cruzada. (p. 3: «We omitted here explicit knowledge-extraction results, limiting cross-validation»)
- A taxonomia da ontologia é uniforme, enquanto a SWEBOK tem uma decomposição mais fina, o que torna questionável a base semântica do alinhamento. (p. 3: «The ontology uses a uniform taxonomy for SE activities, whereas SWEBOK uses a nuanced decomposition of SE knowledge areas»)
- A confiabilidade das avaliações e o esforço da triagem humana ficam para avaliação posterior. (p. 8: «the reliability of assessments and the effort required for human triage remain questions for further evaluation»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
