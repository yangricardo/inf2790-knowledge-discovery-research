---
titulo: "Ficha de leitura: Asai et al. (2026), OpenScholar, síntese de literatura com recuperação"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Asai et al. (2026), OpenScholar, síntese de literatura com recuperação"
description: "Artigo da revista Nature sobre o OpenScholar, sistema que busca passagens em artigos científicos e escreve respostas longas com citações;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://www.nature.com/articles/s41586-025-10072-4.pdf"
  - resource: "https://doi.org/10.1038/s41586-025-10072-4"
  - resource: ../referencias-md/Asai-2026-openscholar.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Asai et al. (2026), OpenScholar, síntese de literatura com recuperação

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://www.nature.com/articles/s41586-025-10072-4.pdf](https://www.nature.com/articles/s41586-025-10072-4.pdf) · **DOI:** [https://doi.org/10.1038/s41586-025-10072-4](https://doi.org/10.1038/s41586-025-10072-4)
>
> **Texto extraído:** [`referencias-md/Asai-2026-openscholar.md`](../referencias-md/Asai-2026-openscholar.md) (marker-fast; 20 páginas, 14 tabelas, 7 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Asai-2026-openscholar.pdf`, SHA-256 `7d3d5b5cf460…`
>
> **Palavras-chave** inferidas da leitura: retrieval-augmented generation; síntese de literatura; citações fabricadas; citation precision; ScholarQABench; self-feedback; reranking; avaliação por especialistas; verificação de citações
>
> **Contribuição para a pesquisa:** Mede correção e citações de respostas com recuperação sobre literatura científica, contra modelos sem busca e especialistas (108 perguntas julgadas): sem busca, o GPT-4o deu títulos inexistentes em 78,7% (computação) e 94,8% (biomedicina). Não cobre triagem, revisão com protocolo, gestão nem ciências sociais, e o empate de citação com especialistas é do modelo de 8 bilhões, por medida automática. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Artigo da revista *Nature* sobre o OpenScholar, sistema que busca passagens em artigos científicos e escreve respostas longas com citações; está na pesquisa porque o artigo o cita para a síntese de literatura com recuperação e para o problema das citações fabricadas. A técnica de base é a geração aumentada por recuperação (RAG, *retrieval-augmented generation*) sobre grandes modelos de linguagem (LLM, *large language model*).

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título e autores | *Synthesizing scientific literature with retrieval-augmented language models*. Akari Asai, Jacqueline He, Rulin Shao, Weijia Shi, Amanpreet Singh e outros | `[V]` PDF p. 1 |
| Veículo | *Nature*, vol. 650, 26 de fevereiro de 2026, 857-863 na paginação da revista (artigo principal); DOI [10.1038/s41586-025-10072-4](https://doi.org/10.1038/s41586-025-10072-4) | `[V]` PDF pp. 1 e 7 |
| Datas | recebido em 16 de fevereiro de 2025, aceito em 17 de dezembro de 2025, on-line em 4 de fevereiro de 2026; a cópia traz a marca "modified publication 2026" | `[V]` PDF pp. 1 e 7 |
| Revisão por pares | sim; os autores declaram não ter conflito de interesse | `[V]` PDF p. 13 |
| Licença | CC BY-NC-ND 4.0 | `[V]` PDF p. 7 |
| PDF local | `05-pesquisa/referencias-pdf/Asai-2026-openscholar.pdf`, 20 páginas, fora do git (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Entrada no artigo | chave `asai2026openscholar`: título, veículo, volume, páginas, ano e DOI conferem. O número 8103 não aparece no PDF `[NV]` | `[V]` `refs.bib` |

**O que foi lido:** o texto extraído inteiro, com os métodos (PDF pp. 8-13) e os dados estendidos (PDF pp. 14-20); as listas de referências por alto. **O que não foi lido:** as informações suplementares, que não estão no PDF.

## 2. O que foi avaliado

**Pergunta, em paráfrase nossa** `[I]`: uma recuperação feita para literatura científica melhora a correção e as citações de respostas longas, comparada a modelos sem busca, a outros sistemas e a especialistas?

**Sistema (PDF pp. 2, 8-9)** `[V]`:

- três fontes de busca: um acervo próprio (*OpenScholar DataStore*, OSDS), a interface de programação (API) do Semantic Scholar e a busca na web;
- reordenação das passagens, ciclo de autocrítica e verificação das citações;
- gerador intercambiável: versões com 8 bilhões (treinada pelos autores, OS-8B) e 70 bilhões de parâmetros, e com o GPT-4o (OS-GPT-4o).

**Comparados (PDF p. 3)** `[V]`: modelos sem busca (Llama 3.1 de 8 e 70 bilhões e GPT-4o `gpt-4o-2024-05-13`); os mesmos com busca simples no acervo; o PaperQA2, usando o acervo dos autores; e o Perplexity Pro.

**Material de teste: ScholarQABench.** Perguntas de computação, física, neurociência e biomedicina (PDF p. 1) `[V]`. Tamanhos por tarefa (PDF p. 19) `[V]`: SciFact 208, PubMedQA 843, QASA 1.375, Scholar-CS 100, Scholar-Bio 1.451, Scholar-Neuro 1.308 e Scholar-Multi 108.

**Medidas** `[V]`:

- correção: acurácia ou sobreposição de texto nas tarefas de um artigo; rubrica na tarefa de computação (Scholar-CS); um modelo juiz, o Prometheus, em Scholar-Multi (PDF pp. 3 e 11);
- citação: precisão, revocação e F1 (média harmônica das duas), calculadas de forma automática (PDF p. 11);
- avaliação humana: especialistas julgam a resposta do sistema contra a de outro especialista (PDF p. 5).

## 3. Os números e o que cada um mede

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| 45 milhões | artigos de acesso aberto no acervo (versão 3, até outubro de 2024) | as avaliações usaram a versão 2, até janeiro de 2023 | p. 8 `[V]` |
| 2.967 e 208 | perguntas escritas por especialistas e respostas longas no *benchmark* | quatro áreas | p. 1 `[V]` |
| 78% a 90% | citações fabricadas pelo GPT-4o quando pedem que cite literatura recente | frase do resumo e da introdução; computação e biomedicina | p. 1 `[V]` |
| 78,7% (4,52 de 5,74) | referências com título inexistente por resposta, GPT-4o sem busca | computação | p. 4, Tabela 2 `[V]` |
| 94,8% (4,97 de 5,24) | o mesmo | biomedicina | p. 4, Tabela 2 `[V]` |
| 92,1% e 97,6% | o mesmo, Llama 3.1 de 8 bilhões | computação e biomedicina | p. 4, Tabela 2 `[V]` |
| 78,1% e 96,6% | o mesmo, Llama 3.1 de 70 bilhões | computação e biomedicina | p. 4, Tabela 2 `[V]` |
| 0 (em 9,65 e 6,25 citações por resposta) | títulos inexistentes no OS-8B | computação e biomedicina | p. 4, Tabela 2 `[V]` |
| 39% | títulos inexistentes na mesma análise com o GPT-5 | sem busca | p. 4 `[V]` |
| 45,0; 45,6; 51,1; 57,7 | nota de rubrica: GPT-4o, PaperQA2, OS-8B, OS-GPT-4o | Scholar-CS | p. 3, Tabela 1 `[V]` |
| 0,1; 48,0; 47,9; 39,5 | F1 de citação dos mesmos quatro | Scholar-CS | p. 3, Tabela 1 `[V]` |
| 43,2 e 40,1 | precisão e revocação de citação de especialistas | Scholar-CS | p. 5, Tabela 3 `[V]` |
| 40,6 e 44,1; 41,1 e 38,1 | o mesmo, OS-8B e OS-GPT-4o | Scholar-CS | p. 5, Tabela 3 `[V]` |
| 44,4 e 41,5 | o mesmo, especialistas | Scholar-Multi | p. 5, Tabela 3 `[V]` |
| 42,5 e 43,2; 38,0 e 37,1 | o mesmo, OS-8B e OS-GPT-4o | Scholar-Multi | p. 5, Tabela 3 `[V]` |
| 31,9%; 50,8%; 70,0% | vezes em que a resposta do sistema foi preferida à do especialista: GPT-4o, OS-8B, OS-GPT-4o | 108 perguntas | p. 6, Tabela 4 `[V]` |
| 54,2%; 36,9%; 23,2% | vezes em que a do especialista foi preferida | 108 perguntas | p. 6, Tabela 4 `[V]` |
| 69,7%; 72,1%; 80,0% | respostas julgadas úteis | 108 perguntas | p. 6, Tabela 4 `[V]` |
| 2,4 e 2,0 vezes | tamanho das respostas do OS-GPT-4o e do OS-8B diante das humanas | os autores dizem que isso afeta o julgamento | p. 5 `[V]` |
| 75% | respostas encurtadas do OS-GPT-4o preferidas ou empatadas | cerca de 333 palavras | p. 5 `[V]` |
| 0,68 e 0,70 | concordância entre avaliadores | com empates e com empates unidos | p. 5 `[V]` |
| 12%, 23%, 29% e 9% | justificativas que citam organização, relevância, cobertura e acurácia de citação | 59 comparações com explicação escrita | pp. 5-6 `[V]` |
| 0,80 e 0,79 | concordância na rubrica entre duas pessoas e entre pessoa e modelo juiz | Scholar-CS | p. 11 `[V]` |
| 12,6; 39,1; 47,6 | F1 de citação só com web, só com Semantic Scholar e com as fontes combinadas | ablação em Scholar-CS | p. 4 `[V]` |
| US$ 0,003; US$ 0,05; US$ 0,3 a 2,3 | custo por pergunta: OS-8B, OS-GPT-4o, PaperQA2 | Scholar-CS | p. 3, Tabela 1 `[V]` |

### Figuras e tabelas em imagem (lidas na imagem)

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![fluxo do sistema](../referencias-md/imagens/a995e0052e16169b.jpg)](../referencias-md/imagens/a995e0052e16169b.jpg) | p. 14 | Dados estendidos, Fig. 1 (`a995e005`) | etapas de busca, reordenação, geração, autocrítica e citação | rótulos das etapas | descreve as mesmas etapas nos métodos |
| [![esquema de avaliação](../referencias-md/imagens/099ea942a834dfff.jpg)](../referencias-md/imagens/099ea942a834dfff.jpg) | p. 15 | Dados estendidos, Fig. 2 (`099ea942`) | quem julga o quê: GPT-4o Turbo na rubrica, modelo de atribuição nas citações, Prometheus na cobertura, relevância e organização | exemplo de pontuação | as medidas estão nos métodos |
| [![curva por número de passagens](../referencias-md/imagens/166be4c7d3dd2716.jpg)](../referencias-md/imagens/166be4c7d3dd2716.jpg) | p. 16 | Dados estendidos, Fig. 3 (`166be4c7`) | curvas conforme o número de passagens recuperadas | eixo de 5 a 25 passagens; sem legenda na imagem | a legenda está no texto |
| [![segunda curva por número de passagens](../referencias-md/imagens/bb275ffaf464bd21.jpg)](../referencias-md/imagens/bb275ffaf464bd21.jpg) | p. 17 | Dados estendidos, Fig. 4 (`bb275ffa`) | curvas conforme o número de passagens recuperadas | eixo de 5 a 25 passagens; sem legenda na imagem | a legenda está no texto |
| [![distribuição das notas humanas](../referencias-md/imagens/168c5f4ac111023c.jpg)](../referencias-md/imagens/168c5f4ac111023c.jpg) | p. 18 | Dados estendidos, Fig. 5 (`168c5f4a`) | notas dos especialistas por critério, resposta humana contra a do sistema | "útil": humano 46 e OS-GPT-4o 62; humano 43 e OS-8B 52; humano 62 e GPT-4o 57; a imagem não diz a unidade | o texto dá médias, não a distribuição |
| [![tamanhos do benchmark](../referencias-md/imagens/7cd28b057a627cc1.png)](../referencias-md/imagens/7cd28b057a627cc1.png) | p. 19 | Dados estendidos, Tabela 1 (`7cd28b05`) | composição do ScholarQABench | tamanhos por tarefa, repetidos na seção 2 | o texto dá o total |
| [![ablações](../referencias-md/imagens/181047970007dfd1.jpg)](../referencias-md/imagens/181047970007dfd1.jpg) | p. 20 | Dados estendidos, Tabela 2 (`18104797`) | o que se perde sem cada componente e com uma só fonte | OS-8B em Scholar-CS, F1 de citação: 47,9 completo e 28,2 sem reordenação | o texto resume as ablações |

## 4. O que é comparado

- **Efeito do conjunto de técnicas:** o mesmo gerador sem busca, com busca simples e dentro do OpenScholar (PDF p. 3, Tabela 1) `[V]`.
- **Efeito de cada componente:** sem treino, sem reordenação, sem autocrítica, sem verificação de citação, e com uma só fonte (PDF p. 20) `[V]`.
- **Outros sistemas:** PaperQA2 e Perplexity Pro; deste não se extraem citações para avaliar (PDF p. 3) `[V]`.
- **Pessoas:** respostas de especialistas, julgadas por especialistas (PDF pp. 5-6) `[V]`.

## 5. Limites

Declarados pelos autores (PDF pp. 6-7) `[V]`:

- não afirmam que sistemas com LLM automatizem a síntese de literatura;
- os conjuntos escritos por pessoas são pequenos, o que pode trazer variância e viés de quem anotou;
- a avaliação automática é imperfeita: pesos heurísticos na rubrica, possível inflação de nota e precisão de citação por frase, que pode ser severa;
- o *benchmark* é público e estático, com risco de contaminação;
- só computação, biomedicina e física; nada de ciências sociais nem de outras engenharias;
- o sistema nem sempre recupera os artigos mais representativos, e a versão de 8 bilhões pode trazer informação sem apoio;
- o GPT-4o por API muda com o tempo, o que dificulta repetir o resultado;
- artigos protegidos por licença ficam fora;
- os avaliadores podem ter julgado mais a redação que a correção ou as citações; a análise humana das citações ficou como trabalho futuro.

## 6. O que o projeto usa

O [contexto da pesquisa](../contexto-da-pesquisa.md) ainda não tem eixos nem diferenciais, e não há lacuna registrada. As ligações abaixo são com as perguntas do artigo.

- **Pergunta sobre o processo** (pesquisa com agentes que permaneça rastreável e reprodutível): o texto apoia conferir cada referência gerada, a começar pela existência do título, e registrar a versão do modelo usado `[I]`.
- **Tarefas e automação:** a síntese de literatura é uma das tarefas em exame; os autores não afirmam automação completa (PDF p. 6) `[V]`.
- **Arquiteturas:** exemplo de RAG com várias fontes, reordenação, autocrítica e verificação de citação `[I]`.
- **Avaliação:** exemplo de três camadas (métrica automática, modelo juiz e especialista), com os limites de cada uma `[I]`.
- **Papel humano:** pouco. As pessoas entram como autoras de referência e avaliadoras, não como usuárias que decidem `[I]`.
- **Situação no artigo:** citado em `introducao.tex`, linha 1, e em `fundamentacao.tex`, linha 23; aparece na tabela de ferramentas como não usado `[V]`.
- **Anotação:** rótulo da linha de base.

## 7. O que não podemos afirmar

- **Que toda versão do OpenScholar iguale os especialistas em citação.** O resumo e a introdução falam do sistema em geral (PDF pp. 1-2); os resultados atribuem a igualdade ao OS-8B (PDF p. 4) `[V]`. Em Scholar-Multi, o OS-GPT-4o fica abaixo (PDF p. 5, Tabela 3) `[V]`. A medida é automática; a análise humana ficou para depois (PDF p. 7) `[V]`.
- **Que 78% a 90% valha para qualquer LLM ou uso.** É um modelo de maio de 2024, sem busca, e a medida é a existência do título (PDF p. 3) `[V]`. Com o GPT-5 a taxa citada é outra (PDF p. 4) `[V]`.
- **Que título existente seja citação que sustenta a frase.** São medidas diferentes: Tabela 2 conta títulos, e o F1 de citação mede apoio (PDF pp. 3-4) `[V]`.
- **Que valha para o tema desta pesquisa.** Não há perguntas de gestão, de ciências sociais ou de sistemas de apoio à decisão (PDF p. 6) `[I]`. O idioma das perguntas é o inglês `[I]`.
- **Quem avaliou:** 16 doutorandos e pós-doutorandos, de um a três por item (PDF pp. 5 e 7) `[V]`.
- **Repetições:** não vi desvio nem intervalo de confiança nas Tabelas 1 a 4, nem o número de execuções por configuração `[I]`.
- **O que o estudo não mede:** efeito sobre o trabalho de quem revisa (tempo, decisões), condução de revisão com protocolo e triagem, e cobertura completa da literatura de um tema `[I]`.

## 8. Cálculos e leituras nossas (`[I]`)

Contas sobre as Tabelas 1 e 3.

- Os ganhos de "6,1%", "5,5%" e "12%" do resumo são diferenças em pontos, não ganho relativo: 51,1 − 45,0 = 6,1; 51,1 − 45,6 = 5,5; 57,7 − 45,0 = 12,7 `[I]`.
- F1 calculado das médias de precisão e revocação (Tabela 3). Scholar-CS: especialistas 41,6; OS-8B 42,3; OS-GPT-4o 39,5. Scholar-Multi: especialistas 42,9; OS-8B 42,8; OS-GPT-4o 37,5; PaperQA2 47,0 `[I]`.
- A Tabela 1 dá ao OS-8B 47,9 de F1 em Scholar-CS, acima dos 42,3 obtidos da Tabela 3. A média de F1 por pergunta não poderia passar o F1 das médias. As duas tabelas parecem medir coisas diferentes ou uma tem erro; o texto não explica `[I]`.
- Divergências internas: "78% a 90%" para o GPT-4o (p. 1) contra 78,7% e 94,8% na Tabela 2 (p. 4); o tamanho do *benchmark* aparece como 2.967 perguntas, "3.000" na introdução e "2.200" na legenda da Fig. 1; a preferência pelo GPT-4o é 32% no resumo, 31% na p. 3; e 31,9% na Tabela 4 `[I]`.
- O acervo anunciado (45 milhões) não é o que gerou os números avaliados (versão até janeiro de 2023, mais as buscas por API e na web) `[I]`.

## 9. Referências cruzadas

- [Gao et al. (2023), ALCE](Gao-2023-alce-citations.md): trata da avaliação automática de citações; os autores do OpenScholar o citam ao definir precisão e revocação de citação.
- [Texto extraído](../referencias-md/Asai-2026-openscholar.md).
- PaperQA2: é o principal comparado e também é citado no artigo; ainda sem ficha.
- Walters e Wilder (2023), sobre citações fabricadas: citado no artigo; ainda sem ficha.

## 10. Para o autor reler

1. `fundamentacao.tex`, linha 23: dizer que os 78% a 90% são do GPT-4o **sem busca**, e que o empate com especialistas é do modelo de 8 bilhões, por medida automática.
2. Decidir se o artigo usa o intervalo do resumo (78% a 90%) ou os valores da Tabela 2.
3. Número 8103 da revista em `refs.bib`: não está no PDF `[NV]`.
4. Informações suplementares não lidas, entre elas a análise das justificativas (Tabela 27 do suplemento) `[NV]`.

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: método ou sistema. Abordagem: com LLM.

O estudo apresenta o OpenScholar, um sistema aberto de síntese de literatura científica que recupera passagens de 45 milhões de artigos de acesso aberto e gera respostas com citações. Avalia-o com o benchmark ScholarQABench e com especialistas, comparando modelos com e sem recuperação, incluindo GPT-4o, Llama 3.1 e PaperQA2.

### Conclusões do estudo

- OpenScholar-8B, um modelo aberto menor, supera o GPT-4o e o PaperQA2 em correção numa tarefa multiartigo do ScholarQABench. (p. 1: «Despite being a smaller open model, OpenScholar-8B outperforms GPT-4o by 6.1% and PaperQA2 by 5.5% in correctness on a challenging multi-paper synthesis task from the new ScholarQABench.»)
- A base de dados, o recuperador e o ciclo de autorrevisão do OpenScholar melhoram modelos prontos: com GPT-4o, o ganho de correção é de 12%. (p. 1: «OpenScholar’s data store, retriever and self-feedback inference loop improve off-the-shelf LMs: for instance, OpenScholar-GPT-4o improves the correctness of GPT-4o by 12%.»)
- Em comparações pareadas com especialistas, as respostas do OpenScholar venceram as humanas em 70% dos casos com GPT-4o e em 51% com o modelo de 8B. (p. 6: «Specifically, OpenScholar, using our trained 8B and GPT-4o achieves a 51% and 70% win rate against human-generated answers, respectively.»)
- Os autores liberam todos os artefatos (código, modelos, data store, bases e demo pública) para acelerar a pesquisa. (p. 6: «We open-source the OpenScholar code, data, model checkpoints, data stores and ScholarQABench, along with a public demo, to support and accelerate future research efforts.»)

### Subpergunta 1: tarefas e automação

- O OpenScholar responde consultas científicas buscando trechos relevantes em 45 milhões de artigos de acesso aberto e sintetizando respostas com citações. (p. 1: «Here we introduce OpenScholar, a specialized retrieval-augmented language model (LM)1 that answers scientific queries by identifying relevant passages from 45 million open-access papers and synthesizing citation-backed …»)
- O mesmo pipeline gera dados sintéticos de alta qualidade para treinar um modelo compacto de 8B, sem depender de LMs proprietários. (p. 1: «This same pipeline is used to generate high-quality synthetic data, enabling the training of a compact 8B model (OpenScholar-8B)»)

### Subpergunta 2: arquiteturas

- Segundo o texto, na RAG padrão a geração em uma só etapa pode gerar afirmações sem suporte ou respostas incompletas. (p. 9: «Although effective for tasks such as question answering2 , this one-step generation can lead to unsupported claims36 or incomplete output owing to missing information7,37.»)
- A recuperação combina uma base de dados vetorial, um bi-encoder e um cross-encoder para escolher as passagens que alimentam o gerador. (p. 8: «Extended Data Fig. 1 (top left) shows our retrieval pipeline, consisting of a data store D, a bi-encoder retriever»)
- Nas ablações, remover o reranking causou as maiores perdas de correção e de acurácia de citação. (p. 4: «Extended Data Table 2 shows notable drops in both correctness and citation accuracy for all removals, with the largest losses from removing reranking.»)

### Subpergunta 3: papel das pessoas

- Cada instância foi revisada por um a três avaliadores especialistas, conforme a disponibilidade. (p. 5: «Each instance was reviewed by one to three expert raters, depending on availability.»)
- Para reduzir viés, os avaliadores não avaliavam respostas às próprias perguntas, e as tarefas foram distribuídas a grupos diferentes de especialistas. (p. 5: «To minimize potential biases, we ensured that raters did not evaluate responses to their own questions by assigning evaluation tasks to different groups of experts.»)
- Criar esses conjuntos exige recursos intensivos, pois pede especialistas com doutorado e experiência de pesquisa. (p. 10: «First, creating such datasets is resource-intensive, as it requires PhD-level domain expertise and research experience, particularly when annotating»)

### Subpergunta 4: qualidade e proveniência

- Nos experimentos, o GPT-4o inventou citações em 78% a 90% dos casos sobre literatura recente, enquanto o OpenScholar teve acurácia de citação semelhante à de especialistas. (p. 1: «Although GPT-4o hallucinates citations 78–90% of the time, OpenScholar achieves citation accuracy on par with human experts.»)
- O gerador confere se as afirmações que exigem citação têm referências nas passagens recuperadas. (p. 9: «Specifically, the generator ensures that all citation-worthy statements—scientific claims requiring justification—are adequately supported by references from the retrieved passages.»)
- Dados sintéticos podem ter alucinações, escrita repetitiva ou seguimento fraco de instruções. (p. 9: «Despite its effectiveness and scalability, synthetic data may also contain issues such as hallucinations, repetitive writing or limited instruction-following39.»)
- Entre os modelos avaliados, 78% a 98% dos títulos citados eram inventados, com as piores taxas na biomedicina. (p. 4: «Across models, the share of cited papers that actually exist is very low: despite plausible-looking reference lists, 78–98% of titles are fabricated, with the worst rates in biomedicine.»)

### Subpergunta 5: avaliação

- Em tarefas de um só artigo, o OpenScholar supera consistentemente os outros modelos. (p. 3: «On single-paper tasks, OpenScholar consistently outperforms other models.»)
- Na avaliação humana, as duas versões do OpenScholar superaram as respostas de especialistas em mais de 50% dos casos. (p. 5: «Notably, both OpenScholar-GPT-4o and our OpenScholar-8B versions outperform human answers in more than 50% of cases»)
- O GPT-4o sem recuperação teve pouca cobertura e foi avaliado como menos útil que as respostas humanas, com 31% de vitórias. (p. 3: «By contrast, vanilla GPT-4o (that is, without retrieval) struggled with information coverage and was rated as less helpful than human experts, achieving only a 31% win rate against human responses.»)

### Subpergunta 6: lacunas

- Os próprios anotadores notaram que o OpenScholar nem sempre recupera os artigos mais representativos ou relevantes para certas perguntas. (p. 6: «First, as highlighted by our expert annotators, OpenScholar does not consistently retrieve the most representative or relevant papers for certain queries.»)
- O benchmark é estático e público, o que traz risco de contaminação em treinamentos futuros. (p. 6: «Third, ScholarQABench is a static, public benchmark, raising future contamination risks.»)
- O benchmark cobre principalmente ciência da computação, biomedicina e física, sem exemplos de ciências sociais. (p. 6: «Last, ScholarQABench primarily focuses on computer science, biomedicine and physics, with no instances from social sciences or other engineering and scientific disciplines.»)

### O que foi medido

- correção em tarefa multiartigo, diferença do OpenScholar-8B frente ao GPT-4o: 6,1% a mais (tarefa multiartigo do ScholarQABench) (p. 1: «Despite being a smaller open model, OpenScholar-8B outperforms GPT-4o by 6.1% and PaperQA2 by 5.5% in correctness on a challenging multi-paper synthesis task from the new ScholarQABench.»)
- rubrica de correção no Scholar-CS, OpenScholar-GPT-4o frente ao GPT-4o sozinho: 12,7 pontos a mais (Scholar-CS, rubrica de correção) (p. 3: «Specifically, OpenScholar-GPT-4o provides a 12.7-point improvement over GPT-4o alone in the Scholar-CS rubric score and a 5.3 improvement over standard RAG.»)
- taxa de citações inventadas pelo GPT-4o: 78% a 90% dos casos (citações de literatura recente em computação e biomedicina) (p. 1: «In our experiments, GPT-4o fabricated citations in 78–90% of cases when asked to cite recent literature across fields such as computer science and biomedicine.»)
- preferência de avaliadores especialistas frente a respostas humanas: mais de 50% dos casos para as duas versões do OpenScholar (avaliação humana de respostas a perguntas de revisão de literatura) (p. 5: «Notably, both OpenScholar-GPT-4o and our OpenScholar-8B versions outperform human answers in more than 50% of cases»)
- cobertura (nota do juiz LLM) do Llama 3.1 8B sem recuperação: 3,45 (respostas multiartigo avaliadas por juiz LLM) (p. 4: «This discrepancy is primarily driven by substantially lower coverage scores; for instance, Llama 3.1 8B achieves a coverage score of 3.45»)

### Limites

- A avaliação automática pode não capturar bem a qualidade, e a pontuação usa pesos heurísticos. (p. 6: «Second, our automatic evaluation may not perfectly capture quality.»)
- O OpenScholar nem sempre recupera os artigos mais representativos ou relevantes, e o modelo de 8B pode ter erros factuais. (p. 6: «OpenScholar outputs may contain factual inaccuracies or unsupported information, particularly in versions based on our 8B model, which has limited capacity for instruction-following and scientific knowledge.»)
- O sistema não usa artigos com licença de proteção na inferência; o uso de conteúdo protegido fica para trabalhos futuros. (p. 6: «Furthermore, note that Open- Scholar does not use license-protected papers at inference time.»)
- Os avaliadores humanos focaram na escrita e na utilidade geral, e não na precisão factual nem nas citações. (p. 6: «As a result, when assessing usefulness or pairwise preferences, annotators may have focused more on the overall quality of writing instead of carefully evaluating»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
