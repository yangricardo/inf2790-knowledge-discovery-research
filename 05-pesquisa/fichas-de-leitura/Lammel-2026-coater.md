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
> **Palavras-chave** declaradas pelo artigo: arXiv cs.AI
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

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
