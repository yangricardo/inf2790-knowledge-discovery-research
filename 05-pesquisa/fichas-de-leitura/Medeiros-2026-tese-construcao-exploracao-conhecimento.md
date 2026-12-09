---
titulo: "Ficha de leitura: Medeiros (2026), construir e explorar conhecimento para apoio à decisão (tese)"
trilha: PESQ
onda: 3
status: rascunho

atualizado: 2026-12-08
responsavel: assistente (extração por modelo menor e releitura dos números); sem revisão humana
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Medeiros (2026), construir e explorar conhecimento para apoio à decisão (tese)"
description: "Tese de doutorado que propõe uma metodologia para transformar informação organizacional em conhecimento explícito e inspecionável, que apoie uma decisão."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: ../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf
  - resource: ../referencias-md/Medeiros-2026-tese-construcao-exploracao-conhecimento.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: ca1747f
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Medeiros (2026), construir e explorar conhecimento para apoio à decisão (tese)

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte:** sem endereço público; o PDF fica fora do git (`05-pesquisa/referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf`)
>
> **Texto extraído:** [`referencias-md/Medeiros-2026-tese-construcao-exploracao-conhecimento.md`](../referencias-md/Medeiros-2026-tese-construcao-exploracao-conhecimento.md) (marker-fast; 223 páginas, 68 tabelas, 1 imagem)
>
> **Palavras-chave** declaradas pelo artigo: Knowledge Construction; Knowledge Exploration; Decision Domain; Ontological Unpacking; Semantic Bridging; Neuro-Symbolic AI; Decision Support
<!-- estudo:fim -->

Tese de doutorado que propõe uma metodologia para transformar informação organizacional em conhecimento explícito e inspecionável, que apoie uma decisão. Entra na pesquisa porque separa, no mesmo sistema, o que a evidência da organização estabelece do que um modelo de linguagem apenas infere. **Não está publicada** até 08/12/2026: o que está aqui vem da cópia que o grupo tem. As páginas são as do PDF.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autor e instituição | *Constructing and Exploring Knowledge for Decision Support*. Antony Seabra de Medeiros. Tese de doutorado, Departamento de Informática, PUC-Rio, 2026 | `[V]` p. 1-3 e 7 |
| Link | Sem DOI, sem repositório público localizado. Cópia de acesso restrito, com o endereço em [`referencias.bib`](../referencias.bib) | `[V]` busca em 08/12/2026 |
| PDF local | `../referencias-pdf/Medeiros-2026-tese-construcao-exploracao-conhecimento.pdf`, 223 páginas, fora do git | `[V]` |
| Estado da evidência | Tese com folha de aprovação por comissão examinadora; não é artigo revisado por pares | `[V]` p. 3 |

## 2. O que foi avaliado

- **Metodologia.** Processos complementares: desempacotamento semântico (torna explícito o modelo de decisão), integração semântica (constrói o modelo formal de conhecimento a partir de fontes heterogêneas), ponte semântica (liga as condições da decisão à evidência) e exploração (raciocínio simbólico com complemento neural restrito). Um desempacotamento ontológico é opcional (p. 7 e 59) `[V]`.
- **Arquitetura.** Quatro componentes: fluxo de construção, serviço de LLM, base de conhecimento híbrida e motor neuro-simbólico (p. 79) `[V]`.
- **Papel do LLM e das pessoas.** O LLM interpreta textos e gera representações candidatas (p. 67, 81-82); um especialista do domínio escolhe o modelo de referência e trata as inconsistências (p. 67 e 88) `[V]`.
- **Estudo de caso.** Criticidade de segurança cibernética de contratos de serviços de tecnologia da informação do BNDES (p. 94): 68 contratos e cinco critérios, 340 pares de contrato e critério (p. 128 e 155) `[V]`.

## 3. Os números e o que cada um mede

| Número | O que mede | Onde |
|---|---|---|
| 89 de 340 pares (26,18%) | Pares que o raciocínio simbólico decidiu de forma conclusiva | p. 125 e 155 `[V]` |
| 135 de 340 pares (39,71%) | O mesmo, somada a interpretação neural das condições em aberto (46 pares a mais) | p. 142, 145 e 155 `[V]` |
| 205 pares | Continuam sem resolução e devem aparecer como lacuna de conhecimento | p. 146 `[V]` |
| 38,24% para 67,65% | Cobertura no critério de acesso a informação sensível, sem e com a parte neural | p. 144 `[V]` |
| 11,76% para 14,71% | O mesmo no critério de acesso físico a áreas críticas: ganho pequeno | p. 144-145 `[V]` |

São medidas de **cobertura de fundamentação**, não de acerto: o texto diz que o aumento não é ganho de acurácia nem de qualidade da decisão (p. 142 e 187) `[V]`.

### Figuras e tabelas em imagem (lidas na imagem)

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Progressão de dados a conhecimento](../referencias-md/imagens/e97ba1d3eb859eda.png)](../referencias-md/imagens/e97ba1d3eb859eda.png) | PDF p. 27 | Figura 2.1 (`e97ba1d3`) | Dez caixas numeradas que organizam os fundamentos do capítulo, dos dados ao conhecimento que apoia decisões. | 1 Data, Information, Knowledge; 2 Organizational Knowledge, Decision Support; 3 Decision Objectives, Knowledge Exploration; 4 Human-AI Collaborative Exploration; 5 Ontologies, Formal Representation; 6 Ontological Grounding; 7 Logic-Based Executable Reasoning; 8 Large Language Models; 9 Semantic Integration, Knowledge Construction; 10 From Information to Decision-Supporting Knowledge. [V] | A p. 26 narra essa sequência e a p. 27 já transcreve as caixas; a figura não acrescenta conteúdo. [V] |

## 4. O que é comparado

Para cada contrato, três respostas apresentadas sem identificar a origem (p. 147) `[V]`:

| Resposta | Como foi gerada |
|---|---|
| A | LLM de propósito geral, com os documentos do contrato e a especificação em linguagem natural |
| B | A metodologia da tese, com os resultados do raciocínio **simbólico** |
| C | Contrato360, busca com geração e texto para SQL, citado como trabalho anterior do próprio autor |

Especialistas julgaram a adequação e deram notas de 1 a 5 em fundamentação, explicabilidade, confiança e utilidade (p. 147-148). O texto relata que B foi, em geral, vista como mais fundamentada e mais útil (p. 148) `[V]`.

Notas do contrato que o texto traz como representativo, com dois avaliadores (p. 152) `[V]`:

| Dimensão | A | B | C |
|---|---|---|---|
| Fundamentação | 3 e 4 | 5 e 4 | 1 e 3 |
| Explicabilidade | 2 e 3 | 4 e 5 | 1 e 1 |
| Confiança | 3 e 5 | 4 e 5 | 1 e 3 |
| Utilidade para a decisão | 3 e 5 | 5 e 5 | 1 e 2 |

## 5. Limites declarados pelo autor

- Um só domínio de decisão; os resultados podem não se repetir em outros (p. 190) `[V]`.
- A interpretação por LLM varia com o modelo, os prompts e o contexto, e o conjunto não é determinístico de ponta a ponta; não houve comparação sistemática entre modelos (p. 191) `[V]`.
- Salvaguardas reduzem o risco de alucinação, mas não garantem detectá-la (p. 88) `[V]`.
- A evolução dos artefatos, o versionamento e a propagação de mudanças não foram investigados (p. 192) `[V]`.
- Os resultados não estabelecem que a metodologia melhore a qualidade da decisão (p. 188); medir isso exigiria acompanhar decisões no tempo (p. 192) `[V]`.

## 6. O que o projeto usa

- **Papel humano e responsabilidade:** o sistema oferece alternativas com a base de evidência e de inferência à vista, e não substitui quem decide (p. 190) `[V]`.
- **Proveniência:** o que veio do modelo de linguagem não é promovido a evidência da organização (p. 151) `[V]`.
- **Antes e depois dos LLMs:** exemplo de arquitetura em que o LLM constrói e completa representações simbólicas, em vez de decidir sozinho (p. 173-174) `[I]`.

## 7. O que não podemos afirmar

- Que a preferência dos especialistas foi medida em todos os contratos: o texto não informa quantos avaliadores houve nem médias gerais, só o padrão qualitativo e o exemplo acima `[I]`.
- Que o método acerta mais que um LLM sozinho: não há padrão-ouro de classificação.
- Que vale fora do caso estudado, nem que a versão lida seja a final depositada.

## 8. Cálculos e leituras nossas (`[I]`)

- Os totais fecham: 135 − 89 = 46 e 340 − 135 = 205.
- A resposta C vem de um sistema anterior do mesmo autor; a comparação não é com um concorrente independente.

## 9. Referências cruzadas

- [Alharbi et al. (2025), perguntas de competência](Alharbi-2025-competency-question-elicitation.md), citado na tese (p. 164)
- [Síntese preliminar](../sintese-preliminar.md)

## 10. Para o autor reler

Páginas 142 a 153 (o que as notas dos especialistas sustentam) e 188 a 192 (conclusões e limites).

## Veja também

- [Fichas de leitura](README.md)
- [Mapa de estudos](../mapa-de-estudos.md)
