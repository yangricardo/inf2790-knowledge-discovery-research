---
titulo: "Ficha de leitura: Higgins (2008), modelo de ciclo de vida de curadoria do DCC"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: fichas de leitura
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Higgins (2008), modelo de ciclo de vida de curadoria do DCC"
description: "Artigo curto (7 páginas) que apresenta o modelo de ciclo de vida de curadoria do Digital Curation Centre (DCC);"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://ijdc.net/index.php/ijdc/article/download/48/48"
  - resource: "https://doi.org/10.2218/ijdc.v3i1.48"
  - resource: ../referencias-md/Higgins-2008-ciclo-curadoria-dcc.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Higgins (2008), modelo de ciclo de vida de curadoria do DCC

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://ijdc.net/index.php/ijdc/article/download/48/48](https://ijdc.net/index.php/ijdc/article/download/48/48) · **DOI:** [https://doi.org/10.2218/ijdc.v3i1.48](https://doi.org/10.2218/ijdc.v3i1.48)
>
> **Texto extraído:** [`referencias-md/Higgins-2008-ciclo-curadoria-dcc.md`](../referencias-md/Higgins-2008-ciclo-curadoria-dcc.md) (marker-fast; 7 páginas, 4 tabelas, 1 imagem) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Higgins-2008-ciclo-curadoria-dcc.pdf`, SHA-256 `c49d88bb0352…`
>
> **Palavras-chave** inferidas da leitura: ciclo de vida da curadoria; preservação digital; ações sequenciais e ocasionais; metadados de preservação; avaliação e seleção de dados; reavaliação de dados; Digital Curation Centre
>
> **Contribuição para a pesquisa:** Descreve o modelo do Digital Curation Centre: ações do ciclo inteiro, sequenciais e ocasionais em torno do dado, que podem servir de grade das etapas de curadoria antes dos LLMs. É descrição conceitual de 2008: não mede efeito, não define quem faz cada ação, não cobre descoberta de conhecimento nem automação. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Artigo curto (7 páginas) que apresenta o modelo de ciclo de vida de curadoria do *Digital Curation Centre* (DCC); está na pesquisa como referência anterior aos grandes modelos de linguagem (LLMs) para as etapas da curadoria, e o artigo da disciplina o cita na fundamentação.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autoria, veículo e ano | Sarah Higgins. *The DCC Curation Lifecycle Model*. *The International Journal of Digital Curation*, volume 3, número 1, 2008, datado de junho de 2008; páginas impressas 134 a 140 | `[V]` PDF p. 1 |
| Link | [DOI 10.2218/ijdc.v3i1.48](https://doi.org/10.2218/ijdc.v3i1.48) | `[NV]` o PDF não imprime o DOI; vem do registro de download |
| PDF local | `05-pesquisa/referencias-pdf/Higgins-2008-ciclo-curadoria-dcc.pdf`, 7 páginas; soma de verificação no índice dos PDFs | `[V]` |
| Estado da evidência | descrição de um modelo pela instituição que o propõe; o periódico se apresenta como publicação do próprio DCC (PDF p. 1). O PDF não diz se houve revisão por pares (`[NV]`) nem a licença (`[NV]`) | `[V]` PDF p. 1 |

## 2. O que foi avaliado

**Nada foi avaliado.** O artigo propõe e descreve um modelo. Não há pergunta de pesquisa, amostra nem medida.

- **Motivação (PDF p. 2):** o material digital está sujeito à mudança tecnológica desde a criação, e o que se faz ou se deixa de fazer numa etapa afeta as seguintes. Uma abordagem de ciclo de vida serve para planejar as etapas na ordem certa e manter autenticidade, confiabilidade, integridade e usabilidade `[V]`.
- **Como o modelo foi construído (PDF p. 2):** revisão de modelos de ciclo de vida de domínios específicos (Higgins, 2007), um rascunho publicado em dezembro de 2007 com chamada aberta a comentários, divulgação em conferência, listas e fórum, e incorporação de comentários de especialistas "where appropriate". O artigo não diz quantos comentários vieram nem o que mudou `[V]`.
- **Para que serve (PDF pp. 2 e 4):** visão gráfica de alto nível; definir papéis e responsabilidades; montar quadros de padrões e tecnologias; documentar processos e políticas `[V]`.
- **Uso declarado (PDF p. 3):** treinamento, estudos de caso do projeto SCARP do DCC e organização dos recursos do próprio DCC `[D]`.

**Os elementos do modelo** `[V]`:

| Grupo | Elementos (nomes do original) | Onde |
|---|---|---|
| Dado no centro | objetos digitais (simples e complexos) e bases de dados | PDF p. 4 |
| Ações do ciclo inteiro | *Description and Representation Information*; *Preservation Planning*; *Community Watch and Participation*; *Curate and Preserve* | PDF p. 4 |
| Ações sequenciais | *Conceptualise*; *Create and Receive*; *Appraise and Select*; *Ingest*; *Preservation Action*; *Store*; *Access, Use and Reuse*; *Transform* | PDF p. 5 |
| Ações ocasionais | *Dispose*; *Reappraise*; *Migrate* | PDF p. 5 |

Três pontos das definições que interessam à pesquisa `[V]` (PDF p. 5):

- *Preservation Action* inclui limpeza de dados, validação e atribuição de metadados de preservação.
- *Reappraise* devolve para nova avaliação o dado que falha na validação.
- *Transform* cria dados novos a partir do original, por migração de formato ou por recorte (seleção ou consulta).

## 3. Os números e o que cada um mede

O artigo não traz medidas. As contagens abaixo são nossas.

| Número | O que conta | Condição | Onde |
|---|---|---|---|
| 4 | ações do ciclo inteiro | contagem nossa `[I]` | PDF p. 4 |
| 8 | ações sequenciais | contagem nossa `[I]` | PDF p. 5 |
| 3 | ações ocasionais | contagem nossa `[I]` | PDF p. 5 |

### Figuras e tabelas em imagem (lidas na imagem)

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![ciclo de vida do DCC](../referencias-md/imagens/646f69ed00ec17e5.jpg)](../referencias-md/imagens/646f69ed00ec17e5.jpg) | PDF p. 3 | Figura 1 (`646f69ed`) | anéis concêntricos com o dado no centro; anel externo com as ações sequenciais em círculo; *Conceptualise* fora do círculo, entrando por cima; *Dispose* fora, à direita; setas de *Reappraise* e *Migrate* `[V]` | centro: *Data (Digital Objects or Databases)*; anéis: *Description / Representation Information*, *Preservation Planning*, *Community Watch & Participation*, *Curate and Preserve*; externo: *Create or Receive*, *Appraise & Select*, *Ingest*, *Preservation Action*, *Store*, *Access, Use & Reuse*, *Transform* `[V]`; sem números | a tabela das pp. 4 e 5 lista os mesmos elementos, mas escreve *Create and Receive* onde a figura traz *Create or Receive* `[V]` |

## 4. O que é comparado

Não há comparação experimental.

- O modelo diz complementar, e não repetir, padrões como o OAIS (*Open Archival Information System*) e a ISO 15489 (PDF p. 2); a lista de referências mostra que a segunda trata de gestão de registros (PDF p. 6) `[V]`.
- Os modelos de domínio revisados antes (Higgins, 2007) informam a proposta, mas não são comparados neste artigo (PDF p. 2) `[V]`.

## 5. Limites

**Declarados pela autora** `[V]`:

- O modelo é genérico e "indicative rather than exhaustive" (PDF p. 2).
- Não é definitivo e deve evoluir; o passo seguinte são variações por domínio (PDF p. 3).

**Achados pela leitura** `[I]`:

- Não há evidência de efeito: o artigo não mostra que quem usa o modelo cura melhor.
- O modelo diz que serve para definir papéis, mas não define nenhum.
- Não trata de automação nem de quem executa cada ação.
- Uma busca no texto do PDF não achou *knowledge discovery* nem *decision* (apoio à decisão).

## 6. O que o projeto usa

O contexto da pesquisa ainda não tem eixos, diferenciais nem lacunas registradas, e a linha de base `B1` não está descrita. As ligações abaixo são com as perguntas do artigo da disciplina e são `[I]`.

- **Citação no artigo** (`sections/fundamentacao.tex`, linha 5): "o DCC propôs um modelo de ciclo de vida". Confere com o PDF pp. 1 e 2.
- **Pergunta central e subpergunta sobre tarefas e automação por etapa:** as ações do modelo podem servir de grade para dizer em que etapa um LLM entra. A grade cobre curadoria e preservação, não a descoberta de conhecimento.
- **Subpergunta sobre qualidade e proveniência:** metadados (PDF p. 4), validação e limpeza em *Preservation Action* e o retorno por *Reappraise* (PDF p. 5) são os controles que o modelo nomeia.
- **Subpergunta sobre o papel das pessoas:** o modelo só abre o lugar para definir papéis (PDF pp. 2 e 4).
- **Antes e depois dos LLMs:** é uma descrição de 2008, útil como retrato do período anterior.

## 7. O que não podemos afirmar

- Que o modelo foi validado ou que melhora a qualidade dos dados: não há medida.
- Que ele descreve o ciclo de curadoria **e descoberta de conhecimento** do estudo: o escopo é a curadoria e a preservação de material digital no longo prazo.
- Que ele diz algo sobre LLMs, agentes ou automação.
- Que é o único ou o melhor modelo de ciclo de vida: o artigo não compara.
- Que a versão de 2008 é a atual do DCC: não verificado (`[NV]`).

## 8. Cálculos e leituras nossas (`[I]`)

- São 15 ações ao todo (4 do ciclo inteiro, 8 sequenciais e 3 ocasionais).
- *Transform* cria dados derivados; isso não é o mesmo que descobrir conhecimento. A distinção do artigo da disciplina (curadoria governa, descoberta transforma a base em conhecimento) é do grupo e não vem de Higgins.
- Se o grupo usar o modelo como grade de codificação, vai precisar de outra referência para as etapas de descoberta, por exemplo a de Fayyad e colegas.

## 9. Referências cruzadas

- [Wilkinson et al. (2016), princípios FAIR](Wilkinson-2016-fair.md): citado no mesmo parágrafo do artigo, sobre as qualidades do dado.
- [Gebru et al. (2021), Datasheets for Datasets](Gebru-2021-datasheets.md): perguntas por fase do ciclo de vida de um conjunto de dados.
- [Fayyad et al. (1996)](Fayyad-1996-kdd.md): o lado da descoberta de conhecimento, no mesmo parágrafo.

## 10. Para o autor reler

- Decidir se o modelo do DCC é a grade de etapas do protocolo ou só contexto.
- *Create and Receive* (tabela) contra *Create or Receive* (figura): escolher uma forma se o nome for usado.
- A entrada `higgins2008dcc` do `refs.bib` está sem volume 3, número 1 e páginas 134 a 140.
- Conferir DOI e licença na página do periódico.

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: guia ou norma. Abordagem: não se aplica.
- Não trata de: avaliação.

Apresenta o DCC Curation Lifecycle Model, um modelo genérico para planejar atividades de curadoria e preservação de materiais digitais em diferentes níveis de detalhe. O material é a descrição do modelo, de suas etapas e de seus usos pelo DCC, sem dados empíricos.

### Conclusões do estudo

- Conclui que o modelo é uma ferramenta genérica e específica para curadoria, usada para planejar atividades. (p. 1: «The DCC Curation Lifecycle Model has been developed as a generic, curation-specific, tool which can be used,»)
- Diz que o modelo complementa padrões de gestão de materiais digitais, sem os repetir. (p. 2: «The DCC Curation Lifecycle Model complements, rather than restates, a number of standards, which provide frameworks for the management of digital materials.»)
- Diz que o modelo não é definitivo e deve evoluir, tendo as variações por domínio como próxima etapa. (p. 3: «The model is not definitive and will undoubtedly evolve. The next stage of the project is the development of domain-specific variations»)

### Subpergunta 1: tarefas e automação

- Como ferramenta de planejamento, o modelo se adapta a domínios diferentes e pode planejar atividades em vários níveis de granularidade. (p. 2: «an organisational planning tool, it is adaptable to different domains, and extensible to allow curation and preservation activities to be planned at different levels of granularity.»)
- Entre as ações de preservação estão limpeza e validação de dados, atribuição de metadados e garantia de formatos aceitáveis. (p. 5: «Actions include data cleaning, validation, assigning preservation metadata, assigning representation information and ensuring acceptable data structures or file formats.»)

### Subpergunta 2: arquiteturas

- Desenho de fluxos, gestão e boas práticas ganham com a aplicação de padrões como OAIS. (p. 2: «Workflow design, management issues, identification of processes and use of best practice can all be enhanced through the application of standards such as OAIS»)

### Subpergunta 3: papel das pessoas

- O modelo é usado como ferramenta de treinamento para curadores entenderem processos e criarem metodologias de curadoria e preservação. (p. 3: «The DCC is using the model as a training tool to help curators understand the processes involved in successful curation, and develop curation and preservation methodologies for their organisations.»)
- Em estudos de caso imersivos, o modelo ajuda os sujeitos a identificar riscos que a prática atual impõe aos dados. (p. 3: «is using the model in their immersive case studies, to help subjects identify the possible risks that current practice places on their data»)
- O modelo serve para definir papéis e responsabilidades de quem faz a curadoria. (p. 2: «It can be used to: define roles and responsibilities; build frameworks of standards and technologies»)

### Subpergunta 4: qualidade e proveniência

- Segundo o texto, a abordagem de ciclo de vida garante a sequência das etapas e pode manter autenticidade, confiabilidade, integridade e usabilidade. (p. 2: «A lifecycle approach ensures that all the required stages are identified and planned, and necessary actions implemented, in the correct sequence. This can ensure the maintenance of authenticity, reliability, integrity …»)
- As ações de preservação devem manter os dados autênticos, confiáveis e utilizáveis, preservando sua integridade. (p. 5: «actions should ensure that data remains authentic, reliable and usable while maintaining its integrity»)

### Subpergunta 6: lacunas

- O modelo se declara indicativo e não exaustivo. (p. 2: «Generic in nature, the model is indicative rather than exhaustive.»)
- O modelo não é definitivo e deve evoluir; as variações por domínio são a próxima etapa do projeto. (p. 3: «The model is not definitive and will undoubtedly evolve. The next stage of the project is the development of domain-specific variations»)

### Limites

- O próprio modelo se declara indicativo e não exaustivo. (p. 2: «Generic in nature, the model is indicative rather than exhaustive.»)
<!-- extracao:fim -->

## Veja também

- [Texto extraído](../referencias-md/Higgins-2008-ciclo-curadoria-dcc.md)
- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
