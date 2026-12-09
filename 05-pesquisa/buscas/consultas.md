---
titulo: "Consultas de busca prontas para copiar"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-12-03
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Consultas de busca prontas para copiar"
description: "As fórmulas copiadas dos slides da disciplina INF2790 [D], a tradução de cada uma para o OpenAlex, as consultas que mostram quais estudos do projeto cada base acha e os termos do vocabulário que…"
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: 9b2d064
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Consultas de busca prontas para copiar

As [fórmulas](formulas.toml) copiadas dos slides da disciplina INF2790 `[D]`, a tradução de cada uma para o OpenAlex, as consultas que mostram quais estudos do projeto cada base acha e os termos do vocabulário que nenhuma fórmula traz. O trecho entre os marcadores é gerado.

## Cuidados

- **A tradução para o OpenAlex é aproximada** `[I]`. O Scopus também pesquisa palavras-chave e usa as áreas do periódico; a tradução pesquisa título e resumo.
- **No OpenAlex, aspas pedem a forma exata** `[D]` ([documentação](https://help.openalex.org/access/oql/)). A tradução com flexões usa `stemmed "..."`.
- **O bloco de revisões não foi testado no Scopus** `[NV]`. Ele junta `LIMIT-TO`, que é um refino, com um campo por `OR`.

<!-- consultas:inicio (gerado por _rotinas/formulas.py; não edite entre os marcadores) -->

## Fórmulas

### Curadoria, qualidade, ontologias e governança

Identificador `scopus-ciclo`, versão 1, 50 termos distintos.
Resultados brutos relatados nos slides: 538 `[D]`.

**Scopus**, como nos slides:

```text
TITLE-ABS-KEY (
  ( "data curat*" OR "digital curat*" OR "data stewardship" OR "knowledge curat*" OR "knowledge lifecycle" OR "data-centric AI" OR "dataset curation" OR "data quality" OR "data profiling" OR "data cleaning" OR "semantic deduplication" OR "data observability" OR "RAGOps" OR "ontology engineering" OR "ontology evolution" OR "ontology learning" OR "knowledge graph construction" OR "knowledge graph refinement" OR "knowledge graph completion" )
  AND ( "knowledge base*" OR "knowledge graph*" OR ontolog* OR "data catalog*" OR "data hub" OR "semantic layer" OR "personal knowledge base" OR "second brain*" OR "property graph" OR "enterprise knowledge graph" )
  AND ( provenance OR "data lineage" OR governance OR "data contract*" OR "ODCS" OR "SHACL" OR "PROV-O" OR "KGCL" OR "FAIR principles" OR "datasheets" OR "model cards" OR "AIBOM" OR "co-versioning" OR "data versioning" OR "audit-as-code" OR "responsible AI" OR "AI Act" OR auditab* OR traceab* OR "human-in-the-loop" OR "expert-in-the-loop" )
)
AND SUBJAREA ( COMP )
AND LANGUAGE ( english OR portuguese )
AND PUBYEAR > 2011
```

**OpenAlex**, tradução com flexões, sem os filtros de área e idioma:

```text
get works since 2012 with (("data curat*" OR "digital curat*" OR stemmed "data stewardship" OR "knowledge curat*" OR stemmed "knowledge lifecycle" OR stemmed "data-centric AI" OR stemmed "dataset curation" OR stemmed "data quality" OR stemmed "data profiling" OR stemmed "data cleaning" OR stemmed "semantic deduplication" OR stemmed "data observability" OR RAGOps OR stemmed "ontology engineering" OR stemmed "ontology evolution" OR stemmed "ontology learning" OR stemmed "knowledge graph construction" OR stemmed "knowledge graph refinement" OR stemmed "knowledge graph completion") AND ("knowledge base*" OR "knowledge graph*" OR ontolog* OR "data catalog*" OR stemmed "data hub" OR stemmed "semantic layer" OR stemmed "personal knowledge base" OR "second brain*" OR stemmed "property graph" OR stemmed "enterprise knowledge graph") AND (provenance OR stemmed "data lineage" OR governance OR "data contract*" OR ODCS OR SHACL OR stemmed "PROV-O" OR KGCL OR stemmed "FAIR principles" OR datasheets OR stemmed "model cards" OR AIBOM OR stemmed "co-versioning" OR stemmed "data versioning" OR stemmed "audit-as-code" OR stemmed "responsible AI" OR stemmed "AI Act" OR auditab* OR traceab* OR stemmed "human-in-the-loop" OR stemmed "expert-in-the-loop")) in the title or abstract
```

### Arquiteturas híbridas, memória e decisão

Identificador `scopus-arquiteturas`, versão 1, 42 termos distintos.
Resultados brutos relatados nos slides: 1320 `[D]`.

**Scopus**, como nos slides:

```text
TITLE-ABS-KEY (
  ( "knowledge discovery" OR "scientific discovery" OR "decision support" OR "organizational memory" OR "tacit knowledge" OR "evidence synthesis" OR "research synthesis" OR "literature-based discovery" OR "hypothesis generation" OR "competency question*" OR "sensemaking" )
  AND ( "large language model*" OR "LLM*" OR "foundation model*" OR "retrieval-augmented generation" OR "GraphRAG" OR "TableRAG" OR "Table-Augmented Generation" OR "Knowledge-Augmented Generation" OR "agentic RAG" OR "hybrid search" OR "hybrid retrieval" OR "neuro-symbolic" OR "context engineering" OR "memory engineering" OR "governed memory" OR "agentic memory" OR "multi-agent" )
  AND ( "knowledge base*" OR "knowledge graph*" OR ontolog* OR "vector database*" OR "vector store*" OR "personal knowledge base" OR "second brain*" OR "data curat*" OR provenance OR "citation faithfulness" OR grounding OR verifiability OR "fact verification" OR "human-AI collaboration" )
)
AND ( LIMIT-TO ( SUBJAREA , "COMP" ) ) AND ( LIMIT-TO ( LANGUAGE , "English" ) OR LIMIT-TO ( LANGUAGE , "Portuguese" ) )
AND PUBYEAR > 2011
```

**OpenAlex**, tradução com flexões, sem os filtros de área e idioma:

```text
get works since 2012 with ((stemmed "knowledge discovery" OR stemmed "scientific discovery" OR stemmed "decision support" OR stemmed "organizational memory" OR stemmed "tacit knowledge" OR stemmed "evidence synthesis" OR stemmed "research synthesis" OR stemmed "literature-based discovery" OR stemmed "hypothesis generation" OR "competency question*" OR sensemaking) AND ("large language model*" OR LLM* OR "foundation model*" OR stemmed "retrieval-augmented generation" OR GraphRAG OR TableRAG OR stemmed "Table-Augmented Generation" OR stemmed "Knowledge-Augmented Generation" OR stemmed "agentic RAG" OR stemmed "hybrid search" OR stemmed "hybrid retrieval" OR stemmed "neuro-symbolic" OR stemmed "context engineering" OR stemmed "memory engineering" OR stemmed "governed memory" OR stemmed "agentic memory" OR stemmed "multi-agent") AND ("knowledge base*" OR "knowledge graph*" OR ontolog* OR "vector database*" OR "vector store*" OR stemmed "personal knowledge base" OR "second brain*" OR "data curat*" OR provenance OR stemmed "citation faithfulness" OR grounding OR verifiability OR stemmed "fact verification" OR stemmed "human-AI collaboration")) in the title or abstract
```

### Integração semântica e riscos epistêmicos

Identificador `scopus-lacunas`, versão 1, 50 termos distintos.
Resultados brutos relatados nos slides: 1058 `[D]`.

**Scopus**, como nos slides:

```text
TITLE-ABS-KEY (
  ( ( "entity resolution" OR "entity matching" OR "entity linking" OR "record linkage" OR "duplicate detection" OR "schema matching" OR "schema alignment" OR "ontology alignment" OR "semantic data integration" OR "ontology-based data access" OR "OBDA" OR "semantic ETL" OR "data harmonization" OR "data fusion" )
  AND ( "knowledge graph*" OR "knowledge base*" OR ontolog* OR "data curat*" OR "large language model*" OR "LLM*" )
  AND ( governance OR provenance OR "human-in-the-loop" OR "expert-in-the-loop" OR "active learning" OR benchmark OR audit* OR "data quality" ) )
  OR
  ( ( "epistemic risk*" OR "illusions of understanding" OR "scientific monoculture*" OR "automation bias" OR "overreliance" OR "rubber-stamping" OR "anchoring bias" OR "cognitive bias" OR "model collapse" OR "synthetic data" OR "data contamination" OR "epistemic trust" OR "scientific pluralism" OR "boundary object*" OR "deskilling" )
  AND ( "large language model*" OR "generative AI" OR "foundation model*" )
  AND ( "scientific discovery" OR "knowledge discovery" OR "literature review" OR "evidence synthesis" OR "data curat*" OR "decision support" OR "knowledge base*" ) )
)
AND ( LIMIT-TO ( SUBJAREA , "COMP" ) ) AND ( LIMIT-TO ( LANGUAGE , "English" ) OR LIMIT-TO ( LANGUAGE , "Portuguese" ) )
AND PUBYEAR > 2011
```

**OpenAlex**, tradução com flexões, sem os filtros de área e idioma:

```text
get works since 2012 with (((stemmed "entity resolution" OR stemmed "entity matching" OR stemmed "entity linking" OR stemmed "record linkage" OR stemmed "duplicate detection" OR stemmed "schema matching" OR stemmed "schema alignment" OR stemmed "ontology alignment" OR stemmed "semantic data integration" OR stemmed "ontology-based data access" OR OBDA OR stemmed "semantic ETL" OR stemmed "data harmonization" OR stemmed "data fusion") AND ("knowledge graph*" OR "knowledge base*" OR ontolog* OR "data curat*" OR "large language model*" OR LLM*) AND (governance OR provenance OR stemmed "human-in-the-loop" OR stemmed "expert-in-the-loop" OR stemmed "active learning" OR benchmark OR audit* OR stemmed "data quality")) OR (("epistemic risk*" OR stemmed "illusions of understanding" OR "scientific monoculture*" OR stemmed "automation bias" OR overreliance OR stemmed "rubber-stamping" OR stemmed "anchoring bias" OR stemmed "cognitive bias" OR stemmed "model collapse" OR stemmed "synthetic data" OR stemmed "data contamination" OR stemmed "epistemic trust" OR stemmed "scientific pluralism" OR "boundary object*" OR deskilling) AND ("large language model*" OR stemmed "generative AI" OR "foundation model*") AND (stemmed "scientific discovery" OR stemmed "knowledge discovery" OR stemmed "literature review" OR stemmed "evidence synthesis" OR "data curat*" OR stemmed "decision support" OR "knowledge base*"))) in the title or abstract
```

### Série aberta 2012–2026

Identificador `openalex-serie`, versão 1, 23 termos distintos.

**OpenAlex**, como nos slides (forma exata e filtro de tipo):

```text
get works from 2012–2026 with (("data curation" OR "data stewardship" OR "knowledge curation" OR "knowledge graph construction" OR "ontology evolution" OR "ontology learning" OR "data-centric AI" OR "knowledge discovery" OR "RAGOps") AND ("knowledge base" OR "knowledge graph" OR ontology OR "retrieval-augmented generation" OR GraphRAG OR "personal knowledge base") AND (provenance OR governance OR "data quality" OR "entity resolution" OR "schema matching" OR "human-in-the-loop" OR "decision support" OR "large language model")) in the title or abstract where type is (article or review or preprint)
```

**OpenAlex**, com flexões e sem o filtro de tipo:

```text
get works from 2012–2026 with ((stemmed "data curation" OR stemmed "data stewardship" OR stemmed "knowledge curation" OR stemmed "knowledge graph construction" OR stemmed "ontology evolution" OR stemmed "ontology learning" OR stemmed "data-centric AI" OR stemmed "knowledge discovery" OR RAGOps) AND (stemmed "knowledge base" OR stemmed "knowledge graph" OR ontology OR stemmed "retrieval-augmented generation" OR GraphRAG OR stemmed "personal knowledge base") AND (provenance OR governance OR stemmed "data quality" OR stemmed "entity resolution" OR stemmed "schema matching" OR stemmed "human-in-the-loop" OR stemmed "decision support" OR stemmed "large language model")) in the title or abstract
```

## Blocos de revisões e de estudos primários

Os slides acoplam um destes blocos ao fim de uma fórmula do Scopus.

```text
AND ( LIMIT-TO(DOCTYPE,"re") OR TITLE("survey" OR "systematic review" OR "mapping study" OR "state of the art") )
```

```text
AND ( LIMIT-TO(DOCTYPE,"ar") OR LIMIT-TO(DOCTYPE,"cp") ) AND NOT TITLE("survey" OR "systematic review" OR "literature review")
```

## Quais estudos do projeto o Scopus acha

Dos 147 estudos do índice, 136 têm identificador; 53 deles só o do arXiv, que fica fora destas consultas, e restam 83 `[V]`. Rode primeiro a consulta só com os identificadores: o total dela diz quantos estudos o Scopus tem. Depois rode uma por fórmula e anote o total de cada.

### Só os identificadores

```text
(
  DOI ( "10.1002/jrsm.1715" ) OR
  DOI ( "10.1007/978-3-031-47240-4_22" ) OR
  DOI ( "10.1007/978-3-031-73503-5_22" ) OR
  DOI ( "10.1007/978-3-031-77847-6_18" ) OR
  DOI ( "10.1007/978-3-031-94575-5_18" ) OR
  DOI ( "10.1007/978-3-032-25156-5_4" ) OR
  DOI ( "10.1007/978-3-032-25159-6_12" ) OR
  DOI ( "10.1007/s00146-023-01777-z" ) OR
  DOI ( "10.1007/s11023-022-09611-z" ) OR
  DOI ( "10.1007/s11192-009-0146-3" ) OR
  DOI ( "10.1007/s11948-019-00165-5" ) OR
  DOI ( "10.1007/s40037-022-00725-9" ) OR
  DOI ( "10.1007/s43681-022-00143-x" ) OR
  DOI ( "10.1016/j.clsr.2022.105681" ) OR
  DOI ( "10.1016/j.inffus.2019.12.012" ) OR
  DOI ( "10.1016/j.inffus.2023.101896" ) OR
  DOI ( "10.1016/j.infsof.2023.107176" ) OR
  DOI ( "10.1038/s41586-024-07566-y" ) OR
  DOI ( "10.1038/s41586-025-10072-4" ) OR
  DOI ( "10.1038/s41598-023-41032-5" ) OR
  DOI ( "10.1038/s42256-019-0088-2" ) OR
  DOI ( "10.1038/s42256-019-0114-4" ) OR
  DOI ( "10.1038/s42256-020-00287-7" ) OR
  DOI ( "10.1038/sdata.2016.18" ) OR
  DOI ( "10.1080/1364557032000119616" ) OR
  DOI ( "10.1093/bioinformatics/btae104" ) OR
  DOI ( "10.1109/icdew67478.2025.00008" ) OR
  DOI ( "10.1109/rew.2019.00050" ) OR
  DOI ( "10.1109/rew66121.2025.00079" ) OR
  DOI ( "10.1109/tkde.2024.3352100" ) OR
  DOI ( "10.1109/tse.2022.3174092" ) OR
  DOI ( "10.1145/1571941.1572114" ) OR
  DOI ( "10.1145/3351095.3372873" ) OR
  DOI ( "10.1145/3447772" ) OR
  DOI ( "10.1145/3458723" ) OR
  DOI ( "10.1145/3522664.3528607" ) OR
  DOI ( "10.1145/3571730" ) OR
  DOI ( "10.1145/3626234" ) OR
  DOI ( "10.1145/3644815.3644945" ) OR
  DOI ( "10.1145/3644815.3644947" ) OR
  DOI ( "10.1145/3661167.3661214" ) OR
  DOI ( "10.1145/3661304.3661901" ) OR
  DOI ( "10.1145/3701716.3715240" ) OR
  DOI ( "10.1145/3701716.3715490" ) OR
  DOI ( "10.1145/3711118" ) OR
  DOI ( "10.1145/3744916.3764546" ) OR
  DOI ( "10.1145/3790096" ) OR
  DOI ( "10.1145/3837074" ) OR
  DOI ( "10.1186/s12874-018-0611-x" ) OR
  DOI ( "10.1186/s13643-016-0384-4" ) OR
  DOI ( "10.1186/s13643-020-01542-z" ) OR
  DOI ( "10.1186/s13643-021-01626-4" ) OR
  DOI ( "10.1186/s13750-025-00374-5" ) OR
  DOI ( "10.14778/2994509.2994518" ) OR
  DOI ( "10.14778/3229863.3229867" ) OR
  DOI ( "10.14778/3565838.3565853" ) OR
  DOI ( "10.14778/3574245.3574258" ) OR
  DOI ( "10.14778/3685800.3685838" ) OR
  DOI ( "10.17605/osf.io/fwaud" ) OR
  DOI ( "10.18653/v1/2023.emnlp-main.398" ) OR
  DOI ( "10.18653/v1/2024.eacl-demo.16" ) OR
  DOI ( "10.18653/v1/2024.emnlp-main.54" ) OR
  DOI ( "10.18653/v1/2024.naacl-long.20" ) OR
  DOI ( "10.18653/v1/2025.emnlp-main.1674" ) OR
  DOI ( "10.18653/v1/2025.emnlp-main.710" ) OR
  DOI ( "10.18653/v1/2025.naacl-long.228" ) OR
  DOI ( "10.18653/v1/d19-1410" ) OR
  DOI ( "10.21105/joss.00205" ) OR
  DOI ( "10.21203/rs.3.rs-10775714/v1" ) OR
  DOI ( "10.2218/ijdc.v3i1.48" ) OR
  DOI ( "10.24251/hicss.2026.289" ) OR
  DOI ( "10.29327/1884517.29-18" ) OR
  DOI ( "10.3389/fdata.2022.850611" ) OR
  DOI ( "10.3389/frobt.2018.00015" ) OR
  DOI ( "10.52202/075280-1835" ) OR
  DOI ( "10.52202/075280-2020" ) OR
  DOI ( "10.52202/079017-1902" ) OR
  DOI ( "10.52202/085713-1010" ) OR
  DOI ( "10.5281/zenodo.4048303" ) OR
  DOI ( "10.5753/eniac.2026.31596" ) OR
  DOI ( "10.5753/sbsi.2025.246613" ) OR
  DOI ( "10.6028/nist.ai.100-1" ) OR
  DOI ( "10.7326/m18-0850" )
)
```

### Identificadores com `scopus-ciclo`

```text
(
  DOI ( "10.1002/jrsm.1715" ) OR
  DOI ( "10.1007/978-3-031-47240-4_22" ) OR
  DOI ( "10.1007/978-3-031-73503-5_22" ) OR
  DOI ( "10.1007/978-3-031-77847-6_18" ) OR
  DOI ( "10.1007/978-3-031-94575-5_18" ) OR
  DOI ( "10.1007/978-3-032-25156-5_4" ) OR
  DOI ( "10.1007/978-3-032-25159-6_12" ) OR
  DOI ( "10.1007/s00146-023-01777-z" ) OR
  DOI ( "10.1007/s11023-022-09611-z" ) OR
  DOI ( "10.1007/s11192-009-0146-3" ) OR
  DOI ( "10.1007/s11948-019-00165-5" ) OR
  DOI ( "10.1007/s40037-022-00725-9" ) OR
  DOI ( "10.1007/s43681-022-00143-x" ) OR
  DOI ( "10.1016/j.clsr.2022.105681" ) OR
  DOI ( "10.1016/j.inffus.2019.12.012" ) OR
  DOI ( "10.1016/j.inffus.2023.101896" ) OR
  DOI ( "10.1016/j.infsof.2023.107176" ) OR
  DOI ( "10.1038/s41586-024-07566-y" ) OR
  DOI ( "10.1038/s41586-025-10072-4" ) OR
  DOI ( "10.1038/s41598-023-41032-5" ) OR
  DOI ( "10.1038/s42256-019-0088-2" ) OR
  DOI ( "10.1038/s42256-019-0114-4" ) OR
  DOI ( "10.1038/s42256-020-00287-7" ) OR
  DOI ( "10.1038/sdata.2016.18" ) OR
  DOI ( "10.1080/1364557032000119616" ) OR
  DOI ( "10.1093/bioinformatics/btae104" ) OR
  DOI ( "10.1109/icdew67478.2025.00008" ) OR
  DOI ( "10.1109/rew.2019.00050" ) OR
  DOI ( "10.1109/rew66121.2025.00079" ) OR
  DOI ( "10.1109/tkde.2024.3352100" ) OR
  DOI ( "10.1109/tse.2022.3174092" ) OR
  DOI ( "10.1145/1571941.1572114" ) OR
  DOI ( "10.1145/3351095.3372873" ) OR
  DOI ( "10.1145/3447772" ) OR
  DOI ( "10.1145/3458723" ) OR
  DOI ( "10.1145/3522664.3528607" ) OR
  DOI ( "10.1145/3571730" ) OR
  DOI ( "10.1145/3626234" ) OR
  DOI ( "10.1145/3644815.3644945" ) OR
  DOI ( "10.1145/3644815.3644947" ) OR
  DOI ( "10.1145/3661167.3661214" ) OR
  DOI ( "10.1145/3661304.3661901" ) OR
  DOI ( "10.1145/3701716.3715240" ) OR
  DOI ( "10.1145/3701716.3715490" ) OR
  DOI ( "10.1145/3711118" ) OR
  DOI ( "10.1145/3744916.3764546" ) OR
  DOI ( "10.1145/3790096" ) OR
  DOI ( "10.1145/3837074" ) OR
  DOI ( "10.1186/s12874-018-0611-x" ) OR
  DOI ( "10.1186/s13643-016-0384-4" ) OR
  DOI ( "10.1186/s13643-020-01542-z" ) OR
  DOI ( "10.1186/s13643-021-01626-4" ) OR
  DOI ( "10.1186/s13750-025-00374-5" ) OR
  DOI ( "10.14778/2994509.2994518" ) OR
  DOI ( "10.14778/3229863.3229867" ) OR
  DOI ( "10.14778/3565838.3565853" ) OR
  DOI ( "10.14778/3574245.3574258" ) OR
  DOI ( "10.14778/3685800.3685838" ) OR
  DOI ( "10.17605/osf.io/fwaud" ) OR
  DOI ( "10.18653/v1/2023.emnlp-main.398" ) OR
  DOI ( "10.18653/v1/2024.eacl-demo.16" ) OR
  DOI ( "10.18653/v1/2024.emnlp-main.54" ) OR
  DOI ( "10.18653/v1/2024.naacl-long.20" ) OR
  DOI ( "10.18653/v1/2025.emnlp-main.1674" ) OR
  DOI ( "10.18653/v1/2025.emnlp-main.710" ) OR
  DOI ( "10.18653/v1/2025.naacl-long.228" ) OR
  DOI ( "10.18653/v1/d19-1410" ) OR
  DOI ( "10.21105/joss.00205" ) OR
  DOI ( "10.21203/rs.3.rs-10775714/v1" ) OR
  DOI ( "10.2218/ijdc.v3i1.48" ) OR
  DOI ( "10.24251/hicss.2026.289" ) OR
  DOI ( "10.29327/1884517.29-18" ) OR
  DOI ( "10.3389/fdata.2022.850611" ) OR
  DOI ( "10.3389/frobt.2018.00015" ) OR
  DOI ( "10.52202/075280-1835" ) OR
  DOI ( "10.52202/075280-2020" ) OR
  DOI ( "10.52202/079017-1902" ) OR
  DOI ( "10.52202/085713-1010" ) OR
  DOI ( "10.5281/zenodo.4048303" ) OR
  DOI ( "10.5753/eniac.2026.31596" ) OR
  DOI ( "10.5753/sbsi.2025.246613" ) OR
  DOI ( "10.6028/nist.ai.100-1" ) OR
  DOI ( "10.7326/m18-0850" )
)
AND TITLE-ABS-KEY (
  ( "data curat*" OR "digital curat*" OR "data stewardship" OR "knowledge curat*" OR "knowledge lifecycle" OR "data-centric AI" OR "dataset curation" OR "data quality" OR "data profiling" OR "data cleaning" OR "semantic deduplication" OR "data observability" OR "RAGOps" OR "ontology engineering" OR "ontology evolution" OR "ontology learning" OR "knowledge graph construction" OR "knowledge graph refinement" OR "knowledge graph completion" )
  AND ( "knowledge base*" OR "knowledge graph*" OR ontolog* OR "data catalog*" OR "data hub" OR "semantic layer" OR "personal knowledge base" OR "second brain*" OR "property graph" OR "enterprise knowledge graph" )
  AND ( provenance OR "data lineage" OR governance OR "data contract*" OR "ODCS" OR "SHACL" OR "PROV-O" OR "KGCL" OR "FAIR principles" OR "datasheets" OR "model cards" OR "AIBOM" OR "co-versioning" OR "data versioning" OR "audit-as-code" OR "responsible AI" OR "AI Act" OR auditab* OR traceab* OR "human-in-the-loop" OR "expert-in-the-loop" )
)
AND SUBJAREA ( COMP )
AND LANGUAGE ( english OR portuguese )
AND PUBYEAR > 2011
```

### Identificadores com `scopus-arquiteturas`

```text
(
  DOI ( "10.1002/jrsm.1715" ) OR
  DOI ( "10.1007/978-3-031-47240-4_22" ) OR
  DOI ( "10.1007/978-3-031-73503-5_22" ) OR
  DOI ( "10.1007/978-3-031-77847-6_18" ) OR
  DOI ( "10.1007/978-3-031-94575-5_18" ) OR
  DOI ( "10.1007/978-3-032-25156-5_4" ) OR
  DOI ( "10.1007/978-3-032-25159-6_12" ) OR
  DOI ( "10.1007/s00146-023-01777-z" ) OR
  DOI ( "10.1007/s11023-022-09611-z" ) OR
  DOI ( "10.1007/s11192-009-0146-3" ) OR
  DOI ( "10.1007/s11948-019-00165-5" ) OR
  DOI ( "10.1007/s40037-022-00725-9" ) OR
  DOI ( "10.1007/s43681-022-00143-x" ) OR
  DOI ( "10.1016/j.clsr.2022.105681" ) OR
  DOI ( "10.1016/j.inffus.2019.12.012" ) OR
  DOI ( "10.1016/j.inffus.2023.101896" ) OR
  DOI ( "10.1016/j.infsof.2023.107176" ) OR
  DOI ( "10.1038/s41586-024-07566-y" ) OR
  DOI ( "10.1038/s41586-025-10072-4" ) OR
  DOI ( "10.1038/s41598-023-41032-5" ) OR
  DOI ( "10.1038/s42256-019-0088-2" ) OR
  DOI ( "10.1038/s42256-019-0114-4" ) OR
  DOI ( "10.1038/s42256-020-00287-7" ) OR
  DOI ( "10.1038/sdata.2016.18" ) OR
  DOI ( "10.1080/1364557032000119616" ) OR
  DOI ( "10.1093/bioinformatics/btae104" ) OR
  DOI ( "10.1109/icdew67478.2025.00008" ) OR
  DOI ( "10.1109/rew.2019.00050" ) OR
  DOI ( "10.1109/rew66121.2025.00079" ) OR
  DOI ( "10.1109/tkde.2024.3352100" ) OR
  DOI ( "10.1109/tse.2022.3174092" ) OR
  DOI ( "10.1145/1571941.1572114" ) OR
  DOI ( "10.1145/3351095.3372873" ) OR
  DOI ( "10.1145/3447772" ) OR
  DOI ( "10.1145/3458723" ) OR
  DOI ( "10.1145/3522664.3528607" ) OR
  DOI ( "10.1145/3571730" ) OR
  DOI ( "10.1145/3626234" ) OR
  DOI ( "10.1145/3644815.3644945" ) OR
  DOI ( "10.1145/3644815.3644947" ) OR
  DOI ( "10.1145/3661167.3661214" ) OR
  DOI ( "10.1145/3661304.3661901" ) OR
  DOI ( "10.1145/3701716.3715240" ) OR
  DOI ( "10.1145/3701716.3715490" ) OR
  DOI ( "10.1145/3711118" ) OR
  DOI ( "10.1145/3744916.3764546" ) OR
  DOI ( "10.1145/3790096" ) OR
  DOI ( "10.1145/3837074" ) OR
  DOI ( "10.1186/s12874-018-0611-x" ) OR
  DOI ( "10.1186/s13643-016-0384-4" ) OR
  DOI ( "10.1186/s13643-020-01542-z" ) OR
  DOI ( "10.1186/s13643-021-01626-4" ) OR
  DOI ( "10.1186/s13750-025-00374-5" ) OR
  DOI ( "10.14778/2994509.2994518" ) OR
  DOI ( "10.14778/3229863.3229867" ) OR
  DOI ( "10.14778/3565838.3565853" ) OR
  DOI ( "10.14778/3574245.3574258" ) OR
  DOI ( "10.14778/3685800.3685838" ) OR
  DOI ( "10.17605/osf.io/fwaud" ) OR
  DOI ( "10.18653/v1/2023.emnlp-main.398" ) OR
  DOI ( "10.18653/v1/2024.eacl-demo.16" ) OR
  DOI ( "10.18653/v1/2024.emnlp-main.54" ) OR
  DOI ( "10.18653/v1/2024.naacl-long.20" ) OR
  DOI ( "10.18653/v1/2025.emnlp-main.1674" ) OR
  DOI ( "10.18653/v1/2025.emnlp-main.710" ) OR
  DOI ( "10.18653/v1/2025.naacl-long.228" ) OR
  DOI ( "10.18653/v1/d19-1410" ) OR
  DOI ( "10.21105/joss.00205" ) OR
  DOI ( "10.21203/rs.3.rs-10775714/v1" ) OR
  DOI ( "10.2218/ijdc.v3i1.48" ) OR
  DOI ( "10.24251/hicss.2026.289" ) OR
  DOI ( "10.29327/1884517.29-18" ) OR
  DOI ( "10.3389/fdata.2022.850611" ) OR
  DOI ( "10.3389/frobt.2018.00015" ) OR
  DOI ( "10.52202/075280-1835" ) OR
  DOI ( "10.52202/075280-2020" ) OR
  DOI ( "10.52202/079017-1902" ) OR
  DOI ( "10.52202/085713-1010" ) OR
  DOI ( "10.5281/zenodo.4048303" ) OR
  DOI ( "10.5753/eniac.2026.31596" ) OR
  DOI ( "10.5753/sbsi.2025.246613" ) OR
  DOI ( "10.6028/nist.ai.100-1" ) OR
  DOI ( "10.7326/m18-0850" )
)
AND TITLE-ABS-KEY (
  ( "knowledge discovery" OR "scientific discovery" OR "decision support" OR "organizational memory" OR "tacit knowledge" OR "evidence synthesis" OR "research synthesis" OR "literature-based discovery" OR "hypothesis generation" OR "competency question*" OR "sensemaking" )
  AND ( "large language model*" OR "LLM*" OR "foundation model*" OR "retrieval-augmented generation" OR "GraphRAG" OR "TableRAG" OR "Table-Augmented Generation" OR "Knowledge-Augmented Generation" OR "agentic RAG" OR "hybrid search" OR "hybrid retrieval" OR "neuro-symbolic" OR "context engineering" OR "memory engineering" OR "governed memory" OR "agentic memory" OR "multi-agent" )
  AND ( "knowledge base*" OR "knowledge graph*" OR ontolog* OR "vector database*" OR "vector store*" OR "personal knowledge base" OR "second brain*" OR "data curat*" OR provenance OR "citation faithfulness" OR grounding OR verifiability OR "fact verification" OR "human-AI collaboration" )
)
AND ( LIMIT-TO ( SUBJAREA , "COMP" ) ) AND ( LIMIT-TO ( LANGUAGE , "English" ) OR LIMIT-TO ( LANGUAGE , "Portuguese" ) )
AND PUBYEAR > 2011
```

### Identificadores com `scopus-lacunas`

```text
(
  DOI ( "10.1002/jrsm.1715" ) OR
  DOI ( "10.1007/978-3-031-47240-4_22" ) OR
  DOI ( "10.1007/978-3-031-73503-5_22" ) OR
  DOI ( "10.1007/978-3-031-77847-6_18" ) OR
  DOI ( "10.1007/978-3-031-94575-5_18" ) OR
  DOI ( "10.1007/978-3-032-25156-5_4" ) OR
  DOI ( "10.1007/978-3-032-25159-6_12" ) OR
  DOI ( "10.1007/s00146-023-01777-z" ) OR
  DOI ( "10.1007/s11023-022-09611-z" ) OR
  DOI ( "10.1007/s11192-009-0146-3" ) OR
  DOI ( "10.1007/s11948-019-00165-5" ) OR
  DOI ( "10.1007/s40037-022-00725-9" ) OR
  DOI ( "10.1007/s43681-022-00143-x" ) OR
  DOI ( "10.1016/j.clsr.2022.105681" ) OR
  DOI ( "10.1016/j.inffus.2019.12.012" ) OR
  DOI ( "10.1016/j.inffus.2023.101896" ) OR
  DOI ( "10.1016/j.infsof.2023.107176" ) OR
  DOI ( "10.1038/s41586-024-07566-y" ) OR
  DOI ( "10.1038/s41586-025-10072-4" ) OR
  DOI ( "10.1038/s41598-023-41032-5" ) OR
  DOI ( "10.1038/s42256-019-0088-2" ) OR
  DOI ( "10.1038/s42256-019-0114-4" ) OR
  DOI ( "10.1038/s42256-020-00287-7" ) OR
  DOI ( "10.1038/sdata.2016.18" ) OR
  DOI ( "10.1080/1364557032000119616" ) OR
  DOI ( "10.1093/bioinformatics/btae104" ) OR
  DOI ( "10.1109/icdew67478.2025.00008" ) OR
  DOI ( "10.1109/rew.2019.00050" ) OR
  DOI ( "10.1109/rew66121.2025.00079" ) OR
  DOI ( "10.1109/tkde.2024.3352100" ) OR
  DOI ( "10.1109/tse.2022.3174092" ) OR
  DOI ( "10.1145/1571941.1572114" ) OR
  DOI ( "10.1145/3351095.3372873" ) OR
  DOI ( "10.1145/3447772" ) OR
  DOI ( "10.1145/3458723" ) OR
  DOI ( "10.1145/3522664.3528607" ) OR
  DOI ( "10.1145/3571730" ) OR
  DOI ( "10.1145/3626234" ) OR
  DOI ( "10.1145/3644815.3644945" ) OR
  DOI ( "10.1145/3644815.3644947" ) OR
  DOI ( "10.1145/3661167.3661214" ) OR
  DOI ( "10.1145/3661304.3661901" ) OR
  DOI ( "10.1145/3701716.3715240" ) OR
  DOI ( "10.1145/3701716.3715490" ) OR
  DOI ( "10.1145/3711118" ) OR
  DOI ( "10.1145/3744916.3764546" ) OR
  DOI ( "10.1145/3790096" ) OR
  DOI ( "10.1145/3837074" ) OR
  DOI ( "10.1186/s12874-018-0611-x" ) OR
  DOI ( "10.1186/s13643-016-0384-4" ) OR
  DOI ( "10.1186/s13643-020-01542-z" ) OR
  DOI ( "10.1186/s13643-021-01626-4" ) OR
  DOI ( "10.1186/s13750-025-00374-5" ) OR
  DOI ( "10.14778/2994509.2994518" ) OR
  DOI ( "10.14778/3229863.3229867" ) OR
  DOI ( "10.14778/3565838.3565853" ) OR
  DOI ( "10.14778/3574245.3574258" ) OR
  DOI ( "10.14778/3685800.3685838" ) OR
  DOI ( "10.17605/osf.io/fwaud" ) OR
  DOI ( "10.18653/v1/2023.emnlp-main.398" ) OR
  DOI ( "10.18653/v1/2024.eacl-demo.16" ) OR
  DOI ( "10.18653/v1/2024.emnlp-main.54" ) OR
  DOI ( "10.18653/v1/2024.naacl-long.20" ) OR
  DOI ( "10.18653/v1/2025.emnlp-main.1674" ) OR
  DOI ( "10.18653/v1/2025.emnlp-main.710" ) OR
  DOI ( "10.18653/v1/2025.naacl-long.228" ) OR
  DOI ( "10.18653/v1/d19-1410" ) OR
  DOI ( "10.21105/joss.00205" ) OR
  DOI ( "10.21203/rs.3.rs-10775714/v1" ) OR
  DOI ( "10.2218/ijdc.v3i1.48" ) OR
  DOI ( "10.24251/hicss.2026.289" ) OR
  DOI ( "10.29327/1884517.29-18" ) OR
  DOI ( "10.3389/fdata.2022.850611" ) OR
  DOI ( "10.3389/frobt.2018.00015" ) OR
  DOI ( "10.52202/075280-1835" ) OR
  DOI ( "10.52202/075280-2020" ) OR
  DOI ( "10.52202/079017-1902" ) OR
  DOI ( "10.52202/085713-1010" ) OR
  DOI ( "10.5281/zenodo.4048303" ) OR
  DOI ( "10.5753/eniac.2026.31596" ) OR
  DOI ( "10.5753/sbsi.2025.246613" ) OR
  DOI ( "10.6028/nist.ai.100-1" ) OR
  DOI ( "10.7326/m18-0850" )
)
AND TITLE-ABS-KEY (
  ( ( "entity resolution" OR "entity matching" OR "entity linking" OR "record linkage" OR "duplicate detection" OR "schema matching" OR "schema alignment" OR "ontology alignment" OR "semantic data integration" OR "ontology-based data access" OR "OBDA" OR "semantic ETL" OR "data harmonization" OR "data fusion" )
  AND ( "knowledge graph*" OR "knowledge base*" OR ontolog* OR "data curat*" OR "large language model*" OR "LLM*" )
  AND ( governance OR provenance OR "human-in-the-loop" OR "expert-in-the-loop" OR "active learning" OR benchmark OR audit* OR "data quality" ) )
  OR
  ( ( "epistemic risk*" OR "illusions of understanding" OR "scientific monoculture*" OR "automation bias" OR "overreliance" OR "rubber-stamping" OR "anchoring bias" OR "cognitive bias" OR "model collapse" OR "synthetic data" OR "data contamination" OR "epistemic trust" OR "scientific pluralism" OR "boundary object*" OR "deskilling" )
  AND ( "large language model*" OR "generative AI" OR "foundation model*" )
  AND ( "scientific discovery" OR "knowledge discovery" OR "literature review" OR "evidence synthesis" OR "data curat*" OR "decision support" OR "knowledge base*" ) )
)
AND ( LIMIT-TO ( SUBJAREA , "COMP" ) ) AND ( LIMIT-TO ( LANGUAGE , "English" ) OR LIMIT-TO ( LANGUAGE , "Portuguese" ) )
AND PUBYEAR > 2011
```

## Vocabulário fora das fórmulas

Dos 177 termos das categorias, 61 não aparecem em nenhuma fórmula `[V]`. Um termo conta como coberto quando um termo de fórmula aparece inteiro dentro dele.

| Categoria | Termos | Fora | Quais |
|---|--:|--:|---|
| Artefatos e bases | 22 | 6 | `knowledge repository`, `semantic data warehouse`, `linked open data`, `RDF`, `computable knowledge`, `personal knowledge management` |
| Curadoria e qualidade | 33 | 14 | `deduplication`, `schema evolution`, `incremental update`, `confident learning`, `label cleaning`, `machine unlearning`, `PII redaction`, `knowledge drift`, `term typing`, `taxonomy induction`, `drift-aware`, `data wrangling`, `metadata management`, `data hygiene` |
| Integração e entidades | 15 | 1 | `data integration` |
| Arquiteturas híbridas e pessoa no circuito | 35 | 13 | `machine learning`, `natural language processing`, `automated curation`, `symbiotic AI`, `RAG`, `OG-RAG`, `Self-RAG`, `PEFT`, `LoRA`, `AI agent`, `cognitive forcing function`, `fine-tuning`, `tool-augmented` |
| Governança e proveniência | 38 | 16 | `versioning`, `decision record`, `ADR`, `hallucination mitigation`, `attributed QA`, `bitemporal`, `contestability`, `governability`, `guardrail`, `PRISMA-S`, `PRISMA-trAIce`, `RAISE`, `reproducibility`, `trustworthy AI`, `compliance`, `explainability` |
| Descoberta e riscos | 34 | 11 | `scientific workflow`, `decision-making`, `exploratory search`, `question answering`, `abductive reasoning`, `deep research`, `knowledge externalization`, `incommensurability`, `trading zone`, `hallucination`, `algorithmic bias` |

Termos de fórmula que não vêm das categorias: `benchmark`, `epistemic trust`, `knowledge curat*`, `knowledge curation`, `literature review`.

<!-- consultas:fim -->

## Veja também

- [Buscas](README.md)
- [Rotinas de busca](rotinas.md)
- [Registro de buscas](registro-de-buscas.md)
