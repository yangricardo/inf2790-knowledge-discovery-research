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
> **Palavras-chave** declaradas pelo artigo: Artificial intelligence; Applied ethics; Data governance; Digital ethics; Governance; Ethics of AI; Machine learning · inferidas da leitura: typology; explicability; beneficence; non-maleficence; autonomy; justice; principles and practices; development pipeline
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

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: levantamento. Abordagem: não se aplica.

Morley e coautores fazem uma revisão de literatura de ferramentas, métodos e pesquisas públicas de ética em aprendizado de máquina (ML), com 425 fontes analisadas em 2019. Os autores organizam o material numa tipologia que cruza princípios éticos com as etapas de desenvolvimento de ML.

### Conclusões do estudo

- A distribuição de esforço entre as etapas da tipologia é desigual. (p. 21: «The research has shown that there is an uneven distribution of effort across the ‘Applied AI Ethics’ typology.»)
- A comunidade de pesquisa de ML deve começar a colaborar agora, com foco específico em uma lista de prioridades. (p. 19: «The opportunity that this presents is too great to be delayed, the ML research community should start collaborating now with a specific focus on:»)
- O progresso em como aplicar ética será lento e terá erros, o que exige paciência construtiva. (p. 22: «Constructive patience needs to be exercised, by society and by the ethical AI community, because such progress on the question of ‘how’ to meet the ‘what’ will not be quick, and there will definitely be mistakes along»)

### Subpergunta 1: tarefas e automação

- A disponibilidade de ferramentas éticas não é uniforme entre princípios e etapas do desenvolvimento de ML. (p. 13: «To start with the most obvious observation: the availability of tools and methods is not evenly distributed across the typology, either in terms of the ethical principles or in terms of the stages of development.»)
- O texto diz que a coluna de implantação da tipologia está muito pouco povoada. (p. 16: «This is evident from the very sparsely populated ‘deployment’ column of the typology.»)

### Subpergunta 2: arquiteturas

- A maioria das ferramentas no cruzamento de explicabilidade e teste é de natureza estatística. (p. 15: «However, as the majority of tools and methods that sit in the concentration at the intersection of explicability and testing are primarily statistical in nature»)
- As ferramentas da tipologia são apresentadas como auxílios ao diálogo, para documentar decisões sobre trade-offs no projeto. (p. 17: «Finally, the tools and methods included in the typology are positioned as discourse aids, designed to facilitate and document rational decisions about trade-offs in the design process»)

### Subpergunta 3: papel das pessoas

- Assume-se que predição equivale a decisão, e há pouca pesquisa sobre como as pessoas transformam predições em decisões. (p. 16: «For example, currently there is an assumption that prediction=decision, and little research has been done (in the context of ML) on how people translate predictions into actionable»)
- Pesquisadores de várias disciplinas devem participar do desenvolvimento de ferramentas de ética em ML. (p. 18: «Bridging together multi-disciplinary researchers into the development process of pro-ethical design tools and methodologies will be essential.»)

### Subpergunta 4: qualidade e proveniência

- Segundo o texto, outro trabalho (Burrell 2016) diz que a fiscalização de sistemas exige combinar ferramentas e processos que facilitem a auditoria e o desenvolvimento transparente. (p. 15: «This kind of scrutiny will only be possible through a combination of tools or processes that facilitate auditing, transparent development, education of the public, and social awareness of developers (Burrell 2016).»)
- Segundo o texto, outro trabalho (Jobin et al. 2019) analisou 84 documentos de ética em IA e encontrou temas recorrentes, como transparência, justiça e privacidade. (p. 5: «A review of 84 ethical AI documents by Jobin et al. (2019) found that although no single principle featured in all of them, the themes of transparency, justice and fairness, non-maleficence, responsibility and privacy»)
- Poucas ferramentas permitem avaliar e responder ao impacto do tratamento de dados sobre o indivíduo. (p. 16: «The next observation of note is that few of the available tools surveyed provide meaningful ways to assess, and respond to, the impact that the data-processing involved in their ML algorithm has on an individual»)

### Subpergunta 5: avaliação

- Os autores propõem criar exemplos trabalhados de como as ferramentas foram usadas para atender a um princípio em cada etapa. (p. 20: «5. the creation of ‘worked examples’ of how tools have been used to satisfy one of the principles at each stage of the development»)
- Propõe-se avaliar as ferramentas já existentes para identificar o que funciona, o que pode melhorar e o que precisa ser criado. (p. 19: «3. the evaluation of the tools that are currently in existence so that what works, what can be improved, and what needs to be developed can be identified;»)

### Subpergunta 6: lacunas

- O texto diz que a grande maioria das ferramentas não é acionável, pois oferece pouca ajuda sobre como usá-las. (p. 17: «However, the vast majority of these tools and methods are not actionable as they offer little help on how to use them»)
- Falta um problema claro e, por consequência, um caso de negócio que justifique investir em ferramentas de ética. (p. 17: «As a result, there is no clear problem statement (and therefore no clear business case) that the ML community can use to justify time and financial investment»)
- Mesmo quando há bibliotecas de código aberto, a documentação costuma ser limitada e o nível de habilidade exigido é alto. (p. 17: «Even when there are open-source code libraries available, documentation is often limited, and the skill-level required for use is high.»)

### O que foi medido

- número de fontes revisadas na revisão de literatura: 425 fontes (buscas em Scopus, arXiv, PhilPapers e Google sobre ética de ML, com revisão até julho de 2019) (p. 8: «In total, 425 sources20 were reviewed. They provide a practical or»)
- percentual de trabalhadores de tecnologia que querem recursos práticos sobre ética (dado citado pelo texto de outro levantamento): 79% (trabalhadores de tecnologia; dado citado, não medido pelos autores) (p. 7: «This is reflected in the fact that 79% of tech workers report that they would like practical resources to help them with ethical considerations»)

### Limites

- Os autores admitem que provavelmente há ferramentas proprietárias de empresas que a revisão não captou. (p. 20: «Building on this, it is again, very likely that there are a number of proprietary applied ethics tools and methods being developed by private companies for internal or consulting purposes»)
- Classificar as ferramentas por etapa de desenvolvimento pode reduzir a utilidade delas, porque desenvolvedores em outros contextos seguem outra ordem. (p. 20: «This implies that by categorising the tools by stage of development, we might be reducing their usability as developers in different contexts might»)
- Não está claro como as ferramentas identificadas vão melhorar a governabilidade dos sistemas algorítmicos. (p. 20: «Finally, the last limitations has already been mentioned and concerns the lack of clarity regarding how the tools and methods that have been identified will improve the governability of algorithmic systems.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
