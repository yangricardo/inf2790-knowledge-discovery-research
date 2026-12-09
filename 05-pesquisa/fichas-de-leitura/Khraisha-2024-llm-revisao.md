---
titulo: "Ficha de leitura: Khraisha et al. (pré-publicação de 2023), GPT-4 na triagem e na extração de uma revisão sistemática"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: fichas de leitura (subagente; sem revisão humana)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Khraisha et al. (pré-publicação de 2023), GPT-4 na triagem e na extração de uma revisão sistemática"
description: "Estudo pré-registrado que compara o GPT-4, sem intervenção humana, com revisores humanos na triagem e na extração de dados de uma revisão sistemática."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2310.17526"
  - resource: "https://doi.org/10.1002/jrsm.1715"
  - resource: ../referencias-md/Khraisha-2024-llm-revisao.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Khraisha et al. (pré-publicação de 2023), GPT-4 na triagem e na extração de uma revisão sistemática

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2310.17526](https://arxiv.org/pdf/2310.17526) · **DOI:** [https://doi.org/10.1002/jrsm.1715](https://doi.org/10.1002/jrsm.1715) · **Página do artigo:** [https://arxiv.org/abs/2310.17526](https://arxiv.org/abs/2310.17526)
>
> **Texto extraído:** [`referencias-md/Khraisha-2024-llm-revisao.md`](../referencias-md/Khraisha-2024-llm-revisao.md) (marker-fast; 10 páginas, 6 tabelas, 2 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Khraisha-2024-llm-revisao.pdf`, SHA-256 `68c9b95af31f…`
>
> **Palavras-chave** declaradas pelo artigo: Systematic reviews; Large language models; LLMs; GPT; Artificial intelligence; AI; Natural Language Processing; NLP; Machine learning; arXiv cs.CL · inferidas da leitura: triagem de estudos; extração de dados; concordância entre avaliadores; kappa ajustado por prevalência; desbalanceamento de classes; literatura cinzenta; confiabilidade de prompts; sem pessoa no circuito
>
> **Contribuição para a pesquisa:** Compara o GPT-4, sem pessoa no circuito, com revisores humanos na triagem e na extração de uma única revisão (parentalidade em refúgio). Com kappa ajustado, a triagem fica de nenhuma a moderada, salvo com prompts muito consistentes, e a extração, moderada. Não testa português nem outro modelo; lida a pré-publicação de 2023, em que texto e tabela divergem em alguns valores. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Estudo pré-registrado que compara o GPT-4, sem intervenção humana, com revisores humanos na triagem e na extração de dados de uma revisão sistemática. Está na pesquisa porque o artigo o usa para dizer o que um modelo de linguagem de grande porte (LLM, de *large language model*) faz nessas etapas.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título no PDF | *Can large language models replace humans in the systematic review process? Evaluating GPT-4's efficacy in screening and extracting data from peer-reviewed and grey literature in multiple languages* | `[V]` p. 1 |
| Autores | Qusai Khraisha, Sophie Put, Johanna Kappenberg, Azza Warraitch e Kristin Hadfield | `[V]` p. 1 |
| Versão lida | arXiv:2310.17526v2 [cs.CL], 27/10/2023; pré-publicação datada de 30/10/2023 | `[V]` p. 1 |
| Versão publicada | *Research Synthesis Methods*, 2024, DOI 10.1002/jrsm.1715, segundo o índice dos PDFs; não lida | `[NV]` |
| Licença | Não achada no PDF | `[NV]` |
| PDF local | `../referencias-pdf/Khraisha-2024-llm-revisao.pdf`, 10 páginas, fora do git | `[V]` |
| Leitura | As 10 páginas | `[V]` |

## 2. O que foi avaliado

- **Pergunta.** O GPT-4 pode substituir pessoas na triagem de título e resumo, na triagem de texto completo e na extração de dados? `[V]` pp. 1 e 2.
- **Material.** Uma única revisão em andamento, sobre parentalidade em situações prolongadas de refúgio, com quatro critérios de inclusão (dados empíricos, comportamento parental, refúgio e situação prolongada). `[V]` p. 2.
- **Modelo e acesso.** GPT-4 pela interface do ChatGPT, de maio a setembro de 2023. `[V]` p. 2.
- **Amostra.** 300 títulos e resumos, 150 textos completos e extração em 30 documentos. `[V]` p. 2.
- **Referência humana.** Um só revisor no texto completo em outras línguas e na extração de todos os estudos, por falta de tempo e recursos. `[V]` p. 2.
- ***Prompts*.** Os autores experimentaram formatos antes e mediram a consistência com 10 estudos por critério, cada *prompt* repetido cinco vezes. O texto não diz se esses ensaios usaram registros fora da amostra de teste. `[V]` p. 3.
- **Procedimento que usa a decisão humana.** Quando as pessoas já tinham excluído um estudo, o GPT-4 começava pelo motivo de exclusão delas. `[V]` p. 4.
- **Métricas.** Sensibilidade, especificidade, acurácia, kappa de Cohen, kappa ponderado (peso 30 para exclusão indevida) e PABAK (*prevalence-adjusted bias-adjusted kappa*, kappa ajustado por prevalência e viés). `[V]` pp. 4 e 5.
- **"Comparável ao humano".** Definido por faixas de acurácia tiradas da literatura: de 80% a 95% (p. 5). `[V]`

## 3. Os números e o que cada um mede

"Equilíbrio" é a razão entre casos relevantes e irrelevantes. As três colunas de kappa medem a concordância do GPT-4 com as pessoas. As classes são de McHugh: até 0,20 nenhuma; 0,21 a 0,40 mínima; 0,41 a 0,59 fraca; 0,60 a 0,79 moderada; 0,80 a 0,90 quase perfeita (p. 5). `[V]`

| Condição | Equilíbrio | Sensibilidade | Especificidade | Acurácia | Kappa de Cohen | Kappa ponderado | Kappa ajustado | Onde |
|---|---|---|---|---|---|---|---|---|
| Título e resumo, inglês revisado por pares | 1 | 0,42 | 0,92 | 0,67 | 0,34 | 0,23 | 0,34 | p. 7 `[V]` |
| Título e resumo, literatura cinzenta em inglês | 1 | 0,48 | 0,84 | 0,66 | 0,32 | 0,24 | 0,32 | p. 7 `[V]` |
| Título e resumo, outras línguas | 0,05 | 0,50 | 0,89 | 0,88 | 0,21 | 0,40 | 0,75 | p. 7 `[V]` |
| Texto completo, inglês revisado por pares | 0,92 | 0,38 | 0,69 | 0,54 | 0,07 | 0,05 | 0,08 | p. 7 `[V]` |
| Texto completo, literatura cinzenta em inglês | 0,11 | 0,60 | 0,80 | 0,78 | 0,24 | 0,44 | 0,55 | p. 7 `[V]` |
| Texto completo, outras línguas | 0,09 | 1 | 0,95 | 0,96 | −0,10 | −0,11 | 0,64 | p. 7 `[V]` |
| Texto completo, só os *prompts* muito consistentes | 0,05 | 0,36 | 0,94 | 0,85 | 0,65 | 0,97 | 0,91 | p. 7 `[V]` |
| Extração, inglês revisado por pares | 0,03 | 0,75 | 0,84 | 0,82 | 0,54 | 0,63 | 0,63 | p. 7 `[V]` |
| Extração, literatura cinzenta em inglês | 0,24 | 0,65 | 0,85 | 0,81 | 0,45 | 0,53 | 0,62 | p. 7 `[V]` |
| Extração, outras línguas | 0,20 | 0,36 | 0,94 | 0,85 | 0,35 | 0,29 | 0,69 | p. 7 `[V]` |

Outros números:

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| 0,77 | Kappa de Cohen entre os revisores humanos | texto completo; revisão ainda em andamento | p. 7 `[V]` |
| 0,89 | Kappa ajustado entre os revisores humanos | mesma amostra | p. 7 `[V]` |
| 100%, 100%, 50% e 70% | Consistência entre repetições dos *prompts* de dados empíricos, refúgio, parentalidade e situação prolongada | teste e reteste | p. 5 `[V]` |
| 23 estudos | Tamanho do subconjunto com os dois *prompts* muito consistentes | um terço de cada tipo de literatura | p. 5 `[V]` |
| 72%, 44% e 18% | Parcela da literatura (inglês por pares, cinzenta e outras línguas) que precisou dos *prompts* de parentalidade e situação prolongada | triagem de texto completo | p. 4 `[V]` |

### Figuras e tabelas em imagem (lidas na imagem)

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Etapas do estudo](../referencias-md/imagens/312c3abf3c25941f.png)](../referencias-md/imagens/312c3abf3c25941f.png) | 3 | Figura 1 (`312c3abf`) | Etapas: preparação, teste de *prompts*, teste e reteste, triagem, extração e análise | protocolo no PROSPERO; ao menos duas pessoas nos documentos em inglês; limite de cinco mensagens (título e resumo) e três (texto completo) | O texto descreve as etapas; sobre a extração, diz que houve um só revisor (p. 2), e a figura fala em duas pessoas em inglês em todas as etapas |
| [![Composição da amostra](../referencias-md/imagens/de35d5557eca4f84.png)](../referencias-md/imagens/de35d5557eca4f84.png) | 4 | Figura 2 (`de35d555`) | Composição da amostra por etapa, língua e tipo | 300 = 200 em inglês e 100 em outras línguas (25 árabe, 25 francês, 25 italiano, 25 urdu); 150 = 100 e 50; 30 = 26 e 4 (2 árabe, 1 francês, 1 russo) | O texto dá os totais 300, 150 e 30; a divisão por língua está na figura |

## 4. O que é comparado

- **Muda:** a etapa (título e resumo, texto completo, extração), o tipo de literatura, a língua e, num subconjunto, o grupo de *prompts*. `[V]` p. 7.
- **Não muda:** o modelo e a revisão. `[V]` p. 2.
- **Referência:** as decisões dos revisores humanos. `[V]` p. 4.
- **Não comparado:** outro modelo, outra ferramenta ou o uso do GPT-4 com uma pessoa no circuito. `[V]` pp. 2 e 3.
- A literatura em inglês foi equilibrada de propósito na triagem; os outros conjuntos ficaram desequilibrados (pp. 5 e 6). `[V]`

## 5. Limites declarados pelos autores

- O equilíbrio forçado e a dificuldade de equilibrar os textos em outras línguas podem ter introduzido viés (p. 8). `[V]`
- Amostra pequena, que limita a generalização para outras revisões (p. 8). `[V]`
- Não houve plano prévio para a engenharia de *prompts* (p. 8). `[V]`
- Os *prompts* longos, de cerca de 400 e 1600 palavras, podem ter perdido contexto (p. 8). `[V]`
- O conjunto em inglês revisado por pares tinha equilíbrio incomum, o que pede cautela ao generalizar (p. 8). `[V]`
- Os autores recomendam cautela substancial no uso atual de LLMs em revisões (p. 1). `[V]`

## 6. O que o projeto usa

O [contexto da pesquisa](../contexto-da-pesquisa.md) ainda não tem eixos nem diferenciais, e não há lacuna registrada. As ligações abaixo são com as perguntas do artigo.

- **Pergunta central** (o que muda no ciclo de curadoria e descoberta com os LLMs): um caso medido de LLM em duas etapas de uma revisão, com resultado desigual `[I]`.
- **Subpergunta sobre tarefas e automação por etapa:** triagem e extração (p. 7) `[I]`.
- **Subpergunta sobre o papel das pessoas:** o desenho sem pessoa no circuito não sustenta substituir o revisor (pp. 1 e 6) `[I]`.
- **Subpergunta sobre como as soluções são avaliadas:** acurácia alta pode vir do desequilíbrio; o estudo mostra por que relatar concordância corrigida e sensibilidade (pp. 6 e 7) `[I]`.
- **Onde o artigo cita:** `fundamentacao.tex`, linha 19, e a tabela gerada `afirmacoes.tex`, linha 24 `[I]`.
- **Anotação:** rótulo da linha de base.

## 7. O que não podemos afirmar

- Que o resultado vale para outros temas: é uma revisão só (p. 2) `[I]`.
- Que vale para português: não há documento em português na amostra (p. 4) `[I]`.
- Que vale para modelos atuais ou para acesso por interface de programação: é o GPT-4 de 2023 pelo ChatGPT (p. 2) `[I]`.
- Que a triagem com *prompts* muito consistentes iguala a humana em achar o que é relevante: nessa linha a sensibilidade é 0,36 (p. 7) `[I]`.
- Que a versão publicada diz o mesmo: só a pré-publicação foi lida `[I]`.

## 8. Cálculos e leituras nossas (`[I]`)

- **Linha dos *prompts* muito consistentes.** Sensibilidade 0,36 quer dizer que 64% dos casos relevantes se perderam. Isso destoa do rótulo "quase perfeito". Um kappa ponderado de 0,97, com peso 30 para exclusão indevida, é difícil de conciliar com essa sensibilidade `[I]`.
- **Possível erro de tabela.** Sensibilidade, especificidade e acurácia dessa linha (0,36; 0,94; 0,85) são iguais às da extração em outras línguas (p. 7) `[I]`.
- **Denominador.** 0,85 não é fração de 23 (19/23 = 0,826; 20/23 = 0,870). Seria compatível com contagem por decisão, com dois critérios por estudo (39/46 = 0,848). O texto não diz `[I]`.
- **Fórmulas impressas.** A p. 5 imprime o kappa como (1 − Pe)/(Po − Pe) e o PABAK como (1 − 0,5)/(2Po − 1). A forma usual é (Po − Pe)/(1 − Pe) e 2Po − 1. O texto em prosa descreve a forma certa para o kappa. Sem as contagens, não dá para refazer a tabela `[I]`.
- **Texto contra tabela.** A p. 6 chama de acurácia 0,69 (texto completo em inglês) e 0,84 (extração), que na tabela são especificidades; a acurácia lá é 0,54 e 0,82. A discussão dá como sensibilidade 67%, que na tabela é a acurácia; a sensibilidade é 0,42 `[I]`.
- **Vazamento da decisão humana.** Começar pelo motivo de exclusão das pessoas (p. 4) pode favorecer a concordância nos estudos excluídos `[I]`.

## 9. Referências cruzadas

- [RAISE 2](Thomas-2025-raise-construir-avaliar.md) pede que os dados usados para afinar *prompts* não entrem no teste; este estudo não informa essa separação `[I]`.
- A [posição de quatro organizações](Flemyng-2025-posicao-ia-sintese.md) pede supervisão humana; o desenho aqui testou o caso sem ela `[I]`.

## 10. Para o autor reler

- Obter e ler a versão publicada antes de manter a frase do artigo, que cita essa versão `[I]`.
- p. 1: o resumo da pré-publicação diz acurácia comparável na **maioria** das tarefas; o artigo diz "em algumas" `[I]`.
- p. 7: a linha dos *prompts* muito consistentes, pela sensibilidade `[I]`.

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
- [Thomas et al. (2026), RAISE 2, construir e avaliar ferramentas de IA](Thomas-2025-raise-construir-avaliar.md)
- [Flemyng et al. (2025), posição sobre IA em sínteses de evidências](Flemyng-2025-posicao-ia-sintese.md)
- [Li et al. (2026), SkillsBench](Li-2026-skillsbench.md)
