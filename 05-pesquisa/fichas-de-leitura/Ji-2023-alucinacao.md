---
titulo: "Ficha de leitura: Ji et al. (2023), alucinação em geração de linguagem natural (levantamento)"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: fichas de leitura
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Ji et al. (2023), alucinação em geração de linguagem natural (levantamento)"
description: "Levantamento sobre alucinação em geração de linguagem natural (NLG, natural language generation): definição, causas, métricas e mitigação;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2202.03629"
  - resource: "https://doi.org/10.1145/3571730"
  - resource: ../referencias-md/Ji-2023-alucinacao.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Ji et al. (2023), alucinação em geração de linguagem natural (levantamento)

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2202.03629](https://arxiv.org/pdf/2202.03629) · **DOI:** [https://doi.org/10.1145/3571730](https://doi.org/10.1145/3571730) · **Página do artigo:** [https://arxiv.org/abs/2202.03629](https://arxiv.org/abs/2202.03629)
>
> **Texto extraído:** [`referencias-md/Ji-2023-alucinacao.md`](../referencias-md/Ji-2023-alucinacao.md) (marker-fast; 59 páginas, 4 tabelas, 1 imagem) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Ji-2023-alucinacao.pdf`, SHA-256 `2c095a109c69…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.CL · inferidas da leitura: divergência fonte-referência; métricas de fidelidade; geração de texto a partir de dados; alucinação numérica; avaliação humana; sumarização abstrativa; mitigação por limpeza de dados
>
> **Contribuição para a pesquisa:** Dá definição, tipos, causas, métricas e mitigações da alucinação, mostrando que o problema é anterior aos LLMs e que a qualidade dos dados é uma das causas. É levantamento sem experimento nem protocolo de busca: os percentuais são de terceiros e nada mede os agentes desta pesquisa, o português ou citações fabricadas. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Levantamento sobre alucinação em geração de linguagem natural (NLG, *natural language generation*): definição, causas, métricas e mitigação; está na pesquisa porque o artigo da disciplina o cita como um dos riscos conhecidos que acompanham os grandes modelos de linguagem (LLMs).

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título e autoria | *Survey of Hallucination in Natural Language Generation*. Ziwei Ji, Nayeon Lee, Rita Frieske, Tiezheng Yu, Dan Su, Yan Xu, Etsuko Ishii, Yejin Bang, Delong Chen, Wenliang Dai, Ho Shu Chan, Andrea Madotto e Pascale Fung | `[V]` PDF p. 1 |
| Versão lida | arXiv 2202.03629, **versão 7, de 14/07/2024**, no molde da ACM, com os campos de publicação por preencher (volume 1, número 1, fevereiro de 2022, DOI vazio) | `[V]` PDF p. 1 |
| Versão citada | *ACM Computing Surveys*, 2023, [DOI 10.1145/3571730](https://doi.org/10.1145/3571730) | `[NV]` não está no PDF; vem do `refs.bib` e do índice dos PDFs |
| Diferença conhecida | a seção 13, sobre LLMs, traz a nota de que foi atualizada em janeiro de 2024, depois do ano citado. O que a versão do periódico contém não foi verificado (`[NV]`) | `[V]` PDF pp. 1 e 36 |
| PDF local | `05-pesquisa/referencias-pdf/Ji-2023-alucinacao.pdf`, 59 páginas; licença não conferida (`[NV]`) | `[V]` |

Lido: pp. 1 a 20 (partes gerais e sumarização), 24 a 29 (perguntas e respostas e *data-to-text*) e 35 a 42 (LLMs e conclusão). **Não lido:** diálogo (pp. 20 a 24), tradução automática (pp. 29 a 33), visão e linguagem (pp. 33 a 35) e as referências (pp. 42 a 59).

## 2. O que foi avaliado

**Nada foi avaliado por experimento.** É um levantamento da literatura. O texto não descreve bases, termos de busca nem critérios de seleção (busca no PDF) `[I]`.

- **Organização (PDF pp. 1 e 4):** visão geral (definições, causas, métricas, mitigação, futuro); seis tarefas (sumarização abstrativa, diálogo, perguntas e respostas generativas, *data-to-text*, tradução e visão e linguagem); e LLMs `[V]`.
- **Definição (PDF p. 4):** texto gerado sem sentido ou infiel à fonte fornecida. Há duas classes: **intrínseca**, que contradiz a fonte, e **extrínseca**, que não pode ser verificada nela. A extrínseca nem sempre é erro `[V]`.
- **Fidelidade e factualidade (PDF p. 5):** fidelidade é coerência com a fonte dada; factualidade é conformidade com o mundo `[V]`.
- **Tolerância (PDF p. 5):** muito baixa em sumarização e em *data-to-text* (texto a partir de dados estruturados) `[V]`.
- **Causas nos dados (PDF pp. 5 a 8):** divergência entre fonte e referência, por coleta heurística ou pela natureza da tarefa; duplicatas não filtradas no corpus de pré-treino `[V]`.
- **Causas no treino e na inferência (PDF pp. 8 e 9):** representação imperfeita, erro de decodificação, viés de exposição e preferência pelo conhecimento guardado nos parâmetros `[V]`.
- **Métricas (PDF pp. 9 a 11):** estatísticas; baseadas em modelo (extração de informação, perguntas e respostas, inferência textual, classificadores, modelos de linguagem); e avaliação humana, ainda uma das mais usadas `[V]`.
- **Mitigação (PDF pp. 11 a 15):** por dados (construir ou limpar conjuntos, enriquecer a entrada) e por modelo e inferência (arquitetura, treino, pós-processamento) `[V]`.
- **LLMs (PDF pp. 35 a 42):** a definição passa a incluir o desvio dos dados de treino; a fluência torna o erro mais difícil de achar; métricas com e sem referência; mitigação por qualidade dos dados, geração aumentada por recuperação (RAG), reforço com retorno humano, decodificação, cadeias de raciocínio, pós-edição e conjunto de modelos `[V]`.

## 3. Os números e o que cada um mede

Todos vêm de trabalhos citados. As condições originais **não foram conferidas** (`[NV]`).

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| 62% | primeiras frases do WikiBio com informação que não está na caixa de dados correspondente | citado de Dhingra e colegas | `[V]` p. 7 |
| 25% | resumos de sistemas de sumarização abstrativa com conteúdo alucinado | três sistemas anteriores aos LLMs atuais, citado de Falke e colegas | `[V]` pp. 9 e 17 |
| 74% | amostras do conjunto QMSum com fatos inconsistentes | citado de Zhong e colegas | `[V]` p. 20 |
| 817 perguntas, 38 categorias | benchmark de veracidade TruthfulQA | citado de Lin e colegas | `[V]` p. 26 |
| 41% para 21% | taxa de alucinação em tarefas de domínio fechado, do GPT-3 para o InstructGPT | citado; o texto extraído perdeu o segundo valor, conferido no PDF | `[V]` p. 39 |

### Figuras e tabelas em imagem (lidas na imagem)

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![esquemas de treino](../referencias-md/imagens/107700708513d600.png)](../referencias-md/imagens/107700708513d600.png) | PDF p. 13 | Figura 1 (`10770070`) | três esquemas de treino contra alucinação `[V]` | *Planning/Sketching*, *Reinforcement Learning*, *Multi-task Learning* `[V]`; sem números | o mesmo, em texto (pp. 13 e 14) |

## 4. O que é comparado

- Não há comparação com resultado próprio.
- Os autores se diferenciam de levantamentos anteriores, restritos a uma tarefa (sumarização ou tradução) (PDF p. 3) `[D]`.
- A Tabela 2 (PDF p. 7) distribui métricas e métodos de mitigação por tarefa `[V]`.

## 5. Limites

**Declarados** `[V]`:

- O foco são tarefas com entrada em texto contra a qual a saída pode ser conferida; o multimodal aparece de forma breve (PDF p. 3).
- Não há seção de limitações do próprio levantamento.

**Problemas em aberto que os autores apontam** `[V]`:

- métricas finas, verificação de fatos e métricas que se generalizem (PDF p. 15);
- alucinação em **números** (PDF pp. 16 e 29);
- alucinação extrínseca, textos longos, raciocínio e controle (PDF pp. 16 e 17);
- línguas e domínios com poucos recursos e a expressão de incerteza (PDF p. 41);
- pouca compreensão teórica da alucinação em LLMs (PDF p. 42).

**Achados pela leitura** `[I]`:

- Sem protocolo de busca, o levantamento não permite dizer quanto da literatura cobre.
- A maior parte trata de modelos anteriores aos LLMs de uso geral; os LLMs ficam numa seção posterior.

## 6. O que o projeto usa

O contexto da pesquisa ainda não tem eixos, diferenciais nem lacunas registradas, e a linha de base `B1` não está descrita. As ligações abaixo são com as perguntas do artigo da disciplina.

- **Citação** (`sections/introducao.tex`, linha 1): "alucinação em geração de linguagem" como risco conhecido. Confere (PDF pp. 1 e 3) `[V]`.
- **Pergunta central (antes e depois dos LLMs):** a alucinação **não começa com os LLMs**; já era estudada em sumarização, tradução e *data-to-text* (PDF pp. 1 a 5). O que o levantamento diz que muda com os LLMs é a definição mais ampla e a dificuldade de perceber o erro (PDF p. 36) `[I]`.
- **Qualidade e proveniência:** a qualidade e a duplicação dos dados são causa (PDF pp. 5 a 8) e a limpeza é mitigação (PDF pp. 12 e 38). Liga a curadoria ao risco `[I]`.
- **Tarefas do ciclo:** gerar texto a partir de tabelas, registros de bases e grafos tem erro próprio (PDF p. 27) `[V]`; vale para relatórios gerados de uma base curada `[I]`.
- **Avaliação:** métricas comuns de qualidade de texto correlacionam mal com o julgamento humano sobre alucinação (PDF p. 9) `[V]`.
- **Pergunta sobre o processo:** a separação entre intrínseca e extrínseca pode classificar os erros achados ao conferir fichas escritas por agente contra a fonte `[I]`.

## 7. O que não podemos afirmar

- Qual é a taxa de alucinação dos LLMs atuais ou dos agentes usados nesta pesquisa: não há medida.
- Que os percentuais citados se comparam entre si: medem tarefas, dados e sistemas diferentes.
- Nada específico sobre português, curadoria de registros bibliográficos ou apoio à decisão.
- Nada sobre **citações fabricadas**: o levantamento não trata do tema (busca no PDF). Para isso o artigo usa outra referência.
- Que o conteúdo sobre LLMs está na versão de 2023 que o artigo cita (`[NV]`).

## 8. Cálculos e leituras nossas (`[I]`)

- O resumo diz que o levantamento tem duas partes e enumera três (PDF p. 1). A leitura provável é que a parte de LLMs entrou depois.
- De 41% para 21% é uma redução de cerca de metade. Não se aplica fora das tarefas e dos modelos medidos.

## 9. Referências cruzadas

- [Tan et al. (2024), LLMs para anotação](Tan-2024-llm-anotacao.md): alucinação como risco das anotações.
- [Gao et al. (2023), respostas com citações](Gao-2023-alce-citations.md): avaliação automática do apoio das afirmações.
- [Walters (2023), citações fabricadas (texto extraído)](../referencias-md/Walters-2023-citacoes-fabricadas.md): o risco que este levantamento não cobre.

## 10. Para o autor reler

- Escolher entre citar a versão do periódico (2023) ou a versão 7 do arXiv. Se algo da seção sobre LLMs for usado, citar a versão 7.
- Se a introdução deve dizer que a alucinação é anterior aos LLMs, para não parecer um risco novo.
- Conferir na versão do periódico a existência e o conteúdo da seção sobre LLMs.

## Veja também

- [Texto extraído](../referencias-md/Ji-2023-alucinacao.md)
- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
