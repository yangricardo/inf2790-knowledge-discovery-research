---
titulo: "Ficha de leitura: Skarlinski et al. (2024), PaperQA2"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: fichas de leitura (subagente; sem revisão humana)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Skarlinski et al. (2024), PaperQA2, agente para busca e síntese de literatura científica"
description: "Pré-publicação que avalia um agente com modelos de linguagem (LLMs, large language models) em três tarefas sobre literatura de biologia;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2409.13740"
  - resource: ../referencias-md/Skarlinski-2024-paperqa2.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Skarlinski et al. (2024), PaperQA2, agente para busca e síntese de literatura científica

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2409.13740](https://arxiv.org/pdf/2409.13740) · **Página do artigo:** [https://arxiv.org/abs/2409.13740](https://arxiv.org/abs/2409.13740)
>
> **Texto extraído:** [`referencias-md/Skarlinski-2024-paperqa2.md`](../referencias-md/Skarlinski-2024-paperqa2.md) (marker-fast; 25 páginas, 11 tabelas, 6 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Skarlinski-2024-paperqa2.pdf`, SHA-256 `7d45adf85d98…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.CL · inferidas da leitura: agente de literatura; geração aumentada por recuperação; LitQA2; percurso de citações; reordenação com resumo contextual; detecção de contradições; avaliação às cegas por especialistas; abstenção com informação insuficiente
>
> **Contribuição para a pesquisa:** Pré-publicação, só em biologia: em perguntas de múltipla escolha, o agente teve precisão de 85,2% contra 73,8% de anotadores, sem diferença significativa de acurácia, e escreveu resumos com citações mais precisas que a Wikipédia, julgados por especialistas. Não mostra superar especialistas na detecção de contradições nem mede triagem, revisão sistemática ou curadoria de dados. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Pré-publicação que avalia um agente com modelos de linguagem (LLMs, *large language models*) em três tarefas sobre literatura de biologia; está na pesquisa porque o artigo da disciplina a cita entre os sistemas que sintetizam literatura com citações.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autoria, veículo e ano | Michael D. Skarlinski e outros oito autores (FutureHouse, University of Rochester, Francis Crick Institute). *Language agents achieve superhuman synthesis of scientific knowledge*. arXiv, 2024; versão v2, de 26 de setembro de 2024 | `[V]` PDF p. 1 |
| Link | [arXiv 2409.13740](https://arxiv.org/abs/2409.13740) | `[V]` identificador impresso no PDF p. 1 |
| PDF local | `../referencias-pdf/Skarlinski-2024-paperqa2.pdf`, 25 páginas, com métodos e apêndices | `[V]` |
| Estado da evidência | pré-publicação; não achamos no PDF indicação de revisão por pares; parte dos autores é da empresa que fez o sistema | `[NV]` revisão por pares; `[V]` afiliação, p. 1 |

## 2. O que foi avaliado

**O sistema (pp. 3 e 13-15)** `[V]`: um agente de geração aumentada por recuperação (RAG, *retrieval-augmented generation*) que escolhe entre quatro ferramentas: buscar artigos, juntar evidências (recupera trechos e um LLM os reordena e resume em função da pergunta), percorrer citações e gerar a resposta.

**Três tarefas:**

- **Perguntas sobre a literatura (LitQA2).** 248 perguntas de múltipla escolha em biologia, cuja resposta está no corpo de um artigo recente e não no resumo (pp. 2 e 16) `[V]`. As perguntas foram usadas para projetar o sistema (pp. 1 e 3) `[V]`. Há três medidas (p. 3): precisão (acertos entre as respondidas), acurácia (acertos entre todas) e revocação (se o artigo certo foi encontrado) `[V]`.
- **Comparação com pessoas (pp. 3 e 16-17).** Anotadores com doutorado em curso ou concluído, com internet e cerca de uma semana, com pagamento por pergunta ligado ao desempenho. Pediu-se que não usassem IA (inteligência artificial), sem como fiscalizar `[V]`.
- **Resumos no estilo da Wikipédia (WikiCrow; pp. 5 e 19-20).** Artigos sobre genes, com afirmações avaliadas às cegas por especialistas, contra os verbetes da Wikipédia dos mesmos genes `[V]`.
- **Detecção de contradições (ContraCrow; pp. 7-9 e 21).** Extrai afirmações de um artigo e procura, na literatura, o que as contradiz. Validação por especialistas sobre uma amostra `[V]`.

**Configuração (pp. 13-15 e 17)** `[V]`: o agente usa o GPT-4 Turbo com temperatura zero; a busca e o percurso de citações usam serviços externos (Semantic Scholar e Crossref); três execuções por configuração.

## 3. Os números e o que cada um mede

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| 85.2% ± 1.1% | precisão do PaperQA2 em LitQA2 | três execuções; configuração com cinco trechos na resposta | PDF p. 3 `[V]` |
| 66.0% ± 1.2% | acurácia do PaperQA2 em LitQA2 | mesma configuração | PDF p. 3 `[V]` |
| 21.9% ± 0.9% | respostas "informação insuficiente" | mesma configuração | PDF p. 3 `[V]` |
| 73.8% ± 9.6% | precisão dos anotadores humanos (nove) | LitQA2 | PDF p. 3 `[V]` |
| 67.7% ± 11.9% | acurácia dos anotadores humanos | diferença para o sistema não significativa (p = 0,66) | PDF p. 3 `[V]` |
| p = 0.0036 | teste da diferença de precisão entre sistema e pessoas | teste t | PDF p. 3 `[V]` |
| 101 | perguntas novas, escritas depois da maior parte do projeto | sem diferença significativa de acurácia para as 147 anteriores | PDF p. 3 `[V]` |
| 91.3% para 81.8% | queda da precisão do sistema com GPT-4 Turbo das 147 perguntas antigas para as 101 novas | tabela dos apêndices | PDF p. 18 `[V]` |
| 87.2% | precisão da configuração de base (quinze trechos), acima dos 85,2% da configuração destacada | lido na figura de ablação; o valor não saiu na extração de texto | PDF p. 18 `[V]` |
| 50.9% contra 64.1% | acurácia sem o laço de agente, contra a configuração de base | lido na figura; os valores não saíram na extração de texto | PDF p. 4 `[V]` |
| 86.1% contra 71.2% | precisão das afirmações: WikiCrow contra Wikipédia | especialistas às cegas (p = 0,0013) | PDF p. 5 `[V]` |
| 13.5% contra 24.9% | afirmações com citação que não as sustenta | WikiCrow contra Wikipédia | PDF p. 5 `[V]` |
| 3.5% contra 13.6% | afirmações sem citação | WikiCrow contra Wikipédia | PDF p. 5 `[V]` |
| 240 | artigos sobre genes gerados e comparados | genes com verbete não mínimo | PDF p. 5 `[V]` |
| 375 | afirmações do estudo de avaliação às cegas | dois conjuntos | PDF p. 5 `[V]` |
| US$ 4.48 ± 1.02 | custo por artigo gerado | em 491.5 ± 324.0 segundos | PDF p. 5 `[V]` |
| 0.842 | área sob a curva ROC (acertos contra falsos positivos) na detecção de contradição em conjunto de referência | ContraDetect | PDF p. 7 `[V]` |
| 2.34 ± 1.99 | contradições por artigo apontadas pelo sistema | 93 artigos de biologia sorteados | PDF p. 7 `[V]` |
| 6.85% | afirmações apontadas como contraditas, em 3,180 | mesmos artigos | PDF p. 7 `[V]` |
| 70% | concordância de especialistas com as contradições apontadas | 100 apontadas (50 com nota 8 e 50 com nota 9 ou 10), vendo as fontes e o raciocínio do sistema | PDF p. 7 `[V]` |
| 75.5% ± 13.43% | concordância entre especialistas na detecção sem ver o raciocínio do sistema | mesmas evidências que o sistema recebeu | PDF p. 8 `[V]` |
| 60.42% ± 5.99% | concordância entre especialistas e sistema na mesma tarefa | menor que a anterior (p = 0,015) | PDF p. 9 `[V]` |

### Figuras e tabelas em imagem (lidas na imagem)

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Figura 1](../referencias-md/imagens/d3755afe9dc796fe.png)](../referencias-md/imagens/d3755afe9dc796fe.png) | 2 | `d3755afe` Fig. 1 | arquitetura do agente e barras de resultado das três tarefas | 85,2 contra 73,8 (precisão); 86,1 contra 71,2 (resumos); 2,34 contradições, 1,64 validadas | a legenda e o texto das pp. 3, 5 e 7 trazem os mesmos valores; na terceira tarefa não há barra de pessoas fazendo a mesma tarefa |
| [![Figura 2](../referencias-md/imagens/d9e243a4e8ea07c7.png)](../referencias-md/imagens/d9e243a4e8ea07c7.png) | 4 | `d9e243a4` Fig. 2 | precisão, acurácia e revocação do sistema, de outros sistemas e de modelos sem recuperação, e ablações | Perplexity Pro 69,7 e 52,0; Elicit 40,9 e 25,9; GPT-4o 44,6 e 20,2; ablação sem agente 50,9 | os valores por barra só estão na figura |
| [![Figura 3](../referencias-md/imagens/7ad61ff8cb214978.png)](../referencias-md/imagens/7ad61ff8cb214978.png) | 6 | `7ad61ff8` Fig. 3 | avaliação dos resumos de genes e tipos de erro | afirmações apoiadas 83,0 contra 61,5; erros de raciocínio 12 contra 26 | o texto das pp. 5-6 comenta os mesmos totais |
| [![Figura 4](../referencias-md/imagens/aa08b46cab8a73e1.png)](../referencias-md/imagens/aa08b46cab8a73e1.png) | 8 | `aa08b46c` Fig. 4 | detecção de contradições: curva ROC, distribuição das notas e validação | acurácia 73, precisão 88, revocação 53, falsos positivos 7 no limiar 8; correlação entre avaliadores 0,579 | o texto da p. 7 dá acurácia, precisão e falsos positivos; a revocação aparece na figura |
| [![Figura 5](../referencias-md/imagens/44afdb1c9a8dee54.png)](../referencias-md/imagens/44afdb1c9a8dee54.png) | 18 | `44afdb1c` Fig. 5 | precisão por configuração | base com 15 trechos 87,2; corte em 5 trechos 85,2 | o valor da base não está no corpo principal |
| [![Figura 6](../referencias-md/imagens/9dde60bacd5284c4.png)](../referencias-md/imagens/9dde60bacd5284c4.png) | 18 | `9dde60ba` Fig. 6 | comparação de quatro leitores de PDF | precisão entre 86,3 e 87,2; acurácia entre 62,9 e 64,7 | o texto trata a diferença como pequena |

## 4. O que é comparado

| Tarefa | Comparador | Observação | Onde |
|---|---|---|---|
| LitQA2 | anotadores humanos; sistemas Perplexity Pro e Elicit; modelos sem recuperação | o Elicit só foi avaliado nas 147 perguntas | PDF pp. 3-4 e 17 `[V]` |
| LitQA2 | o próprio sistema sem partes (ablações) | sem agente, a acurácia cai de modo significativo | PDF pp. 3-4 `[V]` |
| Resumos | verbetes da Wikipédia dos mesmos genes | a comparação é com um texto humano já publicado, e não com especialistas escrevendo na mesma condição | PDF p. 5 `[I]` |
| Contradições | especialistas julgando as afirmações | mede concordância; não há desempenho de especialistas contra um gabarito | PDF pp. 7-9 `[I]` |

O resumo diz que o sistema iguala ou supera especialistas nas três tarefas (p. 1) `[V]`. A introdução só afirma superação em recuperação e resumo (p. 2), e a conclusão diz, para contradições, que o sistema pode ser usado para identificá-las (p. 9) `[V]`.

## 5. Limites

**Declarados pelos autores:**

- Uma afirmação apontada como contraditória não é por isso errada (p. 9) `[D]`.
- Uma terceira rodada com pessoas foi descartada porque parte das perguntas públicas havia contaminado as respostas (p. 17) `[D]`.
- O pacote aberto não inclui o leitor Grobid, a busca remota em texto completo nem o percurso de citações usados no estudo (p. 12) `[V]`.

**Achados na leitura** `[I]`:

- O conjunto de perguntas orientou o projeto e serviu para avaliá-lo. A configuração destacada foi escolhida entre ablações no mesmo conjunto.
- A precisão cai cerca de dez pontos nas perguntas novas (p. 18); o texto principal relata só que a acurácia não muda.
- Os avaliadores humanos de perguntas são poucos (nove) e o desvio é grande. São 266 respostas para 248 perguntas (p. 17), ou seja, pouco mais de uma resposta humana por pergunta.
- Os resultados dependem de modelos e serviços fechados que mudam.

## 6. O que o projeto usa

O arquivo de contexto das fichas não registra lacunas nem oportunidades; a ligação é com as perguntas do artigo ([perguntas.tex](../publicacoes/latex/artigo-outlook-v2/sections/perguntas.tex)).

- **Subpergunta sobre arquiteturas** `[I]`: exemplo de agente com ferramentas de busca, reordenação por LLM e percurso de citações.
- **Subpergunta sobre como as soluções são avaliadas** `[I]`: separa precisão de acurácia, permite a resposta "informação insuficiente" e compara com pessoas.
- **Pergunta sobre o processo** `[H]`: a classificação das afirmações em apoiadas, sem citação e com citação que não sustenta serve para auditar fichas e textos gerados por agente.
- **Frase da fundamentação** ([fundamentacao.tex](../publicacoes/latex/artigo-outlook-v2/sections/fundamentacao.tex), linha 23) `[V]`: repete o resumo (p. 1). O corpo não sustenta a comparação com especialistas na terceira tarefa (pp. 8-9).

## 7. O que não podemos afirmar

- Que o desempenho vale fora da biologia, em outro idioma ou em literatura de computação: tudo foi medido em biologia, em inglês `[I]`.
- Que o sistema faz revisão sistemática, triagem de estudos ou curadoria de dados: nada disso foi medido `[I]`.
- Que supera especialistas em resumir literatura: a comparação é com a Wikipédia (p. 5) `[I]`.
- Que supera especialistas em achar contradições: não há essa medida, e os especialistas concordaram mais entre si (p. 9) `[V]`.
- Que os valores se repetem com o pacote aberto: ele não tem partes usadas no estudo (p. 12) `[V]`.
- Que o resultado passou por revisão por pares `[NV]`.

## 8. Cálculos e leituras nossas (`[I]`)

- 85,2 − 73,8 = 11,4 pontos de precisão a favor do sistema; 66,0 − 67,7 = −1,7 ponto de acurácia. O ganho está em errar menos quando responde, não em responder mais.
- 91,3 − 81,8 = 9,5 pontos de queda de precisão nas perguntas novas, com GPT-4 Turbo. É compatível com ajuste ao conjunto de desenvolvimento, e também com perguntas novas mais difíceis; o estudo não separa as duas coisas.
- Das contradições apontadas, 70% foram validadas; 2,34 × 0,70 = 1,64 por artigo, que é o valor que os autores chamam de limite inferior.

## 9. Referências cruzadas

- [Gao et al. (2023), ALCE](Gao-2023-alce-citations.md): avaliação automática de respostas com citações.
- [Green (2022)](Green-2022-supervisao-humana.md): outro lado da questão, o limite de quem confere a saída `[I]`.
- [Reimers e Gurevych (2019)](Reimers-2019-sentence-bert.md): base dos vetores de sentença usados em recuperação; o PaperQA2 não usa esse modelo `[I]`.

## 10. Para o autor reler

- p. 1 contra pp. 2 e 9: o alcance da frase "três tarefas".
- p. 18: a tabela de perguntas antigas contra novas e a figura de configurações.
- pp. 5-6: o desenho da avaliação às cegas, caso o grupo queira auditar as próprias citações.

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
