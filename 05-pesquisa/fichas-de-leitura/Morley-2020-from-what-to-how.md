---
titulo: Ficha de leitura: Morley, Floridi, Kinsey e Elhalal (2020), do "o quê" ao "como" na ética aplicada à IA
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Morley, Floridi, Kinsey e Elhalal (2020), do \"o quê\" ao \"como\" na ética aplicada à IA"
description: "Revisão de 425 fontes que organiza ferramentas e métodos públicos de ética aplicada a aprendizado de máquina numa tipologia de 5 princípios por 7 etapas do ciclo de ML, mostrando que a oferta é…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://link.springer.com/content/pdf/10.1007/s11948-019-00165-5.pdf"
  - resource: "https://doi.org/10.1007/s11948-019-00165-5"
  - resource: ../referencias-md/Morley-2020-from-what-to-how.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Morley, Floridi, Kinsey e Elhalal (2020), do "o quê" ao "como" na ética aplicada à IA

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://link.springer.com/content/pdf/10.1007/s11948-019-00165-5.pdf](https://link.springer.com/content/pdf/10.1007/s11948-019-00165-5.pdf) · **DOI:** [https://doi.org/10.1007/s11948-019-00165-5](https://doi.org/10.1007/s11948-019-00165-5)
>
> **Texto extraído:** [`referencias-md/Morley-2020-from-what-to-how.md`](../referencias-md/Morley-2020-from-what-to-how.md) (marker-fast; 28 páginas, 10 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Morley-2020-from-what-to-how.pdf`, SHA-256 `92a954d6713a…`
>
> **Palavras-chave** declaradas pelo artigo: Artificial intelligence; Applied ethics; Data governance; Digital ethics; Governance; Ethics of AI; Machine learning
<!-- estudo:fim -->

Revisão de 425 fontes que organiza ferramentas e métodos públicos de ética aplicada a aprendizado de máquina numa tipologia de 5 princípios por 7 etapas do ciclo de ML, mostrando que a oferta é desigual e pouco testada. A proposta a usa para dizer que a distância entre princípio e prática é reconhecida.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *From What to How: An Initial Review of Publicly Available AI Ethics Tools, Methods and Research to Translate Principles into Practices*. Jessica Morley, Luciano Floridi, Libby Kinsey, Anat Elhalal. *Science and Engineering Ethics* 26(4):2141-2168, 2020 (online em 11/12/2019) | `[V]` PDF p. 1; Crossref |
| Link (DOI, arXiv ou página oficial) | [DOI 10.1007/s11948-019-00165-5](https://doi.org/10.1007/s11948-019-00165-5) | `[V]` Crossref, 2026-11-13 |
| PDF local | `../referencias-pdf/Morley-2020-from-what-to-how.pdf` (sha256 no INDEX): versão do periódico, 28 páginas; a página do PDF é a impressa menos 2140 (PDF p. 13 = impressa 2153) | `[V]` |
| Estado da evidência | Artigo revisado por pares, acesso aberto (CC BY 4.0 segundo o Crossref). Revisão da literatura, sem teste das ferramentas | `[V]` |

## 2. O que foi avaliado

- **Tarefa:** identificar ferramentas e métodos disponíveis para desenvolvedores de ML aplicarem ética em cada etapa do desenvolvimento e organizá-los numa tipologia (p. 1, p. 7). `[V]`
- **Busca:** Scopus, arXiv, PhilPapers e Google; buscas rodadas em fevereiro de 2019, com alertas semanais revistos até meados de julho de 2019; mais de 1.000 resultados iniciais, todos checados por relevância, uso por desenvolvedores de ML e generalidade entre setores; 425 fontes revisadas (p. 8, nota 20: o total inclui fontes de ética do discurso acrescentadas a pedido de um revisor). `[V]`
- **Tipologia:** cinco princípios (beneficência, não maleficência, autonomia, justiça, explicabilidade) cruzados com sete etapas, tiradas do arcabouço de auditoria do ICO do Reino Unido: caso de negócio, projeto, obtenção de dados de treino e teste, construção, teste, implantação e monitoramento (Tab. 3, p. 9). Os requisitos por princípio vêm do guia da Comissão Europeia (Tab. 5, p. 11). `[V]`
- **Escopo:** somente ML, sem LLM nem RAG (o texto é de 2019); o conteúdo completo da tipologia está num endereço externo e não no PDF (p. 12). `[V]`; conteúdo `[NV]`.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 425 | Fontes revisadas que dão contribuição prática ou teórica à pergunta de como desenvolver um sistema algorítmico ético | Busca de fev. a jul. de 2019; inclui fontes de ética do discurso | pp. 8 e 10; nota 20 |
| mais de 1.000 | Resultados iniciais das buscas, antes da checagem de relevância | Idem | p. 8 |
| 5 × 7 | Células da tipologia: 5 princípios por 7 etapas. O artigo **não** informa quantas ferramentas há por célula | Tipologia | Tab. 3, p. 9 |
| mais de 70 | Documentos publicados em 3 anos com princípios de ética em IA, citado de Spielkamp *et al.* e Winfield | Contexto, não achado | p. 4 |
| 79% | Parcela de trabalhadores de tecnologia que dizem querer recursos práticos para considerações éticas; vem de Miller e Coldicott (2019), fonte secundária | Pesquisa de terceiros no Reino Unido | p. 7 |

## 4. O que é comparado

Não há comparação formal. A leitura é qualitativa, sobre **onde há e onde falta** ferramenta. Três observações, todas sobre a distribuição na grade e sobre o uso: (1) excesso de ferramentas para explicabilidade, sobretudo explicação posterior (*post hoc*) na etapa de teste (pp. 13 e 15); (2) foco no indivíduo e quase nada sobre impacto coletivo, com a coluna de implantação pouco povoada (p. 16); (3) falta de usabilidade, com pouca documentação e exigência de habilidade alta (p. 17). O que **não** muda: não se testou nenhuma ferramenta. `[V]`

## 5. Limites declarados pelos autores

- Pergunta muito ampla; ferramentas setoriais e proprietárias ficaram de fora; os autores dizem ser muito provável que se tenham perdido muitas ferramentas públicas (p. 20). `[V]`
- A divisão por etapas pode não corresponder à prática, em que as etapas se misturam (p. 20). `[V]`
- Não está claro como as ferramentas melhorarão a governabilidade dos sistemas; o efeito é ainda a ser determinado (pp. 17 e 20). `[V]`
- Um revisor anônimo apontou que o enquadramento de alguns requisitos nos princípios parece ad hoc; os autores dizem usar o quadro da Comissão Europeia como está (nota da Tab. 5, p. 11). `[V]`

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
