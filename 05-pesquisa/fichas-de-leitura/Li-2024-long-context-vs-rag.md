---
titulo: "Ficha de leitura: Li, Cao, Ma e Sun (2024), contexto longo contra RAG: avaliação e revisão"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Li, Cao, Ma e Sun (2024), contexto longo contra RAG: avaliação e revisão"
description: "Li et al. revisam nove estudos que comparam \"pôr tudo na janela do LLM\" (contexto longo, LC) com \"recuperar trechos\" (RAG), mostram por que eles discordam e refazem a comparação em 12 conjuntos de…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2501.01880"
  - resource: ../referencias-md/Li-2024-long-context-vs-rag.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Li, Cao, Ma e Sun (2024), contexto longo contra RAG: avaliação e revisão

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2501.01880](https://arxiv.org/pdf/2501.01880) · **Página do artigo:** [https://arxiv.org/abs/2501.01880](https://arxiv.org/abs/2501.01880)
>
> **Texto extraído:** [`referencias-md/Li-2024-long-context-vs-rag.md`](../referencias-md/Li-2024-long-context-vs-rag.md) (marker-fast; 18 páginas, 15 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Li-2024-long-context-vs-rag.pdf`, SHA-256 `bfdfa35e87b3…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.CL · inferidas da leitura: Long Context; RAG; question answering; chunk-based retrieval; summarization-based retrieval; context relevance; retriever selection; question filtering
<!-- estudo:fim -->

Li et al. revisam nove estudos que comparam "pôr tudo na janela do LLM" (contexto longo, LC) com "recuperar trechos" (RAG), mostram por que eles discordam e refazem a comparação em 12 conjuntos de perguntas e respostas, depois de tirar as perguntas que o modelo acerta sem contexto. Está no projeto como o contraponto de **evidência** ao artigo do CAG (ficha irmã): é o estudo que mede LC contra RAG em escala maior. Mas é só texto em inglês, com recuperação **dentro do contexto de cada pergunta**, e nada nele toca tabelas, números agregados ou uma camada semântica.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Long Context vs. RAG for LLMs: An Evaluation and Revisits*. Xinze Li, Yixin Cao, Yubo Ma e Aixin Sun (S-Lab, Nanyang Technological University; School of Computer Science, Fudan University). Preprint arXiv 2501.01880 v1, **27/12/2024** (cs.CL; o número 2501 reflete o mês de divulgação). O arXiv informa "14 pages excluding references and appendix" e não registra DOI nem periódico | `[V]` PDF p. 1; API do arXiv |
| Link (DOI, arXiv ou página oficial) | [arXiv 2501.01880](https://arxiv.org/abs/2501.01880); [DOI 10.48550/arXiv.2501.01880](https://doi.org/10.48550/arXiv.2501.01880). Código e conjuntos ampliados: github.com/lixinze777/LC_VS_RAG (nota 1, p. 2); **não** abri nem executei | `[V]` identificadores; `[NV]` conteúdo do código |
| PDF local | `../referencias-pdf/Li-2024-long-context-vs-rag.pdf` (18 páginas; sha256 no [INDEX](../referencias-pdf/INDEX.md)). É a v1 do arXiv | `[V]` |
| Estado da evidência | **Preprint**. O OpenAlex (2026-11-13) só lista a localização arXiv, sem versão em conferência ou periódico; revisão por pares não encontrada `[NV]` | `[V]` OpenAlex e API do arXiv; `[NV]` publicação posterior |
| **Não confundir com** | **Li, Z. et al. (2024), *Retrieval Augmented Generation or Long-Context LLMs?* (Self-Route, EMNLP Industry)**: outro grupo e outro estudo, citado por este artigo (como "Li et al., 2024") e pelo artigo do CAG. As duas fichas aqui são de autores diferentes | `[V]` lista de referências, p. 15-17 |

## 2. O que foi avaliado

**Pergunta de pesquisa.** Contexto longo ou RAG é melhor para responder a perguntas que dependem de um texto externo? Por que estudos anteriores chegam a conclusões opostas, e o que muda quando se filtram as perguntas respondíveis sem contexto, se escolhe o melhor recuperador e se amplia a amostra? `[V]` p. 1-2.

### 2.1 Desenho: revisão mais avaliação em três fases

| Etapa | O que acontece | Onde |
|---|---|---|
| Revisão | Nove estudos que comparam ou combinam RAG e LC (Tabela 1) e uma linha do tempo de modelos e recuperadores (Figura 1). Eles divergem sobre combinar os dois métodos e sobre qual vence | `[V]` p. 2, 4-5 |
| Conjuntos | 12 conjuntos de QA de contexto longo: NQ, 2WikiMultihopQA, HotpotQA, MuSiQue, MultiFieldQA, NarrativeQA, QASPER, QuALITY, Coursera, TOEFL-QA, MultiDoc2Dial e NovelQA. Classificados por tipo (conhecimento, raciocínio, compreensão de leitura), contexto único ou múltiplo e modo (aberto ou múltipla escolha) | `[V]` p. 6-7 (Tabela 2) |
| Filtro | O GPT-4o responde **sem contexto**, com correspondência exata (EM) estrita; ficam só as perguntas que ele **erra**, para que o acerto dependa do contexto | `[V]` p. 6 |
| Conjunto-amostra | As perguntas originais: 2.246, das quais 1.564 passam no filtro (soma da coluna "# Kept" da Tabela 2; conta nossa) | `[V]` p. 7; `[I]` soma |
| Expansão | Mais perguntas, só das fontes originais (sem perguntas geradas por LLM), com passagens distratoras somadas ao contexto, como no LongBench. Coursera, MultiFieldQA e MultiDoc2Dial não são ampliados | `[V]` p. 6 |
| Conjunto completo | **19.188** perguntas, **13.628** após o filtro (71%) (Tabela 3). O texto da p. 6 diz 13.651 | `[V]` p. 6-7 |
| Fase 1 | Seis recuperadores no conjunto-amostra; o melhor segue para a fase 2 | `[V]` p. 7-9 |
| Fase 2 | LC contra RAG no conjunto completo, com o melhor recuperador e "o mesmo LLM". No LC, o contexto inteiro da pergunta; se passar da janela, **trunca-se o final** | `[V]` p. 7 |
| Fase 3 | Análise de quatro subconjuntos (só o RAG acerta; só o LC acerta; RAG melhor; LC melhor) por tipo de fonte e de pergunta | `[V]` p. 7, 9-11 |

### 2.2 Modelos, recuperadores, métricas e execuções

| Item | Conteúdo | Evidência |
|---|---|---|
| Contexto | Comprimento médio do contexto, no conjunto original, de 729 (TOEFL-QA) a 67.000 (NovelQA); a unidade não é dita. No conjunto ampliado o comprimento não é informado | `[V]` p. 7 (Tabela 2); `[NV]` unidade e ampliado |
| Modelos | GPT-4o faz o filtro e, nas Tabelas 5 e 6, é o gerador do RAG; o GPT-4-Turbo entra só como comparação do gerador. O texto diz que LC e RAG usam o mesmo LLM, mas **não nomeia** o da Tabela 4; `[I]` é o GPT-4o (os números do RAG coincidem com a linha do GPT-4o da Tabela 6). Outros modelos: "em andamento" | `[V]` p. 6-7, 10-11; `[I]` modelo do LC |
| Recuperadores | Em blocos: BM25, Contriever, `text-embedding-3-small`. Em índice (LlamaIndex): Tree Index e Sentence Window ("Window Parsing"). Por resumos: RAPTOR (árvore de resumos, busca "colapsada"). Tamanho do bloco, número de trechos e orçamento de tokens: **não informados** | `[V]` p. 7-8; `[NV]` configuração | <!-- revisar: trecho escrito para a pesquisa sobre emendas -->
| Prompt | O mesmo nos dois métodos: responder brevemente, sem explicação; em múltipla escolha, só as letras | `[V]` p. 8 |
| Métrica estrita | Correspondência exata (EM) | `[V]` p. 8 |
| Métrica frouxa | Conta como "melhor" o método que acerta por EM quando o outro erra, ou o de F1 maior; F1 sobre conjuntos de tokens únicos (Apêndice A) | `[V]` p. 8, 18 |
| Execuções | Não informadas; nenhum intervalo de confiança nem teste estatístico, embora a seção 3.2 invoque "significância" para justificar a ampliação | `[V]` (ausência); p. 6 |

## 3. Os números e o que cada um mede

### 3.1 Escolha do recuperador (Tabela 5, p. 9; conjunto-amostra filtrado, ≈ 1.564 perguntas)

"Acertos" é a contagem de respostas certas por EM, com o RAG usando aquele recuperador e o GPT-4o `[V]` p. 9.

| Recuperador (tipo) | Acertos (%) | Só RAG | RAG melhor |
|---|---|---|---|
| BM25 (blocos) | 319 (20,4) | 50 | 141 |
| Contriever (blocos) | 315 (20,1) | 43 | 143 |
| `text-embedding-3-small` (blocos) | 338 (21,6) | 47 | 151 |
| Tree Index (índice) | 470 (30,1) | 82 | 234 |
| Sentence Window (índice) | 555 (35,5) | 91 | 237 |
| **RAPTOR (resumos)** | **602 (38,5)** | **97** | **258** |

O LC **não** aparece nesta tabela: não há como ler aqui a distância entre cada recuperador e o contexto longo `[V]`.

### 3.2 LC contra RAG com RAPTOR, por conjunto (Tabela 4, p. 9; conjunto completo filtrado)

| Conjunto | Perguntas | LC acerta | RAG acerta | Só LC | Só RAG | LC melhor | RAG melhor |
|---|---|---|---|---|---|---|---|
| Coursera | 54 | 26 | 20 | 10 | 4 | 10 | 4 |
| 2WikiMHQA | 1.036 | 594 | 431 | 242 | 79 | 265 | 107 |
| HotpotQA | 1.113 | 876 | 723 | 212 | 59 | 231 | 67 |
| MultiFieldQA | 121 | 63 | 60 | 14 | 11 | 44 | 21 |
| NQ | 373 | 189 | 138 | 75 | 24 | 104 | 35 |
| NarrativeQA | 1.880 | 558 | 405 | 276 | 123 | 685 | 281 |
| QASPER | 2.674 | 884 | 863 | 517 | 496 | 1.011 | 762 |
| QuALITY | 2.725 | 2.290 | 2.050 | 402 | 162 | 402 | 162 |
| TOEFL-QA | 962 | 895 | 884 | 26 | 15 | 26 | 15 |
| MuSiQue | 1.663 | 821 | 663 | 344 | 186 | 426 | 225 |
| MultiDoc2Dial | 158 | 14 | 38 | 5 | 29 | 65 | 58 |
| NovelQA | 869 | 466 | 408 | 164 | 106 | 164 | 106 |
| **Total** | **13.628** | **7.676** | **6.683** | **2.287** | **1.294** | **3.433** | **1.843** |

`[V]` p. 9 (Tabela 4). "Só LC" e "só RAG" são perguntas certas por EM para um método e erradas para o outro. "LC melhor" e "RAG melhor" são a medida frouxa (EM ou F1 maior). Somei todas as colunas: batem com a linha de total `[I]`.

### 3.3 Os números do texto

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| **56,3% contra 49,0%** | Fração das perguntas certas por EM: LC 7.676 de 13.628; RAG (RAPTOR) 6.683 de 13.628 | Conjunto completo filtrado, GPT-4o `[I]` quanto ao modelo do LC | p. 9 (§5.2, Tabela 4) |
| 2.287 contra 1.294 | Perguntas certas só no LC contra só no RAG | Idem | p. 9 |
| "Quase 10%" | Só o RAG acerta: 1.294 de 13.628 = 9,5% (conta nossa); argumento de que o recuperador não é dispensável | Idem | p. 9 |
| 3.433 contra 1.843 | LC melhor contra RAG melhor, medida frouxa | Idem | p. 9 |
| MultiDoc2Dial: 5 contra 29 (estrito) e 65 contra 58 (frouxo) | Só LC contra só RAG; LC melhor contra RAG melhor | 158 perguntas; LC acerta 14 e RAG 38 | p. 9 (texto e Tabela 4) |
| Figura 3: Wikipedia 873 contra 348; histórias 842 contra 391; artigos e relatórios 531 contra 507; diálogos 31 contra 44 | Só LC contra só RAG, por tipo de fonte | Eixo rotulado "Word Count"; os valores são **contagens de perguntas** (conferi: somam 2.287 e 1.294, seção 8.2) | p. 10 |
| Figura 4: Quem 268/101, Quando 182/73, Onde 142/59, Qual 250/110, O que 919/468, Como 333/280, Por que 139/63, Outras 54/140 | Só LC / só RAG, por palavra interrogativa | Idem; "Outras" são perguntas gerais, em geral sim ou não | p. 10 |
| Tabela 6: BM25 319 (20,4) com GPT-4o e 310 (19,8) com GPT-4-Turbo; Tree Index 470 e 458; RAPTOR 602 e 589 | Troca do gerador do RAG, mantendo o recuperador | Conjunto-amostra | p. 11 |
| 19.188 → 13.628 (71%) | Perguntas do conjunto completo antes e depois do filtro; o menor aproveitamento é o do Coursera (32%) | Filtro por EM sem contexto, GPT-4o | p. 7 (Tabela 3) |
| "Cerca de 60%" | Respostas idênticas de RAG e LC em avaliações anteriores (Self-Route) | Citado de outro trabalho | p. 6 `[D]` |

## 4. O que é comparado

**O que muda entre as condições:** só a forma de entregar o contexto ao LLM. No LC, o contexto inteiro da pergunta; no RAG, os trechos ou nós que o RAPTOR escolhe **dentro desse mesmo contexto** (os documentos ou trechos são buscados do contexto disponível para a pergunta, p. 7) `[V]`.

**O que não muda:** o LLM (segundo o texto), o prompt, as perguntas filtradas, os documentos de origem e as métricas EM e F1 `[V]` p. 7-8.

**O que não é controlado (e afeta a leitura):**

- **A recuperação é feita dentro de um contexto já entregue à pergunta, não sobre um corpus.** Os autores dizem que contextos "sintéticos" (Wikipedia com ruído) já se parecem com um RAG feito na construção do conjunto (p. 12-13). O estudo não responde à pergunta de corpus grande, que nenhum LC comporta `[V]`; `[I]` consequência.
- **Contextos de Wikipedia são sintéticos.** Passagens relevantes mais ruído; os próprios autores avisam que isso pode criar viés contra o RAG, e que a sumarização pode cortar artigos de forma antinatural (p. 10). É nesse tipo de fonte que o LC mais ganha (Wikipedia: 873 contra 348) `[V]`; `[I]` leitura.
- **Um só RAG na comparação principal** (RAPTOR), com tamanho de bloco, número de trechos e orçamento de tokens não informados `[NV]`. O RAG recebe menos tokens que o LC; **custo, tokens e latência não são medidos**, só acerto `[V]` (ausência). <!-- revisar: trecho escrito para a pesquisa sobre emendas -->
- **Um só modelo na comparação principal** (GPT-4o; o texto não nomeia o do LC) e uma variação de gerador no RAG (GPT-4-Turbo) `[V]`.
- **O filtro usa o mesmo modelo.** Perguntas que o GPT-4o acerta sem contexto saem; o que sobra é um conjunto "difícil para o GPT-4o", e os níveis de acerto (56,3% e 49,0%) não representam a acurácia geral `[I]`. Três conjuntos (MultiDoc2Dial, QuALITY e TOEFL-QA) mantêm 100% das perguntas, o que sugere que o filtro quase não atua neles (possivelmente porque, sem o texto, o EM estrito não acerta); o artigo não explica o motivo `[I]` (p. 7, Tabela 3).
- **A escolha do recuperador usa o conjunto-amostra**, cujas perguntas parecem fazer parte do conjunto completo (três conjuntos não foram ampliados: são idênticos nas duas tabelas) `[I]`.
- **EM estrito sobre respostas livres de um LLM.** A normalização do texto não é descrita; o próprio texto admite que o EM penaliza respostas corretas porém diferentes, e por isso criou a medida frouxa (p. 8) `[V]`; `[NV]` normalização.
- **Sem execuções repetidas, desvio ou teste.** Diferenças pequenas por conjunto não podem ser lidas como reais sem isso (seção 8.1) `[I]`.

## 5. Limites declarados pelos autores

- A análise é só de **texto**; áudio, vídeo e multimodal ficam fora (p. 14, *Limitations*).
- A revisão cobre os artigos que comparam ou combinam RAG e LC, e os recuperadores e LLMs que eles usam, não todos os disponíveis (p. 14).
- As conclusões dependem das implementações e modelos usados; modelos ou recuperadores novos podem mudar o resultado. Dizem que o arcabouço de avaliação continua aplicável (p. 14).
- Não prometem que o recuperador escolhido (RAPTOR) supere todos os outros (p. 14).
- O contexto de Wikipedia, montado com ruído, pode enviesar contra o RAG (p. 10).
- O custo limita o número de modelos e de conjuntos: os resultados com outros modelos são dados como em andamento (p. 11), e os autores notam que cada estudo tem de escolher entre testar muitos modelos e ter um benchmark abrangente (p. 14).
- Não há uma definição fixa de "longo" na literatura; só dois dos nove estudos definem o limite (32k e 8k) (p. 12). O artigo não fixa um limiar próprio `[V]`; `[I]` quanto ao limiar.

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

- Tipo: avaliação empírica. Abordagem: com LLM.

O estudo revisa trabalhos que comparam contexto longo (LC) e geração com busca (RAG) em LLMs, e reavalia os dois com perguntas e respostas de várias bases, filtradas para exigir contexto externo e ampliadas. A comparação usa a mesma base de perguntas, a mesma LLM para responder e medidas de acerto por correspondência exata e por F1.

### Conclusões do estudo

- LC geralmente supera RAG em benchmarks de perguntas e respostas, sobretudo nas perguntas baseadas na Wikipédia. (p. 1: «We show that LC generally outperforms RAG in question-answering benchmarks, especially for Wikipedia-based questions.»)
- O RAG leva vantagem com informação fragmentada, sobretudo em diálogos e em perguntas gerais. (p. 14: «By contrast, RAG demonstrates advantages in handling fragmented information, particularly in dialogue-based scenarios and for more general questions.»)
- Os autores recomendam que qualquer quadro para comparar LC e RAG defina com clareza o que se considera contexto longo. (p. 13: «Therefore, any framework for comparing LC and RAG should clearly define what is considered»)

### Subpergunta 1: tarefas e automação

- A filtragem que tira as perguntas respondíveis sem contexto foi automatizada com o GPT-4o. (p. 6: «For our implementation, we use GPT-4o for question filtering due to its strong capabilities.»)
- A ampliação das bases coletou perguntas só das fontes originais, sem perguntas geradas ou aumentadas por LLM. (p. 6: «First, we collect questions only from the original source of each dataset, avoiding artificially generated or LLM-augmented questions.»)

### Subpergunta 2: arquiteturas

- Os autores separam a recuperação em três famílias: por fragmentos, por índice e por resumo. (p. 3: «We categorize retrieval strategies into three main approaches: chunk-based retrieval, which splits documents into smaller segments and then retrieves those most relevant to a query; index-based retrieval, which builds …»)
- Entre os recuperadores avaliados na amostra, RAPTOR teve a maior taxa de acerto, de 38,5%. (p. 8: «Among them, RAPTOR performs the best with a correct answer rate of 38.5%, while Index-based»)
- Os autores observam que a recuperação por fragmentos tem dificuldade quando a informação necessária está espalhada por vários trechos. (p. 9: «Chunk-based methods struggle when required information is spread across multiple chunks.»)

### Subpergunta 3: papel das pessoas

- Os autores examinaram à mão as perguntas que só um dos métodos errou, para a análise de casos. (p. 11: «We manually examine the questions that only RAG made mistakes, and those only LC made mistakes.»)
- Segundo o texto, o NovelQA é um conjunto de perguntas de alta qualidade, anotado por pessoas e criado por outro trabalho. (p. 6: «We also include the NovelQA (Wang et al., 2024a) dataset, a high-quality, human-annotated resource derived from long-form novels.»)

### Subpergunta 4: qualidade e proveniência

- O acerto exige correspondência exata estrita: o modelo precisa dar a resposta certa e mostrar compreensão completa da informação pedida. (p. 6: «We employ a strict exact-match scoring metric to ensure that the model not only provides the correct answer but also demonstrates a complete understanding of the required information.»)
- Os autores separam contexto longo realista de contexto sintético, que costuma ter baixa relevância, e pedem avaliações separadas para cada um. (p. 13: «It is crucial to distinguish between realistic long contexts and synthetic long contexts. When benchmarks include both types, separate evaluations are necessary, as synthetic contexts often have low relevance and may …»)
- Segundo os autores, dividir o texto em pedaços pode criar viés contra o RAG, ao quebrar a continuidade da informação. (p. 13: «Further chunking can introduce biases against RAG by disrupting the continuity of information within each piece.»)

### Subpergunta 5: avaliação

- Na avaliação completa, LC acertou mais de 2.000 perguntas que o RAG errou, e o RAG acertou quase 1.300 que o LC errou. (p. 9: «LC correctly answers more than 2,000 questions that RAG misses, while RAG exclusively answers almost 1,300 questions.»)
- A comparação usa um esquema de vitórias e derrotas entre LC e RAG, pergunta por pergunta. (p. 8: «We use a win-lose rate system to compare LC and RAG»)
- Mesmo com LC melhor no conjunto, quase 10% das perguntas só o RAG acerta, o que não é pouco. (p. 9: «Although LC shows better overall results than RAG, out of the 13,628 questions, almost 10% can be only answered correctly by RAG, which is not a small ratio.»)

### Subpergunta 6: lacunas

- Segundo o texto, técnicas clássicas de recuperação, como realimentação de relevância e expansão de consulta, ficaram de fora dos quadros existentes. (p. 14: «In addition to more advanced retrievers, certain information retrieval (IR) (Manning et al., 2008) techniques like relevance feedback (Harman, 1992) or query expansion (Carpineto and Romano, 2012) might further enhance …»)
- Segundo o texto, o custo de testar muitos modelos leva os trabalhos existentes a usar poucas bases e poucos modelos. (p. 14: «Computational Cost. Most existing studies test on 6 to 8 datasets, and it becomes increasingly expensive to conduct experiments on too many models.»)
- Ponderar as bases de forma diferente pode mudar o resultado final, o que torna frágeis as médias de avaliação. (p. 6: «Because each dataset has distinct characteristics, placing more emphasis on one dataset and less on another can alter the final results.»)

### O que foi medido

- perguntas acertadas só por um dos métodos, no conjunto filtrado e ampliado: LC acerta mais de 2.000 que o RAG erra; RAG acerta quase 1.300 que o LC erra (conjunto filtrado e ampliado de perguntas de várias bases, correspondência exata) (p. 9: «LC correctly answers more than 2,000 questions that RAG misses, while RAG exclusively answers almost 1,300 questions.»)
- perguntas em que um método é melhor que o outro, na avaliação frouxa (com F1): LC é melhor em 3.433 perguntas (conjunto filtrado e ampliado, avaliação frouxa) (p. 9: «When looking at the loose evaluation setting, LC answers 3,433 questions better than RAG,»)
- taxa de acerto por recuperador, na amostra de seleção: 38,5% com RAPTOR, a maior entre os recuperadores (amostra de perguntas usada para escolher o recuperador) (p. 8: «Among them, RAPTOR performs the best with a correct answer rate of 38.5%, while Index-based»)

### Antes e depois dos LLMs

- Com janelas de contexto maiores, alguns modelos cabem o documento inteiro, e a necessidade de recuperar trechos cai. (p. 4: «some models can contain the entire document, reducing the need to retrieve on documents.»)

### Limites

- Os autores admitem que o contexto sintético, montado com ruído, pode enviesar a comparação contra o RAG. (p. 10: «This synthetic context formation partially simulates the RAG process and may introduce an unfair bias against the RAG pipeline.»)
- Os autores não garantem que o método de recuperação escolhido supere todos os demais. (p. 14: «Although we experiment with index-based and summarization-based retrievers, we cannot promise that our selected method outperforms all retrieval strategies.»)
- Os experimentos usam implementações e modelos existentes; modelos ou métodos de recuperação mais novos podem mudar os resultados. (p. 14: «Our experiments rely on existing LC and RAG implementations, including specific retrieval methods and strong long-context models. As the field continues to evolve, newer models or retrieval strategies may alter the»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
