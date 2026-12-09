---
titulo: "Ficha de leitura: Sharma, Kumar e Li (2024/2025), OG-RAG: geração aumentada ancorada em ontologia"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Sharma, Kumar e Li (2024/2025), OG-RAG: geração aumentada ancorada em ontologia"
description: "O OG-RAG (Ontology-Grounded Retrieval-Augmented Generation, Microsoft Research) converte documentos de texto em um hipergrafo de fatos, guiado por uma ontologia, e recupera como contexto o menor…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2412.15235"
  - resource: "https://doi.org/10.18653/v1/2025.emnlp-main.1674"
  - resource: ../referencias-md/Sharma-2024-og-rag.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Sharma, Kumar e Li (2024/2025), OG-RAG: geração aumentada ancorada em ontologia

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2412.15235](https://arxiv.org/pdf/2412.15235) · **DOI:** [https://doi.org/10.18653/v1/2025.emnlp-main.1674](https://doi.org/10.18653/v1/2025.emnlp-main.1674) · **Página do artigo:** [https://arxiv.org/abs/2412.15235](https://arxiv.org/abs/2412.15235)
>
> **Texto extraído:** [`referencias-md/Sharma-2024-og-rag.md`](../referencias-md/Sharma-2024-og-rag.md) (marker-fast; 22 páginas, 12 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Sharma-2024-og-rag.pdf`, SHA-256 `2d468b9505ee…`
>
> **Palavras-chave** declaradas pelo artigo: Retrieval Augmented Generation; Knowledge Graphs; Factual Deduction; Context Attribution; Ontology Grounded Retrieval; arXiv cs.CL · inferidas da leitura: OG-RAG; hypergraph; hyperedges; domain-specific ontologies; factual block; Query Complexity; precision agriculture; response correctness
<!-- estudo:fim -->

O OG-RAG (*Ontology-Grounded Retrieval-Augmented Generation*, Microsoft Research) converte **documentos de texto** em um hipergrafo de fatos, guiado por uma ontologia, e recupera como contexto o menor conjunto de hiperarestas que cobre os nós relevantes da pergunta. Está na proposta como braço opcional de literatura ("OG-RAG (opcional)", proposta, seção 5.2) e é a técnica de "RAG ancorado em ontologia" do slide de técnicas de geração aumentada; o dado que ele recupera é **texto**, não tabela.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *OG-RAG: Ontology-Grounded Retrieval-Augmented Generation For Large Language Models*. Kartik Sharma, Peeyush Kumar, Yunqing Li (Microsoft Research, Seattle). Preprint arXiv 2412.15235 v1 (12/12/2024, cs.CL; a API do arXiv lista só a v1). Publicado no EMNLP 2025 (trilha principal, Suzhou, nov. 2025), artigo `main.1674`, pp. 32962-32981 no ACL Anthology (o Crossref registra 32950-32969; use o DOI) | `[V]` PDF p. 1; API do arXiv; ACL Anthology (`.bib`); Crossref |
| Link (DOI, arXiv ou página oficial) | [DOI 10.18653/v1/2025.emnlp-main.1674](https://doi.org/10.18653/v1/2025.emnlp-main.1674); [arXiv 2412.15235](https://arxiv.org/abs/2412.15235); [ACL Anthology](https://aclanthology.org/2025.emnlp-main.1674/). Código citado no resumo do Anthology: [github.com/microsoft/ograg2](https://github.com/microsoft/ograg2) (a página responde HTTP 200; **não** abri nem executei o código) | `[V]` identificadores; `[NV]` conteúdo do código |
| PDF local | `../referencias-pdf/Sharma-2024-og-rag.pdf` (22 páginas; sha256 no [INDEX](../referencias-pdf/INDEX.md)). É a **v1 do arXiv** (rótulo "A Preprint", 23/12/2024), **não** a versão do EMNLP | `[V]` |
| Estado da evidência | Revisado por pares (EMNLP 2025, principal). **Todos os números desta ficha são do preprint v1.** O resumo da versão do EMNLP repete os mesmos quatro percentuais (55%, 40%, 30%, 27%) e acrescenta a frase sobre o código; as tabelas da versão publicada **não foram lidas** | `[V]` resumo no Anthology; `[NV]` tabelas do EMNLP |
| **Não confundir com** | **OA-RAG** (Yang, Chen e Gao; Universidade de Manchester e SNOMED International; arXiv 2610.36335, out. 2026): outro grupo, outro método (agente que consulta ontologias OWL por SPARQL e raciocinador) e outro dado (ontologias biomédicas, não documentos). O OA-RAG cita o OG-RAG como trabalho relacionado (p. 2 do OA-RAG). Diferenças na seção 7 | `[V]` PDF do OA-RAG p. 1-2; OpenAlex |

## 2. O que foi avaliado

**Pergunta de pesquisa.** Um RAG que organiza os fatos dos documentos segundo uma ontologia de domínio recupera contexto mais completo, gera respostas mais corretas, é mais fácil de atribuir (conferir contra a fonte) e apoia melhor a dedução com regras do que o RAG comum, o RAPTOR e o GraphRAG? `[V]` p. 2-3.

### 2.1 Como o OG-RAG funciona (o hipergrafo, passo a passo)

| Passo | O que acontece | Onde |
|---|---|---|
| 1. Ontologia | Conjunto de triplas `(sujeito, atributo, valor)`: o valor é outra entidade da ontologia ou um valor de domínio não especificado (texto ou dado livre). É uma ontologia **leve** (entidades, atributos e seus domínios); o artigo não usa axiomas nem raciocinador | `[V]` p. 5 (Definição 1); Figuras 3 e 4, p. 21-22 |
| 2. Mapeamento dos documentos | Um LLM (GPT-4o) recebe o trecho do documento e a definição da ontologia e devolve **blocos de fatos** em JSON-LD: cada bloco preenche os atributos com valores extraídos do texto. O mesmo valor pode aparecer em vários blocos | `[V]` p. 5 (Definição 2); prompt no Apêndice B.1, p. 16 |
| 3. Achatamento (*flatten*) | Cada bloco aninhado vira um conjunto de blocos planos. Cada bloco plano é uma **hiperaresta**; cada **hipernó** é um par chave-valor, em que a chave concatena o caminho na ontologia (por exemplo, "Crop has growing zone CropGrowingZone name") e o valor é o texto extraído. Uma hiperaresta liga vários hipernós ao mesmo tempo (diferente de aresta de grafo, que liga dois) | `[V]` p. 5-6 (Algoritmo 1, Definição 3) |
| 4. "Fato" | O artigo chama de fato cada hiperaresta: uma afirmação que pode ser verificada como verdadeira ou falsa. O texto afirma que o achatamento não perde informação | `[V]` p. 6 (Definição 4); `[D]` quanto à ausência de perda |
| 5. Hipernós relevantes | Com `text-embedding-3-small`, pega-se os `k` hipernós cujas **chaves** mais se parecem com a pergunta e os `k` cujos **valores** mais se parecem com ela (2k no total) | `[V]` p. 7 (seção 4.2.1, Algoritmo 2) |
| 6. Cobertura gulosa | Escolhe-se, uma a uma, a hiperaresta que cobre o maior número de hipernós ainda não cobertos, até cobrir todos ou atingir `L` hiperarestas. O conjunto escolhido é o contexto | `[V]` p. 7 (seção 4.2.2) |
| 7. Geração | Uma única chamada ao LLM com o contexto como lista de fatos em dicionário; não há chamada extra de LLM na recuperação | `[V]` p. 7-8 |

Exemplo da Figura 2 (p. 4): para "Quais sementes de soja são cultivadas em Madhya Pradesh?", os hipernós relevantes são (nome da cultura, soja) e (zona de cultivo, Madhya Pradesh); as hiperarestas que os cobrem trazem as variedades JS335 e JS 95-60, que formam a resposta `[V]`.

### 2.2 Conjuntos de dados, ontologias, modelos e métricas

| Item | Conteúdo | Evidência |
|---|---|---|
| Soja e trigo (agricultura) | Dois conjuntos **proprietários**, 85 documentos preparados por especialistas em agricultura sobre o cultivo de soja e de trigo na Índia | `[V]` p. 8 |
| Notícias | Conjunto público do Multi-hop RAG (Tang e Yang, 2024), filtrado para 149 artigos longos (mais de 2.000 palavras) | `[V]` p. 8 |
| Ontologia de agricultura | Gerada por um módulo proprietário de aprendizado de ontologia e revisada por especialistas em cultivo; classes como práticas de colheita, sementes, solo, temperatura, pragas, herbicidas (Figura 3) | `[V]` p. 8, 21 |
| Ontologia de notícias | A SNaP (*Simple News and Press*, IPTC) **simplificada**: sem classes de imagem, vídeo e a hierarquia "stuff"; um ativo pode ligar vários eventos, e cada evento várias organizações e pessoas (Figura 4) | `[V]` p. 8, 22 |
| Perguntas e gabarito | Até 100 perguntas por conjunto, geradas pelo RAGAS (um LLM) com foco em raciocínio de vários saltos; o **gabarito também é gerado pelo LLM**, não escrito por especialistas | `[V]` p. 9 |
| LLMs | GPT-4o-mini, GPT-4o, Llama-3.1-8B e Llama-3.1-70B (nas tabelas aparecem como "Llama-3-8B" e "Llama-3-70B"), temperatura 0, 4.096 tokens de saída | `[V]` p. 8, 10 |
| Linhas de base | RAG comum (trechos por similaridade), RAPTOR (árvore de resumos, profundidade 3, recuperação "colapsada") e GraphRAG (prompts padrão, busca local, nível de comunidade 2). Para cada método testam-se 2 e 5 contextos e fica o melhor desempenho | `[V]` p. 8-9 |
| Métricas (estrutura do RAGAS) | Calculadas com GPT-4o e `text-embedding-3-small`: **C-Rec** (revocação do contexto: proporção das afirmações do gabarito que se atribuem ao contexto recuperado), **C-ERec** (revocação de entidades: proporção das entidades do gabarito presentes no contexto), **A-Sim** (similaridade vetorial entre resposta e gabarito), **A-Corr** (combinação da similaridade com a medida F1 das afirmações do gabarito presentes na resposta) e **A-Rel** (quão facilmente se reconstrói a pergunta a partir da resposta) | `[V]` p. 9 |
| Intervalo de confiança | Os autores dizem que o IC de 95% é de no máximo 0,05 em todas as métricas e não o mostram; não informam quantas execuções nem o método do intervalo | `[V]` p. 9 (legenda); `[NV]` como foi calculado |
| Estudo com pessoas | 16 participantes (18 a 34 anos, familiarizados com LLMs), 10 perguntas de agricultura, respostas do GPT-4o com contexto de RAG e de OG-RAG; mede-se o tempo para verificar e uma nota de suporte de 1 a 5. RAPTOR e GraphRAG ficam de fora (parecido com o RAG; contexto longo demais) | `[V]` p. 10-11 |
| Dedução | Seis fatos agrícolas sobre emissão de CO2e e 10 perguntas geradas pelo GPT-4o (nota de qualidade 7 ou mais), só com GPT-4o e GPT-4o-mini, em soja e trigo | `[V]` p. 11-12 |

## 3. Os números e o que cada um mede

### 3.1 Os percentuais do resumo e do texto

O resumo diz: aumenta em 55% a revocação de fatos corretos e melhora em 40% a correção da resposta em quatro LLMs; a atribuição é 30% mais rápida; o raciocínio com regras ganha 27% `[V]` p. 1. **O artigo não define se o percentual é ganho relativo ou em pontos, nem contra qual linha de base.** O que os números medem, e o que o recálculo (seção 8) sugere sobre a origem de cada um:

| Número do texto | O que mede | Condição | Onde |
|---|---|---|---|
| Recall de fatos corretos, +55% | **C-Rec**: fração das afirmações do gabarito que estão no contexto recuperado. É métrica **de recuperação**, não de acerto da resposta | Texto da seção 6.1.2. Recalculado: 0,84 contra 0,54 do RAPTOR na soja, no GPT-4o (Tabela 1) dá +55,6% relativo `[I]` | p. 1, 10 (texto); p. 9 (Tabela 1) |
| Recall de entidades corretas, +110% | **C-ERec**: fração das entidades do gabarito presentes no contexto | Recalculado: 0,41 contra 0,19 do RAPTOR na soja dá +115,8% relativo `[I]` (o texto diz 110) | p. 10; p. 9 |
| Correção da resposta, +40% em quatro LLMs | **A-Corr**: mistura de similaridade vetorial com F1 das afirmações. **Não** é acerto exato nem verificação humana | Recalculado: 0,48 contra 0,34 do RAPTOR na soja, GPT-4o ou GPT-4o-mini (Tabela 2) dá +41,2%; com os outros dois LLMs na soja o ganho é de +17,6% (Llama 8B) e +31,7% (Llama 70B) `[I]` | p. 1, 10; p. 10 (Tabela 2) |
| Relevância da resposta, +16% | **A-Rel**: quão bem a pergunta original se reconstrói a partir da resposta | Recalculado: 0,79 contra 0,68 do RAPTOR na soja, GPT-4o dá +16,2% `[I]` | p. 10 |
| Atribuição 30% mais rápida | Tempo médio que 16 pessoas levam para julgar se o contexto sustenta a resposta: **61,15 s ± 28,48** com RAG contra **43,50 s ± 18,08** com OG-RAG (−28,8% no texto) | Só RAG contra OG-RAG, só agricultura, 10 perguntas, respostas do GPT-4o. Os intervalos de 95% dos tempos se sobrepõem; o artigo fala em redução significativa sem apresentar teste estatístico `[I]` | p. 1, 11 (Tabela 4 e seção 6.2.2) |
| Suporte atribuído pelas pessoas +29,6% | Nota de 1 a 5 sobre o quanto o contexto sustenta a resposta: **2,67 ± 0,30** (RAG) contra **3,46 ± 0,19** (OG-RAG) | Idem | p. 11 (Tabela 4) |
| Raciocínio com regras +27% | **A-Corr** na tarefa de dedução (Tabela 5, 10 perguntas, soja e trigo, GPT-4o e GPT-4o-mini). A introdução fala em respostas 27% mais corretas, com regras pré-definidas, em comparação com outros métodos | Recalculado: 0,56 contra 0,44 do RAG na soja com GPT-4o dá +27,3%; contra o melhor concorrente nessa célula (GraphRAG, 0,48) o ganho é +16,7% `[I]` | p. 2-3 (introdução); p. 12 (Tabela 5) |
| Pré-processamento 50% menor | Tempo médio de pré-processamento em segundos | Contra o RAPTOR: 29,61 s contra 71,66 s (soja), 47,76 contra 61,56 (trigo), 655,15 contra 1.513,57 (notícias). Contra o RAG comum o OG-RAG é mais lento (11,41 s na soja). O texto não diz se o tempo é por documento ou por conjunto | p. 10; p. 11 (Tabela 3) `[V]`; unidade `[NV]` |
| No máximo 2 s a mais na consulta | Tempo médio de consulta (recuperação) | OG-RAG 3,75 / 4,09 / 4,12 s contra RAG 2,49 / 2,36 / 3,56 s | p. 10; p. 11 (Tabela 3) |

### 3.2 Valores das tabelas (GPT-4o, o que a Tabela 1 repete da Tabela 2)

| Método | Soja C-Rec | Soja C-ERec | Soja A-Corr | Trigo C-Rec | Trigo A-Corr | Notícias C-Rec | Notícias A-Corr |
|---|---|---|---|---|---|---|---|
| RAG | 0,22 | 0,08 | 0,31 | 0,14 | 0,29 | 0,01 | 0,27 |
| RAPTOR | 0,54 | 0,19 | 0,34 | 0,85 | 0,59 | 0,82 | 0,58 |
| GraphRAG | 0,41 | 0,14 | 0,26 | 0,78 (Tabela 1) / 0,82 (Tabela 2) | sem valor (Tabela 1) / 0,35 (Tabela 2) | não terminou em 1 dia | não terminou em 1 dia |
| OG-RAG | 0,84 | 0,41 | 0,48 | 0,95 | 0,62 | 0,82 | 0,66 |

`[V]` p. 9-10 (Tabelas 1 e 2). Há **inconsistências internas**: a linha do GraphRAG no trigo difere entre as Tabelas 1 e 2 para o mesmo modelo; as células do GraphRAG com Llama estão em branco no texto extraído; na Tabela 2 há um valor não arredondado (0,842995) na linha do RAPTOR com GPT-4o-mini; e, com Llama-3-70B nas notícias, o OG-RAG tem C-Rec 0,70 e C-ERec 0,69 (revocação de entidades quase igual à de afirmações, o que é incomum) contra 0,82 de C-Rec do RAPTOR; o texto só comenta o empate de C-Rec nas notícias com o GPT-4o (Tabela 1) `[V]`.

## 4. O que é comparado

**O que muda entre as condições:** só a forma de montar o contexto. RAG comum recupera trechos por similaridade; RAPTOR recupera nós de uma árvore de resumos; GraphRAG recupera de um grafo de entidades com resumos de comunidades; OG-RAG recupera hiperarestas de fatos já estruturadas segundo uma ontologia `[V]` p. 8-9.

**O que não muda:** os LLMs, a função de embedding (`text-embedding-3-small`), o juiz (GPT-4o), as perguntas e o gabarito de cada conjunto `[V]` p. 9.

**O que não é controlado (e afeta a leitura):**

- A ontologia de agricultura é fruto de módulo proprietário e de revisão por especialistas; **o custo de obtê-la não entra** nos tempos de pré-processamento e as linhas de base não recebem nada equivalente `[V]` p. 8; `[I]` quanto ao efeito.
- **Não há ablação.** O artigo não separa o efeito da ontologia, do mapeamento por LLM para pares chave-valor (que reescreve o documento em fatos curtos) e da cobertura gulosa de hiperarestas. Sem isso, não se pode atribuir o ganho à ontologia `[V]` (leitura completa: nenhuma tabela de ablação) e `[I]` quanto à consequência.
- Os tamanhos dos contextos (coluna `|C|` da Tabela 3) não são informados; contextos menores e densos podem ajudar a correção independentemente do método `[V]` p. 11.
- O gabarito, as perguntas e a avaliação saem de LLMs da mesma família (GPT-4o), o que abre espaço a viés de preferência do juiz `[I]`.
- A escolha do melhor entre 2 e 5 contextos é feita nos próprios dados de teste, sem conjunto de desenvolvimento separado `[V]` p. 9.
- Não há comparação com tabelas, SQL, text-to-SQL, TableRAG nem com RAG sobre grafo de triplas sem ontologia `[V]`.

## 5. Limites declarados pelos autores

A v1 **não tem seção de limitações**. O que os autores dizem, espalhado no texto:

- Ontologias de domínio podem não existir ou ser insuficientes; os autores desenvolvem um método de aprendizado de ontologia, que o artigo deixa fora do escopo `[V]` p. 5.
- A relevância da resposta (A-Rel) fica abaixo do concorrente em algumas combinações (GPT-4o e Llama-3-70B na soja e no trigo), provavelmente porque o contexto recuperado é amplo e traz informação extra; a otimização por domínio fica para trabalho futuro `[V]` p. 10.
- Na dedução, a única exceção em A-Rel é na soja, pelo mesmo motivo `[V]` p. 12.
- O GraphRAG não terminou o conjunto de notícias em um dia e teve contexto longo demais no estudo com pessoas `[V]` p. 9-11.
- Trabalho futuro: construção automática ou semiautomática de ontologias de ponta a ponta `[V]` p. 12-13.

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

O estudo propõe o OG-RAG, que transforma documentos mapeados em uma ontologia de domínio num hipergrafo de fatos e recupera o menor conjunto de hiperarestas como contexto para o LLM. Avalia o método em 85 documentos agrícolas (soja e trigo, na Índia) e 149 artigos de notícias, com quatro LLMs e comparações com RAG, RAPTOR e GraphRAG.

### Conclusões do estudo

- O OG-RAG melhora significativamente a precisão factual das respostas do LLM e facilita a atribuição das respostas ao contexto de apoio. (p. 12: «OG-RAG significantly improves the factual accuracy of LLM-generated responses, while also enabling faster attribution of answers to their supporting context»)
- Os autores recomendam que LLMs tenham melhores formas de incorporar vocabulário controlado e recuperação de evidência estruturada por ontologias fixas. (p. 12: «We recommend that LLMs have better ways to incorporate controlled vocabulary and structured evidence retrieval through fixed ontologies»)

### Subpergunta 1: tarefas e automação

- Com LLMs, o mapeamento das entidades da ontologia para o texto dos documentos é feito com a compreensão de linguagem natural do modelo. (p. 5: «However, with the powerful capabilities of LLMs, we leverage their natural language understanding capabilities to map these ontology entities to corresponding document text more effectively»)
- Os autores afirmam que o processo de aplanagem dos blocos factuais não introduz perda de dados. (p. 6: «Importantly, this flattening process maintains the integrity of the information without introducing data loss.»)
- Na recuperação em tempo de consulta, o método não faz chamadas adicionais ao LLM. (p. 8: «We do not make any additional LLM calls during the querying time in the OG-RETRIEVE procedure.»)

### Subpergunta 2: arquiteturas

- A seleção das hiperarestas é formulada como problema de otimização e resolvida de forma gulosa. (p. 7: «This is formulated as an optimization problem and solved in a greedy manner. Since the objective of minimizing the number of hyperedges is linear under a matroid constraint,»)
- Os autores afirmam que impor as relações da ontologia ajuda a enriquecer e desambiguar a informação dos documentos. (p. 5: «We claim that since domain-specific facts are often grounded in the underlying ontology, enforcing these relationships can help enrich and disambiguate the information contained in the documents.»)
- Segundo o texto, métodos de recuperação com embeddings de domínio geral não captam as relações conceituais profundas do domínio. (p. 2: «use domain-agnostic embeddings to retrieve query-relevant information from domain-specific documents and use the retrieved information for answering. Although promising, these methods fail to capture the deep conceptual …»)

### Subpergunta 3: papel das pessoas

- No domínio agrícola, a ontologia foi gerada por um módulo próprio e depois revisada e verificada por especialistas em cultivo. (p. 8: «For the agriculture domain, the ontology was generated using a proprietary ontology learning module, which was then reviewed and verified by multiple experts specializing in crop cultivation.»)
- Na avaliação humana, participaram 16 pessoas de 18 a 34 anos, familiarizadas com LLMs. (p. 11: «A total of 16 participants, aged 18-34 and familiar with LLMs, took part in the survey.»)

### Subpergunta 4: qualidade e proveniência

- A estrutura em hiperarestas permite ao usuário inspecionar os fatos, o que facilita a verificação deles. (p. 6: «This structure facilitates fact verification by allowing users to inspect the hyperedges, which encapsulate the relationships and dependencies between entities.»)
- Um mesmo atributo não precisa ter valor único entre os documentos, porque os documentos podem conter fatos variados. (p. 5: «Since domain-specific documents may contain a variety of facts, this value assignment does not have to be unique across all documents.»)

### Subpergunta 5: avaliação

- Para testar a exatidão factual, os autores geraram até 100 perguntas de raciocínio multi-salto com o RAGAS. (p. 9: «Specifically, we generate up to 100 unique questions from RAGAS focused on multi-hop reasoning abilities, which is commonly required in specialized domain»)
- Nos três conjuntos, o OG-RAG supera as linhas de base na maior parte dos casos, com ganho de 55% em afirmações corretas e de 110% em entidades corretas. (p. 10: «OG-RAG outperforms the baselines in almost all cases, boosting the recall of correct claims by 55% and recall of correct entities by 110%»)
- A métrica C-Rec mede a proporção de afirmações da resposta de referência atribuíveis ao contexto recuperado. (p. 9: «Context Recall (C-Rec): Proportion of claims in the ground-truth answer that can be attributed to the information present in the retrieved context.»)

### Subpergunta 6: lacunas

- Os autores deixam para trabalhos futuros a otimização específica por domínio, por julgarem a abordagem atual já boa. (p. 10: «We leave domain-specific optimization for future work, as the current approach already delivers good responses across all datasets.»)
- Deixam em aberto técnicas semiautomáticas ou automáticas de construção de ontologias, de ponta a ponta. (p. 13: «semi-automated ontology construction techniques to build these frameworks in an end-to-end fashion»)
- Os autores dizem que os detalhes do trabalho sobre aprendizado de ontologias ficam fora deste artigo, sem serem apresentados. (p. 5: «The details of this work are beyond the scope of the current paper, so we omit them.»)

### O que foi medido

- recall de afirmações corretas (C-Rec) e de entidades corretas (C-ERec) no contexto recuperado, em relação às linhas de base: +55% em afirmações corretas e +110% em entidades corretas, segundo o texto (três conjuntos: soja, trigo e notícias; RAG, RAPTOR e GraphRAG como linhas de base) (p. 10: «OG-RAG outperforms the baselines in almost all cases, boosting the recall of correct claims by 55% and recall of correct entities by 110%»)
- correção da resposta (A-Corr) e relevância da resposta (A-Rel): +40% em correção e +16% em relevância, segundo o texto (três conjuntos; quatro LLMs (Tabela 2)) (p. 10: «OG-RAG consistently outperforms the baselines, significantly improving answer correctness by 40%, and answer relevance by 16%»)
- tempo de consulta (segundos) do OG-RAG em comparação com o RAG simples: aumento de no máximo 2 segundos em relação ao RAG (três conjuntos (Tabela 3)) (p. 10: «OG-RAG performs nearly as efficiently as a simple RAG method, with only a minimal increase of at most 2 seconds during querying time»)
- correção, similaridade e relevância das respostas em dedução factual, com regras predefinidas: melhora em quase todos os casos; exceção na relevância no conjunto de soja (dois conjuntos agrícolas (soja e trigo); GPT-4o e GPT-4o-mini; 10 perguntas) (p. 12: «In all cases, except two, the OG-RAG context substantially improves the correctness, similarity, and relevance of the generated answers compared to baseline methods»)

### Antes e depois dos LLMs

- Antes dos LLMs, sistemas tradicionais de regras faziam deduções interpretáveis e fáceis de controlar a partir de uma entrada, segundo outros trabalhos citados no texto. (p. 3: «Traditional rule-based reasoning systems provide interpretable and easily controllable ways to deduce novel conclusions from a given input»)
- Com LLMs, a dedução fica sujeita a alucinações arbitrárias, o que é problemático em fluxos estruturados, segundo outros trabalhos citados no texto. (p. 3: «On the other hand, LLMs are prone to arbitrary hallucinations in deductive reasoning, which can be problematic in structured workflows»)

### Limites

- A abordagem depende de ontologias de domínio, que nem sempre estão disponíveis ou são completas. (p. 5: «One limitation of this method is that domain-specific ontologies may not always be available or sufficiently comprehensive.»)
- Na relevância da resposta, o OG-RAG fica um pouco abaixo em alguns casos, o que os autores atribuem ao escopo amplo do contexto, que às vezes traz informação estranha. (p. 10: «The only notable exception where OG-RAG slightly underperforms is in the Answer Relevance for Wheat and Soybean datasets in GPT-4o and Llama-3-70B. This is likely due to the broad scope of the retrieved context, which …»)
- Na avaliação humana, RAPTOR e GraphRAG ficaram de fora, por semelhança de conteúdo com RAG e por contexto longo demais. (p. 10: «We exclude RAPTOR due to its content similarity with RAG, and GraphRAG due to its prohibitive context length.»)
- Alguns cálculos não terminaram em um dia e ficaram sem valor nas tabelas. (p. 9: «The symbol ‘-’ denotes that the computation did not complete within 1 day.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
