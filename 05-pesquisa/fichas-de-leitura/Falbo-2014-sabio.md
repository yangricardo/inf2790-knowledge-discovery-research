---
titulo: "Ficha de leitura: Falbo (2014), SABiO"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Falbo (2014), SABiO"
description: "Artigo de 14 páginas que apresenta a versão 2.0 do SABiO, método para construir ontologias de domínio que separa a ontologia de referência (modelo conceitual) da operacional (versão para máquina) e…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://ceur-ws.org/Vol-1301/ontocomodise2014_2.pdf"
  - resource: ../referencias-md/Falbo-2014-sabio.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Falbo (2014), SABiO

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://ceur-ws.org/Vol-1301/ontocomodise2014_2.pdf](https://ceur-ws.org/Vol-1301/ontocomodise2014_2.pdf)
>
> **Texto extraído:** [`referencias-md/Falbo-2014-sabio.md`](../referencias-md/Falbo-2014-sabio.md) (marker-fast; 14 páginas, 1 tabela) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Falbo-2014-sabio.pdf`, SHA-256 `f1f13415d9e6…`
>
> **Palavras-chave** declaradas pelo artigo: ontology engineering; domain ontology; ontology development
<!-- estudo:fim -->

Artigo de 14 páginas que apresenta a versão 2.0 do SABiO, método para construir ontologias de domínio que separa a ontologia de referência (modelo conceitual) da operacional (versão para máquina) e inclui projeto, implementação e teste dirigido por questões de competência; é a base teórica do SABiOx e do rigor de modelagem da proposta.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | Ricardo de Almeida Falbo (NEMO, UFES). *SABiO: Systematic Approach for Building Ontologies*. 1st Joint Workshop ONTO.COM / ODISE on Ontologies in Conceptual Modeling and Information Systems Engineering (FOIS 2014), CEUR-WS vol. 1301, 2014 | `[V]` PDF p. 1; INDEX |
| Link (DOI, arXiv ou página oficial) | [PDF no CEUR-WS](https://ceur-ws.org/Vol-1301/ontocomodise2014_2.pdf) e [volume 1301](https://ceur-ws.org/Vol-1301/). Sem DOI | `[V]` INDEX |
| PDF local | `../referencias-pdf/Falbo-2014-sabio.pdf` (sha256 no INDEX) | `[V]` |
| Estado da evidência | artigo de workshop publicado no CEUR-WS; o PDF não informa o processo de revisão `[NV]` | `[V]` PDF p. 1 |

## 2. O que foi avaliado

**O artigo não avalia o método**; descreve o SABiO 2.0 e o compara por escrito com o NeOn. Na conclusão, diz que a versão foi usada pela primeira vez para construir a ROoST (ontologia de referência em teste de software) e uma ontologia operacional derivada, que em geral funcionou bem, em especial o processo de reúso, e que o editor OLED ajudou a gerar OWL a partir do OntoUML (PDF p. 13) `[V]`. Os próprios autores pedem mais retorno de uso (ver seção 5).

O que o artigo descreve:

- **Cinco fases do processo de desenvolvimento (PDF p. 2):** identificação do propósito e elicitação de requisitos; captura e formalização da ontologia; projeto; implementação; teste. Os **processos de apoio** correm em paralelo (PDF p. 9): aquisição de conhecimento, documentação, gestão de configuração, avaliação e reúso. O método **não prescreve** um modelo de ciclo de vida; recomenda desenvolvimento **incremental e iterativo** (PDF p. 2) `[V]`.
- **Dois tipos de ontologia de domínio (PDF pp. 1-2):** a de **referência** é uma especificação independente de solução, com o objetivo de descrever o domínio da melhor forma possível, para comunicação, aprendizado e solução de problemas; a **operacional** é a versão legível por máquina, projetada para garantir propriedades computacionais desejáveis. Quem quer só a de referência executa apenas as primeiras atividades; quem quer a operacional executa o processo todo (PDF p. 2) `[V]`.
- **Papéis (PDF p. 3):** especialista de domínio, usuário da ontologia, engenheiro de ontologia (responsável pela referência), projetista, programador e testador de ontologia; um trabalhador pode ter vários papéis (projetista e programador costumam ser a mesma pessoa) `[V]`.
- **Requisitos e CQs (PDF p. 4):** requisitos funcionais (conteúdo) escritos como questões de competência; as CQs definem o escopo e dão uma forma de avaliar. Requisitos não funcionais em três grupos: atributos de qualidade da ontologia (desempenho de raciocínio, disponibilidade, usabilidade, manutenibilidade), requisitos de projeto (processo, implementação, entrega, consenso) e requisitos ligados aos usos pretendidos (fontes de conhecimento, interoperabilidade) `[V]`.
- **Captura e formalização (PDF pp. 5-7):** análise ontológica à luz de uma ontologia de fundamentação (UFO), com OntoUML como linguagem sugerida; axiomas primeiro em linguagem natural, depois formalizados (lógica de primeira ordem, OCL); **formalizar não é implementar** (PDF p. 6) `[V]`.
- **Projeto e implementação (PDF pp. 7-8):** o projeto traduz a especificação conceitual em especificação de projeto, considerando requisitos não funcionais tecnológicos e o ambiente; ontologias *pesadas* (muito expressivas) dão origem a *leves* porque as linguagens operacionais são menos expressivas `[V]`.
- **Teste (PDF p. 8):** verificação e validação **dinâmicas** do comportamento da ontologia operacional num conjunto finito de casos de teste, contra o comportamento esperado das CQs; teste de caixa-preta principalmente. **Caso de teste = CQ implementada como consulta no ambiente de implementação + dados de instanciação (entrada) + resultado esperado (saída).** Três atividades: teste de subontologia, de integração e da ontologia completa; nesta última entram testes de estresse, recuperação e desempenho de inferência; a validação em aplicações reais cabe aos usuários `[V]`.
- **Avaliação (PDF pp. 11-12):** **verificação** (a ontologia está sendo construída corretamente: critérios de qualidade como competência, clareza, coerência, consistência e compromisso ontológico mínimo; padrões e processos aplicados) e **validação** (é a ontologia certa: especialistas e usuários). Na ontologia de referência, a verificação se faz por julgamento de especialistas e por uma **tabela que indica quais elementos (conceitos, relações, axiomas) respondem a cada CQ**, que também serve de rastreabilidade para gestão de mudanças; a validação se faz também por **tabela de instanciação** com situações reais `[V]`.
- **Reúso (PDF pp. 9-10):** reúso de ontologias de domínio (total ou parcial, com fusão, mapeamento e reengenharia), de ontologias de núcleo (por especialização), de ontologias de fundamentação (por especialização, por analogia ou como base de análise) e de padrões de ontologia (conceituais, arquiteturais, de projeto e de programação); casos de teste também podem ser reutilizados `[V]`.
- **Documentação e gestão de configuração (PDF pp. 10-11):** três documentos principais (especificação da ontologia de referência, especificação de projeto da operacional, documento de teste com casos e resultados); convenções de nomes e de comentários para o código; uso de wikis. Os documentos e o código da operacional devem ter a configuração gerida, ao menos quanto a mudanças, versões e entrega `[V]`.

## 3. Os números e o que cada um mede

O artigo não mede desempenho; os números são contagens do método e do trabalho relacionado.

| Número | O que mede (definição) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 5 fases | fases do processo de desenvolvimento | SABiO 2.0 | PDF p. 2, Fig. 1 (p. 3) |
| 5 processos de apoio | processos paralelos ao desenvolvimento | SABiO 2.0 | PDF p. 9 |
| 6 papéis | papéis do processo | SABiO 2.0 | PDF p. 3 |
| 3 tipos de requisito não funcional | qualidade da ontologia, projeto, usos pretendidos | requisitos | PDF p. 4 |
| 3 estratégias de CQs | descendente, ascendente e *middle-out* | elicitação | PDF p. 4 |
| 3 critérios de modularização | independência, coesão e tamanho | modularização | PDF p. 5 |
| 3 atividades de teste | subontologia, integração, ontologia completa | teste | PDF p. 8 |
| 4 tipos de padrão de ontologia | conceitual, arquitetural, de projeto, de programação | reúso | PDF p. 10 |
| 14 parceiros, 4 anos, 9 cenários | porte do projeto NeOn e número de cenários do NeOn | trabalho relacionado | PDF p. 12 |
| 1997 e 2.0 | ano da primeira definição e versão descrita | histórico | PDF pp. 1-2 |

## 4. O que é comparado

- **SABiO × NeOn (PDF pp. 12-13), apenas textual.** Falbo escolhe o NeOn porque é o resultado do maior projeto de engenharia de ontologias já realizado (14 parceiros, 4 anos), focado em redes de ontologias, sem fluxo rígido e com 9 cenários. Processos comuns: desenvolvimento, avaliação (verificação e validação), reúso, documentação, gestão de configuração e aquisição de conhecimento. O NeOn considera ainda localização, gestão, alinhamento e processo de busca de consenso, que o SABiO não trata explicitamente; o SABiO tem como traços próprios (i) o reconhecimento de que ontologias de referência e operacionais são úteis em si, o que leva a uma fase de **projeto** ao estilo da engenharia de software, e (ii) o uso de ontologia de fundamentação e do OntoUML na captura `[V]`.
- **Maturidade dos métodos (PDF p. 12).** Cita Corcho et al. (2003) para dizer que nenhuma abordagem existente é plenamente madura frente às metodologias de engenharia de software, e Simperl et al. (2010) para o estado da prática em 2009; **não foram lidos por nós** `[V]` quanto à citação, `[NV]` quanto aos originais.
- **O que não muda nem é testado:** nenhuma comparação empírica entre métodos ou com e sem o SABiO.

## 5. Limites declarados pelos autores

- O autor reconhece que precisa de mais retorno para melhorar as práticas e pretende coletar feedback dos projetos em andamento para avaliar melhor a versão atual (PDF p. 13) `[V]`.
- Aspectos de **desenvolvimento colaborativo** (como no DILIGENT) não são tratados adequadamente no SABiO e deveriam ser incorporados; ideias do NeOn também poderiam enriquecer o SABiO (PDF p. 12) `[V]`.
- Não existe forma universal de modularizar uma ontologia; a escolha depende dos requisitos (PDF p. 5) `[V]`.
- Citando Corcho et al., nenhum método existente estaria plenamente maduro (PDF p. 12) `[V]` quanto à citação.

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
