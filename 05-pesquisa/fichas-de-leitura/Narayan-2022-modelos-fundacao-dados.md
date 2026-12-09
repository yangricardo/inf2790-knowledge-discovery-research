---
titulo: "Ficha de leitura: Narayan et al. (2022), modelos de fundação em tarefas de preparação de dados"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Narayan et al. (2022), modelos de fundação em tarefas de preparação de dados"
description: "Estudo que testa se um modelo de fundação (modelo grande, pré-treinado em texto geral e reaproveitado em outras tarefas), usado só com instruções e poucos exemplos, executa tarefas de limpeza e…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2205.09911"
  - resource: "https://doi.org/10.14778/3574245.3574258"
  - resource: ../referencias-md/Narayan-2022-modelos-fundacao-dados.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Narayan et al. (2022), modelos de fundação em tarefas de preparação de dados

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2205.09911](https://arxiv.org/pdf/2205.09911) · **DOI:** [https://doi.org/10.14778/3574245.3574258](https://doi.org/10.14778/3574245.3574258) · **Página do artigo:** [https://arxiv.org/abs/2205.09911](https://arxiv.org/abs/2205.09911)
>
> **Texto extraído:** [`referencias-md/Narayan-2022-modelos-fundacao-dados.md`](../referencias-md/Narayan-2022-modelos-fundacao-dados.md) (marker-fast; 12 páginas, 9 tabelas, 1 imagem) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Narayan-2022-modelos-fundacao-dados.pdf`, SHA-256 `8c0d6ed7d478…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.LG · inferidas da leitura: foundation models; data wrangling; entity matching; error detection; schema matching; data imputation; few-shot prompting; GPT-3; sensibilidade ao prompt
>
> **Contribuição para a pesquisa:** Registra, em 2022, o GPT-3 usado com instruções e exemplos escolhidos à mão em cinco tarefas de limpeza e integração de tabelas, no limite entre os períodos que o artigo compara. Mede F1 e acurácia em conjuntos de referência em inglês, sem julgamento humano, e mostra sensibilidade à redação do pedido. Não mede custo, dados internos de organização, agentes nem o ciclo completo de curadoria. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Estudo que testa se um modelo de fundação (modelo grande, pré-treinado em texto geral e reaproveitado em outras tarefas), usado só com instruções e poucos exemplos, executa tarefas de limpeza e integração de dados tabulares; está na pesquisa como registro do que já se media no fim de 2022, no limite entre os dois períodos que o artigo compara.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título e autores | *Can Foundation Models Wrangle Your Data?* Avanika Narayan, Ines Chami, Laurel Orr, Simran Arora, Christopher Ré | `[V]` PDF p. 1 |
| Versão lida | arXiv [2205.09911](https://arxiv.org/abs/2205.09911), versão 2, de 24 de dezembro de 2022, com apêndices | `[V]` PDF p. 1 |
| Veículo | a versão lida não traz marca de veículo. A publicação nos *Proceedings of the VLDB Endowment* (DOI 10.14778/3574245.3574258) vem de `refs.bib` | `[NV]` |
| Código | repositório indicado pelos autores: `HazyResearch/fm_data_tasks` | `[V]` PDF p. 1 |
| Licença | não conferida | `[NV]` |
| PDF local | `05-pesquisa/referencias-pdf/Narayan-2022-modelos-fundacao-dados.pdf`, 12 páginas, fora do git (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Entrada no artigo | chave `narayan2022wrangle`: título e ano conferem. A entrada tem quatro autores; o PDF lido tem cinco (falta Simran Arora) | `[V]` `refs.bib` |

**O que foi lido:** as 12 páginas do texto extraído; a lista de referências por alto. **O que não foi lido:** o relatório completo que os autores citam como referência própria e a versão publicada no veículo.

## 2. O que foi avaliado

**Pergunta:** um modelo de fundação, sem treino específico, faz tarefas de preparação de dados? E o que muda o resultado? (PDF pp. 1-2) `[V]`

**Tarefas (PDF p. 2)** `[V]`, cada uma reescrita como pergunta em linguagem natural:

- casamento de entidades (dois registros são a mesma coisa?);
- detecção de erros;
- casamento de esquemas (dois atributos são o mesmo?);
- transformação de dados;
- imputação de valores ausentes.

**Método (PDF pp. 3-4)** `[V]`:

- cada linha da tabela vira texto no formato `atributo: valor`;
- modelo GPT-3 de 175 bilhões de parâmetros (`text-davinci-002`), pela interface de programação (API) da OpenAI;
- zero exemplos ou poucos exemplos no próprio pedido;
- os exemplos são escolhidos à mão, num conjunto de validação de 10% dos dados rotulados, com no máximo uma hora de análise de erros por tarefa.

**Dados (PDF p. 4)** `[V]`: *benchmarks* Magellan (entidades), Synthea (esquemas), dois do TDE (transformação), Restaurant e Buy (imputação), Hospital e Adult (erros). No Adult, uma amostra de mil linhas, por orçamento.

**Medidas (PDF p. 4)** `[V]`: F1 (média harmônica de precisão e revocação) em casamentos e detecção de erros; acurácia em imputação e transformação.

**Comparados (PDF p. 4)** `[V]`: Magellan e Ditto (entidades); HoloClean e IMP (imputação); HoloClean e HoloDetect (erros); SMAT (esquemas); TDE (transformação).

## 3. Os números e o que cada um mede

"Modelo" abaixo é o GPT-3 de 175 bilhões, salvo indicação. "k" é o número de exemplos no pedido.

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| 100, 100, 98,2 e 87,0 | F1 em Fodors-Zagats, Beer, iTunes-Amazon e Walmart-Amazon | k=10 | p. 4, Tabela 1 `[V]` |
| 100, 94,37, 97,06 e 86,76 | F1 do Ditto nos mesmos quatro | modelo ajustado | p. 4, Tabela 1 `[V]` |
| 96,6, 83,8 e 63,5 contra 98,99, 95,60 e 75,58 | modelo contra Ditto em DBLP-ACM, DBLP-Google e Amazon-Google: o modelo perde | k=10 | p. 4, Tabela 1 `[V]` |
| 88,4 e 98,5 contra 77,2 e 96,5 | acurácia de imputação, modelo contra IMP, em Restaurant e Buy | k=10 | p. 4, Tabela 2 `[V]` |
| 97,8 e 99,1 contra 94,4 e 99,1 | F1 de detecção de erros, modelo contra HoloDetect, em Hospital e Adult | k=10 | p. 4, Tabela 2 `[V]` |
| 6,9 e 0,0 | os mesmos dois conjuntos sem nenhum exemplo | k=0 | p. 4, Tabela 2 `[V]` |
| 2,1 | F1 em Hospital do GPT-3 de 6,7 bilhões | k=10 | p. 4, Tabela 2 `[V]` |
| 65,3 e 54,0 contra 63,0 e 32,0 | acurácia de transformação, modelo contra TDE | k=3 | p. 4, Tabela 3 `[V]` |
| 45,2 contra 38,5; 0,5 sem exemplos | F1 de casamento de esquemas, modelo contra SMAT | k=3 e k=0 | p. 4, Tabela 3 `[V]` |
| 13,7 pontos | ganho médio por escolher à mão os atributos | três conjuntos de entidades, até 200 amostras | p. 5 `[V]` |
| 9,4 pontos | diferença média ao trocar uma palavra do pedido ("*same*" por "*equivalent*") | mesmos três conjuntos | p. 5 `[V]` |
| 14,7 pontos | vantagem média dos exemplos escolhidos à mão sobre os sorteados | três sementes | p. 5 `[V]` |
| 91,1, 86,6 e 65,2 | F1 com exemplos sorteados (com os escolhidos: 100, 98,2 e 88,9) | Beer, iTunes-Amazon, Walmart-Amazon | p. 5, Tabela 4 `[V]` |
| 3,1 pontos | distância média entre o modelo de 6,7 bilhões ajustado e o de 175 bilhões | apêndice, três conjuntos | p. 10 `[V]` |
| 5% | parâmetros atualizados pelo ajuste leve (adaptador) | apêndice | p. 10 `[V]` |
| 0,0 contra 50,0 | acurácia em cidades raras no treino: modelo de 175 bilhões contra o de 6,7 com adaptador | fatia do conjunto Restaurant | p. 11, Tabela 5 `[V]` |

### Figuras e tabelas em imagem (lidas na imagem)

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![arquitetura do adaptador](../referencias-md/imagens/64655a08e7b507e4.png)](../referencias-md/imagens/64655a08e7b507e4.png) | p. 10 | Fig. 3 (`64655a08`) | um adaptador treinável ao lado do modelo congelado, com exemplo de pergunta de detecção de erro | `[V]` Entrada com "Is there an error in Country?" ("Task Description") e "Country: France City: Paris" ("Prompt"); "Foundation Model" com "Adapter" ao lado; saída "No" comparada ao rótulo "No", com "Gradient Updates" voltando ao adaptador. Sem números | o apêndice descreve o mesmo arranjo |

## 4. O que é comparado

- **Modelo geral contra método feito para a tarefa:** o centro do estudo (PDF p. 4) `[V]`.
- **Com e sem exemplos:** a queda sem exemplos é grande em erros e esquemas (PDF p. 4) `[V]`.
- **Formas do pedido:** atributos, redação e escolha dos exemplos (PDF p. 5) `[V]`.
- **Modelo pequeno ajustado contra modelo grande sem ajuste:** nos apêndices (PDF pp. 10-12) `[V]`.

## 5. Limites

Declarados ou mostrados pelos autores:

- o resultado é sensível a pequenas mudanças no pedido (PDF p. 5) `[V]`;
- o modelo vai pior em domínios com jargão ou códigos de produto (PDF p. 5) `[V]`;
- por custo, as ablações usam até 200 amostras (PDF p. 5) `[V]`;
- modelos de fundação não são determinísticos e erram de modo inesperado; faltam meios de transparência e depuração (PDF p. 6) `[V]`;
- dados sensíveis muitas vezes não podem ir para uma API de terceiros (PDF p. 6) `[V]`;
- vieses do modelo podem passar para o reparo de dados (PDF p. 12) `[V]`.

## 6. O que o projeto usa

O [contexto da pesquisa](../contexto-da-pesquisa.md) ainda não tem eixos nem diferenciais, e não há lacuna registrada. As ligações abaixo são com as perguntas do artigo.

- **Pergunta central (o que muda do período pré-LLM para o pós-LLM):** compara, nas mesmas tarefas, métodos que exigem regras ou treino específico com um modelo geral dirigido por instruções `[I]`.
- **Tarefas e automação:** nomeia cinco tarefas de preparação de dados e mostra onde o modelo geral alcança ou não os métodos anteriores `[I]`.
- **Arquiteturas:** a agenda propõe usar o modelo no protótipo e na rotulagem, e deixa aberto como traduzir regras para ele (PDF p. 6) `[V]`.
- **Papel humano:** o esforço passa de rotular e treinar para escolher atributos, redigir o pedido e escolher exemplos (PDF pp. 5-6) `[V]`.
- **Qualidade, proveniência e avaliação:** avalia a saída contra o gabarito; não trata de proveniência `[I]`.
- **Situação no artigo:** citado em `introducao.tex`, linha 1, e em `fundamentacao.tex`, linha 9 `[V]`.
- **Anotação:** rótulo da linha de base.

## 7. O que não podemos afirmar

- **Que modelos de fundação resolvam a preparação de dados.** São 14 conjuntos de referência, com um modelo, e três derrotas em entidades `[I]`.
- **Que "poucos exemplos" signifique pouco trabalho.** Os exemplos bons foram escolhidos à mão com um conjunto rotulado de validação (PDF p. 3) `[V]`.
- **Que valha para os modelos atuais.** É o GPT-3 por API, em 2022; o `text-davinci-002` não é o que se usa hoje `[I]`.
- **Escopo medido:** texto em inglês, tabelas de produtos, publicações, restaurantes, hospitais, censo e esquemas de saúde, mais transformações de cadeias de texto; avaliação automática contra gabarito, sem julgamento de pessoas `[I]`.
- **Repetições:** só a escolha aleatória de exemplos usa três sementes (PDF p. 5) `[V]`; as demais tabelas não trazem variação `[I]`.
- **Que os conjuntos fossem inéditos para o modelo.** São públicos; o texto não mede contaminação do treino `[I]`.
- **O que o estudo não mede:** custo e tempo, dados em português, dados internos de organização, efeito dos erros sobre uma decisão e o ciclo completo de curadoria `[I]`.
- **Nada sobre agentes.** O texto trata de chamadas isoladas ao modelo `[I]`.

## 8. Cálculos e leituras nossas (`[I]`)

- Contagem sobre as Tabelas 1 a 3: com exemplos, o modelo de 175 bilhões iguala ou supera o melhor método anterior em 11 dos 14 conjuntos. Dois dos 11 são empates (Fodors-Zagats, 100 e 100; Adult, 99,1 e 99,1). Fica abaixo em DBLP-ACM, DBLP-Google e Amazon-Google `[I]`.
- A margem em Walmart-Amazon é de 0,24 ponto (87,0 contra 86,76), sem medida de variação `[I]`.
- No Adult, o modelo de 6,7 bilhões, o de 175 bilhões e o HoloDetect dão o mesmo 99,1, e o mesmo 6,7 bilhões dá 2,1 no Hospital. O Adult pode não separar os métodos `[H]`.
- A seção do apêndice sobre o arranjo experimental diz que os adaptadores usam GPT-Neo 1.3B e GPT-J 6.7B; os resultados rotulam os modelos como GPT-3 de 1,3 e 6,7 bilhões. A identidade dos modelos pequenos fica ambígua `[I]`.

## 9. Referências cruzadas

- [Abedjan et al. (2016), detecção de erros em dados](Abedjan-2016-detecting-data-errors.md): ferramentas de detecção anteriores aos LLMs.
- [Schelter et al. (2018), verificação de qualidade de dados](Schelter-2018-deequ.md): regras declaradas por pessoas.
- [Zhang et al. (2025), limpeza de dados com LLM](Zhang-2025-cocoon-limpeza-llm.md) e [Glock et al. (2026), regras geradas por LLM](Glock-2026-ledqer-regras-llm.md): trabalhos posteriores no tema.
- [Tan et al. (2024), LLM na anotação de dados](Tan-2024-llm-anotacao.md): citado no artigo ao lado deste.
- [Texto extraído](../referencias-md/Narayan-2022-modelos-fundacao-dados.md).

## 10. Para o autor reler

1. Completar os autores em `refs.bib` (o PDF lido tem cinco) e conferir veículo, volume, páginas e DOI no registro da publicação `[NV]`.
2. Decidir qual versão citar: a lida é a do arXiv, com apêndices.
3. O artigo compara períodos "até 2022" e "2023 em diante": este estudo usa um LLM e cai no primeiro. Pensar se o corte é por ano ou por técnica `[I]`.

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
