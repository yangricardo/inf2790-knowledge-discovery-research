---
titulo: "Ficha de leitura: Tan et al. (2024), LLMs para anotação e síntese de dados (levantamento)"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: fichas de leitura
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Tan et al. (2024), LLMs para anotação e síntese de dados (levantamento)"
description: "Levantamento sobre o uso de grandes modelos de linguagem (LLMs) para anotar e gerar dados;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://aclanthology.org/2024.emnlp-main.54.pdf"
  - resource: "https://doi.org/10.18653/v1/2024.emnlp-main.54"
  - resource: ../referencias-md/Tan-2024-llm-anotacao.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Tan et al. (2024), LLMs para anotação e síntese de dados (levantamento)

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://aclanthology.org/2024.emnlp-main.54.pdf](https://aclanthology.org/2024.emnlp-main.54.pdf) · **DOI:** [https://doi.org/10.18653/v1/2024.emnlp-main.54](https://doi.org/10.18653/v1/2024.emnlp-main.54)
>
> **Texto extraído:** [`referencias-md/Tan-2024-llm-anotacao.md`](../referencias-md/Tan-2024-llm-anotacao.md) (marker-fast; 28 páginas, 7 tabelas, 2 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Tan-2024-llm-anotacao.pdf`, SHA-256 `148d84298fa3…`
>
> **Palavras-chave** inferidas da leitura: dados sintéticos; LLM como juiz; filtragem de anotações; coanotação humano-LLM; ajuste fino supervisionado; alinhamento de modelos; colapso de modelo
>
> **Contribuição para a pesquisa:** Organiza o uso de LLMs em anotação em geração, avaliação com filtragem e uso das anotações, e lista riscos como alucinação, viés e colapso de modelo. É levantamento sem protocolo de busca declarado e sem medida própria de qualidade; foca linguagem natural e treino de modelos, não a curadoria em apoio à decisão. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Levantamento sobre o uso de grandes modelos de linguagem (LLMs) para anotar e gerar dados; está na pesquisa porque o artigo da disciplina o cita como evidência de que LLMs passaram a ser propostos para anotação, uma das tarefas do ciclo de curadoria.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autoria, veículo e ano | Zhen Tan, Dawei Li, Song Wang, Alimohammad Beigi, Bohan Jiang, Amrita Bhattacharjee, Mansooreh Karami, Jundong Li, Lu Cheng e Huan Liu. *Large Language Models for Data Annotation and Synthesis: A Survey*. *Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing* (EMNLP), pp. 930 a 957, novembro de 2024 | `[V]` PDF p. 1 |
| Link | [DOI 10.18653/v1/2024.emnlp-main.54](https://doi.org/10.18653/v1/2024.emnlp-main.54); [ACL Anthology](https://aclanthology.org/2024.emnlp-main.54.pdf) | `[NV]` o PDF não imprime o DOI |
| PDF local | `05-pesquisa/referencias-pdf/Tan-2024-llm-anotacao.pdf`, 28 páginas | `[V]` |
| Estado da evidência | levantamento publicado em anais; os autores declaram ter usado o ChatGPT-4 para revisar trechos do texto (PDF p. 24); licença não conferida (`[NV]`) | `[V]` PDF p. 24 |

Lido: pp. 1 a 10 e o apêndice (pp. 23, 24 e a primeira tabela, p. 25). Das demais tabelas (pp. 26 a 28) só foram procurados valores. A lista de referências (pp. 10 a 22) não foi lida.

## 2. O que foi avaliado

**Nada foi avaliado por experimento.** É um levantamento que organiza a literatura.

- **Escopo (PDF p. 2):** modelos de linguagem puros; os multimodais não são cobertos em profundidade `[V]`.
- **O que chamam de anotação (PDF pp. 1 e 2):** rótulos de classe, rótulos intermediários, confiança, preferência, relações entre entidades, papéis semânticos, ordem temporal e a geração de instruções, respostas, justificativas e avaliações para treinar modelos `[V]`.
- **Modelo conceitual (PDF p. 2):** um anotador (o LLM) e um aprendiz de tarefa, que usa os dados anotados `[V]`.
- **Três eixos:**
  - geração: instrução e resposta, rótulo, justificativa, comparação aos pares, avaliação em texto e dados de domínio (PDF pp. 2 a 6) `[V]`;
  - avaliação e filtragem das anotações (PDF pp. 6 e 7) `[V]`;
  - uso: ajuste fino, alinhamento e inferência (PDF pp. 7 e 8) `[V]`.
- **Método do levantamento:** o texto não descreve bases consultadas, termos de busca, período nem critérios de inclusão (busca no PDF) `[I]`.

**Como se avalia uma anotação, segundo o levantamento** (PDF pp. 6 e 7) `[V]`:

- pessoas comparam a saída do modelo com referências ou a examinam à mão;
- métricas próprias de cada tarefa;
- comparação com rótulos de referência numa pequena amostra rotulada;
- um LLM como juiz;
- filtros por regra, por fonte externa ou pelo próprio LLM.

**Antes e depois (PDF pp. 2 e 4):** conjuntos de dados e justificativas dependiam antes de anotadores e especialistas humanos, o que limitava a escala `[V]`.

## 3. Os números e o que cada um mede

O corpo do texto (pp. 1 a 10) não traz percentual nem métrica de qualidade de anotação (busca no PDF) `[I]`. Os números abaixo vêm de trabalhos citados e **não foram conferidos na fonte original** (`[NV]`).

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| 1 billion personas | coleção usada para diversificar dados sintéticos (Persona Hub) | trabalho citado | `[V]` p. 3 |
| US$ 600 pelo conjunto | custo de anotação do Self-Instruct, com GPT-3 | tabela do apêndice | `[V]` p. 25 |
| US$ 0,74 por amostra | custo do *Tree of Thoughts*, com GPT-4 | tabela do apêndice | `[V]` p. 25 |
| US$ 0,67 por amostra | custo do RLAIF (aprendizado por reforço com avaliação de IA), com PaLM-2 | tabela do apêndice | `[V]` p. 25 |
| US$ 223,55 pelo conjunto | custo do SynthIE (dados para extração de informação), com GPT-3.5 | tabela do apêndice | `[V]` p. 26 |

### Figuras e tabelas em imagem (lidas na imagem)

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| (vetorial, sem arquivo extraído; lida na página renderizada) | PDF p. 3 | Figura 1 | taxonomia em três blocos: geração, avaliação e uso das anotações `[V]` | geração: *Instruction & Response*, *Label*, *Rationale*, *Pairwise Feedback*, *Textual Feedback*, *Domain-specific Data*; avaliação: *Evaluating* e *Filtering & Selection*; uso: *Supervised Fine-tuning*, *Alignment Tuning*, *Inference Time* `[V]` | a extração só traz fragmentos da figura |
| [![painel do Stack AI](../referencias-md/imagens/8fc8723538e72d63.png)](../referencias-md/imagens/8fc8723538e72d63.png) | PDF p. 23 | Figura 3 (`8fc87235`) | tela de um fluxo de classificação com dois passos de LLM no serviço Stack AI `[V]` | *Input*, *OpenAI*, *gpt-4*, *Output*; sem resultado de avaliação | a legenda diz que é a interface para desenhar e acompanhar o fluxo; valor baixo para a pesquisa `[I]` |
| [![anotação no UBIAI](../referencias-md/imagens/196ddbcf5dc22a98.png)](../referencias-md/imagens/196ddbcf5dc22a98.png) | PDF p. 23 | Figura 4 (`196ddbcf`) | entidades marcadas num PDF de ficha de segurança química, na ferramenta UBIAI `[V]` | rótulos *PRODUCT_NAME*, *PRODUCT_NUMBER*, *CAS_NUMBER*, *USE_CASES* | a legenda diz que é o resultado de uma anotação; valor baixo para a pesquisa `[I]` |

## 4. O que é comparado

- Não há comparação entre métodos com resultado próprio.
- O levantamento se diferencia de outros sobre LLMs, voltados a arquitetura, treino e avaliação em tarefas finais, por focar a anotação (PDF p. 2) `[V]`.

## 5. Limites

**A seção *Limitations* (PDF p. 10) trata dos limites da anotação por LLM, não do levantamento** `[V]`:

- viés de amostragem e alucinação;
- reprodução de vieses sociais;
- dependência de dados de alta qualidade, cuja curadoria é trabalhosa;
- exigência de engenharia de *prompt* e de ajuste fino;
- risco de sobreajuste e pouca generalização;
- custo computacional.

**Outros riscos apontados** `[V]`: colapso de modelos treinados com saídas de outros modelos (PDF pp. 8 e 9); alucinação nas anotações, que pede verificação automática e manual (PDF p. 9); resultados enviesados ou injustos sem julgamento humano em decisões de alto risco (PDF p. 8).

**Achados pela leitura** `[I]`:

- Sem método de busca declarado, não se sabe o que ficou de fora.
- Não há peso de evidência: pré-publicações e artigos publicados aparecem lado a lado.
- As frases favoráveis da introdução (PDF p. 1) vêm sem medida no próprio texto.

## 6. O que o projeto usa

O contexto da pesquisa ainda não tem eixos, diferenciais nem lacunas registradas, e a linha de base `B1` não está descrita. As ligações abaixo são com as perguntas do artigo da disciplina.

- **Citações** (`sections/introducao.tex`, linha 1, e `sections/fundamentacao.tex`, linha 9): o uso de LLMs em anotação e síntese de dados confere com o resumo (PDF p. 1) `[V]`.
- **Tarefas e automação por etapa:** anotação e geração de dados passam a ser propostas para o LLM (PDF pp. 2 a 6) `[V]`.
- **Papel das pessoas:** o levantamento cita a coanotação entre pessoa e LLM, que reparte o trabalho conforme a incerteza (PDF pp. 3 e 9) `[V]`.
- **Qualidade e avaliação:** os modos de avaliar e filtrar das pp. 6 e 7 são candidatos a categorias de extração do estudo `[I]`.
- **Lacunas depois dos LLMs:** colapso de modelo, alucinação e ética (PDF pp. 8 e 9) `[V]`.
- **Pergunta sobre o processo:** as fichas desta pesquisa são anotação feita por LLM. Conferir uma amostra contra rótulos humanos (procedimento descrito na p. 6) é um controle que o projeto pode aplicar `[I]`.

## 7. O que não podemos afirmar

- Que a anotação por LLM iguala ou supera a humana: o levantamento não mede.
- Que isso vale para curadoria de dados em sistemas de apoio à decisão: o foco é processamento de linguagem natural e treino de modelos.
- Que cobre dados tabulares ou grafos em profundidade: aparecem num parágrafo (PDF p. 5).
- Que vale para português: o texto só menciona anotação multilíngue de passagem (PDF p. 6).
- Que é uma revisão sistemática.
- Que os custos das tabelas valem hoje: são dos trabalhos originais, com modelos e preços daquela época.

## 8. Cálculos e leituras nossas (`[I]`)

- A palavra "síntese" no título é **geração** de dados sintéticos, não síntese de evidências. No texto em português, "síntese de dados" pode ser lido como a etapa de uma revisão que combina os dados extraídos.
- O artigo da disciplina apresenta o levantamento sob "Na gestão de dados"; o levantamento se situa em aprendizado de máquina e linguagem natural (PDF p. 2).

## 9. Referências cruzadas

- [Ji et al. (2023), alucinação em geração de linguagem](Ji-2023-alucinacao.md): definição e métricas do erro que o levantamento aponta.
- [Zheng et al. (2023), juiz LLM](Zheng-2023-llm-as-judge.md): avaliação com um LLM como juiz, medida em experimento.

## 10. Para o autor reler

- Se "síntese de dados" no artigo deve virar "geração de dados sintéticos".
- Se algum dado deste levantamento entrar em argumento sobre qualidade, buscar o estudo primário.
- A entrada `tan2024annotation` do `refs.bib` está sem as páginas 930 a 957.

## Veja também

- [Texto extraído](../referencias-md/Tan-2024-llm-anotacao.md)
- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
