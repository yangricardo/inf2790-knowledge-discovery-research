---
titulo: Ficha de leitura: Santoni de Sio e van den Hoven (2018), controle humano significativo
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Santoni de Sio e van den Hoven (2018), controle humano significativo"
description: "Teoria filosófica do \"controle humano significativo\" (condições de tracking e tracing), nascida do debate sobre armas autônomas e estendida a veículos autônomos."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2018.00015/pdf"
  - resource: "https://doi.org/10.3389/frobt.2018.00015"
  - resource: ../referencias-md/SantoniDeSio-2018-meaningful-human-control.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Santoni de Sio e van den Hoven (2018), controle humano significativo

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2018.00015/pdf](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2018.00015/pdf) · **DOI:** [https://doi.org/10.3389/frobt.2018.00015](https://doi.org/10.3389/frobt.2018.00015)
>
> **Texto extraído:** [`referencias-md/SantoniDeSio-2018-meaningful-human-control.md`](../referencias-md/SantoniDeSio-2018-meaningful-human-control.md) (marker-fast; 14 páginas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/SantoniDeSio-2018-meaningful-human-control.pdf`, SHA-256 `74561ba48ca5…`
>
> **Palavras-chave** declaradas pelo artigo: meaningful human control; autonomous weapon systems; responsibility gap; ethics of robotics; responsible innovation in robotics; value-sensitive design in robotics; AI ethics; ethics of autonomous systems · inferidas da leitura: guidance control; tracking; tracing; design requirements; moral responsibility; self-driving cars; armed drones; military operations
<!-- estudo:fim -->

Teoria filosófica do "controle humano significativo" (condições de *tracking* e *tracing*), nascida do debate sobre armas autônomas e estendida a veículos autônomos. A proposta a usa para fundamentar a decisão humana por pessoa nomeada e a responsabilidade rastreável.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Meaningful Human Control over Autonomous Systems: A Philosophical Account*. Filippo Santoni de Sio, Jeroen van den Hoven (TU Delft). *Frontiers in Robotics and AI* 5:15, 28/02/2018 | `[V]` PDF p. 1; Crossref |
| Link (DOI, arXiv ou página oficial) | [DOI 10.3389/frobt.2018.00015](https://doi.org/10.3389/frobt.2018.00015) | `[V]` Crossref, 2026-11-13 |
| PDF local | `../referencias-pdf/SantoniDeSio-2018-meaningful-human-control.pdf` (sha256 no INDEX): PDF do periódico, 14 páginas; a página do PDF coincide com a impressa nas pp. 1-12 | `[V]` |
| Estado da evidência | Artigo revisado por pares (revisores Giovanni Sartor e Thomas Burri, p. 1; recebido em 24/10/2017, aceito em 01/02/2018). Teoria filosófica, sem dados | `[V]` |

## 2. O que foi avaliado

- **Tipo:** análise conceitual. Parte do princípio político de controle humano significativo sobre armas autônomas, constata que falta uma teoria detalhada do que isso significa e propõe uma, baseada no controle por orientação (*guidance control*) de Fischer e Ravizza (resumo, pp. 1-3). Formula o resultado como **requisitos de projeto** (Responsible Innovation e Design for Values; p. 3). `[V]`
- **Duas condições necessárias** (resumo, p. 1):
  - *tracking* (rastreio): o sistema deve responder às razões morais relevantes dos humanos que o projetam e implantam e aos fatos relevantes do ambiente (pp. 6-7);
  - *tracing* (atribuição): o resultado deve ser atribuível a pelo menos um humano da cadeia de projeto e operação que entenda ou possa entender as capacidades do sistema e os efeitos de seu uso, e saiba que outros podem reagir moralmente a ele (pp. 8-9). `[V]`
- **Aplicação:** armas autônomas (pp. 9-11) e, em esboço, direção automatizada (pp. 11-12).

## 3. Os números e o que cada um mede

O artigo não tem números empíricos. Contagens estruturais:

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 2 | Condições necessárias do controle humano significativo (*tracking*, *tracing*) | Argumento filosófico | resumo, p. 1; pp. 6-9 |
| 3 | Ideias que o conceito pretende capturar: estar "no loop" não basta; ter contribuição causal intencional também não basta; formas de responsabilidade jurídica exigem controle mais estrito | Argumento | p. 4 |
| 2 | Diretrizes de projeto: sensibilidade do sistema às razões relevantes (e projeto do ambiente) e projeto das práticas sociais e institucionais | Esboço fora do campo militar | pp. 11-12 |

O limiar de quanta confiabilidade conta como *tracking* fica indefinido: o texto diz só que, na prática, é preciso fixar um limiar razoável por finalidade (p. 7). `[V]`

## 4. O que é comparado

Compara posições do debate (por exemplo, a de Roorda, para quem um bom procedimento de alvo basta, e a de Asaro e outros, para quem uma decisão humana por ataque é necessária; pp. 4 e 10). O texto concorda parcialmente com Roorda: controle não exige proximidade no tempo e no espaço, mas exige condições de *tracing* que os procedimentos oficiais não garantem sozinhos (p. 10). Nada é medido. `[V]`

## 5. Limites declarados pelos autores

- Controle humano significativo é **necessário, mas não suficiente** para um sistema ser moralmente bom: um sistema pode estar sob controle e perseguir fins errados (nota 13, p. 8; p. 11). `[V]`
- Não protege contra controladores humanos mal-intencionados (nota 10, p. 7). `[V]`
- A extensão a sistemas civis é apenas um primeiro esboço, com trabalho futuro (p. 11); o ponto de partida é militar (p. 1). `[V]`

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

- Tipo: posição ou ensaio. Abordagem: sem LLM.
- Não trata de: avaliação.

O estudo propõe uma fundamentação filosófica para o controle humano significativo sobre sistemas autônomos, com base no controle de orientação (guidance control) de Fischer e Ravizza e na noção de rastreamento de Nozick. O material é o debate sobre sistemas de armas autônomas, com extensão para sistemas autônomos civis, como carros autônomos.

### Conclusões do estudo

- Primeira condição necessária: o sistema deve ser capaz de responder, de forma demonstrável e verificável, às razões morais humanas relevantes. (p. 7: «In order to be under meaningful human control, a decision-making system should demonstrably and verifiably be responsive to the human moral reasons relevant in the circumstances»)
- Segunda condição necessária: as ações e estados do sistema devem ser rastreáveis até uma compreensão moral adequada de pelo menos uma pessoa humana que o projeta ou usa. (p. 9: «in order for a system to be under meaningful human control, its actions/states should be traceable to a proper moral understanding on the part of one or more relevant human persons»)
- Recomenda duas diretrizes gerais de projeto derivadas da análise, uma para cada condição. (p. 11: «Based on our analysis of meaningful human control, we propose the following two general design guidelines»)
- Em tese, sistemas de armas com alto grau de autonomia podem continuar sob controle humano significativo. (p. 11: «In conclusion, whereas our philosophical analysis offers support to the political concerns of critics of autonomous weapon systems, it also leaves open the conceptual possibility that future weapon systems with a high …»)

### Subpergunta 1: tarefas e automação

- O texto defende que níveis mais altos de autonomia dos sistemas podem e devem ser combinados com controle e responsabilidade humanos. (p. 2: «We argue that higher levels of autonomy of systems can and should be combined with human control and responsibility»)
- O texto diz que é preciso entender a distribuição ideal de tarefas entre humanos e robôs, do ponto de vista funcional. (p. 12: «Not only do we need to understand what the ideal distribution of tasks between humans and robots is, from a functional point of view»)

### Subpergunta 2: arquiteturas

- O texto diz que as mesmas ideias valem para decisões automatizadas com IA que funciona por aprendizado de máquina em um ambiente de dados. (p. 5: «The ideas developed here apply equally to automated decision-making on the basis of advanced AI working via Machine Learning in a data environment»)
- Segundo o texto, outro trabalho relata, como caso alegado, que sistemas de aprendizado de máquina confundiram tanques amigos e inimigos porque o conjunto de treinamento tinha muitas imagens de tanques inimigos com nuvens e de tanques amigos com céu limpo. (p. 7: «More recently, the use of machine-learning systems has allegedly led to misclassification of enemy and friendly tanks because the training set had many images of enemy tanks with clouds and many of friendly tanks with …»)

### Subpergunta 3: papel das pessoas

- Usuários e operadores envolvidos na implantação do sistema têm a chamada responsabilidade de meta-tarefa: a obrigação de checar se o sistema é responsivo. (p. 9: «In general, users and operators who are somehow related to the loop (in or on, or half in) or otherwise involved in the deployment of the system have a so-called meta-task responsibility, i.e. an obligation to check …»)
- Mesmo com obrigação legal imposta aos comandantes, o sistema pode sair do controle humano significativo se eles não perceberem a responsabilidade pelas ações. (p. 10: «In other words, no matter how strict the legal obligation is that is imposed on commanders to take responsibility for the behavior of autonomous systems, the system may not be under meaningful human control if …»)
- O rastreamento é componente essencial do controle humano significativo, porque exige pessoas capazes e motivadas a agir. (p. 10: «Tracing is an essential component of meaningful human control over a system, because it requires that there always are individual humans along the chain who are capable and motivated to take active steps»)

### Subpergunta 4: qualidade e proveniência

- O sistema deve ser projetado para que o resultado de suas operações possa sempre ser rastreado até pelo menos um humano na cadeia de projeto e operação. (p. 1: «second, a “tracing” condition, according to which the system should be designed in such a way as to grant the possibility to always trace back the outcome of its operations to at least one human along the chain of …»)
- Segundo o texto, outro trabalho mostra que um classificador de lobos, se visse um husky na neve, o classificaria como lobo, porque seguia a cor e a textura do fundo. (p. 8: «If it were presented with a husky in the snow, it would have classified it as a wolf, since it was tracking the color and texture of the background, not the features of the animal»)
- O controle humano significativo não basta para que o comportamento do sistema seja moralmente adequado. (p. 11: «That means that meaningful human control is not a sufficient condition for morally appropriate behavior of a robotic systems»)

### Subpergunta 6: lacunas

- O texto aponta como problema que formuladores de políticas e projetistas técnicos não têm uma teoria detalhada do que é controle humano significativo. (p. 3: «policy-makers and technical designers lack a detailed theory of what “meaningful human control” exactly means»)
- Sem uma teoria abrangente, o texto diz que é difícil avaliar como o controle humano significativo pode ser projetado e alcançado. (p. 4: «However, we think that in the absence of an adequate comprehensive account of what meaningful human control is, it is difficult to assess how meaningful human control can be designed for and achieved»)
- O texto diz que a teoria geral de projeto para controle humano significativo ainda está nas primeiras linhas. (p. 11: «In line with this program, in this last section we start brushing the first strokes of a general theory of design for meaningful human control over autonomous systems»)

### Limites

- O próprio texto diz que o controle humano significativo é necessário, mas não basta, para um sistema ser moralmente ou socialmente bom. (p. 8: «Meaningful human control is a necessary but not sufficient condition for a system to be morally or societally good»)
- Mesmo concordando que o rastreamento é condição necessária, ainda é possível discordar se ele se realiza em certas circunstâncias. (p. 8: «So, even by agreeing on tracking being a necessary condition for meaningful human control, it is still possible to disagree on whether tracking is realized under specific circumstances»)
- A possibilidade de controle humano significativo em sistemas de alta autonomia só existe se houver avanços técnicos e institucionais e se o uso for restrito a operações adequadas. (p. 11: «provided that a series of technical and institutional advancements are realized, and their use is properly constrained to the right kind of operations»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
