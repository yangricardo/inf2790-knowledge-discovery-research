---
titulo: "Ficha de leitura: Noy e McGuinness (2001), Ontology Development 101"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Noy e McGuinness (2001), Ontology Development 101"
description: "Tutorial de 25 páginas (relatório técnico de Stanford) que propõe um processo iterativo de sete passos para construir uma primeira ontologia, com o exemplo de vinhos e comida no Protégé-2000;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://protege.stanford.edu/publications/ontology_development/ontology101.pdf"
  - resource: ../referencias-md/Noy-2001-ontology-development-101.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Noy e McGuinness (2001), Ontology Development 101

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://protege.stanford.edu/publications/ontology_development/ontology101.pdf](https://protege.stanford.edu/publications/ontology_development/ontology101.pdf)
>
> **Texto extraído:** [`referencias-md/Noy-2001-ontology-development-101.md`](../referencias-md/Noy-2001-ontology-development-101.md) (marker-fast; 25 páginas, 8 tabelas, 11 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Noy-2001-ontology-development-101.pdf`, SHA-256 `f7b4ecf125ca…`
>
> **Palavras-chave** inferidas da leitura: Ontology development; Competency questions; class hierarchy; Slot cardinality; Domain and range; Knowledge-Engineering Methodology; class cycles; domain knowledge
<!-- estudo:fim -->

Tutorial de 25 páginas (relatório técnico de Stanford) que propõe um processo iterativo de sete passos para construir uma primeira ontologia, com o exemplo de vinhos e comida no Protégé-2000; é a referência clássica, citada por Alharbi et al. e por Hogan et al., para o passo de definir escopo por questões de competência e para o vocabulário classes, propriedades e facetas.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | Natalya F. Noy e Deborah L. McGuinness (Stanford University). *Ontology Development 101: A Guide to Creating Your First Ontology*. Stanford Knowledge Systems Laboratory, relatório técnico KSL-01-05, 2001 | `[V]` PDF p. 1; relatório citado em Alharbi et al., PDF p. 18 |
| Link (DOI, arXiv ou página oficial) | [PDF no site do Protégé](https://protege.stanford.edu/publications/ontology_development/ontology101.pdf). Sem DOI | `[V]` INDEX |
| PDF local | `../referencias-pdf/Noy-2001-ontology-development-101.pdf` (sha256 no INDEX) | `[V]` |
| Estado da evidência | literatura cinzenta (relatório técnico/tutorial); licença não consultada `[NV]` | `[V]` PDF p. 1 |

## 2. O que foi avaliado

**Nada foi avaliado empiricamente.** O guia é um tutorial: usa uma ontologia de vinhos e comida, adaptada de uma base de conhecimento do sistema CLASSIC, para ilustrar decisões de modelagem no Protégé-2000 (PDF pp. 2, 4-12) `[V]`. As próprias autoras dizem que não existe uma metodologia única e correta de projeto de ontologias e que não tentaram definir uma; as ideias são as que acharam úteis na própria experiência (PDF p. 3) `[V]`.

O que o guia descreve:

- **Regras fundamentais (PDF p. 4):** (1) não há um único modo correto de modelar um domínio; a melhor solução depende da aplicação e das extensões previstas; (2) o desenvolvimento é necessariamente iterativo; (3) os conceitos devem ficar próximos dos objetos e relações do domínio (substantivos e verbos) `[V]`.
- **Os sete passos (PDF pp. 5-12):** 1) determinar domínio e escopo; 2) considerar o reúso de ontologias existentes; 3) enumerar os termos importantes; 4) definir as classes e a hierarquia; 5) definir as propriedades das classes (*slots*); 6) definir as facetas dos *slots* (cardinalidade, tipo de valor, domínio e alcance); 7) criar instâncias `[V]`.
- **Passo 1 e questões de competência (PDF p. 5):** responder quatro perguntas (qual o domínio; para que se usará; que tipos de pergunta a informação deve responder; quem usará e quem manterá). Uma forma de determinar o escopo é esboçar uma lista de questões que uma base de conhecimento baseada na ontologia deve poder responder, as *competency questions* (de Gruninger e Fox, 1995). Servem como *litmus test* mais adiante (a ontologia tem informação suficiente? pede nível de detalhe ou área específica?); são um esboço, não precisam ser exaustivas. O guia dá sete CQs de exemplo no domínio de vinhos `[V]`.
- **Uso posterior das CQs:** o Passo 5 lembra que só as classes não bastam para responder às CQs do Passo 1 (PDF p. 8), e o guia usa as CQs para decidir o que é instância: os conceitos mais específicos que constituem respostas às CQs são bons candidatos a indivíduos (PDF p. 18) `[V]`.
- **Reúso (PDF pp. 5-6):** quase sempre vale ver o que outros fizeram; o reúso pode ser requisito quando o sistema interage com outras aplicações que já adotaram ontologias ou vocabulários controlados; o formalismo pouco importa porque a tradução costuma ser simples; bibliotecas de ontologias reutilizáveis existem. O exemplo, porém, assume que não há ontologia relevante e começa do zero `[V]`.
- **Orientações de modelagem (PDF pp. 12-19):** hierarquia como relação *é-um*, transitividade, sinônimos não são classes distintas, evitar ciclos, irmãos no mesmo nível de generalidade, de dois a uma dúzia de subclasses diretas por classe como regra prática, decisão classe × instância (PDF pp. 12-18); mais detalhes de propriedades (PDF p. 20) e convenções de nomes (PDF pp. 21-23) `[V]`.
- **Avaliação (PDF pp. 4, 23):** depois de uma versão inicial, a ontologia é avaliada e depurada **usando-a em aplicações ou métodos de solução de problemas, ou discutindo-a com especialistas**; o projeto iterativo continua por todo o ciclo de vida. A seção 7 menciona o Chimaera, que verifica a correção lógica e diagnostica erros comuns de projeto. A conclusão afirma que a qualidade só se avalia usando a ontologia nas aplicações para as quais foi feita `[V]`.
- **Ontologia e base de conhecimento (PDF p. 3):** uma ontologia somada a um conjunto de instâncias de suas classes constitui uma **base de conhecimento**; a fronteira é tênue `[V]`.

## 3. Os números e o que cada um mede

O guia não tem resultados numéricos. As únicas contagens são as do próprio método e uma regra prática.

| Número | O que mede (definição) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 7 passos | passos do processo proposto | guia | PDF pp. 5-12 |
| 3 regras fundamentais | regras de projeto citadas ao longo do guia | guia | PDF p. 4 |
| 4 perguntas de escopo | domínio, uso, tipos de pergunta, quem usa e mantém | Passo 1 | PDF p. 5 |
| 7 CQs de exemplo | questões que a base de vinhos deveria responder | exemplo | PDF p. 5 |
| entre 2 e uma dúzia | quantidade usual de subclasses diretas em ontologias bem estruturadas; menos de 2 ou mais de 12 sugere problema ou categorias intermediárias | regra prática das autoras, sem evidência apresentada | PDF p. 14 |
| 3 abordagens de hierarquia | descendente, ascendente e combinada (nenhuma é intrinsecamente melhor; a combinada costuma ser a mais fácil) | Passo 4 | PDF pp. 6-7 |

## 4. O que é comparado

Nada é comparado empiricamente. Há duas comparações conceituais:

- **Três modos de montar a hierarquia** (descendente, ascendente e combinado); a escolha depende da visão pessoal do domínio (PDF pp. 6-7) `[V]`.
- **Projeto de ontologia × projeto de classes em programação orientada a objetos:** a programação gira em torno de métodos e decisões operacionais; o projetista de ontologia decide por propriedades estruturais (PDF p. 2) `[V]`.

## 5. Limites declarados pelos autores

- Não há metodologia única e correta; o guia é um ponto de partida, não cobre todas as questões, e indica outros métodos nas referências (PDF pp. 2-3, 23) `[V]`.
- Foi escrito para sistemas declarativos baseados em *frames* (PDF p. 23) `[V]`.
- Não existe ontologia única e correta para um domínio; duas pessoas projetariam ontologias diferentes (PDF p. 23) `[V]`.
- A afirmação central sobre avaliação: a prova está no uso. Em palavras das autoras, "the proof is in the pudding" (PDF p. 23) `[V]`.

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

- Tipo: guia ou norma. Abordagem: sem LLM.

O guia ensina a desenvolver a primeira ontologia por um método iterativo: definir domínio e escopo, reusar fontes existentes, enumerar termos, criar classes, slots, facetas e instâncias. O material é um exemplo didático de ontologia de vinhos e comidas, com o editor Protégé-2000, sem dados experimentais.

### Conclusões do estudo

- Não há uma ontologia correta para cada domínio; a qualidade só se avalia usando a ontologia nas aplicações para que foi feita. (p. 23: «The proof is in the pudding”—we can assess the quality of our ontology only by using it in applications for which we designed it.»)
- Recomenda-se começar pela definição de domínio e escopo, usando perguntas de competência como teste. (p. 5: «We suggest starting the development of an ontology by defining its domain and scope.»)
- A modelagem depende da aplicação pretendida e do grau de detalhe; o desenvolvimento é iterativo. (p. 4: «That is, deciding what we are going to use the ontology for, and how detailed or general the ontology is going to be will guide many of the modeling decisions down the road.»)

### Subpergunta 1: tarefas e automação

- O sistema de aquisição de conhecimento poderia preencher sozinho o valor da relação inversa, garantindo a consistência da base. (p. 20: «The knowledge-acquisition system could then automatically fill in the value for the inverse relation insuring consistency of the knowledge base.»)
- Valores padrão dos slots são preenchidos automaticamente quando uma nova instância é criada. (p. 21: «new instance of a class containing this slot is created, the system fills in the default value automatically»)

### Subpergunta 2: arquiteturas

- Para o guia, a ontologia é uma descrição formal e explícita dos conceitos de um domínio. (p. 3: «For the purposes of this guide an ontology is a formal explicit description of concepts in a domain»)
- A melhor modelagem depende quase sempre da aplicação pretendida e das extensões previstas. (p. 4: «The best solution almost always depends on the application that you have in mind and the extensions that you anticipate.»)
- O guia descreve uma metodologia de desenvolvimento de ontologias para sistemas declarativos baseados em frames. (p. 23: «In this guide, we have described an ontology-development methodology for declarative frame-based systems.»)

### Subpergunta 3: papel das pessoas

- Se quem mantém a ontologia descreve o domínio numa língua diferente da dos usuários, pode ser preciso um mapeamento entre as línguas. (p. 5: «If the people who will maintain the ontology describe the domain in a language that is different from the language of the ontology users, we may need to provide the mapping between the»)
- Depois de uma versão inicial, a ontologia pode ser depurada também discutindo-a com especialistas do domínio. (p. 4: «After we define an initial version of the ontology, we can evaluate and debug it by using it in applications or problem-solving methods or by discussing it with experts»)

### Subpergunta 4: qualidade e proveniência

- Declarar classes como disjuntas permite ao sistema validar melhor a ontologia. (p. 20: «Specifying that classes are disjoint enables the system to validate the ontology better.»)
- Segundo o texto, outro trabalho (Chimaera) faz uma verificação de correção lógica da ontologia e diagnóstico de erros comuns de modelagem. (p. 23: «The analysis that Chimaera performs includes both a check for logical correctness of an ontology and diagnostics of common ontology-design»)
- O texto recomenda registrar a decisão de modelagem na documentação, em benefício de quem olhar a ontologia. (p. 20: «we should record such design decision in the documentation for the benefit of the users who will be looking at this ontology»)

### Subpergunta 5: avaliação

- As perguntas de competência servem de teste posterior: a ontologia deve ter informação para respondê-las. (p. 5: «These questions will serve as the litmus test later: Does the ontology contain enough information to answer these types of questions?»)
- A qualidade da ontologia só se avalia usando-a nas aplicações para que foi feita. (p. 23: «The proof is in the pudding”—we can assess the quality of our ontology only by using it in applications for which we designed it.»)

### Subpergunta 6: lacunas

- O texto prevê que, com mais ontologias geradas e reusadas, haverá mais ferramentas para analisá-las. (p. 23: «As more ontologies are generated and reused, more tools will be available to analyze ontologies.»)
- O guia cobre apenas o básico e não trata de muitos tópicos avançados nem de metodologias alternativas. (p. 23: «We have tried to address the very basics of ontology development and have not discussed many of the advanced topics or alternative methodologies for ontology development.»)

### Limites

- O guia não cobre todos os problemas de modelagem nem todas as propriedades do domínio. (p. 2: «It is impossible to cover all the issues that an ontology developer may need to grapple with and we are not trying to address all of them in this guide.»)
- O guia não define nem tenta definir uma única metodologia de desenho de ontologias. (p. 3: «Finally, there is no single correct ontology-design methodology and we did not attempt to define one.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
