---
titulo: "Ficha de leitura: Wilkinson et al. (2016), princípios FAIR"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-08
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Wilkinson et al. (2016), princípios FAIR"
description: "Artigo curto (tipo Comment, 9 páginas) que enuncia os princípios FAIR de localizável, acessível, interoperável e reutilizável para dados e metadados, com ênfase em máquinas, e dá exemplos de…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://www.nature.com/articles/sdata201618.pdf"
  - resource: "https://doi.org/10.1038/sdata.2016.18"
  - resource: ../referencias-md/Wilkinson-2016-fair.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Wilkinson et al. (2016), princípios FAIR

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://www.nature.com/articles/sdata201618.pdf](https://www.nature.com/articles/sdata201618.pdf) · **DOI:** [https://doi.org/10.1038/sdata.2016.18](https://doi.org/10.1038/sdata.2016.18)
>
> **Texto extraído:** [`referencias-md/Wilkinson-2016-fair.md`](../referencias-md/Wilkinson-2016-fair.md) (marker-fast; 9 páginas, 1 tabela) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Wilkinson-2016-fair.pdf`, SHA-256 `cdddd9f4808f…`
>
> **Palavras-chave** inferidas da leitura: Findability; Interoperability; Reusability; metadata; persistent identifier; data stewardship; machine-actionable; Digital Object Identifier
<!-- estudo:fim -->

Artigo curto (tipo *Comment*, 9 páginas) que enuncia os princípios FAIR de localizável, acessível, interoperável e reutilizável para dados e metadados, com ênfase em máquinas, e dá exemplos de implementação em repositórios; está na pesquisa como referência de curadoria anterior aos grandes modelos de linguagem (LLMs, do inglês *large language models*), com destaque para proveniência e uso por agentes computacionais, e **não** como definição de curadoria nem como medida de qualidade dos valores.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | Mark D. Wilkinson, Michel Dumontier, Barend Mons e outros (53 autores, segundo a Crossref). *The FAIR Guiding Principles for scientific data management and stewardship*. *Scientific Data* 3, artigo 160018, 2016; recebido em 10/12/2015, aceito em 12/02/2016, publicado em 15/03/2016 | `[V]` PDF p. 1; Crossref |
| Link (DOI, arXiv ou página oficial) | [DOI 10.1038/sdata.2016.18](https://doi.org/10.1038/sdata.2016.18) | `[V]` Crossref |
| PDF local | `../referencias-pdf/Wilkinson-2016-fair.pdf` (sha256 no INDEX); 9 páginas; o cabeçalho da p. 1 traz a marca *Amended: Addendum*, e o **texto do adendo não está no arquivo** `[NV]` | `[V]` PDF p. 1 |
| Estado da evidência | artigo do tipo *Comment* em periódico de acesso aberto (CC BY 4.0); o texto se declara a primeira publicação formal dos princípios (PDF p. 1); o PDF não detalha o processo de revisão `[NV]` | `[V]` PDF p. 1; Crossref |

## 2. O que foi avaliado

**Nada foi avaliado.** O artigo propõe princípios, não mede a adesão a eles. O que contém:

- **Motivação (PDF pp. 1-3):** a gestão de dados boa não é um fim, mas o canal para descoberta, integração e reúso depois da publicação; financiadores já exigem planos de gestão e *stewardship*, e o que seria boa gestão está em grande parte indefinido. **Stewardship** inclui, além de coleta, anotação e arquivamento, o **cuidado de longo prazo** de ativos digitais valiosos, para que sejam descobertos e reutilizados (PDF p. 1). Os princípios valem para dados e também para **algoritmos, ferramentas e fluxos de trabalho** que geraram os dados (PDF p. 1) `[V]`.
- **Origem (PDF p. 3):** oficina em Leiden em 2014 (*Jointly Designing a Data Fairport*) e um grupo de trabalho do FORCE11 que refinou os princípios `[V]`.
- **Máquinas como interessadas (PDF pp. 3-4):** *machine-actionable* é um contínuo em que o objeto digital dá a um agente autônomo informação para identificar o tipo do objeto, avaliar se é útil, avaliar se é utilizável (licença, consentimento) e agir; os agentes devem manter registro de **proveniência** para citar corretamente os dados `[V]`.
- **Os princípios (Quadro 2, PDF p. 4):** quatro grupos, com 15 itens (contagem nossa, `[I]`): F1 a F4, A1 (A1.1 e A1.2) e A2, I1 a I3, R1 (R1.1 a R1.3).
- **Exemplos de implementação (PDF pp. 5-6):** Dataverse, FAIRDOM, ISA, Open PHACTS, wwPDB e UniProt, descritos em prosa, com a letra FAIR que cada característica atende; Quadro 3 lista iniciativas (bioCADDIE, CEDAR) `[V]`.

## 3. Os números e o que cada um mede

O artigo não tem medidas de desempenho; os números são contagens descritivas.

| Número | O que mede (definição) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 4 princípios e 15 itens | grupos F, A, I, R e seus itens numerados | princípios | PDF p. 4, Quadro 2 (contagem de itens `[I]`) |
| mais de 60 mil conjuntos | tamanho do Harvard Dataverse, o maior repositório Dataverse | exemplo | PDF p. 5 |
| mais de 150 bancos | bancos de dados com que cada registro do UniProt se liga | exemplo | PDF p. 6 |
| mais de 600 padrões de conteúdo | padrões em ciências da vida, motivo para um registro de padrões (BioSharing) | exemplo | PDF p. 5 |
| 2014 | ano da oficina em Leiden | origem | PDF p. 3 |

## 4. O que é comparado

- **FAIR × iniciativas pares:** os princípios são de alto nível e independentes de domínio, em contraste com publicações focadas em melhorias específicas por domínio (PDF p. 4); distinguem-se de iniciativas centradas no estudioso humano ao enfatizar a **máquina** (PDF p. 1).
- **FAIR × Declaração Conjunta de Princípios de Citação de Dados (JDDCP) e *Data Seal of Approval* (DSA) (PDF pp. 6-7):** o DSA foca nas responsabilidades e na conduta de produtores e repositórios; o FAIR foca no próprio dado `[V]`.
- **Dado × metadado:** a distinção permite alto grau de adesão (*FAIRness*) mesmo sem publicar o dado, no caso de dado sensível (PDF p. 4).
- **Máquina-acionável por parser específico × por tecnologias gerais e abertas** (PDF p. 4): os autores consideram insustentável criar analisadores para cada tipo de dado.

## 5. Limites declarados pelos autores

- Os princípios **precedem as escolhas de implementação**; não sugerem tecnologia, padrão ou solução, e **não são, eles mesmos, um padrão ou especificação** (PDF p. 5) `[V]`.
- Os elementos são relacionados, mas independentes e separáveis; podem ser adotados em qualquer combinação e **de forma incremental**, e o limiar de entrada foi mantido baixo de propósito (PDF p. 4) `[V]`.
- O estado ótimo, em que máquinas operam de forma plenamente autônoma e correta sobre um objeto novo, **raramente será atingido**; os princípios dão passos ao longo de um caminho até esse estado (PDF p. 3) `[V]`.
- Pendências: vocabulários comunitários sem os atributos necessários (estender ou criar vocabulário novo seguindo FAIR) e identificação explícita do padrão escolhido (PDF p. 5); guias detalhados de implementação estão num documento vivo em construção (PDF p. 4) `[V]`.

## 6. O que o projeto usa

- **No artigo v2, três usos.** A [fundamentação](../publicacoes/latex/artigo-outlook-v2/sections/fundamentacao.tex) diz que os princípios orientam que dados científicos sejam localizáveis, acessíveis, interoperáveis e reutilizáveis; a tabela de afirmações aponta a p. 4; a tabela do grafo conceitual liga os princípios FAIR à curadoria de dados (pp. 1-4). `[V]`
- **Nas buscas.** A expressão *FAIR principles* está na fórmula 1 ([texto das fórmulas](../publicacoes/latex/artigo-outlook-v2/sections/anexos-literatura.tex)). `[V]`
- **Entre curadoria e descoberta.** O texto diz que a boa gestão de dados não é um fim, e sim o que apoia a descoberta de conhecimento (pp. 1 e 7). `[D]` Serve de apoio à distinção que o grupo adota entre governar os dados e transformar a base em conhecimento. `[I]`
- **Agentes antes dos LLMs.** O texto já fala de agentes computacionais que buscam e analisam dados em nosso nome (p. 2) e que precisam manter registro de proveniência (p. 3). `[D]` Dá um ponto de comparação entre o que se pedia dos dados para agentes em 2016 e o que se pede para agentes baseados em LLM. `[I]`
- **Controles de qualidade e proveniência.** Licença de uso, proveniência detalhada e padrões da comunidade (itens R1.1 a R1.3) e metadados acessíveis mesmo sem o dado (item A2) (p. 4). `[V]`

## 7. O que não podemos afirmar

- Que o artigo define curadoria de dados ou um ciclo de curadoria. Os termos que ele usa são gestão e *stewardship* (p. 1); *curation* e variantes aparecem ao descrever repositórios e ferramentas (pp. 2, 5 e 6). `[V]`
- Que FAIR quer dizer dado aberto. O protocolo de acesso pode exigir autenticação e autorização, e dado sensível pode ter alto grau de adesão só com a publicação dos metadados e das regras de acesso (p. 4). `[V]`
- Que os princípios medem ou garantem a qualidade dos valores. Os itens tratam de identificador, acesso, linguagem, descrição, licença, proveniência e padrões (p. 4). `[I]`
- Que o artigo traz métricas ou avaliação de adesão. O resumo chama o conjunto de mensurável (p. 1), mas o texto não define métrica nem mede adesão. `[V]`
- Que aderir aumenta o reúso. Os exemplos de repositórios são descritos em prosa, sem medida (pp. 5-6). `[V]`
- Que são um padrão ou uma especificação: o texto diz que não (p. 5). `[V]`
- Que o artigo trata de LLMs, de inteligência artificial ou de aprendizado de máquina: essas expressões não aparecem no texto extraído. `[V]`
- O que o adendo mudou: ele não está no arquivo lido. `[NV]`

## 8. Cálculos e leituras nossas (`[I]`)

Contas sobre o Quadro 2 (p. 4) `[I]`:

- Itens por grupo: F com 4, A com 4 (A1, A1.1, A1.2 e A2), I com 3 e R com 4 (R1 e R1.1 a R1.3), ao todo 15.
- Pela redação, 10 itens falam de dados e metadados juntos (F1, F4, A1, I1 a I3, R1 e R1.1 a R1.3), 2 só de metadados (F3 e A2), 1 só de dados (F2) e 2 do protocolo (A1.1 e A1.2). O peso está na descrição, no identificador e no acesso, não no conteúdo dos valores.

Leitura nossa dos itens contra o ciclo do grupo ([metodologia](../publicacoes/latex/artigo-outlook-v2/sections/metodologia.tex)) `[I]`:

| Itens | Etapa mais próxima do ciclo do grupo |
|---|---|
| R1.1 (licença) | 0, requisitos e governança |
| I1 a I3 | 4, harmonização semântica; 5, organização do conhecimento |
| R1.2 (proveniência) | 6, validação e proveniência |
| F1 a F4, A1 e A2 | 7, consumo e retorno dos usuários |
| nenhum item direto | 1, ingestão; 2, extração; 3, deduplicação e qualidade |

## 9. Referências cruzadas

- [Garijo e Poveda-Villalón (2020), vocabulários e ontologias FAIR](Garijo-2020-fair-vocabularios.md): aplicam os princípios à publicação de vocabulários e ontologias. `[D]`
- [Hogan et al. (2021), grafos de conhecimento](Hogan-2021-knowledge-graphs.md): reproduzem os princípios na seção de publicação, ao lado dos princípios de Linked Data. `[V]`
- [Gebru et al. (2021), Datasheets for Datasets](Gebru-2021-datasheets.md): perguntas a quem cria o conjunto de dados, complementares às propriedades que FAIR pede do dado e do metadado. `[I]`
- [Rauber et al. (2016), recortes reproduzíveis de dados que mudam](Rauber-2016-citacao-dados-dinamicos.md): tratam de identificar e citar recortes de bases que mudam, ponto que os princípios não detalham. `[I]`

## 10. Para o autor reler

1. O adendo anunciado na p. 1 (*Amended: Addendum*): ler no site do periódico e ver se muda algo que o artigo usa. `[NV]`
2. Acrescentar ao `refs.bib` do artigo v2 o volume 3 e o número do artigo, 160018, que o próprio texto traz na indicação de como citar (p. 8). `[V]`
3. A ligação entre os princípios FAIR e a curadoria de dados no grafo conceitual é leitura nossa; dizer isso na justificativa, porque o texto fala de gestão e *stewardship*. `[I]`
4. Avaliar se a fundamentação deve registrar a ênfase em máquinas, que o resumo põe como o que distingue os princípios (p. 1). `[I]`

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: posição ou ensaio. Abordagem: não se aplica.
- Não trata de: avaliação.

O texto é um comentário que propõe quatro princípios (FAIR: encontrável, acessível, interoperável e reutilizável) para a gestão e o reuso de dados e de outros objetos digitais de pesquisa. O material é o próprio comentário, que cita exemplos de repositórios e iniciativas da comunidade.

### Conclusões do estudo

- Os princípios FAIR oferecem marcos para produtores e publicadores de dados. (p. 7: «We demonstrate, therefore, that the FAIR Data Principles provide a set of mileposts for data producers and publishers»)
- Os princípios podem ser adotados em qualquer combinação e de forma incremental. (p. 4: «The Principles may be adhered to in any combination and incrementally, as data providers’ publishing environments evolve to increasing degrees of ‘FAIRness’.»)

### Subpergunta 1: tarefas e automação

- Os princípios pedem que dados e metadados sejam recuperáveis pelo identificador, por meio de protocolo padronizado. (p. 4: «A1. (meta)data are retrievable by their identifier using a standardized communications protocol»)
- Segundo o texto, os princípios exigem que máquinas ajam de forma autônoma diante de tipos e formatos variados de dados. (p. 3: «This necessitates machines to be capable of autonomously and appropriately acting when faced with the wide range of types, formats, and»)
- Segundo o texto, criar analisadores específicos para cada tipo de dado e cada ferramenta não é uma atividade sustentável. (p. 4: «Creating bespoke parsers, in all computer languages, for all data-types and all analytical tools that require those data-types, is not a sustainable activity»)

### Subpergunta 2: arquiteturas

- O princípio F1 pede identificador global, único e persistente para dados e metadados. (p. 4: «F1. (meta)data are assigned a globally unique and persistent identifier»)
- O princípio I2 pede que os vocabulários de metadados também sigam os princípios FAIR. (p. 4: «I2. (meta)data use vocabularies that follow FAIR principles»)
- Para escolher padrões, o texto sugere identificar explicitamente o padrão adotado quando há mais de um disponível. (p. 5: «Second, to explicitly identify the standard chosen when more than one vocabulary or other (meta)data standard is available»)

### Subpergunta 3: papel das pessoas

- Há muitas partes interessadas que ganham ao superar os obstáculos ao reuso de dados. (p. 1: «There are numerous and diverse stakeholders who stand to benefit from overcoming these obstacles»)
- Os princípios valem para humanos e também para agentes computacionais, tratados como partes interessadas. (p. 2: «Humans, however, are not the only critical stakeholders in the milieu of scientific data»)

### Subpergunta 4: qualidade e proveniência

- O princípio R1.2 pede que dados e metadados tenham proveniência detalhada. (p. 4: «R1.2. (meta)data are associated with detailed provenance»)
- O princípio R1.1 pede licença de uso clara e acessível para dados e metadados. (p. 4: «R1.1. (meta)data are released with a clear and accessible data usage license»)
- Segundo o texto, máquinas precisam manter um registro de proveniência muito detalhado. (p. 3: «It also necessitates that the machines keep an exquisite record of provenance such that the data»)

### Subpergunta 6: lacunas

- O texto diz que ainda há questões em aberto, entre elas o que fazer com vocabulários da comunidade que não têm os atributos necessários. (p. 5: «Additional issues, however, remain to be addressed. First, when community-endorsed vocabularies or other (meta)data standards do not include the attributes necessary to achieve rich annotation»)
- Os princípios dão passos rumo à máquina-acionabilidade, e não um estado já alcançado. (p. 3: «Nevertheless, the FAIR principles provide ‘steps along a path’ toward machine-actionability»)

### Limites

- Os princípios não são padrão nem especificação, e não sugerem tecnologia, padrão ou solução de implementação específicos. (p. 5: «These high-level FAIR Guiding Principles precede implementation choices, and do not suggest any specific technology, standard, or implementation-solution»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
