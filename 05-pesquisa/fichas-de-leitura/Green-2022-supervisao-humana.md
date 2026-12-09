---
titulo: "Ficha de leitura: Green (2022), falhas das políticas que exigem supervisão humana"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: fichas de leitura (subagente; sem revisão humana)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Green (2022), falhas das políticas que exigem supervisão humana de algoritmos de governo"
description: "Artigo que examina 41 documentos de política sobre supervisão humana de algoritmos de governo e os confronta com estudos de terceiros;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2109.05067"
  - resource: "https://doi.org/10.1016/j.clsr.2022.105681"
  - resource: ../referencias-md/Green-2022-supervisao-humana.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Green (2022), falhas das políticas que exigem supervisão humana de algoritmos de governo

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2109.05067](https://arxiv.org/pdf/2109.05067) · **DOI:** [https://doi.org/10.1016/j.clsr.2022.105681](https://doi.org/10.1016/j.clsr.2022.105681) · **Página do artigo:** [https://arxiv.org/abs/2109.05067](https://arxiv.org/abs/2109.05067)
>
> **Texto extraído:** [`referencias-md/Green-2022-supervisao-humana.md`](../referencias-md/Green-2022-supervisao-humana.md) (marker-fast; 22 páginas, 3 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Green-2022-supervisao-humana.pdf`, SHA-256 `8abecdd548f5…`
>
> **Palavras-chave** declaradas pelo artigo: Human oversight · inferidas da leitura: viés de automação; supervisão institucional; falsa sensação de segurança; discricionariedade; intervenção humana significativa; justificativa para contrariar o sistema; evidência empírica da supervisão; avaliação de risco na justiça criminal
>
> **Contribuição para a pesquisa:** Examina 41 documentos de política sobre supervisão humana de algoritmos de governo, reúne estudos de terceiros que indicam que as pessoas não cumprem bem essa função e propõe exigir evidência de que a supervisão funciona, com revisão democrática. Dá apoio a não tratar o ponto de decisão humana como controle suficiente. Não tem experimento nem dado próprio e não trata de LLM nem de pesquisa assistida. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Artigo que examina 41 documentos de política sobre supervisão humana de algoritmos de governo e os confronta com estudos de terceiros; está na pesquisa porque o artigo da disciplina o cita para dizer que pôr uma pessoa no circuito não basta.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autoria, veículo e ano | Ben Green (University of Michigan). *The flaws of policies requiring human oversight of government algorithms*. *Computer Law & Security Review*, volume 45, artigo 105681, 2022 | `[V]` PDF p. 1 |
| Link | [DOI 10.1016/j.clsr.2022.105681](https://doi.org/10.1016/j.clsr.2022.105681); cópia obtida de arXiv 2109.05067 | `[V]` DOI no PDF p. 1; arXiv no índice dos PDFs |
| PDF local | `../referencias-pdf/Green-2022-supervisao-humana.pdf`, 22 páginas; versão da editora, licença CC BY 4.0 | `[V]` PDF p. 1 |
| Estado da evidência | análise de documentos e de literatura por um autor só; o autor declara que nenhum dado foi usado na pesquisa (p. 16) | `[V]` |

## 2. O que foi avaliado

**Nenhum experimento nem dado próprio.** O artigo examina o que as políticas pedem das pessoas e se estudos de terceiros indicam que elas conseguem fazê-lo.

- **O que chama de supervisão humana (p. 2, nota 1):** o julgamento de uma pessoa no momento em que o algoritmo produz uma previsão ou decisão. Fica fora o governo democrático ou institucional sobre algoritmos `[V]`.
- **Coleta (p. 4):** documentos de três tipos: projetos de lei e leis; orientações de órgãos de governo ou nomeados por governo; manuais, políticas e decisões judiciais sobre dois instrumentos de avaliação de risco. As fontes foram buscas em legislação, literatura, notícias e documentação de fornecedores `[V]`.
- **Corpus (p. 4):** 41 documentos; pela nota 5, 23 de legislação, oito de orientação e dez ligados aos dois instrumentos `[V]`.
- **Análise (p. 4):** codificação indutiva de como cada documento descreve o papel da pessoa `[V]`.
- **Alcance (p. 4, nota 4):** parte dos documentos é mais geral que o governo, e o autor diz que boa parte da análise vale fora dele `[D]`.

**As três abordagens encontradas** `[V]`:

| Abordagem | Quantos dos 41 | Onde |
|---|---|---|
| Restringir decisões tomadas só por máquina | 20, todos de legislação | PDF p. 5 |
| Enfatizar o poder de decisão (discricionariedade) da pessoa | 14 (1 de legislação, 3 de orientação, 10 ligados aos instrumentos) | PDF p. 5 |
| Exigir participação humana "significativa" | 7 (2 de legislação, 5 de orientação) | PDF p. 6 |

A participação "significativa" costuma pedir que a pessoa possa contrariar o sistema, entendê-lo e não depender dele (pp. 6-7) `[V]`.

## 3. Os números e o que cada um mede

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| 41 | documentos de política examinados | contagem do autor | PDF p. 4 `[V]` |
| 23, 8 e 10 | divisão dos 41: legislação, orientação, instrumentos | nota 5 | PDF p. 4 `[V]` |
| 20 | documentos que restringem decisões só automatizadas | abordagem 1 | PDF p. 5 `[V]` |
| 12 de 19 | políticas que preveem direito a intervenção humana depois da decisão | o texto fala em 19 "discutidas nesta seção", uma a menos que as 20 | PDF p. 5 `[V]` |
| 14 | documentos que enfatizam a discricionariedade | abordagem 2 | PDF p. 5 `[V]` |
| 7 | documentos que pedem participação "significativa" | abordagem 3 | PDF p. 6 `[V]` |
| três vezes | polícia de Londres julgou correspondências de reconhecimento facial corretas numa taxa três vezes a acurácia real | estudo de terceiros (Fussey e Murray, 2020) | PDF p. 8 `[D]` |
| 96% | proporção de erro do reconhecimento facial de Detroit, segundo o chefe de polícia | relato de imprensa (Koebler, 2020) | PDF p. 11 `[D]` |
| 62 | organizações da sociedade civil que pediram proibições ("linhas vermelhas") antes da proposta europeia de lei de IA (inteligência artificial) | citado de terceiros | PDF p. 15 `[D]` |

## 4. O que é comparado

Não há linha de base experimental. A comparação é entre o que as políticas supõem e o que os estudos citados observam `[V]`:

| A política supõe que a pessoa | O que o autor opõe | Onde |
|---|---|---|
| corrige o erro quando pode intervir | viés de automação (aceitar a sugestão da máquina) e confirmação mecânica | PDF pp. 7-8 |
| contraria o sistema quando convém | pessoas leigas e servidores contrariam de modo prejudicial, com disparidade racial em juízes | PDF p. 8 |
| decide melhor com explicação e transparência | explicações não melhoram o uso, e a transparência reduz a detecção de erros | PDF p. 8 |
| aprende a não depender por treinamento | o treinamento não elimina o viés de automação | PDF pp. 8 e 12 |

O autor registra evidência em sentido contrário: no instrumento de triagem do condado de Allegheny, a equipe contrariou muitas recomendações erradas (p. 8) `[V]`.

## 5. Limites

**Declarados pelo autor:**

- Até onde a supervisão humana pode melhorar é questão empírica em aberto; ele cita mecanismos promissores, como pedir a decisão preliminar antes de mostrar a sugestão e exigir justificativa escrita e aprovação superior para contrariar o sistema (p. 11) `[D]`.
- Não propõe retirar a supervisão humana (p. 12) `[V]`.

**Achados na leitura** `[I]`:

- Não há protocolo de revisão sistemática: faltam termos de busca, datas, critérios de inclusão e segundo codificador.
- Os estudos de comportamento citados vêm sobretudo de justiça criminal, polícia e proteção à infância.
- A proposta institucional não foi testada.

**A proposta (pp. 12-15)** `[V]`: trocar a supervisão humana por supervisão institucional como mecanismo central, em duas etapas. Primeiro, o órgão justifica por escrito o uso do algoritmo e mostra evidência de que a forma de supervisão proposta funciona, com experimentos e acompanhamento das vezes em que a pessoa contraria o sistema. Depois, a justificativa precisa de revisão e aprovação democráticas antes da adoção. A suposição padrão passa a ser que a supervisão tende a não funcionar até prova em contrário (p. 15).

## 6. O que o projeto usa

O arquivo de contexto das fichas não registra lacunas nem oportunidades; a ligação é com as perguntas do artigo ([perguntas.tex](../publicacoes/latex/artigo-outlook-v2/sections/perguntas.tex) e [subperguntas](../publicacoes/latex/artigo-outlook-v2/sections/gerado/subperguntas.tex)).

- **Subpergunta sobre o papel das pessoas** `[I]`: o estudo dá um motivo para não tratar a presença de uma pessoa como controle suficiente.
- **Subpergunta sobre controles de qualidade e procedência** `[I]`: dá a exigência de mostrar que o controle funciona, e não só que existe.
- **Pergunta sobre o processo** `[H]`: os pontos de decisão humana do *harness* poderiam registrar a taxa de discordância entre a sugestão do agente e a decisão do autor.
- **Frase da fundamentação** ([fundamentacao.tex](../publicacoes/latex/artigo-outlook-v2/sections/fundamentacao.tex), linha 13) `[V]`: o texto sustenta a falsa sensação de segurança e a proposta institucional (p. 1). A frase do artigo afirma que as pessoas não conseguem supervisionar; o autor escreve que a evidência indica isso (pp. 1 e 16).

## 7. O que não podemos afirmar

- Que a supervisão humana falha em revisão de literatura, curadoria de dados ou uso de modelos de linguagem: nada disso é objeto do estudo `[I]`.
- Que o resultado vale para quem revisa a saída de um agente depois, sem prazo de decisão: a definição do autor é o julgamento no momento da decisão do algoritmo (p. 2) `[I]`.
- Que há uma medida própria da falha: os números de desempenho humano são de estudos citados `[V]` (p. 16, nenhum dado usado).
- Que a evidência cobre outros idiomas ou países de forma equilibrada: não achamos no texto como se trataram documentos em outras línguas `[NV]`.
- Que a supervisão institucional melhora os resultados: é proposta, sem avaliação `[I]`.

## 8. Cálculos e leituras nossas (`[I]`)

- 20 + 14 + 7 = 41: as três contagens somam o total, o que sugere que cada documento foi posto numa abordagem só.
- A frase "12 de 19" ao lado de "20 de 41" é uma diferença interna de um documento. Não afeta as conclusões; não usar o 19 em texto nosso.
- A consequência que o artigo da disciplina tira ("registrar uma pessoa no circuito não basta") é compatível com o estudo. A parte que ele não repete é a central da proposta: exigir evidência de que a forma de supervisão funciona.

## 9. Referências cruzadas

- [Laux (2024)](Laux-2024-human-oversight-ai-act.md): usa Green como principal evidência empírica de terceiros.
- [Santoni de Sio e van den Hoven (2018)](SantoniDeSio-2018-meaningful-human-control.md): trata do controle humano "significativo", de outro ângulo `[I]`.

## 10. Para o autor reler

- p. 1: o resumo, para decidir se a frase do artigo ganha "a evidência indica".
- p. 11: os mecanismos promissores (decisão antes da sugestão; justificativa para contrariar).
- pp. 13-15: a tabela de discricionariedade por confiabilidade e a proposta em duas etapas.

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: posição ou ensaio. Abordagem: não se aplica.

O estudo examina 41 políticas (leis, guias e casos de tribunal e de avaliação de risco) que exigem supervisão humana de algoritmos usados por governos. Confronta essas políticas com a evidência empírica sobre como pessoas interagem com algoritmos e propõe, no lugar, uma supervisão institucional com justificativa escrita e aprovação democrática.

### Conclusões do estudo

- A supervisão humana não protege contra os danos dos algoritmos de governo, porque a maior parte da evidência indica que as pessoas não conseguem exercê-la como se pretende. (p. 16: «First, the vast majority of evidence suggests that people cannot adequately provide the envisioned forms of oversight.»)
- Essas políticas justificam usos inadequados de algoritmos e dificultam a responsabilização dos responsáveis institucionais pelas decisões. (p. 16: «Thus, rather than enable governments to attain the benefits of algorithms without incurring the associated risks, human oversight policies justify inappropriate uses of algorithms and hinder accountability for …»)
- Recomendação: trocar a supervisão humana por supervisão institucional, em duas etapas, com justificativa escrita e aprovação democrática antes de o órgão adotar o algoritmo. (p. 16: «My proposed institutional oversight approach involves two stages that precede an agency’s ability to adopt an algorithm.»)

### Subpergunta 1: tarefas e automação

- Quanto mais uma decisão exige discrição humana individualizada, menos apropriado é o algoritmo ter papel nela. (p. 13: «Because algorithms make decisions according to predetermined rules, the more that a decision requires individualized human discretion, the less appropriate it is for algorithms to play a role in decision-making.»)
- Com baixa necessidade de discrição e algoritmo confiável (quadrante 3), o governo deve decidir sobretudo por algoritmo. (p. 13: «Conversely, if there is a low need for human discretion and a trustworthy algorithm (quadrant 3), then governments should rely primarily on algorithmic decision-making.»)

### Subpergunta 2: arquiteturas

- Segundo o autor, pode ser adequado adotar aprendizado de máquina apenas para problemas de predição pura, não para decisões que equilibram predições com outros fatores. (p. 13: «This analysis suggests thatit may be appropriate for governments to adopt machine learning algorithms for pure prediction problems, but not for decisions that involve balancing predictions with other factors.»)
- A confiabilidade de um algoritmo depende de vários fatores; o primeiro é ser avaliado com rigor para a tarefa em questão. (p. 13: «The trustworthiness of an algorithm depends on several factors. First and foremost, the algorithm must be rigorously evaluated for the task at hand.»)

### Subpergunta 3: papel das pessoas

- Para que a supervisão seja significativa, o revisor humano precisa ter competência e autoridade para anular decisões algorítmicas. (p. 6: «In other words, for human oversight to be meaningful, human reviewers must have the competence and authority to override algorithmic decisions»)
- No caso de Detroit, o chefe de polícia e os fornecedores do sistema respondem mais que os operadores humanos pelo erro, segundo o autor. (p. 11: «Thus, although the human operators were the most proximate to the wrongful arrest, the police chief and vendors are more substantively responsible for the incident.»)

### Subpergunta 4: qualidade e proveniência

- Segundo o autor, a confiança nos algoritmos deve exigir avaliações rigorosas e transparentes, e não se deve adotar algoritmos com falhas conhecidas ou ocultos do escrutínio público. (p. 13: «These principles suggest that it may be appropriate for governments to adopt algorithms which have passed rigorous and transparent evaluations, but not algorithms which have known flaws or are hidden from public …»)
- Segundo o texto, outros trabalhos mostram que muitos algoritmos usados por governos são enviesados contra mulheres, minorias e pessoas de baixa renda. (p. 4: «Many of these and other algorithms used by governments are biased against women, minorities, and low-income individuals»)

### Subpergunta 5: avaliação

- Na proposta do autor, o método principal para avaliar a supervisão humana são experimentos com a colaboração humano-algoritmo antes de adotar o algoritmo. (p. 14: «The primary method for assessing human oversight is to conduct experimental evaluations of human-algorithm collaborations before implementing an algorithm in practice.»)
- O autor afirma que as políticas não têm apoio empírico: a maioria das pesquisas indica que as pessoas não conseguem exercer as funções de supervisão desejadas. (p. 2: «First, human oversight policies are not supported by empirical evidence: the vast majority of research suggests that people cannot reliably perform any of the desired oversight functions.»)

### Subpergunta 6: lacunas

- Segundo o autor, nenhuma política exige avaliação antes da implantação das colaborações humano-algoritmo. (p. 15: «Third, no policies require predeployment evaluations of human-algorithm collaborations.»)
- O autor afirma que as políticas quase não incluem linhas vermelhas, e as exceções, como o AI Act, trazem só um conjunto mínimo delas. (p. 15: «First, these policies rarely include red lines, and exceptions such as the EU AI Act include only a minimal set»)

### O que foi medido

- proporção de políticas que restringem decisões tomadas só por meios automatizados: vinte de 41 políticas (41 documentos de políticas sobre supervisão humana de algoritmos de governo (leis, guias e casos de avaliação de risco)) (p. 5: «Twenty of the 41 policy documents take this approach to oversight.»)
- proporção de políticas que preveem direito a intervenção humana posterior: doze de 19 políticas (19 políticas da seção sobre decisões tomadas só por meios automatizados) (p. 5: «Twelve of the 19 policies discussed in this section explicitly incorporate a right to human intervention.»)
- taxa de erro do reconhecimento facial da polícia de Detroit, segundo admissão citada do chefe de polícia: incorreto em 96% das vezes (um sistema de reconhecimento facial do Departamento de Polícia de Detroit) (p. 11: «that the DPD’s facial recognition system is incorrect 96% percent of the time»)

### Limites

- A matriz 2x2 é uma simplificação: muitos cenários não cabem nela com clareza. (p. 13: «Of course, many scenarios will not fit neatly into this 2x2 grid.»)
- Experimentos com leigos iluminam só alguns comportamentos de especialistas na prática, segundo o próprio autor. (p. 14: «Although these experiments would be with laypeople, they can shed light on some behaviors of experts in practice»)
- A participação pública robusta na governança algorítmica ainda é um desafio em aberto, embora existam processos que podem ser adaptados. (p. 14: «Although fostering robust public participation in algorithmic governance remains an open challenge, there are several existing processes that can be adapted for this purpose.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
