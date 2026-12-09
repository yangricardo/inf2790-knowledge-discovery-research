---
titulo: "Ficha de leitura: van de Schoot et al. (2021), ASReview"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: van de Schoot et al. (2021), ASReview"
description: "Apresenta o ASReview, programa de código aberto que ordena a triagem de títulos e resumos por aprendizado ativo (o modelo escolhe o próximo registro e aprende com o rótulo dado pela pessoa)."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://www.nature.com/articles/s42256-020-00287-7.pdf"
  - resource: "https://doi.org/10.1038/s42256-020-00287-7"
  - resource: ../referencias-md/Vandeschoot-2021-asreview.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: van de Schoot et al. (2021), ASReview

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://www.nature.com/articles/s42256-020-00287-7.pdf](https://www.nature.com/articles/s42256-020-00287-7.pdf) · **DOI:** [https://doi.org/10.1038/s42256-020-00287-7](https://doi.org/10.1038/s42256-020-00287-7)
>
> **Texto extraído:** [`referencias-md/Vandeschoot-2021-asreview.md`](../referencias-md/Vandeschoot-2021-asreview.md) (marker-fast; 9 páginas, 5 tabelas, 4 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Vandeschoot-2021-asreview.pdf`, SHA-256 `88131652249b…`
>
> **Palavras-chave** inferidas da leitura: aprendizado ativo; triagem de títulos e resumos; priorização de registros; work saved over sampling; researcher-in-the-loop; simulation mode; naive Bayes; dados desbalanceados
>
> **Contribuição para a pesquisa:** Dá o ASReview, que ordena a triagem de títulos e resumos por aprendizado ativo; em simulação sobre quatro revisões publicadas (uma de engenharia de software), versão 0.7.2, o trabalho poupado médio a 95% de recuperação foi de 83%. Não estima a taxa de erro, não testa regra de parada, não usa LLM generativo e não mede texto completo. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Apresenta o ASReview, programa de código aberto que ordena a triagem de títulos e resumos por aprendizado ativo (o modelo escolhe o próximo registro e aprende com o rótulo dado pela pessoa). Está na pesquisa como ferramenta planejada para priorizar a leitura.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título e autores | *An open source machine learning framework for efficient and transparent systematic reviews*. Rens van de Schoot, Jonathan de Bruin, Raoul Schram e outros | `[V]` PDF p. 1 |
| Veículo | *Nature Machine Intelligence*, vol. 3, fevereiro de 2021, pp. 125–133 do periódico | `[V]` PDF p. 1 |
| Identificador | DOI [10.1038/s42256-020-00287-7](https://doi.org/10.1038/s42256-020-00287-7) | `[V]` PDF p. 1 |
| Datas | recebido em 4 de junho de 2020, aceito em 17 de dezembro de 2020, publicado on-line em 1º de fevereiro de 2021 | `[V]` PDF p. 7 |
| Financiamento e conflitos | fundo de projetos de TI em pesquisa da Universidade de Utrecht; autores declaram não ter conflitos | `[V]` PDF p. 8 |
| Licença | artigo em CC BY 4.0; programa em Apache 2.0 | `[V]` PDF pp. 4 e 9 |
| PDF local | `05-pesquisa/referencias-pdf/Vandeschoot-2021-asreview.pdf`, 9 páginas, fora do git | `[V]` |
| Entrada no artigo | chave `vandeschoot2021asreview`: título, autores listados, ano, periódico e DOI conferem; faltam volume e páginas | `[V]` `refs.bib` |

**O que foi lido:** o artigo inteiro; das referências, só o começo. **O que não foi lido:** a informação suplementar e os depósitos de código e resultados, que não estão no PDF.

## 2. O que foi avaliado

**Pergunta:** o aprendizado ativo reduz o trabalho de triagem de títulos e resumos mantendo a recuperação dos estudos relevantes? E como usuários percebem o programa?

**Funcionamento (PDF pp. 3-4)** `[V]`:

- a pessoa carrega os registros e indica ao menos um relevante e um irrelevante;
- o modelo apresenta um registro por vez, recebe o rótulo e é treinado de novo;
- a parada é critério de quem revisa;
- a saída tem os registros rotulados e os não rotulados, ordenados pela relevância prevista;
- o padrão é classificador *naive Bayes*, vetores TF-IDF (frequência do termo e inverso da frequência nos documentos), reamostragem dinâmica e escolha do registro mais provável;
- os dados ficam no computador do usuário.

**Simulação (PDF p. 5)** `[V]`: quatro conjuntos já rotulados por revisões publicadas, versão 0.7.2, 15 execuções por conjunto, cada uma partindo de um incluído e um excluído sorteados.

| Conjunto | Registros | Incluídos |
|---|---|---|
| sequenciamento de vírus em animais de criação | 2.481 | 120 (4,84%) |
| predição de falhas em engenharia de software | 8.911 | 104 (1,2%) |
| trajetórias de estresse pós-traumático | 5.782 | 38 (0,66%) |
| eficácia de inibidores da enzima conversora de angiotensina | 2.544 | 41 (1,6%) |

**Testes de uso (PDF pp. 6-7)** `[V]`: entrevistas com uma equipe acadêmica; sessões com revisores experientes; e um teste sistemático remoto em maio de 2020.

## 3. Os números e o que cada um mede

WSS (*work saved over sampling*) é a redução de registros a triar, em relação à ordem aleatória, para um dado nível de recuperação. RRF@10% é a fração dos relevantes achada depois de triar 10% dos registros (PDF p. 5).

| Número | O que mede (definição) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 83%, de 67% a 92% | WSS a 95% de recuperação, média e faixa | quatro conjuntos, simulação | PDF p. 6 `[V]` |
| de 8% a 33% | fração triada para achar 95% dos relevantes, segundo o texto (ver a seção 8) | idem | PDF p. 6 `[D]` |
| de 70% a 100% | relevantes achados com 10% triados | idem | PDF p. 6 `[V]` |
| 7,9 (desvio-padrão 0,9), N = 11 | nota de 1 a 10 dada ao programa | teste sistemático de uso | PDF pp. 6-7 `[V]` |
| 8,0 (desvio-padrão 1,1; N = 6) | nota dos inexperientes | idem | PDF p. 7 `[V]` |
| 7,8 (desvio-padrão 0,9; N = 5) | nota dos experientes | idem | PDF p. 7 `[V]` |
| 10.115 triados e 9.847 excluídos | exemplo de outro estudo sobre o gargalo da triagem | citado na introdução do método | PDF p. 3 `[D]` |

### Figuras e tabelas em imagem (lidas na imagem)

As quatro imagens são os painéis da Figura 2 (PDF p. 6), sem eixos nem rótulos no arquivo. Os valores vêm do texto da página no PDF. A correspondência entre arquivo e painel foi feita pela posição das linhas tracejadas `[I]`.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Fig. 2a](../referencias-md/imagens/03c19d1ba0a65b9d.png)](../referencias-md/imagens/03c19d1ba0a65b9d.png) | 6 | 2a (`03c19d1b`) | animais de criação: 15 execuções acima da diagonal aleatória; uma sai atrasada | WSS@100% 41,39%; WSS@95% 67,4%; RRF@10% 70,2% | só média e faixa dos quatro |
| [![Fig. 2b](../referencias-md/imagens/f310e9ef2b2f8e18.png)](../referencias-md/imagens/f310e9ef2b2f8e18.png) | 6 | 2b (`f310e9ef`) | falhas de software: subida quase vertical | WSS@100% 73,39%; WSS@95% 92,11%; RRF@10% 99,03% | idem |
| [![Fig. 2c](../referencias-md/imagens/4dea71d1e2d70393.png)](../referencias-md/imagens/4dea71d1e2d70393.png) | 6 | 2c (`4dea71d1`) | estresse pós-traumático: tudo achado cedo | WSS@100% 92,6%; WSS@95% 91,64%; RRF@10% 100,0% | idem |
| [![Fig. 2d](../referencias-md/imagens/774fc970329bc9a9.png)](../referencias-md/imagens/774fc970329bc9a9.png) | 6 | 2d (`774fc970`) | inibidores: uma execução muito atrasada no começo; o último relevante sai tarde | WSS@100% 38,28%; WSS@95% 78,67%; RRF@10% 83,33% | idem |

## 4. O que é comparado

- Ordem dada pelo ASReview contra achar os relevantes ao acaso (linha tracejada da Figura 2, PDF p. 6) `[V]`.
- Características de ferramentas com aprendizado ativo, entre elas o Rayyan, na Tabela 1 (PDF p. 2). É comparação de recursos e de política de privacidade, sem medida de desempenho, feita por autores de uma das ferramentas `[I]`.
- Os padrões do programa são justificados por outro trabalho, citado e não lido aqui (PDF p. 4).

## 5. Limites

**Declarados pelos autores** `[V]`:

- o aprendizado ativo impede estimar com facilidade a taxa de erro sem rotular mais; os autores chamam isso de problema aberto (PDF p. 7);
- não há medidas fora de revisões sistemáticas (PDF p. 7);
- automatiza só a triagem, não a busca, a extração ou a síntese (PDF p. 7);
- o resultado depende da qualidade da busca inicial (PDF p. 5);
- os padrões devem ser examinados a cada aplicação (PDF p. 7).

**Achados na leitura** `[I]`:

- a simulação sabe de antemão todos os rótulos; ela diz onde se chegaria a 95% ou 100%, mas não testa uma regra de parada;
- as notas de uso medem satisfação, não tempo poupado nem qualidade da revisão;
- a versão avaliada na simulação é a 0.7.2; o programa mudou depois.

## 6. O que o projeto usa

O [contexto da pesquisa](../contexto-da-pesquisa.md) ainda não tem eixos nem diferenciais, e não há lacuna registrada. As ligações abaixo são com as perguntas do artigo.

- **Pergunta sobre o processo** (como construir um processo de pesquisa com agentes que permaneça rastreável e reprodutível): o protocolo prevê priorização no ASReview e triagem em dupla no Rayyan, sem exclusão automática (`metodologia.tex`, linha 63). O estudo sustenta a ordenação. A regra de não excluir é do projeto `[I]`.
- **Subpergunta sobre o papel das pessoas:** o arranjo *researcher-in-the-loop*, em que a pessoa vê todos os registros da seleção relevante (PDF p. 1), é um exemplo a comparar `[I]`.
- **Pergunta central:** exemplo de automação da triagem com classificadores, anterior ao uso de LLMs (grandes modelos de linguagem) generativos; pode servir de referência do período anterior `[I]`.
- **Anotação:** rótulo da linha de base.

## 7. O que não podemos afirmar

- Que o ganho se repete no corpus do projeto: são quatro revisões publicadas, com critérios fechados, e só uma de computação `[I]`.
- Que o programa acha todos os relevantes, ou que se pode parar com segurança (PDF p. 7) `[V]`.
- Que vale para texto completo, extração de dados ou outros idiomas: o estudo trata de títulos e resumos e não informa o idioma dos registros `[I]`.
- Que o ASReview é melhor que outra ferramenta: não houve comparação medida `[I]`.
- Que a priorização não exclui nada: quem para antes do fim deixa registros sem leitura `[I]`.

## 8. Cálculos e leituras nossas (`[I]`)

- Média dos quatro WSS@95% da figura: (67,4 + 92,11 + 91,64 + 78,67) / 4 = 82,5. O texto diz 83%; a diferença é compatível com arredondar cada valor antes `[I]`.
- Pela definição, a fração triada para 95% de recuperação é 95% menos o WSS@95%: 27,6%, 2,9%, 3,4% e 16,3%. As linhas tracejadas da figura caem nesses pontos. A faixa seria de cerca de 3% a 28%, e não de 8% a 33% como diz o texto, que parece ter subtraído de 100% `[I]`.
- Para achar todos os relevantes, 100% menos o WSS@100%: 58,6%, 26,6%, 7,4% e 61,7% dos registros `[I]`.

## 9. Referências cruzadas

- Artigo `artigo-outlook-v2`: `sections/fundamentacao.tex`, linhas 19 e 36; `sections/anexos-base.tex`, linha 131; sem citação formal, `sections/metodologia.tex`, linha 63.
- [Page et al. (2021), PRISMA 2020](Page-2021-prisma-2020.md): pede o relato das ferramentas de automação usadas na seleção.
- Rayyan, a outra ferramenta de triagem prevista: chave `ouzzani2016rayyan`.

## 10. Para o autor reler

- Que critério de parada o protocolo vai usar, e como declarar o que ficou sem leitura.
- Não repetir "de 8% a 33%" sem conferir (ver a seção 8).
- Se o artigo diz que a triagem priorizada é de títulos e resumos.
- Informação suplementar não lida `[NV]`.

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: método ou sistema. Abordagem: sem LLM.

Apresenta o ASReview, um sistema de código aberto que usa aprendizado de máquina com aprendizado ativo para acelerar a triagem de títulos e resumos em revisões sistemáticas. Avalia o sistema com simulações em bases rotuladas de revisões e com testes de uso com pesquisadores.

### Conclusões do estudo

- O sistema foi desenhado para acelerar a triagem de títulos e resumos em revisões sistemáticas e meta-análises, de forma eficiente e transparente. (p. 7: «We designed a system to accelerate the step of screening titles and abstracts to help researchers conduct a systematic review or meta-analysis as efficiently and transparently as possible.»)
- Os padrões do software tiveram bom desempenho médio nas aplicações examinadas, mas os autores ressalvam que devem ser examinados com cuidado em cada aplicação prática. (p. 7: «Based on our experiments, ASReview provides defaults on its parameters, which exhibited good performance on average across the applications we examined.»)
- Os autores recomendam que usuários e desenvolvedores avaliem a abordagem em suas próprias aplicações e contribuam com o projeto de código aberto. (p. 7: «We encourage users and developers to perform further evaluation of the proposed approach in their application, and to take advantage of the open source nature of the project by contributing further developments.»)

### Subpergunta 1: tarefas e automação

- O ASReview não substitui a etapa inicial de coleta dos estudos potencialmente relevantes. (p. 5: «ASReview does not replace the initial step of collecting all potentially relevant studies.»)
- No ciclo de aprendizado ativo, o software apresenta um registro por vez para o usuário classificar. (p. 3: «In the active learning cycle, the software presents one new record to be screened and labelled by the user.»)
- A maioria dos registros é excluída na fase de títulos e resumos. (p. 3: «Most records are excluded in the title and abstract phase.»)

### Subpergunta 2: arquiteturas

- A arquitetura usa um classificador e deixa configuráveis a extração de atributos, o balanceamento e a estratégia de consulta. (p. 7: «The classifier, feature extraction technique, balance strategy and active learning query strategy are flexible.»)
- O classificador é treinado com o conhecimento prévio para prever a relevância a partir do texto do registro. (p. 3: «A machine learning classifier is trained to predict study relevance (labels) from a representation of the record-containing text (feature space) on the basis of prior knowledge.»)
- Os padrões do software foram escolhidos por desempenho consistentemente alto em experimentos de referência em vários conjuntos de dados. (p. 4: «These defaults were chosen on the basis of their consistently high performance in benchmark experiments across several datasets»)

### Subpergunta 3: papel das pessoas

- No modo oráculo, o pesquisador é quem classifica os registros apresentados. (p. 4: «The oracle mode presents records to the researcher and the researcher classifies these.»)
- Sem histórico de decisões anteriores, o usuário precisa escolher pelo menos um registro relevante para começar o modelo. (p. 4: «If unavailable, the user has to select at least one relevant record that can be identified by searching the pool of records.»)

### Subpergunta 4: qualidade e proveniência

- O texto afirma que propriedade e confidencialidade dos dados são cruciais e que nenhum dado é processado por terceiros. (p. 4: «Data ownership and confidentiality are crucial and no data are processed or used in any way by third parties.»)
- Os autores afirmam que muitas ferramentas existentes são de código fechado, com algoritmos caixa-preta, o que prejudica a transparência. (p. 3: «First, many are closed source applications with black box algorithms, which is problematic as transparency and data ownership are essential in the era of open science»)
- Os autores deixaram nome de autor e rede de citações fora do modelo para evitar viés de autoridade nas inclusões. (p. 3: «We have purposefully chosen not to include an author name or citation network representation in the feature space to prevent authority bias in the inclusions.»)

### Subpergunta 5: avaliação

- Nas simulações, a economia média de triagem com 95% de revocação foi de 83%, variando de 67% a 92%. (p. 6: «The average work saved over sampling at 95% recall for ASReview is 83% and ranges from 67% to 92%.»)
- Nas simulações, após ler 10% dos resumos, o número de relevantes encontrados variou de 70% a 100%. (p. 6: «Furthermore, the number of relevant abstracts found after reading 10% of the abstracts ranges from 70% to 100%.»)
- No primeiro teste de usabilidade, os participantes usaram o software em uma sessão e deram retorno por entrevistas não estruturadas e discussões em grupo. (p. 6: «In one 3.5h session, the participants used the software and provided feedback via unstructured interviews and group discussions.»)

### Subpergunta 6: lacunas

- Os sistemas de triagem automatizam só a etapa de triagem, que é uma parte de um processo de revisão maior. (p. 7: «Third, machine learning-based screening systems automate the screening step only; although the screening step is time-consuming and a good target for automation, it is just one part of a much larger process, including …»)
- Os autores dizem que ainda não existem benchmarks empíricos de desempenho real nas outras situações além da revisão. (p. 7: «Second, although, as argued above, the use of such systems is not limited in principle to reviewing, no empirical benchmarks of actual performance in these other situations yet exist to our knowledge.»)
- O texto deixa em aberto o trabalho futuro de testar o desempenho em textos completos, outros tamanhos de documento, outros domínios e outros tipos de texto. (p. 7: «Possible future research could also focus on the performance of identifying full text articles with different document length and domain-specific terminologies or even other types of text»)

### O que foi medido

- Economia de triagem (WSS@95%) frente à seleção aleatória, em simulação: 83% em média; de 67% a 92% (simulação sobre bases rotuladas de revisões sistemáticas) (p. 6: «The average work saved over sampling at 95% recall for ASReview is 83% and ranges from 67% to 92%.»)
- Relevantes encontrados após ler 10% dos resumos (RRF10%), em simulação: 70% a 100% (simulação sobre bases rotuladas de revisões sistemáticas) (p. 6: «Furthermore, the number of relevant abstracts found after reading 10% of the abstracts ranges from 70% to 100%.»)

### Limites

- Os sistemas de triagem automatizam só a etapa de triagem, não a revisão inteira. (p. 7: «Third, machine learning-based screening systems automate the screening step only; although the screening step is time-consuming and a good target for automation, it is just one part of a much larger process, including …»)
- Segundo os autores, os benchmarks de desempenho real desses sistemas são em grande parte inexistentes. (p. 3: «Benchmark testing is crucial to understand the real-world performance of any machine learning-aided system, but such benchmark options are currently mostly lacking.»)
- Os padrões devem ser examinados com cuidado em cada aplicação prática, por isso o modo de simulação é oferecido. (p. 7: «However, we stress that in practical applications, these defaults should be carefully examined; for this purpose, the software provides a simulation mode to users.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
