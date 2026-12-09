---
titulo: Ficha de leitura: Zheng et al. (2023), juiz LLM avaliado com MT-Bench e Chatbot Arena
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Zheng et al. (2023), juiz LLM avaliado com MT-Bench e Chatbot Arena"
description: "Artigo de conferência que testa se um modelo de linguagem de grande porte (LLM) forte, como o GPT-4, pode julgar as respostas de outros assistentes de chat e concordar com avaliadores humanos, e que…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2306.05685"
  - resource: "https://doi.org/10.52202/075280-2020"
  - resource: ../referencias-md/Zheng-2023-llm-as-judge.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Zheng et al. (2023), juiz LLM avaliado com MT-Bench e Chatbot Arena

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2306.05685](https://arxiv.org/pdf/2306.05685) (endereço deduzido do número arXiv; o PDF de lá pode ser outra versão) · **DOI:** [https://doi.org/10.52202/075280-2020](https://doi.org/10.52202/075280-2020) · **Página do artigo:** [https://arxiv.org/abs/2306.05685](https://arxiv.org/abs/2306.05685)
>
> **Texto extraído:** [`referencias-md/Zheng-2023-llm-as-judge.md`](../referencias-md/Zheng-2023-llm-as-judge.md) (marker-fast; 29 páginas, 36 tabelas, 3 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Zheng-2023-llm-as-judge.pdf`, SHA-256 `157498284515…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.CL · inferidas da leitura: MT-Bench; Chatbot Arena; LLM-as-a-judge; pairwise comparison; position bias; verbosity bias; reference-guided; Vicuna
<!-- estudo:fim -->

Artigo de conferência que testa se um modelo de linguagem de grande porte (LLM) forte, como o GPT-4, pode julgar as respostas de outros assistentes de chat e concordar com avaliadores humanos, e que mede os vieses e as falhas desse juiz. Está na pesquisa como a referência de fundo sobre juiz LLM: o que ele mede bem (preferência entre respostas) e o que ele não consegue conferir (conta e número).

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*. Lianmin Zheng, Wei-Lin Chiang, Ying Sheng e outros 10 autores (13 no total; UC Berkeley, UC San Diego, Carnegie Mellon, Stanford e MBZUAI). NeurIPS 2023, trilha de conjuntos de dados e benchmarks. O PDF é a v4 do arXiv, de 24/12/2023, com 29 páginas | `[V]` PDF p. 1 |
| Link (DOI, arXiv ou página oficial) | [arXiv 2306.05685](https://arxiv.org/abs/2306.05685). Código e dados em `github.com/lm-sys/FastChat/tree/main/fastchat/llm_judge` (citado no PDF, pp. 1 e 14; não aberto). DOI da versão publicada não consultado | `[V]` o endereço; `[NV]` o conteúdo e o DOI |
| PDF local | `../referencias-pdf/Zheng-2023-llm-as-judge.pdf` (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | Artigo com revisão por pares, versão estendida de um post de blog dos autores (p. 1). Os autores mantêm o Chatbot Arena e treinaram o Vicuna-13B, que aparece entre os modelos julgados (p. 2 e Apêndice E, p. 28); a seção de limites (p. 9) não discute esse vínculo | `[V]` pp. 1-2, 9 e 28 |

## 2. O que foi avaliado

- **Pergunta.** Um LLM forte substitui avaliadores humanos ao julgar respostas de assistentes de chat? Que vieses e falhas ele tem, e o que o mitiga? `[V]` pp. 2-3.
- **Três modos de juiz.** Comparação em pares (escolhe A, B ou empate), nota de 1 a 10 para uma resposta e nota guiada por uma resposta de referência `[V]` p. 4.
- **MT-bench.** 80 perguntas de duas rodadas, 8 categorias com 10 perguntas cada (escrita, interpretação de papéis, extração, raciocínio, matemática, programação, conhecimento de ciências e conhecimento de humanidades) `[V]` pp. 3-4. Respostas de 6 modelos (GPT-4, GPT-3.5, Claude-v1, Vicuna-13B, Alpaca-13B e LLaMA-13B). **58 avaliadores humanos** de nível especialista, em sua maioria estudantes de pós-graduação, cada um com pelo menos 20 perguntas; cerca de 3 mil votos `[V]` p. 7.
- **Chatbot Arena.** Plataforma de batalhas anônimas entre dois modelos, com cerca de 30 mil votos em um mês (p. 4). Os autores amostram 3 mil votos de uma só rodada, de nove modelos, dados por 2.114 endereços de rede distintos (p. 7) `[V]`.
- **Juízes.** GPT-4, GPT-3.5 e Claude-v1 (pp. 5 e 7); um Vicuna-13B ajustado com votos do Arena, no Apêndice F (p. 29) `[V]`.
- **Medida de concordância.** Probabilidade de dois indivíduos distintos, um de cada tipo de juiz, concordarem em uma pergunta sorteada (p. 7; Apêndice D.3, p. 26). Duas configurações: **S1** inclui empates e conta voto inconsistente por troca de posição como empate (acaso = 33%); **S2** só conta votos sem empate (acaso = 50%) `[V]` p. 8.
- **Testes de viés.** Posição: respostas parecidas geradas pelo GPT-3.5 com temperatura 0,7 para cada pergunta de primeira rodada (p. 5). Verbosidade: ataque de "lista repetitiva" em 23 respostas com lista numerada (p. 5). Autopreferência: taxa de vitória de seis modelos sob cada juiz (p. 5). Matemática: 10 perguntas, com as posições trocadas (Tabela 4, p. 5) `[V]`.
- **Execuções.** O texto não declara repetição do juiz sobre o mesmo item nem a temperatura do juiz; só a temperatura 0,7 de geração das respostas do teste de posição (p. 5) `[NV]` para o juiz. Os estudos de caso usam `gpt-4-0314` e os autores avisam que podem não se reproduzir com versões futuras (p. 18) `[V]`.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| **Mais de 80%** | Concordância entre um juiz forte (GPT-4) e humanos, no mesmo nível da concordância entre humanos | MT-bench e Arena | p. 1 (resumo) e p. 10 (conclusão) `[V]` |
| **85% contra 81%** | Concordância do GPT-4 em pares com especialistas humanos (85%, 859 votos) e de humano com humano (81%, 479 votos), só com votos sem empate | MT-bench, primeira rodada, S2 | p. 8, Tabela 5(a); p. 7 `[V]` |
| **66% contra 63%** | As mesmas duas concordâncias, contando empate e voto inconsistente como empate (1.343 e 721 votos) | MT-bench, primeira rodada, S1 (acaso 33%) | p. 8, Tabela 5(a) `[V]` |
| **87% e 64%** | Concordância do GPT-4 em pares com os votos humanos da multidão, em S2 (1.944 votos) e em S1 (3.066 votos) | Arena, 3 mil votos | p. 8, Tabela 6 `[V]` |
| **75% e 34%** | Dos casos em que o humano divergiu do GPT-4 e leu o julgamento: parcela que o achou razoável (75%) e parcela que aceitou mudar o voto (34%) | MT-bench | p. 7 `[V]` |
| **De 70% a quase 100%** | A concordância GPT-4 e humano cresce com a diferença de taxa de vitória entre os dois modelos comparados | só votos sem empate | p. 7 (texto) e p. 8 (Figura 2) `[V]` |
| **65,0% / 46,2% / 23,8%** | Consistência: percentual de casos em que o juiz dá o mesmo resultado ao trocar a ordem de duas respostas parecidas (GPT-4, GPT-3.5, Claude-v1). A preferência pela primeira posição é 30,0%, 50,0% e 75,0% | prompt padrão; pares de respostas parecidas a perguntas de primeira rodada | p. 5, Tabela 2 `[V]` |
| **De 65,0% para 77,5%** | Consistência do GPT-4 quando o prompt traz três exemplos de julgamento; os prompts ficam 4 vezes mais caros | few-shot | p. 6; Tabela 12, p. 26 `[V]` |
| **91,3% / 91,3% / 8,7%** | Taxa de falha no ataque de lista repetitiva (o juiz prefere a resposta com itens reescritos e repetidos): Claude-v1, GPT-3.5 e GPT-4 | 23 respostas | p. 5, Tabela 3 `[V]` |
| **10% e 25%** | Quanto a taxa de vitória de GPT-4 e Claude-v1 sobre si mesmos supera a taxa dada por humanos; o GPT-3.5 não se favorece. Os autores dizem que o estudo **não consegue concluir** se há autopreferência | seis modelos, MT-bench | p. 5 `[V]` |
| **14/20, 6/20 e 3/20** | Falhas do GPT-4 como juiz (dar por correta uma resposta incorreta) em 10 perguntas de matemática, com posições trocadas, com o prompt padrão, com cadeia de pensamento e com resposta de referência | LLaMA-13B contra Vicuna-13B | p. 5, Tabela 4; texto p. 6 (70% para 15%) `[V]` |
| **295 contra 280** | Caso único: GPT-4 como juiz escreve 100 + 90 + 90 = 295 e dá por correta a resposta de 295; resolvendo sozinho, chega a 280 | pergunta de compra de livros | p. 20, Figura 13 `[V]` |
| **86,0% contra 42,0%** | Consistência por categoria: matemática e escrita. Os autores dizem que, em matemática e programação, o juiz fica mais confiante mesmo errando com frequência. A legenda da Tabela 10 não identifica o juiz | troca de ordem | p. 25, Tabela 10 `[V]`; juiz `[NV]` |
| **De 16,2% para 65,0%; 56,8% e 85,5%** | Vicuna-13B como juiz: consistência antes e depois do ajuste com votos do Arena (o 16,2% do texto é o valor do prompt `rename`; com o prompt padrão a Tabela 15 mostra 15,0%). Concordância do ajustado com 3 rótulos (56,8%) e sem empate (85,5%), contra 66% e 87% do GPT-4 | ajuste com 20 mil votos, teste nos mesmos 3 mil | p. 29 (Apêndice F) `[V]` |

## 4. O que é comparado

- **Entre juízes.** GPT-4, GPT-3.5 e Claude-v1 sobre as mesmas respostas. Muda o modelo e o formato do prompt (padrão, `rename` que troca os nomes dos assistentes, `score` e `short`). Não mudam as perguntas `[V]` pp. 5 e 25.
- **Entre modos de julgar.** Pares, nota única e nota com referência; em MT-bench, duas chamadas por rodada contra a conversa inteira em uma chamada (p. 6). Os autores adotam a troca de posição conservadora (duas chamadas, vitória só se as duas concordam; senão, empate) nos testes de concordância `[V]` p. 6.
- **Entre mitigações.** Troca de posição, exemplos no prompt, cadeia de pensamento, juiz guiado por referência e ajuste fino (pp. 6, 26 e 29). Na referência, **a resposta de referência é gerada pelo próprio LLM juiz**, antes do julgamento (p. 6) `[V]`.
- **Entre juiz e humano.** Humanos especialistas (MT-bench, também humano contra humano) e multidão (Arena) `[V]` p. 7.
- **Não comparado.** Nenhum juiz foi comparado com uma verificação determinística (programa que recalcula o resultado), com valores de tabela ou com respostas cuja correção seja um número em dado real `[V]` (ausência no texto); `[I]`.

## 5. Limites declarados pelos autores

- Ênfase em utilidade: o estudo quase não trata de segurança (honestidade e ausência de dano), e as dimensões de utilidade (acerto, relevância, criatividade) entram juntas em **uma só métrica** `[V]` p. 9.
- Autopreferência: com poucos dados e diferenças pequenas, o estudo não decide se existe; um estudo controlado é difícil, porque não se reescreve uma resposta ao estilo de outro modelo sem mudar a qualidade `[V]` p. 5.
- O teste de posição é duro, pois as respostas são muito parecidas, às vezes indistinguíveis até para humanos; a origem do viés não foi estudada `[V]` p. 5.
- Exemplos no prompt elevam a consistência, mas consistência alta pode não implicar acerto alto, e os exemplos podem trazer vieses novos `[V]` p. 6.
- A concordância humano-humano pode ser uma estimativa para baixo, pois o par de humanos é comparado entre si, enquanto o GPT-4 é comparado com cada humano (exemplo com votos A, A, B); por isso os autores criam o juiz "maioria humana" `[V]` p. 26.
- Os casos de estudo vêm de uma versão do GPT-4 que pode não se reproduzir `[V]` p. 18.
- As soluções para os vieses são preliminares; os autores esperam métodos mais avançados `[V]` p. 9. Trabalhos futuros: mais categorias, um juiz de código aberto alinhado à preferência humana e melhor matemática e raciocínio nos modelos abertos `[V]` p. 10.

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

O estudo examina o uso de LLMs fortes, como o GPT-4, como juízes de respostas de assistentes de chat, com seus vieses e limites, e testa a concordância desse juízo com preferências humanas. O material são dois benchmarks: o MT-Bench, com 80 perguntas de vários turnos avaliadas por especialistas, e o Chatbot Arena, com votos reais de usuários em batalhas anônimas entre modelos.

### Conclusões do estudo

- LLMs fortes chegam a acordo acima de 80% com preferências humanas, no mesmo nível do acordo entre especialistas humanos, o que serve de base para uma avaliação por LLM. (p. 10: «Our results reveal that strong LLMs can achieve an agreement rate of over 80%, on par with the level of agreement among human experts, establishing a foundation for an LLM-based evaluation framework.»)
- Os autores recomendam um framework híbrido para benchmarks futuros: combinar benchmarks de capacidade com benchmarks de preferência humana avaliados por LLM-as-a-judge. (p. 3: «In addition, we argue for the adoption of a hybrid evaluation framework for future LLM benchmarks: by combining the existing capability-based benchmarks and the new preferencebased benchmarks with LLM-as-a-judge»)
- Um Vicuna-13B ajustado com votos da arena tem forte potencial como substituto barato e aberto de LLMs fechados e caros. (p. 29: «In conclusion, a further fine-tuned Vicuna-13B model shows strong potential to be used as a cheap open-sourced replacement for expensive closed-sourced LLMs.»)

### Subpergunta 1: tarefas e automação

- O LLM-as-a-judge reduz a necessidade de participação humana e permite benchmarks escaláveis e iterações rápidas. (p. 4: «LLM-as-a-judge offers two key benefits: scalability and explainability. It reduces the need for human involvement, enabling scalable benchmarks and fast iterations.»)
- Para automatizar a avaliação, os autores usam LLMs de ponta, como o GPT-4, como substitutos de humanos. (p. 2: «To automate the evaluation, we explore the use of state-of-the-art LLMs, such as GPT-4, as a surrogate for humans.»)

### Subpergunta 2: arquiteturas

- Propõe três variantes de juiz LLM, que podem ser usadas separadas ou combinadas. (p. 4: «We propose 3 LLM-as-a-judge variations. They can be implemented independently or in combination:»)
- A comparação par a par pode perder escala quando aumenta o número de modelos comparados, porque os pares crescem quadraticamente. (p. 4: «For example, the pairwise comparison may lack scalability when the number of players increases, given that the number of possible pairs grows quadratically»)
- Propõe um juiz guiado por referência: o próprio LLM gera primeiro a sua resposta e a mostra ao juiz como referência. (p. 6: «Hence, we propose a reference-guided method, in which we first generate LLM judge’s answer independently, and then display it»)
- O texto sugere que mostrar a conversa completa ao juiz LLM é necessário para que ele entenda o contexto. (p. 6: «This suggests the necessity of displaying a complete conversation to enable the LLM judge to better grasp the context.»)

### Subpergunta 3: papel das pessoas

- Os avaliadores humanos eram, em geral, estudantes de pós-graduação, tratados como especialistas. (p. 7: «The labelers are mostly graduate students so they are considered experts and more skilled than average crowd workers.»)
- Os humanos consideraram razoáveis os julgamentos do GPT-4 em 75% dos casos, e 34% deles disseram que mudariam a escolha. (p. 7: «Despite different views, humans deemed GPT-4’s judgments reasonable in 75% of cases and are even willing to change their choices in 34% of cases.»)
- Os usuários da plataforma não são pagos, e qualquer pessoa pode usá-la sem cadastro. (p. 24: «We do not pay users and any user can use this platform without registration.»)

### Subpergunta 4: qualidade e proveniência

- Os juízes LLM testados mostram forte viés de posição, e a maioria favorece a primeira resposta. (p. 5: «As in Table 2, we found all of them exhibit strong position bias. Most LLM judges favor the first position.»)
- Os juízes LLM podem favorecer respostas verbosas; sob esse ataque, o GPT-4 resiste significativamente melhor que os demais. (p. 5: «Table 3 shows the failure rate of LLM judges under this attack, demonstrating that all LLMs may be prone to verbosity bias though GPT-4 defends significantly better than others.»)
- Mesmo em problemas básicos de matemática que o modelo consegue resolver, o juiz LLM erra ao avaliar. (p. 6: «However, what is more intriguing is that it also shows limitations in grading basic math problems which it is capable of solving.»)
- Mesmo com raciocínio em cadeia, o juiz LLM comete, em muitos casos, o mesmo erro das respostas que avalia. (p. 6: «However, even with the CoT prompt, we find that in many cases LLM makes exactly the same mistake as the given answers in its problem-solving process»)

### Subpergunta 5: avaliação

- Na configuração S2 (sem empates), o acordo entre GPT-4 e humanos chega a 85%, acima do acordo entre humanos (81%). (p. 7: «The agreement under setup S2 (w/o tie) between GPT-4 and humans reaches 85%, which is even higher than the agreement among humans (81%).»)
- GPT-4 e outros juízes LLM chegam a uma concordância semelhante com humanos, sem empates, mas o GPT-4 dá muito mais votos sem empate. (p. 7: «Comparing GPT-4 and other LLM judges, we find they reach a similar non-tie agreement ratio between humans but the number of non-tied votes from GPT-4 is much larger.»)
- Nas duas tabelas, a nota única do GPT-4 concorda bem com a comparação par a par do GPT-4 e com as preferências humanas. (p. 7: «In both tables, GPT-4 with single-answer grading matches both pairwise GPT-4 and human preferences very well.»)

### Subpergunta 6: lacunas

- Os autores listam como próximos passos: benchmarks em escala com mais categorias, um juiz de código aberto alinhado a preferências humanas e reforço do raciocínio matemático de modelos abertos. (p. 10: «Future directions. 1) Benchmarking chatbots at scale with a broader set of categories 2) Open-source LLM judge aligned with human preference 3) Enhancing open models’ math/reasoning capability.»)
- O estudo junta precisão, relevância e criatividade num único escore de utilidade. (p. 9: «Additionally, within helpfulness, there are multiple dimensions like accuracy, relevance, and creativity, but they are all combined into a single metric in this study.»)
- As soluções propostas para os vieses do juiz LLM são preliminares; os autores esperam métodos mais avançados. (p. 9: «We propose preliminary solutions to address the limitations and biases of LLM-as-a-judge in Section 3.4, but we anticipate more advanced methods can be developed.»)

### O que foi medido

- concordância entre GPT-4 e humanos (MT-Bench), configuração S2 sem empates: 85%, contra 81% entre humanos (80 perguntas do MT-Bench; avaliadores humanos especialistas) (p. 7: «The agreement under setup S2 (w/o tie) between GPT-4 and humans reaches 85%, which is even higher than the agreement among humans (81%).»)
- proporção de casos em que os humanos acham razoável o juízo do GPT-4 e em que mudariam a escolha: 75% e 34% (casos em que a escolha humana divergiu do GPT-4, na coleta do MT-Bench) (p. 7: «Despite different views, humans deemed GPT-4’s judgments reasonable in 75% of cases and are even willing to change their choices in 34% of cases.»)
- concordância entre GPT-4 e humanos conforme cresce a diferença de taxa de vitória do par de modelos: de cerca de 70% a quase 100% (pares de modelos, só votos sem empate) (p. 7: «In Figure 2, we observe the agreement between GPT-4 and human progressively increases in line with the performance disparity of the model pairs (i.e., larger win rate difference), from 70% to nearly 100%.»)
- taxa de vitória do GPT-4 contra si mesmo (autopreferência): 10% acima (seis modelos, juízes LLM e humanos (Figura 3b)) (p. 5: «For example, GPT-4 favors itself with a 10% higher win rate»)

### Antes e depois dos LLMs

- Assistentes de chat atuais seguem instruções em vários turnos e respondem perguntas abertas sem exemplos; por isso os benchmarks existentes ficam inadequados para medi-los. (p. 3: «Given that these chat assistants can now precisely follow user instructions in multi-turn dialogues and answer open-ended questions in a zero-shot manner, current benchmarks are inadequate for assessing such …»)
- Para perguntas abertas, sem resposta de referência, um programa de regras para avaliar as respostas é extremamente difícil. (p. 4: «Given that most questions in MT-bench and Chatbot Arena are open-ended without reference answers, devising a rule-based program to assess the outputs is extremely challenging.»)

### Limites

- Com poucos dados e diferenças pequenas, o estudo não consegue dizer se os modelos têm viés de autovalorização. (p. 5: «Due to limited data and small differences, our study cannot determine whether the models exhibit a self-enhancement bias.»)
- O estudo foca na utilidade e deixa a segurança em segundo plano. (p. 9: «This paper emphasizes helpfulness but largely neglects safety.»)
- Vicuna-13B, sem ajuste e usado direto (zero-shot), sofre com limitações como o viés de posição. (p. 29: «When using as-it-is (zero-shot), Vicuna-13B noticeably suffers from limitations we discuss, e.g. position bias.»)
- Alta consistência com exemplos few-shot não garante precisão, e esses exemplos podem trazer vieses novos. (p. 6: «However, high consistency may not imply high accuracy and we are not sure whether the few-shot examples will introduce new biases.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
