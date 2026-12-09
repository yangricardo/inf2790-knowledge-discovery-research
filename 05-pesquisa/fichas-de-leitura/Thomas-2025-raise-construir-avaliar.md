---
titulo: "Ficha de leitura: Thomas et al. (RAISE 2, versão 4 de 2026), construir e avaliar ferramentas de IA para síntese de evidências"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: fichas de leitura (subagente; sem revisão humana)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Thomas et al. (RAISE 2, versão 4 de 2026), construir e avaliar ferramentas de IA para síntese de evidências"
description: "Minuta de orientação sobre como construir, testar, avaliar e relatar ferramentas de inteligência artificial (IA) para síntese de evidências."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://osf.io/download/y26pj/"
  - resource: "https://doi.org/10.17605/OSF.IO/FWAUD"
  - resource: ../referencias-md/Thomas-2025-raise-construir-avaliar.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Thomas et al. (RAISE 2, versão 4 de 2026), construir e avaliar ferramentas de IA para síntese de evidências

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://osf.io/download/y26pj/](https://osf.io/download/y26pj/) · **DOI:** [https://doi.org/10.17605/OSF.IO/FWAUD](https://doi.org/10.17605/OSF.IO/FWAUD)
>
> **Texto extraído:** [`referencias-md/Thomas-2025-raise-construir-avaliar.md`](../referencias-md/Thomas-2025-raise-construir-avaliar.md) (marker-fast; 51 páginas, 40 tabelas, 1 imagem) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Thomas-2025-raise-construir-avaliar.pdf`, SHA-256 `cda6e07e20e0…`
>
> **Palavras-chave** inferidas da leitura: avaliação de ferramentas de IA; síntese de evidências; dados de desenvolvimento e de teste; padrão-ouro; taxonomia de métricas; relato de ferramentas; remoção de duplicatas; plataformas agênticas
>
> **Contribuição para a pesquisa:** Orienta como construir, testar, avaliar e relatar ferramentas de IA para síntese de evidências: separar dados de desenvolvimento e de teste, repetir execuções, taxonomia de métricas e itens de relato. Não mede nada; os números que traz são de terceiros. É minuta para consulta, versão 4 de 2026, restrita à síntese de evidências. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Minuta de orientação sobre como construir, testar, avaliar e relatar ferramentas de inteligência artificial (IA) para síntese de evidências. É o segundo documento da série RAISE (*Responsible use of AI in Evidence Synthesis*); o artigo cita o primeiro, das recomendações, e este está na pesquisa para dizer o que a série acrescenta sobre avaliação.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título | *Responsible use of AI in Evidence Synthesis (RAISE 2026) 2: Living guidance for building and evaluating AI evidence synthesis tools* | `[V]` p. 1 |
| Autores | Os mesmos do documento 1 (James Thomas, Ella Flemyng, Anna Noel-Storr e outros); contribuições na p. 27 | `[V]` pp. 1 e 27 |
| Veículo e versão | Minuta para consulta e revisão, versão 4, 25 de agosto de 2026 | `[V]` p. 1 |
| Link | <https://osf.io/download/y26pj/>, segundo o índice dos PDFs; DOI 10.17605/OSF.IO/FWAUD, também só no índice (o PDF não o imprime) | `[D]` (endereço); `[NV]` (DOI) |
| Licença | Não achada no PDF | `[NV]` |
| PDF local | `../referencias-pdf/Thomas-2025-raise-construir-avaliar.pdf`, 51 páginas, fora do git | `[V]` |
| Leitura | Corpo, pp. 1 a 26, e trechos das pp. 27 a 30. Não lidas: referências (pp. 30 a 38), Apêndice 1 (pp. 39 a 51) e as declarações de interesse, uma a uma | `[V]` |
| Atenção ao nome | O arquivo diz 2025, mas a versão é de 2026. O cabeçalho do texto extraído e o `indice.json` trazem o título do documento 1 | `[V]` |

## 2. O que foi avaliado

- **Nada foi medido pelos autores.** É orientação, em quatro seções, cada uma dirigida a certos papéis do ecossistema (p. 2). `[V]`
- **Base de evidência.** Os autores dizem que, para muitas ferramentas, ela é quase inexistente (p. 2). `[V]`
- **Conteúdo.** Classes de IA e seus usos (pp. 5 a 8); como construir e testar (pp. 8 a 13); como avaliar por etapa da revisão (pp. 15 a 20); métricas (pp. 21 a 23); como relatar uma ferramenta ou avaliação (pp. 24 a 26). `[V]`

## 3. Os números e o que cada um mede

O documento não tem resultados próprios. Os números abaixo são de trabalhos de terceiros que ele cita, e não foram conferidos nas fontes.

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| 280.000 registros | Base de treino do classificador de ensaios controlados randomizados (RCT, de *randomised controlled trial*) da Cochrane, rotulada pela Cochrane Crowd | exemplo de construção | p. 10 `[D]` |
| mais de 99% | Sensibilidade e especificidade da triagem coletiva que gerou os rótulos | idem | p. 10 `[D]` |
| 92.000 RCTs | Conjunto usado para conferir o desempenho do classificador | idem | p. 10 `[D]` |
| 99% de revocação e 8% de precisão | Limiar exigido antes do uso e a precisão que sobrou | idem | p. 10 `[D]` |
| 89,7% | Parte dos dados de treino do modelo Llama 2 que estava em inglês | alerta sobre idioma | p. 12 `[D]` |
| 17 ferramentas | Base de um instrumento de avaliação de ferramentas de busca de uma agência canadense | busca | p. 17 `[D]` |
| 88,9% contra 89,0% | Compreensão média de resumos em linguagem simples, feitos com apoio de IA e por pessoas | ensaio de não inferioridade, 3 revisões | p. 19 `[D]` |

### Figuras e tabelas em imagem (lidas na imagem)

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Taxonomia de métricas](../referencias-md/imagens/f4301285a8425573.png)](../referencias-md/imagens/f4301285a8425573.png) | 23 | Figura 1 (`f4301285`) | Taxonomia de métricas para avaliar ferramentas | 1 acurácia (classificação; qualidade do conteúdo gerado); 2 confiabilidade (variabilidade, consistência, robustez); 3 eficiência (recursos, impacto no trabalho); 4 usabilidade (experiência, integração); 5 risco (impacto do erro; segurança e ética) | O texto anuncia a taxonomia; os itens estão na figura |

## 4. O que é comparado

- Não há comparação de ferramentas nem de condições. `[V]` pp. 1 a 26.
- O texto distingue três fases: construção, teste (registros que não entraram na construção) e avaliação (se a ferramenta serve ao uso pretendido) (p. 8). `[V]`
- Distingue ainda a avaliação independente da validação no próprio contexto de uma revisão (p. 15). `[V]`

Pontos de orientação que a pesquisa pode usar:

- Busca por IA deve maximizar a revocação; devolver os primeiros resultados da lista não serve (p. 4). `[V]`
- Usar métrica de citação para ordenar a importância dos resultados amplifica o viés de publicação e deve ser evitado (p. 5). `[V]`
- Relatórios de plataformas agênticas, que fazem a revisão a partir de uma pergunta, não devem ser tidos como síntese de evidência rigorosa nem basear decisões clínicas, de política ou de regulação (p. 8). `[V]`
- Montar e testar um fluxo de instruções (*prompts*) é construir uma ferramenta, que precisa ser avaliada (p. 8). `[V]`
- Os dados usados para afinar *prompts* não podem ser os do teste (p. 11). `[V]`
- Rodar as mesmas entradas várias vezes e procurar alucinação (p. 12). Sem evidência de avaliação, usar só em piloto rotulado, com supervisão (p. 12). `[V]`
- Avaliar a remoção de duplicatas contra um padrão-ouro com grupos de duplicatas rotulados e uma definição de duplicata (p. 17). `[V]`
- Incluir casos em que a informação pedida não existe; um LLM (modelo de linguagem de grande porte) usado como juiz também precisa ser validado (p. 19). `[V]`
- Ao medir estabilidade, cuidar do cache do provedor; quando a saída cita fontes, conferir se existem e se dizem o que se afirma (p. 22). `[V]`
- Relato: nome e versão da ferramenta, supervisão humana, dados e padrão-ouro, versões de modelo, *prompts*, variabilidade, erros, limites, vieses, interesses, dados e código, replicabilidade e ambiente (pp. 24 a 26). `[V]`

## 5. Limites declarados pelos autores

- É minuta para consulta e revisão, e se declara orientação viva (p. 1). `[V]`
- A base de evidência é fraca ou ausente em muitos casos (p. 2). `[V]`
- Um teste em dados separados não prova que o desempenho se repete em outros temas, fontes ou idiomas (p. 12). `[V]`
- Há poucas métricas estabelecidas de estabilidade (p. 22). `[V]`

## 6. O que o projeto usa

O [contexto da pesquisa](../contexto-da-pesquisa.md) ainda não tem eixos nem diferenciais, e não há lacuna registrada. As ligações abaixo são com as perguntas do artigo. O artigo ainda não cita este documento.

- **Pergunta sobre o processo** (como construir um processo de pesquisa com agentes que permaneça rastreável e reprodutível): a lista de relato (pp. 24 a 26) pode ser confrontada com a declaração de uso de IA do artigo `[I]`.
- **Subpergunta sobre como as soluções são avaliadas e com que evidência:** a separação entre dados de desenvolvimento e de teste, a repetição de execuções e a taxonomia de métricas (pp. 11, 12 e 23) `[I]`.
- **Subpergunta sobre controles de qualidade e proveniência:** conferir fontes citadas e avaliar a remoção de duplicatas (pp. 17 e 22) `[I]`.
- **Subpergunta sobre o papel das pessoas:** supervisão humana (p. 12) e a extração feita muitas vezes por ao menos duas pessoas, que serve de comparação para avaliar a ferramenta (p. 18) `[I]`.
- **Fase exploratória do projeto:** o artigo diz que usou relatórios de assistentes de pesquisa. A p. 8 admite esse uso como exploratório e nega que tais relatórios sejam síntese rigorosa `[I]`.
- **Anotação:** rótulo da linha de base.

**O artigo poderia citá-lo?** Sim, com entrada própria na bibliografia (por exemplo, `thomas2026raise2`), onde fala em avaliar o que o processo usa: a ressalva de que as *skills* não foram medidas (`anexos-processo.tex`, linha 13) e a frase sobre orientações de uso de IA (`fundamentacao.tex`, linha 17). O conteúdo daqui não deve ser atribuído à chave `thomas2026raise`, que é o documento 1 `[I]`.

## 7. O que não podemos afirmar

- Que é norma publicada ou final: é minuta (p. 1) `[I]`.
- Que as ferramentas ou métodos citados funcionam: o documento não os mede, e as fontes não foram lidas `[I]`.
- Que o projeto cumpre a orientação: nenhum item foi conferido contra o repositório `[I]`.
- Que os números da seção 3 são deste documento: são de terceiros `[I]`.
- Que a orientação cobre curadoria de dados em geral: ela trata de síntese de evidências `[I]`.

## 8. Cálculos e leituras nossas (`[I]`)

- O documento 1 usado na bibliografia é a versão 4 de 23 de setembro de 2026; este é a versão 4 de 25 de agosto de 2026. O mesmo número de versão não quer dizer a mesma data `[I]`.
- O artigo informa pares de duplicatas ainda sem revisão manual. A recomendação da p. 17 sugere medir a remoção de duplicatas por grupos, e não só por pares `[I]`.
- Os *prompts* e as *skills* do projeto se encaixam na definição de construir uma ferramenta (p. 8, Box 1). Não há conjunto de teste separado para eles `[I]`.
- O exemplo do classificador (99% de revocação com 8% de precisão) mostra o custo de não perder estudos: muito registro a mais para ler (p. 10) `[I]`.

## 9. Referências cruzadas

- A posição conjunta de quatro organizações apoia os objetivos do RAISE e baseia sua tabela numa versão 2.1, anterior a esta: [Flemyng et al. (2025)](Flemyng-2025-posicao-ia-sintese.md) `[I]`.
- O estudo de [Khraisha et al.](Khraisha-2024-llm-revisao.md) é um caso de avaliação de LLM em triagem e extração. Ele descreve experimentos de formato de *prompt* sem dizer se usaram registros fora da amostra de teste, que é o cuidado pedido na p. 11 deste documento `[I]`.

## 10. Para o autor reler

- p. 8: o parágrafo sobre plataformas agênticas e o Box 1. Valem para o próprio processo do projeto `[I]`.
- pp. 24 a 26: a lista de relato, a confrontar com a declaração de uso de IA `[I]`.
- p. 17: a avaliação de remoção de duplicatas `[I]`.

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: guia ou norma. Abordagem: compara os dois.

O texto é o segundo de três guias RAISE, com orientações para construir e avaliar ferramentas de IA usadas em síntese de evidências, em quatro seções: construção e teste, avaliações, métricas de desempenho e relato. Ele trata de ferramentas baseadas em regras, aprendizado de máquina e LLMs, com base em exemplos de ferramentas e avaliações já publicadas.

### Conclusões do estudo

- Teste em dados reservados pode justificar avaliação posterior, mas não basta para estabelecer que a ferramenta serve para uso amplo. (p. 12: «Clear results from held-out testing may support progression to independent, prospective, or context-specific evaluation, but testing on held-out data alone will not usually establish that a tool is fit for widespread …»)
- Avaliações devem seguir modelos metodológicos aceitos, para que os resultados de diferentes estudos possam ser combinados. (p. 15: «Evaluations, especially those carried out within the context of a single review, should use widely used and accepted methodological ‘templates’ so that their results can be combined.»)
- Na falta de base de evidência geral, a recomendação é fazer validação específica do contexto dentro da própria revisão. (p. 15: «In this situation, evidence synthesists and methodologists may need to conduct a context-specific evaluation of a tool within the review in which it will be used.»)

### Subpergunta 1: tarefas e automação

- Ferramentas de IA existem para quase todas as fases da revisão, por isso a avaliação deve ser adaptada à tarefa. (p. 16: «AI tools are available for nearly every phase of the review process, making it vital to tailor the evaluation method to the specific task at hand.»)
- Segundo o texto, modelos generativos podem, com supervisão e avaliação adequadas, executar triagem, extração, resumo e redação de relatórios. (p. 7: «Moreover, being trained on massive amounts of data, these models have become very powerful and can apparently perform a wide range of highly context-specific tasks including screening, extraction, summarisation, and …»)
- Há menos avaliações sobre as etapas finais da revisão, como análise e avaliação da certeza da evidência. (p. 16: «Fewer evaluations have addressed later review stages, such as analysis or assessing the certainty of evidence, but activity is likely to increase.»)

### Subpergunta 2: arquiteturas

- Algoritmos de regras escritos à mão são confiáveis e muitas vezes transparentes, mas frágeis fora das regras previstas. (p. 6: «Human-written rule-based (or ‘symbolic AI’) algorithms are reliable and often transparent. However, they are also “fragile” in situations which lie outside the rules.»)
- Aprendizado supervisionado exige, em geral, muitos dados rotulados para construir o modelo. (p. 6: «A notable characteristic of supervised machine learning is that substantial amounts of labelled data are typically required to build the model»)
- Modelos generativos podem apresentar fatos ou citações incorretos, o chamado risco de alucinação. (p. 7: «First and foremost, there is a risk of ‘hallucination’: the generative AI tool may present incorrect facts or citations.»)
- Relatórios de plataformas agênticas não devem ser tomados como síntese de evidência rigorosa, embora possam ajudar no planejamento. (p. 8: «While such systems may be useful for exploratory work during the planning stage of a review, any reports generated from agentic AI platforms should not be considered rigorous evidence synthesis outputs»)

### Subpergunta 3: papel das pessoas

- Os sintetizadores de evidência respondem pelos seus resultados e devem evitar os vieses citados. (p. 5: «Evidence synthesists are expected to be responsible for their outputs, ensuring that they accurately reflect current knowledge and avoid the biases mentioned earlier.»)
- Sem evidência de avaliação, a ferramenta só deve ser usada em processo claramente rotulado, com supervisão humana adequada. (p. 12: «If this evidence is not available, the tool should be used only within a clearly labelled evaluation, pilot, or testing process, with appropriate human oversight»)
- Segundo o texto, outro trabalho (ensaio com resumos em linguagem simples) mostrou que a verificação humana corrigiu erros numéricos consequentes dos rascunhos de IA. (p. 19: «However, human verification identified and corrected consequential numerical errors in the initial AI drafts before the trial.»)

### Subpergunta 4: qualidade e proveniência

- Os dados de treino precisam ser de alta qualidade; caso contrário, o modelo reproduz a imprecisão deles. (p. 9: «Data must be high quality – that is, accurately reflecting the relevant categories and contexts of interest – otherwise, any resulting model will reflect this inaccuracy.»)
- Compartilhar os dados de treino e de teste permite que outros examinem as limitações da ferramenta. (p. 9: «Transparently sharing the data used for training and testing enables others to interrogate the data and fosters a deeper understanding of an AI tool’s limitations.»)
- Avaliadores devem verificar e relatar contaminação: sobreposição entre revisões de avaliação e dados de treino torna essas revisões inadequadas para avaliar ferramentas com LLM. (p. 18: «Fourth, evaluators should assess and report potential contamination, for example, possible overlap between reviews used for evaluation with model training data would render those reviews unsuitable for evaluating …»)
- Segundo o texto, outro trabalho mostra que 89,7% dos dados de treino do Llama 2 eram em inglês, e o modelo foi testado só em tarefas em inglês. (p. 12: «For example, 89.7% of the training data for the popular Llama 2 model was in English, and the model's performance was tested only in English tasks.»)

### Subpergunta 5: avaliação

- O guia recomenda combinar várias métricas (exatidão, confiabilidade, eficiência, usabilidade e riscos) em vez de usar uma só. (p. 21: «Rather than relying on any single metric, we recommend selecting a range that provides complementary insights into accuracy, reliability, efficiency, usability, and/or risks.»)
- Quando o sistema deve citar fontes, o texto recomenda verificar se elas existem e contêm a informação atribuída. (p. 22: «When the system is expected to cite its sources, verifying that the cited sources exist and contain the information claimed is an essential check to perform in this context.»)
- Segundo o texto, outro trabalho (ensaio de não inferioridade) obteve compreensão de 88,9% com resumos de IA e 89,0% com resumos humanos, dentro do critério pré-especificado. (p. 19: «Mean comprehension was 88.9% for the AI-assisted summaries and 89.0% for the human-generated summaries, meeting the prespecified criterion for non-inferiority.»)
- Estudos de não inferioridade verificam se a extração ou o risco de viés assistidos por IA não ficam piores que o comparador humano além de uma margem pré-especificada. (p. 18: «‘Non-inferiority’ studies, aim to address this issue by checking that AI-assisted data extraction and risk of bias assessment are not worse than the specified human-only comparator by more than a prespecified, justified …»)

### Subpergunta 6: lacunas

- Há pouca base de evidência para conclusões generalizáveis sobre o desempenho de uma ferramenta nova em diferentes temas e domínios. (p. 15: «That said, at present, there is often little in the way of an evidence base to support generalisable conclusions about the applicability and performance of a new tool across different topics and domains.»)
- Ainda não está claro como avaliar, durante a triagem, quando se atingiu certo nível de recall; a pesquisa segue em andamento. (p. 18: «A key unknown now, however, is how to evaluate, during the screening, when a given level of recall has been achieved, and research in this area is ongoing.»)
- Há poucas métricas estabelecidas para avaliar a estabilidade de ferramentas generativas. (p. 22: «Few established metrics are available for evaluating stability. Estimating the frequency and seriousness of deviations may be a useful starting point.»)

### O que foi medido

- compreensão média de resumos em linguagem simples, em ensaio de não inferioridade: 88,9% com IA e 89,0% com resumos humanos (resumos de três revisões Cochrane, segundo o texto) (p. 19: «Mean comprehension was 88.9% for the AI-assisted summaries and 89.0% for the human-generated summaries, meeting the prespecified criterion for non-inferiority.»)
- precisão do classificador de ensaios aleatorizados da Cochrane, com recall alto exigido: 8% (classificador de títulos e resumos, para a tarefa de triagem) (p. 10: «the user community demanded a very high level of recall. This resulted in a system with relatively low precision (8%).»)

### Antes e depois dos LLMs

- A IA generativa ampliou os tipos de tarefa e o número de revisões em que a IA pode ter impacto, o que torna a avaliação mais difícil. (p. 21: «The advent of generative AI has dramatically expanded the types of tasks and the number of reviews where AI could have an impact. This makes evaluation more challenging»)
- Segundo o texto, a avaliação pode passar de foco em métrica para foco em capacidades do sistema, mas isso é uma previsão. (p. 21: «We may witness a shift from performance-oriented evaluation, where the focus is placed on a metric or benchmark, to capability-oriented evaluation»)

### Limites

- Teste em dados reservados não garante desempenho em temas, fontes, idiomas, períodos ou contextos operacionais diferentes. (p. 12: «Although held-out testing provides an estimate of performance on previously unseen records, it does not by itself establish that performance will generalise to substantially different topics, sources, languages, time …»)
- Métricas automáticas de texto (BLEU e ROUGE) não parecem funcionar bem para avaliar extração em revisões de evidência. (p. 18: «Please note that automated metrics, such as BLEU and ROUGE scores, which claim to be able to provide automatic evaluations of extracted text, do not appear to work well in the evidence synthesis context.»)
- Avaliar o desempenho de LLMs é difícil porque as métricas são aplicadas de forma inconsistente entre estudos. (p. 22: «Assessing the performance of LLMs can be challenging due to the inconsistent application of evaluation metrics across studies.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
- [Flemyng et al. (2025), posição sobre IA em sínteses de evidências](Flemyng-2025-posicao-ia-sintese.md)
- [Khraisha et al. (2024), GPT-4 na triagem e na extração](Khraisha-2024-llm-revisao.md)
- [Li et al. (2026), SkillsBench](Li-2026-skillsbench.md)
