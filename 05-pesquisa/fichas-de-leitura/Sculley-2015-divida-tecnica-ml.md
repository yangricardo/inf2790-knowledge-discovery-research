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
>
> **Palavras-chave** inferidas da leitura: technical debt; glue code; feedback loops; Configuration Debt; undeclared consumers; Data Dependencies; Entanglement; boundary erosion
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

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: posição ou ensaio. Abordagem: não se aplica.

O artigo argumenta, com base na experiência interna de engenharia do Google, que sistemas de aprendizado de máquina acumulam dívida técnica oculta e custos altos de manutenção. Descreve fatores de risco específicos de ML e padrões de projeto problemáticos, sem propor algoritmo novo nem experimento.

### Conclusões do estudo

- Recomenda cultura de equipe que valorize remover funcionalidades, reduzir complexidade e monitorar, no mesmo grau em que se valoriza a acurácia. (p. 8: «It is important to create team cultures that reward deletion of features, reduction of complexity, improvements in reproducibility, stability, and monitoring to the same degree that improvements in accuracy are valued»)
- Soluções de pesquisa que ganham pouca acurácia ao custo de muita complexidade raramente são boa prática. (p. 8: «Research solutions that provide a tiny accuracy benefit at the cost of massive increases in system complexity are rarely wise practice»)
- Engenheiros e pesquisadores precisam estar cientes da dívida técnica em ML. (p. 8: «Perhaps the most important insight to be gained is that technical debt is an issue that engineers and researchers both need to be aware of»)

### Subpergunta 1: tarefas e automação

- Ferramentas de análise estática de dependências de dados são raras, mas são essenciais para checar erros e rastrear consumidores. (p. 4: «Tools for static analysis of data dependencies are far less common, but are essential for error checking, tracking down consumers, and enforcing migration and updates»)
- Monitoramento ao vivo com resposta automática é apontado como crítico para a confiabilidade de longo prazo. (p. 7: «Comprehensive live monitoring of system behavior in real time combined with automated response is critical for long-term system reliability»)
- Depender de intervenção humana em alertas é uma estratégia que pode ser frágil em problemas urgentes. (p. 7: «Relying on human intervention in response to alert pages is one strategy, but can be brittle for time-sensitive issues»)

### Subpergunta 2: arquiteturas

- Código de cola torna o sistema preso às particularidades de um pacote específico. (p. 5: «Glue code is costly in the long term because it tends to freeze a system to the peculiarities of a specific package»)
- Pode ser mais barato criar uma solução nativa e limpa do que reutilizar um pacote genérico. (p. 5: «it may be less costly to create a clean native solution rather than re-use a generic package»)
- Combinar modelos em conjunto cria forte emaranhamento: melhorar um componente pode piorar a acurácia do sistema. (p. 2: «Relying on the combination creates a strong entanglement: improving an individual component model may actually make the system accuracy worse»)
- Uma estratégia contra o código de cola é envolver pacotes caixa-preta em APIs comuns. (p. 5: «An important strategy for combating glue-code is to wrap black-box packages into common API’s»)

### Subpergunta 3: papel das pessoas

- Equipes híbridas, com engenheiros e pesquisadores juntos, podem reduzir bastante o atrito entre pesquisa e engenharia. (p. 5: «A hybrid research approach where engineers and researchers are embedded together on the same teams (and indeed, are often the same people) can help reduce this source of friction significantly»)
- Separação rígida entre pesquisa e engenharia de ML pode atrapalhar a saúde do sistema a longo prazo. (p. 8: «There is sometimes a hard line between ML research and engineering, but this can be counter-productive for long-term system health»)

### Subpergunta 4: qualidade e proveniência

- Sem controle de acesso, consumidores não declarados podem usar a saída de um modelo em silêncio. (p. 2: «Without access controls, some of these consumers may be undeclared, silently using the output of a given model as an input to another system»)
- Para dependências de dados instáveis, uma defesa comum é guardar uma cópia versionada do sinal. (p. 3: «One common mitigation strategy for unstable data dependencies is to create a versioned copy of a given signal»)
- Reprodutibilidade estrita é difícil em sistemas reais, por causa de algoritmos aleatórios. (p. 8: «designing real-world systems to allow for strict reproducibility is a task made difficult by randomized algorithms»)
- Configurações devem passar por revisão de código completa e ser guardadas em repositório. (p. 6: «Configurations should undergo a full code review and be checked into a repository»)

### Subpergunta 5: avaliação

- Testes unitários e de ponta a ponta são úteis, mas não bastam como evidência de que o sistema funciona num mundo que muda. (p. 7: «Unit testing of individual components and end-to-end tests of running systems are valuable, but in the face of a changing world such tests are not sufficient»)
- Um time que ainda anda rápido não é, por si só, prova de baixa dívida ou de boas práticas. (p. 8: «Simply noting that a team is still able to move quickly is not in itself evidence of low debt or good practices»)
- O texto afirma que a dívida técnica é metáfora útil, mas não oferece métrica estrita que acompanhe o sistema no tempo. (p. 8: «Technical debt is a useful metaphor, but it unfortunately does not provide a strict metric that can be tracked over time»)

### Subpergunta 6: lacunas

- Para aprendizado distribuído, faltam abstrações amplamente aceitas. (p. 5: «For distributed learning in particular, there remains a lack of widely accepted abstractions»)
- Desenvolver ferramentas para recuperar incidentes de produção é apontado como crítico. (p. 8: «Developing tooling to aid recovery from production incidents is also critical»)
- Não é óbvio o que monitorar, porque invariantes testáveis nem sempre são claros em sistemas que se adaptam. (p. 7: «The key question is: what to monitor? Testable invariants are not always obvious given that many ML systems are intended to adapt over time»)

### Limites

- O artigo não propõe algoritmos novos de ML; busca aumentar a consciência sobre os trade-offs difíceis na prática. (p. 1: «This paper does not offer novel ML algorithms, but instead seeks to increase the community’s awareness of the difficult tradeoffs»)
- Checar se a distribuição de rótulos previstos bate com a observada não é teste completo, pois um modelo nulo também passa. (p. 7: «In a system that is working as intended, it should usually be the case that the distribution of predicted labels is equal to the distribution of observed labels. This is by no means a comprehensive test»)
- Versionar sinais tem custos próprios, como defasagem e manutenção de várias versões ao mesmo tempo. (p. 3: «Versioning carries its own costs, however, such as potential staleness and the cost to maintain multiple versions of the same signal over time»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
