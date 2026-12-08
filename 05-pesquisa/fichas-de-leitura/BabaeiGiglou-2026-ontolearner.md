---
titulo: "Ficha de leitura: Babaei Giglou et al. (2026), OntoLearner, biblioteca modular para aprendizado de ontologia com LLMs"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Babaei Giglou et al. (2026), OntoLearner, biblioteca modular para aprendizado de ontologia com LLMs"
description: "Biblioteca Python de código aberto e estudo empírico que reúnem 180 ontologias, divisões de treino e teste \"sem vazamento\" e três tarefas de aprendizado de ontologia (tipagem de termos, taxonomia,…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2607.01977"
  - resource: ../referencias-md/BabaeiGiglou-2026-ontolearner.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Babaei Giglou et al. (2026), OntoLearner, biblioteca modular para aprendizado de ontologia com LLMs

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2607.01977](https://arxiv.org/pdf/2607.01977) · **Página do artigo:** [https://arxiv.org/abs/2607.01977](https://arxiv.org/abs/2607.01977)
>
> **Texto extraído:** [`referencias-md/BabaeiGiglou-2026-ontolearner.md`](../referencias-md/BabaeiGiglou-2026-ontolearner.md) (marker-fast; 30 páginas, 20 tabelas, 10 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/BabaeiGiglou-2026-ontolearner.pdf`, SHA-256 `32f128fc00de…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.AI
<!-- estudo:fim -->

Biblioteca Python de código aberto e estudo empírico que reúnem 180 ontologias, divisões de treino e teste "sem vazamento" e três tarefas de aprendizado de ontologia (tipagem de termos, taxonomia, relações não taxonômicas), avaliadas com 22 recuperadores e 12 LLMs abertos. Está na proposta como infraestrutura possível para **medir** uma ontologia gerada contra uma ontologia de referência e como a evidência mais recente sobre onde os LLMs falham (hierarquia).

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | Babaei Giglou, D'Souza, Aioanei, Mihindukulasooriya, Auer. *OntoLearner: A Modular Python Library for Ontology Learning with Large Language Models*. Preprint arXiv v1 (02/07/2026), 30 páginas; também preprint no Research Square (25/06/2026). O comentário do arXiv diz que o trabalho está em revisão na Nature Communications e que há versão reformatada | `[V]` PDF p. 1; API do arXiv; Crossref (10.21203/rs.3.rs-9539494/v1) |
| Link (DOI, arXiv ou página oficial) | [arXiv 2607.01977](https://arxiv.org/abs/2607.01977); [DOI do Research Square](https://doi.org/10.21203/rs.3.rs-9539494/v1); código: [sciknoworg/OntoLearner](https://github.com/sciknoworg/OntoLearner) (MIT, 129 estrelas, criado em 2025-01-08, último envio 2026-11-06, pela API do GitHub); documentação em ontolearner.readthedocs.io (citada p. 3) | `[V]` |
| PDF local | `../referencias-pdf/BabaeiGiglou-2026-ontolearner.pdf` (sha256 no [INDEX](../referencias-pdf/INDEX.md)); arXiv v1, 30 páginas | `[V]` |
| Estado da evidência | **Preprint, ainda sem revisão por pares** (em avaliação); resultados dos próprios autores; sem replicação independente | `[V]` |

## 2. O que foi avaliado

**Ficha técnica.**

| Aspecto | Conteúdo | Evidência |
|---|---|---|
| Entrada | Ontologias existentes em OWL, RDF, XML ou TTL, carregadas do HuggingFace ou do disco, transformadas em conjuntos de tipagem de termos, pares is-a e relações. Um módulo em desenvolvimento (Text2Onto) gera corpora sintéticos a partir de uma ontologia (axiomas em linguagem natural controlada, parafraseados por LLM). **Não** parte de esquema relacional, CQs nem histórias de usuário | `[V]` p. 5-8 |
| Saída | Previsões (tipo de um termo, pares de subclasse, triplas com relação) e relatórios de precisão, revocação e F1. **Não** produz uma ontologia OWL nova: os autores dizem que a maioria dos sistemas anteriores são ferramentas de construção, e que o OntoLearner é um *framework* de avaliação | `[V]` p. 3-4, 8 |
| LLM | 12 LLMs de pesos abertos: Qwen3 (0,6B, 4B instruct, 4B thinking, 8B, 14B, Next-80B-A3B), Gemma-3 (1B, 4B, 12B, 27B), Mistral-Small-3.2-24B e Falcon-H1-1.5B; mais 22 modelos de recuperação (n-gramas, GloVe, Word2Vec, sentence transformers, Nomic, Qwen3-Embedding, híbridos) | `[V]` p. 13-14 |
| Onde roda e o que sai da máquina | O texto principal **não informa** hardware nem servidor de inferência `[NV]`; como os pesos são abertos, a execução local é possível `[I]`. Os dados são ontologias públicas baixadas do HuggingFace | `[V]` p. 3-4, 13-14 |
| Quem avaliou | Medição automática contra a ontologia de origem como gabarito; **sem avaliação humana**. Os requisitos da biblioteca foram definidos pelos próprios desenvolvedores, sem medida de concordância | `[V]` p. 5 |

**Tarefas e RAG** (p. 15). Um recuperador seleciona candidatos (tipos, pais, relações) e um LLM faz o papel de verificador (sim ou não) sobre cada candidato. As etapas são tipagem de termos, taxonomia (pais prováveis de cada tipo) e relação não taxonômica (pares candidatos, depois a relação). A "divisão sem vazamento" (p. 7-8) estratifica por tipo e impede que um termo do treino apareça no teste.

**Base.** 180 ontologias em 22 domínios, 612.223 classes ao todo (p. 11, 15-16). As experiências usam **26 ontologias** escolhidas por diversidade (Tabela 4, p. 14): entre elas Gene Ontology, ChEBI, FoodOn, Wine, GeoNames, schema.org, DBpedia, QUDT e OM.

## 3. Os números e o que cada um mede

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| Recall@15 na tipagem de termos | Fração dos tipos corretos entre os 15 mais bem classificados. Mediana acima de 95% para a maioria dos modelos de embeddings; Qwen3 e Nomic em média 89 a 92% | 22 recuperadores, 26 ontologias | p. 17 |
| Recall@15 na taxonomia | Os melhores modelos chegam só a 9 a 37%. Com recuperação **aumentada por LLM** (o LLM propõe pais candidatos antes do ranqueamento), a média sobe 14 a 16 pontos: Nomic de 33,2 para 47,9%, Qwen3-4B de 32,9 para 47,9%, Qwen3-8B de 33,8 para 47,7% | idem | p. 17-18 |
| F1 do RAG completo (Tabela 5) | F1 médio por domínio e tarefa, com Qwen3-Embedding-8B e 12 LLMs como verificadores. Tipagem: 40 a 83% (Qwen3-Next-80B, 82,7% em finanças). Taxonomia: de 1,6% (agricultura, Qwen3-0.6B) a 42,1% (finanças, Qwen3-14B); o texto diz que em biologia, agricultura e ecologia ficam em um dígito (ver seção 8). Relação não taxonômica: de 0,2% (agricultura) a 95,7% (unidades e medidas, Falcon-H1-1.5B) | 14 domínios, 26 ontologias | p. 19-20 |
| Disciplina de saída | Qwen3-4B-Instruct supera Qwen3-4B-Thinking: tipagem em finanças 71,2% contra 25,0%; taxonomia em educação 25,4% contra 9,9% | idem | p. 19 |
| Contaminação | Perplexidade em 1.191 pares de relação: OM com perplexidade baixa (média 128,7 a 251,6; 29 a 61% das amostras abaixo de 100), sugerindo exposição no pré-treino; GoodRelations com perplexidade muito alta (média acima de 6.148) mas F1 de 71,8 a 82,7% | Famílias Qwen | p. 19-20 |
| Comportamento dos LLMs | No Gene Ontology (393 amostras) e no MDSOnto (223 amostras de taxonomia): erro de calibração, vieses de falso positivo e negativo e alucinações; até 158 alucinações por modelo no GO e 0 a 3 no MDSOnto; o Qwen3-4B-Thinking marca 0,0% de F1 | 12 LLMs | Figura 7, p. 23 |
| Estatísticas das ontologias | Média de 3.401 classes por ontologia, **mediana 99**, máximo 220.816; média de 93 propriedades, mediana 35 | 180 ontologias | Figura 3b, p. 16 |
| Escore de complexidade | Combinação ponderada de métricas de grafo, cobertura, hierarquia, largura e conjunto de dados (pesos 0,30, 0,25, 0,10, 0,20 e 0,15), com transformação log(1+x) e sigmoide em [0, 1]. Estável a perturbações de peso (Spearman mínimo 0,9990) e sensível à normalização (0,8557) | 180 ontologias | p. 9-10; Tabela 3b |

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Lidas em tamanho cheio em 19/11/2026. Página do PDF; entre crases, os 8 primeiros caracteres do arquivo da imagem. A imagem é uma só e não traz número de resultado.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Fig. 1, arquitetura conceitual e funcional da biblioteca Ont](../referencias-md/imagens/372ef4b0a3d1be0a.jpg)](../referencias-md/imagens/372ef4b0a3d1be0a.jpg) | 7 | Fig. 1, arquitetura conceitual e funcional da biblioteca OntoLearner, `372ef4b0` | Três faixas horizontais, uma por componente, e uma coluna de integrações à direita | `[V]` Faixa "Ontologizer": "Import (or) Load" (ícones de nuvem e do Hugging Face), "Specifying Ontology Metadata" (ID, Name, Domain, Format, URL, Creator, Category, License, Version, Updated Date), "Ontology Metrics" (Knowledge Coverage and Popularity, Structural Ontology, Tasks Stats) e "Documentation" (Overview, Usage, Ontology Card). Faixa "Learning Tasks": "Ontology" para "LLMs4OL Paradigm Tasks" (Term Typing, Taxonomy Discovery, Non-Taxonomic Relation Extraction) e, em linha pontilhada, "Text2Onto Tasks" (Term Extraction, Type Extraction). Faixa "Learner Models": "Import (and) Load", "Helpers" (Train-Test Splitor, grafia impressa; Evaluators, Utils, etc.) e "AutoLearner Pipeline" com "Retrieval" (N-Gram, BERT, FlanT5, ..., Nomic) e "LLMs" (Gemma, Falcon, Qwen, ..., Mistral). Coluna "Integration": Read the Docs, DublinCore, GitHub, Hugging Face, Spaces, PyPI. Setas verdes e azuis ligam as caixas em sequência dentro de cada faixa | O texto diz que a biblioteca tem três componentes (Ontologizer, Learning Tasks, Learner Models), descreve cada um e diz que o Text2Onto está em desenvolvimento. Os campos de metadados, a lista de métricas, os recuperadores e LLMs do desenho e a coluna "Integration" só estão na imagem |

## 4. O que é comparado

- **22 recuperadores** (lexicais, embeddings clássicos, sentence transformers, embeddings modernos, domínio específico, híbridos) e **12 LLMs** verificadores, nas **três tarefas** e em 14 domínios.
- **Recuperação simples contra aumentada por LLM** (só taxonomia); **instrução contra raciocínio** (variantes Qwen3 4B); **tamanho** (0,6B a 14B e o MoE de 80B) e **família** (Qwen, Gemma, Mistral, Falcon).
- Também a análise de contaminação e dois estudos aprofundados (GO e MDSOnto).
- **Não muda**: as divisões sem vazamento e as métricas. **Não há** comparação com humanos nem com sistemas de construção como NeOn-GPT ou Ontogenia (a Tabela 1b os contrasta só em características, p. 3).

## 5. Limites declarados pelos autores

- Os requisitos da biblioteca foram definidos pelos desenvolvedores e atendem 13 de 16 funcionais e 8 de 9 não funcionais; não houve medida formal de concordância (p. 5).
- O módulo Text2Onto (geração de corpus sintético) está em desenvolvimento; o corpus sintético é um substituto da falta de corpora-ouro (p. 8).
- A conclusão central (falhas determinadas pela ontologia, não pelo modelo) vem de um número limitado de domínios e de uma análise aprofundada em duas ontologias; um único pipeline de RAG **não generaliza** entre domínios (p. 19, 24).
- O F1 sozinho é insuficiente para caracterizar os modos de falha (p. 24).
- Parte do bom desempenho pode ser memorização (OM), embora o contraexemplo (GoodRelations) mostre que não é só isso (p. 19-20).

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

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
