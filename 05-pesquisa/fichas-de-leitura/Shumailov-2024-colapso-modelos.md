---
titulo: "Ficha de leitura: Shumailov et al. (2024), colapso de modelos treinados recursivamente com dados gerados"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: fichas de leitura
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Shumailov et al. (2024), colapso de modelos treinados recursivamente com dados gerados"
description: "Artigo na Nature que mostra, com teoria e experimentos, que treinar uma geração de modelos com dados da geração anterior, sem critério, faz o modelo perder as partes raras da distribuição;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://www.nature.com/articles/s41586-024-07566-y.pdf"
  - resource: "https://doi.org/10.1038/s41586-024-07566-y"
  - resource: ../referencias-md/Shumailov-2024-colapso-modelos.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Shumailov et al. (2024), colapso de modelos treinados recursivamente com dados gerados

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://www.nature.com/articles/s41586-024-07566-y.pdf](https://www.nature.com/articles/s41586-024-07566-y.pdf) · **DOI:** [https://doi.org/10.1038/s41586-024-07566-y](https://doi.org/10.1038/s41586-024-07566-y)
>
> **Texto extraído:** [`referencias-md/Shumailov-2024-colapso-modelos.md`](../referencias-md/Shumailov-2024-colapso-modelos.md) (marker-fast; 6 páginas, 1 tabela, 2 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Shumailov-2024-colapso-modelos.pdf`, SHA-256 `474c820b5224…`
>
> **Palavras-chave** inferidas da leitura: colapso de modelos; dados gerados por modelo; treino recursivo; ajuste fino sucessivo; perplexidade; caudas da distribuição; proveniência de conteúdo gerado
>
> **Contribuição para a pesquisa:** Mostra, com teoria e ajuste fino sucessivo de um modelo de linguagem pequeno (OPT-125m, wikitext2), que treinar com dado gerado sem critério degrada o modelo e apaga eventos raros; manter 10% de dado original deixa a degradação pequena. Não mede modelos grandes treinados do zero, outros corpora nem sistemas de apoio à decisão. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Artigo na *Nature* que mostra, com teoria e experimentos, que treinar uma geração de modelos com dados da geração anterior, sem critério, faz o modelo perder as partes raras da distribuição; está na pesquisa porque o artigo da disciplina o cita entre os riscos do período posterior aos grandes modelos de linguagem (LLMs).

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autoria, veículo e ano | *AI models collapse when trained on recursively generated data*. Ilia Shumailov, Zakhar Shumaylov, Yiren Zhao, Nicolas Papernot, Ross Anderson e Yarin Gal. *Nature*, volume 631, paginação da revista 755 a 759, 2024 | `[V]` PDF pp. 1 e 5 |
| Link | [DOI 10.1038/s41586-024-07566-y](https://doi.org/10.1038/s41586-024-07566-y) | `[V]` PDF p. 1 |
| Datas e versão | recebido em outubro de 2023, aceito em maio de 2024, em linha em julho de 2024; o PDF é a "publicação corrigida" de 2025 | `[V]` PDF pp. 1 e 5 |
| PDF local | `05-pesquisa/referencias-pdf/Shumailov-2024-colapso-modelos.pdf`, 6 páginas (fora do git). As páginas desta ficha são as do PDF | `[V]` |
| Licença | CC BY 4.0 | `[V]` PDF p. 5 |
| Estado da evidência | artigo publicado em revista com revisão por pares | `[V]` PDF p. 6 |
| Leitura | as 6 páginas lidas; o material suplementar não está no PDF e não foi lido | `[V]` |

## 2. O que foi avaliado

**Pergunta.** O que acontece com um modelo generativo quando o conteúdo gerado por modelos entra, geração após geração, no treino do modelo seguinte? `[V]` p. 1.

**A tese.** O uso indiscriminado causa defeitos irreversíveis: primeiro somem as caudas da distribuição (colapso inicial), depois o modelo converge para algo muito diferente do original (colapso tardio). Os autores dão exemplos em LLMs, em autocodificadores variacionais e em misturas de gaussianas. `[V]` p. 1.

**Três fontes de erro.** Aproximação estatística, tida como a principal, e capacidade de expressão e aproximação funcional do modelo. `[V]` pp. 1-3.

**Teoria.** Em distribuições discretas, a amostragem repetida leva a uma distribuição concentrada num só valor; no caso gaussiano, a variância tende a zero. As demonstrações estão no suplementar. `[V]` p. 3.

**Experimento com LLM** (pp. 3-4) `[V]`:

- ajuste fino sucessivo do modelo OPT-125m no corpus wikitext2;
- texto gerado com busca em feixe de cinco vias, em blocos de 64 símbolos (*tokens*);
- cinco execuções com sementes diferentes;
- a cada geração, parte-se do melhor modelo no conjunto de validação original;
- dois regimes: cinco épocas sem dado original; dez épocas mantendo 10% dos dados originais.

**Medida.** Perplexidade no conjunto de teste real do wikitext2 (quanto menor, melhor). `[V]` pp. 2 e 4.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 34 | perplexidade média do modelo ajustado com dado real | OPT-125m, wikitext2 | p. 4 `[V]` |
| 115 | perplexidade sem ajuste fino | mesmo modelo | p. 4 `[V]` |
| 20 a 28 pontos | perda de desempenho, em pontos de perplexidade | cinco épocas por geração, sem dado original | p. 4 `[V]` |
| 10% | fração de dados originais preservada | dez épocas; os autores relatam só degradação pequena | p. 4 `[V]` |
| 5 execuções | repetições com sementes diferentes | os dois regimes | p. 4 `[V]` |
| 2,0 | penalidade de repetição testada | os modelos ficam ainda piores; a perplexidade dobra em relação ao original | p. 4 `[V]` |

### Figuras e tabelas em imagem (lidas na imagem)

A Figura 1 está na p. 2. A extração separou só os histogramas, sem os eixos de média; os rótulos abaixo foram lidos na página renderizada. Não estimamos valores de pontos sem rótulo.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Sem dado original](../referencias-md/imagens/4bf5f21563aecefe.jpg)](../referencias-md/imagens/4bf5f21563aecefe.jpg) | 2 | Figura 1b (`4bf5f215`) | histogramas da perplexidade dos dados gerados, por geração, sem dado original | gerações 0, 1, 2, 3, 5 e 9; no painel ao lado, cinco execuções, do modelo real à geração 9, com eixo de 35 a 60 | a legenda diz que o colapso aparece como mais massa em perplexidade baixa |
| [![Com 10% de dado original](../referencias-md/imagens/972683461ef97ffa.jpg)](../referencias-md/imagens/972683461ef97ffa.jpg) | 2 | Figura 1c (`97268346`) | o mesmo, preservando 10% dos dados originais | mesmas gerações; no painel ao lado, eixo de 32 a 42 | o texto relata só degradação pequena |

## 4. O que é comparado

- Gerações sucessivas contra o modelo treinado com dado real (pp. 2 e 4). `[V]`
- Regime sem dado original contra regime com 10% preservados (p. 4). `[V]`
- Com e sem penalidade de repetição (p. 4). `[V]`

## 5. Limites declarados pelos autores

- Não treinaram do zero modelos de linguagem maiores, pelo custo e pela emissão de carbono; o ajuste fino é apresentado como prova de conceito (p. 3). `[V]`
- A teoria trata do limite de infinitas gerações; o experimento observa poucas (p. 4). `[V]`
- Não está claro como rastrear em escala o conteúdo gerado por LLM colhido da internet (p. 5). `[V]`

## 6. O que o projeto usa

O projeto não registrou lacunas nem oportunidades; a ligação é com as perguntas do artigo da disciplina.

| Pergunta do artigo | O que o estudo oferece |
|---|---|
| Como a transição do período pré-LLM para o pós-LLM modifica a gestão do ciclo de curadoria de dados e descoberta de conhecimento em sistemas de apoio à decisão? | um risco próprio do período posterior: o dado gerado volta a ser insumo `[I]` |
| Como mudam os requisitos e os controles de qualidade e proveniência? | saber o que é gerado e guardar acesso a dado humano passam a ser requisitos (p. 5) `[V]` |
| Que lacunas permanecem ou surgem depois dos LLMs? | rastrear conteúdo gerado em escala fica em aberto (p. 5) `[V]` |

O termo "model collapse" também aparece nas fórmulas de busca (`05-pesquisa/buscas/consultas.md`). `[V]`

**Onde o artigo da disciplina cita.** A frase em `introducao.tex` (linha 1), sobre a degradação de modelos treinados recursivamente com dados gerados, confere. `[V]` p. 1.

## 7. O que não podemos afirmar

- **Todo uso de dado sintético.** O resultado é sobre uso sem critério em gerações sucessivas. Com 10% de dado original, a degradação relatada é pequena. `[V]` pp. 1 e 4.
- **Modelos grandes e treino do zero.** O experimento com linguagem usa um modelo pequeno, um corpus e ajuste fino. `[V]` pp. 3-4; `[I]`.
- **Outros idiomas e domínios.** Só o wikitext2, um corpus de texto em inglês, foi medido no texto principal. `[I]`
- **Sistemas de apoio à decisão.** Nada foi medido sobre recuperação, anotação ou decisão. `[I]`
- **Misturas e filtros reais.** O texto principal não mede dado de várias fontes nem filtragem do que é gerado. `[I]`
- **VAE e misturas de gaussianas.** Os experimentos estão no suplementar, que não lemos. `[NV]`

## 8. Cálculos e leituras nossas (`[I]`)

- Lemos "from 20 to 28" como perda de 20 a 28 pontos, e não como perplexidade que vai de 20 a 28. Razões: o modelo com dado real já marca 34, o texto fala em perder desempenho e o eixo da Figura 1b vai até 60. Isso daria algo entre 54 e 62. `[I]`
- O documento interno do grupo sobre curadoria de dados descreve esse resultado como perplexidade que passa de 20 para 28, e acrescenta um erro relativo de 40%. A [ficha dele](Interno-2026-curadoria-de-dados-moderna.md) repete os dois valores. Essa leitura não bate com o artigo. `[I]`
- Leitura nossa: para o artigo da disciplina, "sem critério" é o qualificador que evita generalizar o resultado. `[I]`

## 9. Referências cruzadas

- [Ficha do documento interno sobre curadoria](Interno-2026-curadoria-de-dados-moderna.md): usa o resultado, com a divergência da seção 8.
- [Ficha de Ji et al. sobre alucinação](Ji-2023-alucinacao.md): outro risco citado na mesma frase da introdução.

## 10. Para o autor reler

1. Corrigir, onde for usado, o "20 para 28" do documento interno.
2. Decidir se a introdução diz "sem critério".
3. A bibliografia do artigo não traz volume e páginas.
4. Não conferimos o que a correção de 2025 mudou. `[NV]`

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: avaliação empírica. Abordagem: com LLM.
- Não trata de: tarefas e automação, papel das pessoas.

O estudo, que combina intuição teórica e experimentos, mostra que treinar modelos generativos com dados produzidos por modelos anteriores leva ao colapso de modelo. Os experimentos usam GMMs, VAEs e, em especial, o modelo de linguagem OPT-125m ajustado com o conjunto wikitext2 e dados gerados por gerações sucessivas.

### Conclusões do estudo

- O uso indiscriminado de conteúdo gerado por modelos no treinamento causa defeitos irreversíveis nos modelos resultantes, que perdem as caudas da distribuição original. (p. 1: «We find that indiscriminate use of model-generated content in training causes irreversible defects in the resulting models, in which tails of the original content distribution disappear»)
- O acesso à distribuição original de dados é crucial, e tarefas em que as caudas importam exigem dados reais produzidos por humanos. (p. 1: «We note that access to the original data distribution is crucial: in learning tasks in which the tails of the underlying distribution matter, one needs access to real human-produced data»)
- Para sustentar o aprendizado por longo tempo, é preciso preservar o acesso à fonte de dados original e manter disponíveis dados não gerados por LLMs. (p. 5: «To sustain learning over a long period of time, we need to make sure that access to the original data source is preserved»)

### Subpergunta 2: arquiteturas

- O colapso de modelo é mostrado em GMMs, VAEs e LLMs. (p. 1: «We give examples of model collapse for GMMs, VAEs and LLMs»)
- Nos experimentos com LLM, os dados de cada ciclo vêm de outro modelo pré-treinado já ajustado. (p. 3: «The data here come from another fine-tuned pre-trained model»)

### Subpergunta 4: qualidade e proveniência

- Os autores apontam que distinguir dados gerados por LLMs de outros dados levanta questões de proveniência, e não está claro como rastrear esse conteúdo em escala. (p. 5: «The need to distinguish data generated by LLMs from other data raises questions about the provenance of content that is crawled from the Internet: it is unclear how content generated by LLMs can be tracked at scale»)
- Uma opção apontada pelos autores é a coordenação entre a comunidade para que as partes que criam e implantam LLMs compartilhem informação sobre proveniência. (p. 5: «One option is community-wide coordination to ensure that different parties involved in LLM creation and deployment share the information needed to resolve questions of provenance»)
- Para tarefas em que as caudas importam, os autores dizem que é preciso acesso a dados reais produzidos por humanos. (p. 1: «We note that access to the original data distribution is crucial: in learning tasks in which the tails of the underlying distribution matter, one needs access to real human-produced data»)

### Subpergunta 5: avaliação

- Cada experimento com LLM foi repetido cinco vezes, com sementes de aleatoriedade diferentes. (p. 4: «Each experiment is run five times and the results are shown as five separate runs with different randomness seeds»)
- Preservar dados originais permite um ajuste fino melhor, com pouca degradação do desempenho. (p. 4: «We find that preservation of the original data allows for better model fine-tuning and leads to only minor degradation of performance»)

### Subpergunta 6: lacunas

- Os experimentos usam um número finito, em geral pequeno, de gerações. (p. 4: «To be precise, in all experiments, generational learning is only performed on a finite (usually small) number of generations»)
- Os dois conceitos próximos da literatura citados no texto não explicam totalmente o fenômeno, porque o contexto é diferente. (p. 1: «Neither is able to explain the phenomenon of model collapse fully, as the setting is fundamentally different»)

### O que foi medido

- Perplexidade média do modelo ajustado com dados reais, em comparação com a linha de base zero-shot: 34 contra 115 na linha de base zero-shot (OPT-125m, conjunto wikitext2) (p. 4: «The original model fine-tuned with real wikitext2 data obtains 34 mean perplexity, from the zero-shot baseline of 115, that is, it successfully learns the task»)
- Perda de desempenho com cinco épocas e sem dados originais preservados: de 20 para 28 pontos de perplexidade (OPT-125m, conjunto wikitext2, gerações com dados sintéticos) (p. 4: «We find that training with generated data allows us to adapt to the underlying task, losing some performance, from 20 to 28 perplexity points»)
- Degradação com 10% dos dados originais preservados e dez épocas: degradação pequena, segundo o texto, sem número informado (OPT-125m, conjunto wikitext2) (p. 4: «We find that preservation of the original data allows for better model fine-tuning and leads to only minor degradation of performance»)

### Antes e depois dos LLMs

- Com a chegada dos LLMs, a poluição de dados pode ocorrer em escala maior, porque pode ser automatizada. (p. 4: «What is different with the arrival of LLMs is the scale at which such poisoning can happen once it is automated»)
- Com os LLMs, grande parte do texto da internet pode passar a ser gerada por modelos, cenário que o estudo analisa. (p. 1: «Here we consider what may happen to GPT-{n} once LLMs contribute much of the text found online»)

### Limites

- Os experimentos usam um número finito, em geral pequeno, de gerações. (p. 4: «To be precise, in all experiments, generational learning is only performed on a finite (usually small) number of generations»)
- O próprio texto aponta que os experimentos com linguagem levaram semanas para rodar. (p. 3: «Note that even the language experiments described in this paper took weeks to run»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
- [PDF original](https://www.nature.com/articles/s41586-024-07566-y.pdf) (cópia local, fora do git: `05-pesquisa/referencias-pdf/Shumailov-2024-colapso-modelos.pdf`) e [texto extraído](../referencias-md/Shumailov-2024-colapso-modelos.md)
