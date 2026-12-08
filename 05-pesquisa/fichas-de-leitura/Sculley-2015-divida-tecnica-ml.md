---
titulo: "Ficha de leitura: Sculley et al. (2015), dívida técnica oculta em sistemas de aprendizado de máquina"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Sculley et al. (2015), dívida técnica oculta em sistemas de aprendizado de máquina"
description: "Texto de posição de engenheiros do Google, publicado no NeurIPS, que usa a metáfora da dívida técnica para listar riscos de manutenção de sistemas de aprendizado de máquina em produção."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://proceedings.neurips.cc/paper_files/paper/2015/file/86df7dcfd896fcaf2674f757a2463eba-Paper.pdf"
  - resource: ../referencias-md/Sculley-2015-divida-tecnica-ml.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Sculley et al. (2015), dívida técnica oculta em sistemas de aprendizado de máquina

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://proceedings.neurips.cc/paper_files/paper/2015/file/86df7dcfd896fcaf2674f757a2463eba-Paper.pdf](https://proceedings.neurips.cc/paper_files/paper/2015/file/86df7dcfd896fcaf2674f757a2463eba-Paper.pdf)
>
> **Texto extraído:** [`referencias-md/Sculley-2015-divida-tecnica-ml.md`](../referencias-md/Sculley-2015-divida-tecnica-ml.md) (marker-fast; 9 páginas, 1 tabela) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Sculley-2015-divida-tecnica-ml.pdf`, SHA-256 `1a67da09a8bd…`
<!-- estudo:fim -->

Texto de posição de engenheiros do Google, publicado no NeurIPS, que usa a metáfora da dívida técnica para listar riscos de manutenção de sistemas de aprendizado de máquina em produção. Está na pesquisa por um trecho: a dependência de dados instável e a cópia versionada como mitigação, usadas para justificar que o painel da prova de conceito (PoC) CuradorIA Emendas leia uma cópia datada dos dados, e não o banco do ETL (extração, transformação e carga). O estudo trata de entradas de modelos; levar o trecho para um painel é analogia nossa.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título e autores | *Hidden Technical Debt in Machine Learning Systems*. D. Sculley, Gary Holt, Daniel Golovin, Eugene Davydov, Todd Phillips, Dietmar Ebner, Vinay Chaudhary, Michael Young, Jean-François Crespo e Dan Dennison (Google) | `[V]` PDF p. 1 |
| Veículo e ano | *Advances in Neural Information Processing Systems* 28 (NeurIPS, na época NIPS), 2015, p. 2494-2502; 9 páginas | `[V]` (metadado do PDF nomeia o NeurIPS; 9 páginas); `[D]` ano, volume e paginação, do [índice dos PDFs](../referencias-pdf/INDEX.md) |
| Link (DOI, arXiv ou página oficial) | [PDF nos anais do NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2015/file/86df7dcfd896fcaf2674f757a2463eba-Paper.pdf); o índice local registra que não há DOI | `[V]` (endereço); `[NV]` (existência de DOI, não pesquisada) |
| PDF local | `../referencias-pdf/Sculley-2015-divida-tecnica-ml.pdf` (fora do git; sha256 no INDEX, início conferido) | `[V]` |
| Estado da evidência | Artigo em anais de conferência. Não tem experimento, base de dados nem medida; o PDF não descreve revisão por pares | `[V]` pp. 1-9 (ausência); `[NV]` (revisão) |
| Leitura | Texto extraído lido por inteiro (9 páginas); a Figura 1 (p. 4), que a extração transformou em tabela quebrada, foi lida na página renderizada | `[V]` |

## 2. O que foi avaliado

- **Nada é medido.** Não há base de dados, sistemas comparados, métrica nem execuções `[V]` (ausência no texto).
- **Objetivo declarado.** Não propor algoritmo novo, e sim chamar a atenção da comunidade para trocas difíceis de longo prazo, com foco em interações e interfaces no nível do sistema `[D]` p. 1.
- **Método.** Reflexão a partir da prática dos autores; os agradecimentos falam em lições aprendidas no dia a dia `[D]` p. 8. Não há protocolo de coleta nem de seleção dos casos `[V]` (ausência).
- **Riscos tratados:**

| Grupo | Exemplos | Página |
|---|---|---|
| Erosão de fronteiras | emaranhamento (mudar qualquer coisa muda tudo, princípio CACE), cascatas de correção, consumidores não declarados | pp. 2-3 `[V]` |
| Dependências de dados | instáveis, pouco aproveitadas, falta de análise estática | pp. 3-4 `[V]` |
| Laços de realimentação | diretos e ocultos | p. 4 `[V]` |
| Antipadrões de sistema | código de cola, emaranhado de preparação de dados, ramos experimentais mortos, dívida de abstração, maus cheiros de projeto | pp. 4-6 `[V]` |
| Configuração | seis princípios para um sistema de configuração | p. 6 `[V]` |
| Mundo externo | limiares fixos, monitoramento e testes | p. 7 `[V]` |
| Outras dívidas | teste de dados, reprodutibilidade, gestão de processos, cultura | pp. 7-8 `[V]` |

## 3. Os números e o que cada um mede

Nenhum número do artigo é resultado de medida feita nele.

| Número | O que é | Condição | Onde (página) |
|---|---|---|---|
| **5% e 95%** | Parcelas de código de aprendizado (no máximo) e de código de cola (no mínimo) que um sistema maduro pode acabar tendo | afirmação hipotética, sem medida nem amostra | p. 5 `[V]` |
| US$ 465 milhões em 45 minutos | Perda da Knight Capital, exemplo do risco de ramos experimentais obsoletos; o texto diz que a causa foi aparentemente essa | caso de terceiro, com referência à SEC (órgão regulador do mercado dos EUA) | p. 5 `[V]` |
| 1992 | Ano em que Ward Cunningham introduziu a metáfora da dívida técnica | citação | p. 1 `[V]` |

### Figura 1, lida na página renderizada

`[V]` p. 4: nove caixas rotuladas "Configuration", "Data Collection", "Data Verification", "Machine Resource Management", "Serving Infrastructure", "Monitoring", "Feature Extraction", "Analysis Tools" e "Process Management Tools", em torno de uma pequena caixa preta, "ML Code". A legenda diz que só uma fração pequena de um sistema real é código de aprendizado e que a infraestrutura em volta é vasta e complexa. `[I]` É um desenho ilustrativo, sem escala, eixo ou fonte de dados; o tamanho das caixas não é medida. A figura é desenho do próprio PDF, sem imagem extraída, e o texto em Markdown a mostra como tabela com rótulos fora de ordem.

## 4. O que é comparado

Não há comparação experimental `[V]`. Há contrastes qualitativos:

- Software tradicional contra sistema com aprendizado: fronteiras fortes de abstração ajudam a manutenção, mas são difíceis de impor quando o comportamento desejado depende de dados externos (p. 2) `[V]`.
- Dependência de código contra dependência de dados: a primeira pode ser identificada por análise estática (compiladores e ligadores); para a segunda faltam ferramentas equivalentes (pp. 3-4) `[V]`.
- Mitigação contra custo: cópia versionada de um sinal contra defasagem e manutenção de várias versões (p. 3); solução própria contra pacote genérico cercado de código de cola (p. 5) `[V]`.

## 5. Limites declarados pelos autores

O texto não tem seção de limites `[V]`. Há reservas em frases soltas:

- Os maus cheiros de sistemas de aprendizado são indicadores subjetivos, e não regras (p. 6) `[V]`.
- As sugestões de monitoramento são pontos de partida, e a checagem de viés de predição não é um teste completo (p. 7) `[V]`.
- A metáfora da dívida não fornece métrica estrita que se acompanhe no tempo (p. 8) `[V]`.
- Versionar tem custo próprio: defasagem possível e várias versões a manter (p. 3) `[V]`.
- Reprodutibilidade estrita é difícil por causa de algoritmos aleatórios, paralelismo, condições iniciais e interação com o mundo externo (p. 8) `[V]`.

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
