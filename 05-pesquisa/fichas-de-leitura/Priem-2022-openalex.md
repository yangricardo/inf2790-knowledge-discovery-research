---
titulo: "Ficha de leitura: Priem, Piwowar e Orr (2022), OpenAlex"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: fichas de leitura (subagente; sem revisão humana)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Priem, Piwowar e Orr (2022), OpenAlex, índice aberto de obras acadêmicas"
description: "Texto curto, da própria equipe, que descreve o OpenAlex; está na pesquisa porque o OpenAlex é uma das quatro bases das buscas e o artigo da disciplina o cita como fonte."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2205.01833"
  - resource: ../referencias-md/Priem-2022-openalex.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Priem, Piwowar e Orr (2022), OpenAlex, índice aberto de obras acadêmicas

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2205.01833](https://arxiv.org/pdf/2205.01833) · **Página do artigo:** [https://arxiv.org/abs/2205.01833](https://arxiv.org/abs/2205.01833)
>
> **Texto extraído:** [`referencias-md/Priem-2022-openalex.md`](../referencias-md/Priem-2022-openalex.md) (marker-fast; 5 páginas, 1 imagem) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Priem-2022-openalex.pdf`, SHA-256 `2ab89d6ff786…`
>
> **Palavras-chave** inferidas da leitura: índice acadêmico aberto; grafo de conhecimento acadêmico; Microsoft Academic Graph; metadados bibliográficos; desambiguação de autores; identificadores persistentes; acesso por API; versões de uma obra
>
> **Contribuição para a pesquisa:** Descrição, pela própria equipe, do índice aberto usado nas buscas: cinco tipos de entidade, fontes, identificadores, casamento entre pré-publicação e versão publicada e acesso por API. Não mede cobertura, completude nem exatidão, e os autores dizem que essa validação ainda falta; tamanhos e condições de acesso são de 2022. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Texto curto, da própria equipe, que descreve o OpenAlex; está na pesquisa porque o OpenAlex é uma das quatro bases das buscas e o artigo da disciplina o cita como fonte.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autoria, veículo e ano | Jason Priem, Heather Piwowar e Richard Orr (OurResearch). *OpenAlex: A fully-open index of scholarly works, authors, venues, institutions, and concepts*. 2022. O PDF vem no modelo da 26ª conferência *Science and Technology Indicators* (STI 2022, Granada, 7 a 9 de setembro) | `[V]` PDF p. 1 |
| Link | [arXiv 2205.01833](https://arxiv.org/abs/2205.01833) | `[V]` identificador no índice dos PDFs, de onde o arquivo foi obtido |
| PDF local | `../referencias-pdf/Priem-2022-openalex.pdf`, 5 páginas | `[V]` |
| Estado da evidência | descrição de um serviço por quem o mantém; revisão por pares e publicação nos anais não conferidas | `[NV]` |

## 2. O que foi avaliado

**Nada foi avaliado.** O texto descreve a origem, o modelo de dados, as fontes e as formas de acesso. Não há amostra, medida de cobertura nem de exatidão.

- **Origem (p. 1)** `[V]`: a Microsoft anunciou em maio de 2021 o fim do Microsoft Academic Graph (MAG). O OpenAlex foi lançado como substituto direto quando o MAG saiu do ar, em 1º de janeiro de 2022. Declara dados, interface de programação (API, *application programming interface*) e código abertos.
- **Modelo (pp. 1-2)** `[V]`: grafo dirigido com cinco tipos de entidade (obras, autores, veículos, instituições e conceitos), cada uma com identificador próprio em forma de endereço e, quando há, identificador externo.
- **Fontes das obras (p. 2)** `[V]`: Crossref, PubMed, repositórios institucionais e temáticos, como o arXiv, e o MAG para obras antigas.
- **Versões (p. 3)** `[V]`: um algoritmo casa a pré-publicação e a versão publicada e marca a publicada como principal.
- **Acesso (p. 3)** `[V]`: cópia completa quinzenal, API atualizada por dia e interface na web, gratuitas e sem cadastro, à época do texto.

## 3. Os números e o que cada um mede

Todos são tamanhos declarados do índice em 2022, sem método de contagem.

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| 209 milhões | obras indexadas | cerca de 50,000 acrescentadas por dia | PDF p. 2 `[D]` |
| cerca de metade | obras com DOI (identificador de objeto digital) | declarado | PDF p. 2 `[D]` |
| 213 milhões | autores | poucos com identificador ORCID | PDF p. 2 `[D]` |
| 124,000 | veículos | cerca de 90% com número de periódico (ISSN) | PDF p. 3 `[D]` |
| 109,000 | instituições | cerca de 94% com identificador ROR (registro de organizações de pesquisa) | PDF p. 3 `[D]` |
| 65 mil | conceitos | 19 de topo e 5 níveis abaixo | PDF p. 3 `[D]` |
| 85% | obras com ao menos um conceito atribuído | classificador treinado no MAG, sobre título e resumo; sem medida de acerto | PDF p. 3 `[D]` |
| 100 mil pedidos por dia | a partir daí o texto recomenda a cópia completa | o texto diz que a API não tinha limite de taxa | PDF p. 3 `[D]` |

### Figuras e tabelas em imagem (lidas na imagem)

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Figura 1](../referencias-md/imagens/c5e742c157afeec1.png)](../referencias-md/imagens/c5e742c157afeec1.png) | 2 | `c5e742c1` Fig. 1 | esboço à mão do modelo de dados | veículos e conceitos ligados a obras; autores e instituições ligados às obras pelo objeto de autoria | o texto das pp. 2-3 descreve as mesmas ligações; a figura não traz números |

## 4. O que é comparado

Não há comparação medida. O texto cita outros grafos acadêmicos abertos ou parcialmente abertos (p. 1) e apresenta o OpenAlex como alternativa a fontes pagas (p. 4) `[D]`.

## 5. Limites

**Declarados pelos autores (p. 4)** `[V]`:

- falta melhorar a leitura, a normalização e a desambiguação das entidades, sobretudo autores e instituições;
- não há dados de financiamento nem de autor correspondente;
- falta validar a completude e a exatidão, em especial contra ferramentas parecidas.

**Achados na leitura** `[I]`:

- O texto é de 2022; a API, os limites de uso e o modelo de dados podem ter mudado. O projeto registrou, em dezembro de 2026, uma cota diária para uso sem chave.
- O texto descreve "conceitos", e não as palavras-chave que o projeto lê no OpenAlex.
- Não descreve como resumos são obtidos nem quantas obras os têm.

## 6. O que o projeto usa

O arquivo de contexto das fichas não registra lacunas nem oportunidades; a ligação é com o artigo da disciplina.

- **Fonte das buscas** `[V]`: o OpenAlex é uma das quatro bases ([metodologia.tex](../publicacoes/latex/artigo-outlook-v2/sections/metodologia.tex), tabela de ferramentas e relato da coleta).
- **Citações que o texto sustenta** `[V]`: identificar a fonte ([anexos-literatura.tex](../publicacoes/latex/artigo-outlook-v2/sections/anexos-literatura.tex), linha 4) e o acesso por API ([fundamentacao.tex](../publicacoes/latex/artigo-outlook-v2/sections/fundamentacao.tex), linha 33; PDF p. 3).
- **Pergunta sobre o processo** `[I]`: a ligação entre pré-publicação e versão publicada importa para a junção de registros em obras, e a falta de validação declarada recomenda não tratar os metadados como corretos sem conferir.

## 7. O que não podemos afirmar

- Que o OpenAlex tem cobertura maior, igual ou menor que a do Scopus ou a de outra base: o texto não compara `[V]` (p. 4 declara que falta fazer).
- Que os metadados são completos ou exatos `[V]` (p. 4).
- Que os tamanhos de 2022 valem hoje `[I]`.
- Que o uso atual é sem limite e sem cadastro: o texto descreve 2022 `[I]`.
- Nada sobre a cobertura em computação, em português ou em curadoria de dados `[I]`.

## 8. Cálculos e leituras nossas (`[I]`)

- Se cerca de metade de 209 milhões de obras tinha DOI, da ordem de 100 milhões não tinham. Para essas, juntar registros entre bases depende de outros identificadores ou de título e autor.
- A contagem do projeto (8.729 obras em quatro bases) não pode ser comparada com os totais deste texto: são coisas diferentes (resultado de fórmulas contra tamanho do índice).

## 9. Referências cruzadas

- [Wilkinson et al. (2016), princípios FAIR](Wilkinson-2016-fair.md): dados localizáveis, acessíveis, interoperáveis e reutilizáveis; os identificadores persistentes do OpenAlex vão nessa direção `[I]`.
- [Rauber et al. (2016)](Rauber-2016-citacao-dados-dinamicos.md): recortes reproduzíveis de dados que mudam, caso de um índice atualizado por dia `[I]`.

## 10. Para o autor reler

- p. 4: as limitações, para o texto sobre ameaças à validade das buscas.
- p. 1 e rodapé do PDF: decidir se a referência do artigo continua como pré-publicação do arXiv ou passa a citar a conferência.

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
