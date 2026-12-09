---
titulo: "Ficha de leitura: Caufield et al. (2024), SPIRES, extração recursiva de semântica guiada por esquema"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-08
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Caufield et al. (2024), SPIRES, extração recursiva de semântica guiada por esquema"
description: "Método (implementado no pacote OntoGPT) que preenche uma base de conhecimento a partir de texto: dado um esquema escrito pelo usuário em LinkML, o LLM é interrogado de forma recursiva para devolver…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2304.02711"
  - resource: "https://doi.org/10.1093/bioinformatics/btae104"
  - resource: ../referencias-md/Caufield-2023-spires.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Caufield et al. (2024), SPIRES, extração recursiva de semântica guiada por esquema

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2304.02711](https://arxiv.org/pdf/2304.02711) · **DOI:** [https://doi.org/10.1093/bioinformatics/btae104](https://doi.org/10.1093/bioinformatics/btae104) · **Página do artigo:** [https://arxiv.org/abs/2304.02711](https://arxiv.org/abs/2304.02711)
>
> **Texto extraído:** [`referencias-md/Caufield-2023-spires.md`](../referencias-md/Caufield-2023-spires.md) (marker-fast; 21 páginas, 13 tabelas, 7 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Caufield-2023-spires.pdf`, SHA-256 `2de0afde5b96…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.AI · inferidas da leitura: SPIRES; zero-shot learning; entity grounding; relation extraction; hallucinations; knowledge bases; OWL
<!-- estudo:fim -->

Método (implementado no pacote OntoGPT) que preenche uma base de conhecimento a partir de texto: dado um **esquema escrito pelo usuário** em LinkML, o LLM é interrogado de forma recursiva para devolver instâncias no formato do esquema, e os termos são então "aterrados" (ligados a identificadores) em ontologias e bancos externos. **Não gera ontologias**; está na proposta como o caso do LLM **guiado por esquema** e como evidência de que ancorar saídas em vocabulários externos reduz alucinação.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | Caufield, Hegde, Emonet, Harris, Joachimiak, Matentzoglu, Kim, Moxon, Reese, Haendel, Robinson, Mungall. *Structured Prompt Interrogation and Recursive Extraction of Semantics (SPIRES): a method for populating knowledge bases using zero-shot learning*. *Bioinformatics* 40(3), 2024 (21/02/2024); PDF local é o arXiv v2 (22/12/2023), 21 páginas | `[V]` PDF p. 1; Crossref (10.1093/bioinformatics/btae104); API do arXiv |
| Link (DOI, arXiv ou página oficial) | [DOI](https://doi.org/10.1093/bioinformatics/btae104); [arXiv 2304.02711](https://arxiv.org/abs/2304.02711); código: [monarch-initiative/ontogpt](https://github.com/monarch-initiative/ontogpt) (BSD-3-Clause, 1.099 estrelas, criado em 2023-01-03, último envio 2026-09-10, pela API do GitHub) | `[V]` |
| PDF local | `../referencias-pdf/Caufield-2023-spires.pdf` (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | Revisado por pares (*Bioinformatics*); li o preprint v2, que o autor do arXiv diz atualizado em 22/12/2023. Resultados dos próprios autores; domínio biomédico, em inglês | `[V]` |

## 2. O que foi avaliado

**Ficha técnica.**

| Aspecto | Conteúdo | Evidência |
|---|---|---|
| Entrada | (1) um **esquema de conhecimento** (classes, atributos, faixas, conjuntos de valores, prompt por atributo) em **LinkML**, escrito pelo usuário; (2) a classe de entrada; (3) um **texto**. O LinkML aceita converter esquemas de SHACL, JSON-Schema ou **SQL DDL** para LinkML, sem que o artigo avalie essa conversão | `[V]` p. 2-4, 6, 8 |
| Saída | Instâncias em YAML ou JSON no formato do esquema, com identificadores de ontologias. Opcionalmente, tradução para OWL (LinkML-OWL, ROBOT, DOSDP, OTTR) e raciocínio (por exemplo, o reasoner Elk) | `[V]` p. 8, 9 |
| LLM | Por padrão o GPT-3.5-turbo pela API da OpenAI; compatível com qualquer modelo que devolva a estrutura pedida; também aceita alguns LLMs abertos. Nas avaliações: GPT-3.5-turbo (inclusive 16k), GPT-4 e GPT-4-turbo | `[V]` p. 5-7, 11 |
| Onde roda e o que sai da máquina | O texto de entrada e o prompt vão ao provedor do LLM (OpenAI). As consultas de aterramento vão ao anotador do BioPortal, ao Ontology Lookup Service, ao Gilda e ao normalizador de nós do Translator, que são serviços externos. Os autores avisam que o uso extensivo da API da OpenAI pode ser proibitivo em custo e que os modelos fechados têm dados de treino inescrutáveis (p. 11). Nada sobre privacidade de dado de entrada | `[V]` p. 5, 8, 11 |
| Quem avaliou | Medição automática contra listas de identificadores (aterramento) e contra o corpus BC5CDR; os próprios autores examinaram alucinações de forma qualitativa. **Sem avaliadores humanos independentes** | `[V]` p. 5, 10-11 |

**Método** (p. 6-8): o algoritmo gera o prompt a partir do esquema, completa-o no LLM, interpreta o pseudo-YAML devolvido, **chama a si mesmo** para atributos aninhados, aterra os termos nomeados e normaliza segundo os conjuntos de valores e os prefixos de identificadores permitidos.

## 3. Os números e o que cada um mede

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| 98 e 97 de 100 (GO) | Termos do Gene Ontology em que o rótulo ficou inalterado e o identificador correto foi devolvido, com SPIRES: GPT-3.5-turbo 98, GPT-4-turbo 97. **Sem** SPIRES (perguntar o ID ao LLM): 3 corretos com GPT-3.5-turbo | 100 termos aleatórios por ontologia | p. 5, 9 |
| 100 de 100 (EMAPA) | Idem, anatomia de camundongo, com SPIRES. Sem SPIRES o GPT-3.5-turbo trouxe IDs da ontologia errada (EHDAA2) e o GPT-4-turbo **se recusou** a devolver identificadores | idem | p. 9 |
| 97 e 18 de 100 (MONDO) | Doenças: SPIRES com GPT-3.5-turbo 97; com GPT-4-turbo só 18. Sem SPIRES, no máximo um correto em ambos | idem | p. 10 |
| BC5CDR: F 41,16 (precisão 0,43, revocação 0,39) | Relação químico-induz-doença (1.066 triplas, 500 resumos de teste), com GPT-3.5-turbo e janelas de texto ("chunking") | Zero-shot, sem ajuste | p. 10 |
| BC5CDR: F 36,64 (0,63 e 0,26) e F 43,80 (0,69 e 0,32) | Sem janelas, documento inteiro; o primeiro com GPT-3.5-turbo; a frase não identifica o modelo do segundo (provavelmente GPT-4, ver seção 8) | idem | p. 10 |
| Referências no BC5CDR | Média das 18 equipes do desafio: ligeiramente acima de SPIRES; BioGPT, 44,98; melhor sistema do desafio, 0,57, treinado com muitos exemplos | Gabarito da tarefa | p. 10 |

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Leitura das imagens em tamanho cheio. `[V]` é o que está impresso na imagem; `[I]` é leitura nossa. Nenhuma das três imagens traz resultado numérico. A Fig. 3 (p. 5, `5d47bf18`, esquema, texto e OntoGPT ligados ao GPT-3+ e a bases públicas) não entra: a legenda já descreve o mesmo fluxo.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Fig. 1, esquema de exemplo (receitas)](../referencias-md/imagens/574334c52034ee45.png)](../referencias-md/imagens/574334c52034ee45.png) | 3 (`574334c5`) | Fig. 1, esquema de exemplo (receitas) | Diagrama de classes ligadas por relações nomeadas; algumas classes mostram uma tabela de atributos | `[V]` Classes: Recipe (string label, string description), Step, Ingredient, RecipeCategory (string id, string label), UtensilType (id, label), FoodItem (string state), Action (id, label), Quantity (string value), Unit (id, label), FoodType (id, label). Relações: de Recipe, "steps", "ingredients" e "categories"; de Step, "utensils", "inputs", "outputs" e "action"; de Ingredient, "food_item" e "amount"; de FoodItem, "food"; de Quantity, "unit". Marcas de múltiplos valores (pés de galinha) aparecem em torno de steps, ingredients, categories, utensils, inputs e outputs. `[I]` É um esquema de receitas, não de dados públicos; mostra o tipo de esquema que o usuário escreve | Legenda: caixas são classes, setas são atributos cuja faixa é uma classe, Recipe é composta de rótulo, descrição, categorias, passos e ingredientes (p. 3); a lista completa de classes e relações não está no texto |
| [![Fig. 4, algoritmo do SPIRES (fragmento)](../referencias-md/imagens/99b991c66bf1ca3a.png)](../referencias-md/imagens/99b991c66bf1ca3a.png) | 6 (`99b991c6`) | Fig. 4, algoritmo do SPIRES | Fluxograma do algoritmo do SPIRES: seis etapas em coluna, com os dados que cada uma consome e produz, e duas decisões | `[V]` Entradas "Schema" e "Text"; etapas "Generate Prompt", "Complete Prompt", "Parse Completion", "Ground", "Translate to OWL" e "Reason"; dados intermediários "Prompt", "Completion Payload", "(partial) instance", "Instance + terms" e "OWL"; decisão "Additional non-terminals?" ("Y" volta a "Generate Prompt"; "N" segue) e decisão "Create OWL?", cujas duas saídas estão impressas como "N"; uma caixa laranja sem rótulo encerra o fluxo. `[I]` A caixa "Reason" não está entre os cinco passos numerados do algoritmo (p. 7); o texto só fala em "additional reasoning steps" depois do passo 5 | Cita os nomes das etapas como "(Figure 4, Generate Prompt)" etc. e lista cinco passos, sem o passo de raciocínio; os rótulos "Completion Payload", "Additional non-terminals?" e "(partial) instance" saíram soltos no texto |

## 4. O que é comparado

- **SPIRES contra consulta direta ao LLM** para obter identificadores (aterramento): a comparação é entre "LLM + busca em ontologia" e "LLM de memória", não entre dois extratores.
- **Com e sem janelas** de texto, e dois LLMs, no BC5CDR; contra o resultado de outros sistemas de extração de relações, de forma **indireta** (números publicados, não reexecutados).
- **Não muda**: o esquema do BC5CDR (modelo do Biolink restrito ao MeSH). **Não há** comparação com humanos nem outro método de geração de esquema.

## 5. Limites declarados pelos autores

- **Alucinação** e relações extraídas de forma errada; os resultados dos LLMs devem ser validados antes de entrar na base (p. 11). Exemplo: o LLM trocou uma classe de fármaco por um fármaco específico.
- Custo e opacidade dos modelos fechados da OpenAI; necessidade de modelos abertos e de domínio (p. 11).
- A acurácia de extração de relações fica no meio da faixa dos métodos existentes, abaixo dos sistemas treinados (p. 10).
- O modelo mais novo (GPT-4-turbo) **piorou** em parte do aterramento (MONDO) e recusou-se a devolver identificadores (GO e EMAPA, sem SPIRES); para o MONDO, os autores sugerem que parte da queda vem da interpretação incorreta das entidades (p. 9-10).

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

- Tipo: método ou sistema. Abordagem: com LLM.

O estudo apresenta o SPIRES, um método que usa LLMs em aprendizado zero-shot, com prompts guiados por um esquema, para extrair instâncias de textos e ancorá-las em ontologias e vocabulários. Demonstra o método com receitas, vias de sinalização, tratamentos de doenças, mecanismos de fármacos e relações químico-doença, avaliado no corpus BioCreative CDR.

### Conclusões do estudo

- O SPIRES é fácil de personalizar e faz novas tarefas de extração sem dados de treino novos. (p. 1: «SPIRES has the advantage of easy customization, flexibility, and, crucially, the ability to perform new tasks in the absence of any new training data.»)
- Recomenda-se usar o SPIRES em combinação com expertise humana, reconhecimento de padrões linguísticos, aprendizado profundo e raciocínio dedutivo clássico, e não isolado. (p. 11: «We envision SPIRES being used not in isolation, but rather in synergistic strategies combining human expertise, linguistic pattern recognition, deep learning and classical deductive reasoning approaches.»)
- Resultados de LLMs devem ser validados com cuidado antes de entrar em bases de conhecimento, até haver métodos melhores de controle de alucinação. (p. 11: «Until there are better methods to control this hallucination and explain justifications for statements in terms of the text and prior knowledge, results from LMs should be carefully validated before being entered into …»)

### Subpergunta 1: tarefas e automação

- A triagem de literatura e o reconhecimento de entidades nomeadas são etapas em que o PLN ajuda a construir bases de conhecimento. (p. 2: «Literature triage aids selection of relevant texts to curate; Named Entity Recognition (NER) can identify textual spans mentioning»)
- O SPIRES gera, a partir de um texto, uma instância com pares atributo-valor, para preencher esquemas personalizados. (p. 2: «The objective of SPIRES is to generate an instance (i.e., an object) from a text, where that instance has a collection of attribute-value associations.»)

### Subpergunta 2: arquiteturas

- O SPIRES é uma abordagem de extração de conhecimento que depende de LLMs para fazer aprendizado zero-shot a partir de prompts. (p. 1: «Here we present Structured Prompt Interrogation and Recursive Extraction of Semantics (SPIRES), a Knowledge Extraction approach that relies on the ability of Large Language Models (LLMs) to perform zero-shot learning»)
- A ancoragem em léxicos e ontologias mapeia identificadores de forma mais consistente do que só consultar um LLM, que alucina. (p. 2: «This grounding method offers far more consistent mapping to unique identifiers than hallucination-prone LLM querying alone.»)
- A resposta do LLM não é garantidamente YAML válido nem segue o modelo, então o SPIRES usa análise heurística. (p. 8: «the completion provided by the LLM is not guaranteed to be strict YAML or even conform directly to the specified template, so a heuristic approach is used.»)
- Rodar o OntoGPT com modelos da OpenAI sobre um corpus grande pode ser proibitivamente caro para alguns usuários. (p. 11: «Running OntoGPT across a large corpus with OpenAI models may be prohibitively expensive for some users.»)

### Subpergunta 3: papel das pessoas

- O método auxilia a curadoria e a aquisição manual de conhecimento ao montar bases com LLMs. (p. 1: «This method supports a general strategy of leveraging the language interpreting capabilities of LLMs to assemble knowledge bases, assisting manual knowledge curation and acquisition»)
- Os autores propõem usar LLMs na construção das bases, em vez de entregar respostas brutas, e validar fatos antes de inseri-los na base. (p. 2: «If instead of passing the unfiltered results of LLM queries to users, we use LLMs to build KBs using NLP at the time of KB construction, then we can assist manual knowledge curation and acquisition while validating …»)

### Subpergunta 4: qualidade e proveniência

- Os prompts foram escritos para limitar alucinações, pedindo ao LLM apenas o que está no texto, com configuração de baixa criatividade. (p. 11: «We crafted prompts to limit hallucination, asking only for the LM to extract what was found in the text, and keeping default low-creativity settings.»)
- Na análise, as alucinações eram em geral raras, e a maior parte dos falsos positivos e negativos vinha de extração de relações incorreta. (p. 11: «On examination we found that hallucinations were generally infrequent, with most false positives and negatives attributable to incorrect relation extraction.»)
- Há casos em que a afirmação extraída é mais precisa que a do texto original, o que a torna diferente do que o texto diz. (p. 11: «However, this more precise statement is not the one that is in the original text.»)

### Subpergunta 5: avaliação

- Na ancoragem de 100 termos GO, o SPIRES acertou 98 identificadores com GPT-3.5-turbo e 97 com GPT-4-turbo, contra 3 corretos sem o SPIRES. (p. 9: «Of 100 GO terms chosen at random, SPIRES returned the correct identifiers for 98 when using GPT-3.5-turbo and 97 with GPT-4-turbo. Without SPIRES, GPT-3.5-turbo returned just 3 correct identifiers.»)
- Para a ontologia de anatomia de camundongo EMAPA, o SPIRES acertou os 100 termos, enquanto o GPT-3.5-turbo deu identificadores da ontologia de anatomia humana EHDAA2. (p. 9: «For the EMAPA mouse anatomy ontology, SPIRES returned correct identifiers for all 100 term descriptions, while GPT-3.5-turbo repeatedly provided identifiers from the EHDAA2 human anatomy ontology instead.»)
- O GPT-4-turbo muitas vezes se recusava a devolver identificadores de ontologia, alegando não ter acesso a bancos em tempo real. (p. 9: «GPT-4-turbo demonstrated a different challenge by consistently refusing to retrieve identifiers, returning responses such as»)
- No BioCreative CDR, os resultados do SPIRES ficaram um pouco abaixo da média das 18 equipes do desafio original. (p. 10: «These results place SPIRES just below the average of all 18 teams that participated in the original CDR challenge.»)

### Subpergunta 6: lacunas

- O SPIRES pode melhorar com LLMs ajustados ou específicos do domínio, segundo o texto. (p. 10: «SPIRES bypasses this step but may see further improvement with fine-tuned and/or domain-specific LLMs.»)
- Não está claro quanto contexto basta para melhorar a ancoragem de termos. (p. 9: «Even so, it may be challenging to determine how much context is sufficient to improve grounding.»)

### O que foi medido

- F-score na tarefa de relação químico-doença BC5CDR, com chunking e GPT-3.5-turbo: 41,16 (precisão 0,43; revocação 0,39) (conjunto de teste BC5CDR) (p. 10: «For SPIRES, we saw initially encouraging results on the BC5CDR task with chunking and GPT-3.5-turbo: we observed an F-score of 41.16, precision of 0.43, and recall of 0.39.»)
- F-score na tarefa BC5CDR, sem chunking: 36,64 com GPT-3.5-turbo; 43,80 com modelo não nomeado no trecho (conjunto de teste BC5CDR) (p. 10: «Using the "no chunking" approach (i.e., no preprocessing of the test document) yielded an F-score of 36.64 (precision 0.63, recall 0.26) with GPT-3.5-turbo and an F-score of 43.80 (precision 0.69, recall 0.32).»)
- acerto de identificadores GO na ancoragem de termos: 98 de 100 com GPT-3.5-turbo; 97 de 100 com GPT-4-turbo (100 termos GO escolhidos ao acaso) (p. 9: «Of 100 GO terms chosen at random, SPIRES returned the correct identifiers for 98 when using GPT-3.5-turbo and 97 with GPT-4-turbo.»)

### Limites

- Não há métodos bons para controlar a alucinação e justificar afirmações; os resultados precisam de validação antes de entrar na base. (p. 11: «Until there are better methods to control this hallucination and explain justifications for statements in terms of the text and prior knowledge, results from LMs should be carefully validated before being entered into …»)
- A comparação com as 18 equipes não é direta: elas usaram o conjunto de treino completo, e o SPIRES não teve treino específico. (p. 10: «We assume all 18 teams used the full training set, whereas with SPIRES there was no task-specific training or fine tuning.»)
- Interfaces de chamada de função não resolvem a alucinação, mesmo quando impõem a estrutura do esquema. (p. 11: «It is worth noting that LLM interfaces designed for direct function calling may duplicate some of the data structure enforcement afforded by SPIRES but do not alleviate the issue of hallucination»)
- Não está claro quanto contexto basta para melhorar a ancoragem de termos. (p. 9: «Even so, it may be challenging to determine how much context is sufficient to improve grounding.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
