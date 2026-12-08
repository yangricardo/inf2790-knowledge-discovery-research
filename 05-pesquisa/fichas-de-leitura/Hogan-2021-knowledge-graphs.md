---
titulo: "Ficha de leitura: Hogan et al. (2021), Knowledge Graphs"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Hogan et al. (2021), Knowledge Graphs"
description: "Tutorial-levantamento de 135 páginas (cópia local: arXiv v6) que apresenta grafos de conhecimento e dedica quatro seções seguidas a criação e enriquecimento, avaliação de qualidade, refinamento e…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2003.02320"
  - resource: ../referencias-md/Hogan-2021-knowledge-graphs.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Hogan et al. (2021), Knowledge Graphs

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2003.02320](https://arxiv.org/pdf/2003.02320) · **Página do artigo:** [https://arxiv.org/abs/2003.02320](https://arxiv.org/abs/2003.02320)
>
> **Texto extraído:** [`referencias-md/Hogan-2021-knowledge-graphs.md`](../referencias-md/Hogan-2021-knowledge-graphs.md) (marker-fast; 135 páginas, 49 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Hogan-2021-knowledge-graphs.pdf`, SHA-256 `348d06999cd5…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.AI
<!-- estudo:fim -->

Tutorial-levantamento de 135 páginas (cópia local: arXiv v6) que apresenta grafos de conhecimento e dedica quatro seções seguidas a criação e enriquecimento, avaliação de qualidade, refinamento e publicação; está na proposta como fonte do vocabulário de qualidade (validade, exatidão semântica, adequação ao propósito) e do teste de CQs como consultas, e **não** como teoria de governança.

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
