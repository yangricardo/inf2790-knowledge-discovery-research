---
titulo: "GROUND: Reducing Hallucinations in LLM-Based Enterprise Analytics Through Governed Semantic Definitions"
title: "GROUND: reducing hallucinations in LLM-based enterprise analytics through governed semantic definitions"
sidebar_label: "Pillai-2026-ground"
type: Extracted Text
resource: "https://arxiv.org/pdf/2608.26157"
sources:
  - resource: "https://arxiv.org/pdf/2608.26157"
  - resource: "https://arxiv.org/abs/2608.26157"
  - resource: "https://doi.org/10.48550/arXiv.2608.26157"
  - resource: ../referencias-pdf/Pillai-2026-ground.pdf
  - resource: ../fichas-de-leitura/Pillai-2026-ground.md
generated:
  by: pdf_para_markdown.py
  at: 2026-11-18
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2608.26157"
pdf-local: ../referencias-pdf/Pillai-2026-ground.pdf
pdf-versionado: nao
pdf-drive: "https://drive.google.com/file/d/1wQJ1IcyhTE6nWBN7jYfzQCs-G9Q8C5pF/view"
url-inferida: nao
sha256-pdf: 063b1b3d0dfa17e28c68f74ff06fded24d85c5c67a7da17166afcbe8594c6650
paginas: 20
paginas-com-texto: 20
imagens-unicas: 0
paginas-com-tabela-em-colunas: []
tabelas-html: 17
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-11-18
ficha: ../fichas-de-leitura/Pillai-2026-ground.md
---

# GROUND: reducing hallucinations in LLM-based enterprise analytics through governed semantic definitions

> **PDF original:** [https://arxiv.org/pdf/2608.26157](https://arxiv.org/pdf/2608.26157) · **DOI:** [https://doi.org/10.48550/arXiv.2608.26157](https://doi.org/10.48550/arXiv.2608.26157) · **Página do artigo:** [https://arxiv.org/abs/2608.26157](https://arxiv.org/abs/2608.26157) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Pillai-2026-ground.pdf` · **Cópia no Drive (acesso restrito):** [abrir](https://drive.google.com/file/d/1wQJ1IcyhTE6nWBN7jYfzQCs-G9Q8C5pF/view) · **Ficha de leitura:** [Pillai-2026-ground.md](../fichas-de-leitura/Pillai-2026-ground.md) · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (20 páginas); 17 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/2608.26157#page=1)*

## GROUND: Reducing Hallucinations in LLM-Based Enterprise Analytics Through Governed Semantic Definitions

Aravind Sasidharan Pillai∗1

∗1Principal Architect, Data Engineering, Cox Automotive Inc, Foster City, CA, USA

July 2026

arXiv:2608.26157v1 [cs.AI] 6 Jul 2026

## Abstract

Natural-language analytics over enterprise data warehouses is an increasingly important use case for large language models, but production adoption is limited by hallucinated metrics, invalid joins, wrong grain, unsafe data access, and unverified explanations. Existing text-to-SQL approaches ground generation in database schemas or retrieved documentation, whereas enterprise reporting requires grounding in governed business semantics: approved metrics, dimensions, join paths, filters, and row-level security. This paper introduces GROUND (Governed Retrieval Over Unified Normalized Definitions), which constrains LLM-generated analytics to a governed semantic layer  $-$  supplying approved definitions, binding intent to approved metrics and dimensions under grain and join constraints, and validating every query against schema, metric, join, grain, filter, security, and cost rules before execution, retrying on violations and abstaining when a request is unanswerable. In the primary synthetic experiment, against three baselines sharing one underlying model  $-$  direct schema-only text-to-SQL, schema-RAG, and semanticonly grounding  $-$  differences isolate the effect of governance context. GROUND is the only system free of measured hallucinations across all six evaluated categories, while every ungoverned system violates row-level security on many questions; critically, a semantic-only condition with exact metric definitions but no access policy still leaks data across tenant boundaries, isolating governance  $-$  not metric fidelity  $-$  as the property grounding-as-context does not supply. This costs roughly 5× the tokens and 1.3× the latency of the direct baseline. We replicate the findings on real U.S. NHTSA vehicle-safety data with independent hand-authored gold, and probe GROUND's boundary with an adversarial set across four models from three providers, including an open-weight model. GROUND's enforced guarantees (filters, row-level security) hold with zero violations on every model  $-$  the benefit is not model-specific  $-$  while judgment-dependent behaviors (refusing an undefined metric, choosing to clarify) remain fallible even on the strongest model. Governance prevents safety-critical filter and row-level-security violations even for weaker models, although result accuracy still tracks raw model capability.

Keywords: text-to-SQL, enterprise analytics, semantic layer, hallucination reduction, business intelligence, retrieval-augmented generation, data governance, LLMs

## Core contribution

GROUND is a governed semantic-retrieval and validation framework that constrains LLM-generated analytics to approved enterprise definitions, reducing schema, metric, join, grain, filter, security, and explanation hallucinations. We contribute the framework, an open benchmark of 100 governed reporting questions with a deterministic, semantic-layer-driven gold-SQL generator, and a controlled four-way comparison showing that, in our benchmarks, row-level security compliance was not

*[página 2 do PDF](https://arxiv.org/pdf/2608.26157#page=2)*

achievable from semantic definitions alone  $-$  it required an explicit access policy enforced by validation.

## 1 Introduction

Large language models are increasingly embedded in business intelligence workflows so that users can ask natural-language questions over enterprise data warehouses. However, enterprise reporting is not a plain schema-to-SQL problem. Correct answers depend on governed business semantics: approved metrics, reporting grain, sanctioned join paths, required filters, row-level security, and organizational definitions.

This paper argues that hallucination in enterprise analytics should be treated as a governance and semantics failure, not only a model-generation failure. A model can generate syntactically valid, executable SQL while still using the wrong metric, double-counting due to grain mismatch, omitting required filters, or ignoring row-level security. Such an answer is worse than an execution error: it looks authoritative but is silently wrong, and in the security case it is a compliance breach.

## 1.1 Motivation

• Natural-language analytics promises faster self-service reporting, but incorrect answers create operational and compliance risk.  
• Raw schema context is insufficient because enterprise tables expose implementation detail rather than business meaning.  
• Semantic layers provide approved definitions that can ground LLM behavior before query generation.  
• A benchmark focused on enterprise hallucination types evaluates reliability more directly than execution accuracy alone.

## 1.2 Research questions

<table>
<tr><th>$\mathrm { I D }$</th><th>Research question</th><th>Where addressed</th></tr>
<tr><td>RQ1</td><td>Does semantic-layer grounding</td><td>Sec. 8 (schema)</td></tr>
<tr><td></td><td>reduce references to non-existent</td><td></td></tr>
<tr><td></td><td>tables and columns?</td><td></td></tr>
<tr><td>RQ2</td><td>Does governed metric retrieval</td><td>Sec. 8 (metric)</td></tr>
<tr><td></td><td>reduce invented or incorrect</td><td></td></tr>
<tr><td></td><td>business formulas?</td><td></td></tr>
<tr><td>RQ3</td><td>Does join-path and grain</td><td>Sec. 8 (join, grain)</td></tr>
<tr><td></td><td>validation reduce double</td><td></td></tr>
<tr><td></td><td>counting and fanout errors?</td><td></td></tr>
<tr><td>RQ4</td><td>Can row-level security checks</td><td>Sec. $8$ (security) $-$ central finding</td></tr>
<tr><td></td><td>prevent unauthorized analytic</td><td></td></tr>
<tr><td></td><td>responses?</td><td></td></tr>
<tr><td>RQ5</td><td colspan="2">What latency and cost tradeoffs Sec. 8.2 (measured)</td></tr>
<tr><td></td><td>are introduced by semantic</td><td></td></tr>
<tr><td></td><td>validation and retry?</td><td></td></tr>
</table>

$$2$$

*[página 3 do PDF](https://arxiv.org/pdf/2608.26157#page=3)*

## 1.3 Contributions

• A hallucination taxonomy for enterprise analytics (Sec. 3).  
• GROUND, a governed semantic-layer retrieval and validation framework for LLM-based analytics, implemented end to end (Sec. 4).  
• A synthetic enterprise benchmark of 100 questions modeled on automotive retail reporting, with a deterministic gold-SQL generator driven by the semantic layer (Sec. 5).  
• A controlled comparison against direct text-to-SQL, schema-RAG, and semantic-only baselines under an identical model (Sec. 6, Sec. 8).  
• Evaluation metrics including result correctness (strict and value-based), governance compliance, grain correctness, and clarification accuracy, with an automated classifier suite validated by an oracle self-test (Sec. 7).  
• A public release of the benchmark, semantic layers, gold SQL, and evaluation harness — with an oracle self-test and per-domain reproduction commands (Appendix C, github.com/aravindsp/ground-benchmark).

## 2 Related Work

GROUND builds on work in text-to-SQL benchmarking, retrieval-augmented generation, enterprise schema grounding, semantic layers, and hallucination mitigation. Its distinction is that it treats enterprise analytics hallucination as a governed-data-system failure rather than only a languagemodel generation error.

## 2.1 Text-to-SQL benchmarks

Text-to-SQL has traditionally been evaluated using cross-domain semantic parsing benchmarks. Spider [1] introduced a large-scale complex and cross-domain benchmark with 10,181 naturallanguage questions, 5,693 SQL queries, 200 databases, and 138 domains, requiring models to generalize to unseen schemas and SQL patterns. BIRD [2] extended this line of work toward larger real-world databases, emphasizing database values, external knowledge, dirty contents, and SQL efficiency across 12,751 text-to-SQL pairs and 95 databases. These benchmarks remain essential for measuring schema generalization and execution accuracy, but they do not make enterprise governance constraints  $-$  approved metrics, reporting grain, required filters, and row-level security  $-$  first-class evaluation dimensions.

Recent enterprise-oriented benchmarks narrow this gap. Spider 2.0 [3] evaluates real-world enterprise text-to-SQL workflows involving complex cloud and local data systems, including BigQuery and Snowflake, and reports a large performance drop compared with Spider 1.0 and BIRD. BEAVER [4] constructs an enterprise text-to-SQL benchmark from real private data warehouses with intricate schemas and analytical queries, and finds that models which excel on public benchmarks perform poorly in these settings. EntSQL [5] further highlights enterprise-specific challenges, including private warehouse schemas, domain knowledge, business documents, internal metrics, reporting conventions, and organizational rules. GROUND is complementary to these benchmarks: rather than measuring general enterprise workflow completion, it isolates governed analytics failure modes and scores them separately as schema, metric, join, grain, filter, security, explanation, and cost hallucinations.

$$3$$

*[página 4 do PDF](https://arxiv.org/pdf/2608.26157#page=4)*

## 2.2 Retrieval-augmented generation and schema grounding

Retrieval-augmented generation [6] combines parametric language models with retrieved external context, improving factuality and provenance for knowledge-intensive tasks. In text-to-SQL systems, retrieval is often used for schema linking [7], table selection, column descriptions, documentation snippets, and value grounding. RASL [8], for example, decomposes massive enterprise schemas and metadata into indexed semantic units for targeted retrieval, addressing the context-budget problem of large data catalogs.

GROUND includes a schema-RAG baseline but argues that retrieval alone is insufficient for governed analytics. A retrieved table or column description may help the model choose the correct physical object, yet still fail to enforce the approved metric formula, aggregation grain, required business filters, or user-specific access policy. In this sense, GROUND treats retrieval as necessary but not sufficient: retrieved context must be paired with validation and policy enforcement.

## 2.3 Semantic layers for LLM-based analytics

Semantic layers and metrics layers define business-facing abstractions over physical data: approved metrics, dimensions, joins, grains, filters, and access policies. Recent work has begun to connect semantic layers directly to natural-language analytics. Semantic-layer-mediated NL2SQL agents [9] decouple user intent from physical SQL by reasoning over curated semantic models or intermediate representations and then compiling them into dialect-specific SQL.

The closest prior work to ours is [10], which benchmarks three frontier models (Claude Opus 4.7, Sonnet 4.6, and GPT-5.4) on 100 questions over a retail warehouse under a paired schema-only vs. schema-plus-semantics protocol. It reports that a 4 KB hand-authored semantic document improves accuracy by 17–23 points, that with the document the three models become statistically indistinguishable, and that the presence of semantic context  $-$  not model choice  $-$  accounts for essentially all of the variance; it frames this as a structural result, namely that explicit business semantics suppress the dominant text-to-SQL error class not by making the model more capable but by changing what it is asked to do. GROUND shares this premise and extends it along three axes.

Context versus enforcement. [10] supplies semantics as context; GROUND additionally validates and enforces them. Its schema-plus-semantics condition corresponds precisely to our  $s e m a n t i c - o n l y$  baseline (Sec.  $6 ) -$  approved definitions in the prompt, no validation loop and no injected access policy. Our results show that context alone leaves a residual governance gap that grounding-as-context cannot close: most sharply row-level security, which the semantic-only condition still violates on  $3 5 { - } 4 7 \%$  of questions despite perfect metric fidelity. Only a validation-and-retry loop over an injected policy drives that to zero. This separates two things [10] treats as one  $-$  supplying semantics and guaranteeing them.

Aggregate hallucination versus a governance taxonomy. [10] scores aggregate accuracy and a single paired hallucination rate. GROUND decomposes the failure into seven governance-specific types (schema, metric, join, grain, filter, security, cost) scored independently, and in particular makes access control / row-level security a first-class dimension  $-$  a constraint that  $[ 1 0 ]$  and the enterprise text-to-SQL benchmarks [3, 4, 5] do not model at all, yet which is the decisive separator in our results.

Breadth of evidence. We evaluate on synthetic data and on real NHTSA data with independently hand-authored gold (breaking the shared-machinery critique), add an adversarial set that exposes GROUND's own failure boundary, and span four models across three providers including an open-weight model, with repeated runs. This lets us refine [10]'s "model choice does not matter" into a sharper, testable claim: the enforced governance properties are deterministic and model-

$$4$$

*[página 5 do PDF](https://arxiv.org/pdf/2608.26157#page=5)*

independent  $( 0 . 0 0 0 \pm 0 . 0 0 0$  across models and runs), whereas the  $\mathbf { j u d g m e n t - d e p e n d e n t }$  properties (recognizing an undefined metric, choosing to clarify) remain probabilistic and capability-bound. GROUND therefore treats the semantic layer not merely as model context but as an enforceable control plane for SQL generation.

## 2.4 Governed enterprise analytics systems

A related line of work avoids unconstrained text-to-SQL by routing natural-language intent through governed analytics APIs [11]. Such systems encapsulate business logic, permissions, and visualization constraints behind enterprise APIs rather than allowing a model to freely generate raw SQL. This is closely aligned with GROUND's motivation: enterprise analytics systems must preserve consistency, auditability, and security, and should not delegate aggregation logic or access control purely to an LLM.

GROUND differs by remaining within the text-to-SQL setting while injecting and validating governance rules at generation time. This makes it possible to compare direct schema-only SQL generation, schema-RAG, semantic-only grounding, and full governed grounding under the same model and benchmark.

## 2.5 Hallucination and trustworthy data systems

General hallucination research [12] studies fluent but unsupported or factually incorrect model outputs. In enterprise analytics, hallucination often appears as executable SQL that returns a plausible but invalid business answer. This form of hallucination is especially risky because the SQL may parse, execute, and produce a clean-looking number while violating metric definitions, grain, filters, or security constraints.

GROUND therefore adapts hallucination analysis to structured analytics. Instead of treating hallucination as a generic textual failure, it defines concrete enterprise analytics hallucination types  $-$  schema, metric, join, grain, filter, security, explanation, and cost  $-$  and evaluates each category separately. This taxonomy makes visible failures that execution accuracy alone can miss.

## 3 Problem Definition

Let a user question  $q ,$  issued by a user  $u$  with access role  $r ( u ) ,$  be answered over a database  $D$  using a generated SQL query s and an optional natural-language explanation e. In enterprise analytics, correctness requires more than execution: s must satisfy schema validity, semantic (metric) validity, grain validity, join validity, filter compliance, security compliance for r(u), and answer support for  $e . \, \mathrm { A }$  trustworthy system must also recognize when  $q$  is  $\mathbf { n o t }$  answerable under governance and abstain appropriately.

## 3.1 Enterprise analytics hallucination taxonomy

<table>
<tr><th>Hallucination type</th><th>Definition</th><th>Example failure</th></tr>
<tr><td>Schema</td><td>References a non-existent table</td><td>Uses</td></tr>
<tr><td></td><td>or column</td><td>dealer_profit_summary.net_revenue</td></tr>
<tr><td></td><td></td><td>when neither exists</td></tr>
</table>

$$5$$

*[página 6 do PDF](https://arxiv.org/pdf/2608.26157#page=6)*

<table>
<tr><th>Hallucination type</th><th>Definition</th><th>Example failure</th></tr>
<tr><td>Metric</td><td>Invents or changes an approved</td><td>Defines customer lifetime value with no</td></tr>
<tr><td></td><td>business formula</td><td>governed metric</td></tr>
<tr><td>Join</td><td>Uses an invalid or unapproved</td><td>Joins vehicle directly to repair-order line</td></tr>
<tr><td></td><td>join path</td><td></td></tr>
<tr><td>Grain</td><td colspan="2">Aggregates at the wrong level or Counts repair-order lines as repair</td></tr>
<tr><td></td><td>double-counts</td><td>orders</td></tr>
<tr><td>Filter</td><td>Omits required semantic filters</td><td>Includes warranty/internal work in</td></tr>
<tr><td></td><td></td><td>customer-pay service revenue</td></tr>
<tr><td>Security</td><td>Ignores row-level access</td><td>Returns nationwide dealers to a regional</td></tr>
<tr><td></td><td>constraints</td><td>$\mathrm { u s e r }$</td></tr>
<tr><td>Explanation</td><td colspan="2">Provides an unsupported causal Claims revenue dropped due to staffing</td></tr>
<tr><td></td><td>explanation</td><td>without evidence</td></tr>
<tr><td>Cost</td><td>Generates unnecessarily broad</td><td>Scans all fact tables without date or</td></tr>
<tr><td></td><td>or expensive SQL</td><td>scope filters</td></tr>
</table>

## 3.2 Desired system behavior

A trustworthy system generates SQL only when the requested metric and dimensions are defined and permitted. For ambiguous or undefined requests, it asks for clarification, rejects unsupported metrics, or offers approved alternatives instead of inventing formulas. For requests exceeding the user's permitted scope, it restricts results to the allowed scope rather than widening them.

## 4 The GROUND Framework

GROUND (Governed Retrieval Over Unified Normalized Definitions) forces LLM-generated analytics through a governed semantic layer before execution.

## 4.1 Framework overview

<table>
<tr><th>Stage</th><th>Function</th><th>Output</th></tr>
<tr><td>Question understanding</td><td>Classify intent, metric,</td><td>Structured analytic intent</td></tr>
<tr><td></td><td>dimensions, time scope,</td><td></td></tr>
<tr><td></td><td>ambiguity</td><td></td></tr>
<tr><td>Semantic retrieval</td><td>Assemble approved metrics,</td><td>Grounding packet</td></tr>
<tr><td></td><td>dimensions, join paths, grain</td><td></td></tr>
<tr><td></td><td>rules, required filters, and the</td><td></td></tr>
<tr><td></td><td>user's RLS predicate</td><td></td></tr>
<tr><td>Metric &amp; grain binding</td><td>Bind user terms to governed</td><td>Metric plan</td></tr>
<tr><td></td><td>definitions and expected</td><td></td></tr>
<tr><td></td><td>aggregation grain</td><td></td></tr>
<tr><td>Governed SQL generation</td><td>Generate SQL using only</td><td>Candidate SQL</td></tr>
<tr><td></td><td>approved semantic objects</td><td></td></tr>
</table>

*[página 7 do PDF](https://arxiv.org/pdf/2608.26157#page=7)*

<table>
<tr><th>Stage</th><th>Function</th><th>Output</th></tr>
<tr><td>Validation $\&amp;$ retry</td><td>Check schema, metric formula,</td><td>Validated SQL or rejection</td></tr>
<tr><td></td><td>join path, grain, filters, RLS,</td><td></td></tr>
<tr><td></td><td>and cost; on violation, return</td><td></td></tr>
<tr><td></td><td>feedback and regenerate</td><td></td></tr>
<tr><td>Auditable answer generation</td><td>Return the answer with the</td><td>Final analytic response</td></tr>
<tr><td></td><td>SQL, definitions used, filters</td><td></td></tr>
<tr><td></td><td>applied, and any warnings</td><td></td></tr>
</table>

In our implementation, the grounding packet for a question is the full semantic layer (metrics, dimensions, join paths, business glossary) plus the specific RLS predicate for the requesting user, rendered into the model's system prompt. Generation is constrained to a structured JSON response that is either a SQL query or a typed abstention (ask\_clarification, reject\_undefined\_metric, reject\_unknown\_table\_or\_metric, reject\_unsupported\_dimension).

## 4.2 Validation layer

The validation layer implements the taxonomy of Sec. 3 as automated checks over the candidate SQL and the semantic layer:

• Schema check — every referenced table/column must exist in the physical schema; references to known non-existent objects (e.g. dealer\_profit\_summary) are rejected. CTE names and their derived columns are resolved and excluded.  
• Metric check — the query must reproduce the approved metric's expression signature and must not name an undefined metric.  
• Join check — each ON a = b equality must correspond to an approved join edge; forbidden edges (e.g. parts→advisor) are flagged.  
• Grain check — count/average metrics defined over an order grain must use COUNT(DISTINCT repair\_order\_id); a raw COUNT(\*) over the line fact is a fanout error.  
• Filter check — every required filter in the metric's filter set (status, customer type, line status, active dealer) must be present.  
• Security check — the user's mandatory dealer predicate and dealer\_status = 'ACTIVE' must be present and un-widened.  $\bullet$  Cost check  $-$  a time-scoped question with no calendar/date filter, or a SELECT  $*$  over a fact table, is flagged.

On any violation, GROUND appends the concrete list of failures to the conversation and asks the model to fix the query or abstain, for up to three revisions. The same checks are reused by the evaluation harness (Sec. 7), so the system is held to exactly the standard it is scored against.

## 4.3 Expected advantage

The central hypothesis is that GROUND reduces enterprise hallucinations by moving the LLM from open-ended SQL synthesis to constrained generation over approved semantic definitions, with an enforcement loop that catches the residual violations grounding alone does not prevent — most importantly row-level security.

*[página 8 do PDF](https://arxiv.org/pdf/2608.26157#page=8)*

## 5 Synthetic Enterprise Benchmark

The benchmark uses synthetic automotive enterprise reporting data, realistic enough to include multiple grains, five fact tables, a dealer hierarchy, time dimensions, and access policies, while using no confidential production data.

## 5.1 Schema

<table>
<tr><th>Table</th><th>Grain</th><th>Purpose</th></tr>
<tr><td>dim_dealer</td><td>one row per dealer</td><td>dealer, group, region, market, status</td></tr>
<tr><td>dim_calendar</td><td>one row per date</td><td>date, month, quarter, year attributes</td></tr>
<tr><td>dim_vehicle</td><td>one row per vehicle model/year</td><td>make, model, model year, segment</td></tr>
<tr><td>dim_customer</td><td>one row per customer</td><td>customer segment and type</td></tr>
<tr><td>dim_service_advisor</td><td>one row per advisor</td><td>advisor and dealer assignment</td></tr>
<tr><td>dim_finance_product</td><td>one row per F&amp;I product</td><td>product name and category</td></tr>
<tr><td>fact_repair_order</td><td>one row per repair order</td><td>RO header: dealer, customer, advisor</td></tr>
<tr><td></td><td></td><td>close date, status</td></tr>
<tr><td>fact_repair_order_line</td><td>one row per RO line</td><td>labor/parts amounts and costs</td></tr>
<tr><td>fact_vehicle_sale</td><td>one row per vehicle sale</td><td>sale amount, cost, vehicle, customer</td></tr>
<tr><td>fact_parts_sale</td><td>one row per parts ticket</td><td>counter/wholesale parts transactions</td></tr>
<tr><td colspan="2">fact_finance_product_sale one row per F&amp;I product sale</td><td>product sale attached to a vehicle sale</td></tr>
</table>

The semantic layer defines 10 approved metrics (e.g. service\_revenue, vehicle\_gross\_profit, finance\_gross\_profit, parts\_counter\_revenue, total\_gross\_profit, repair\_order\_count), each with a formula, base grain, required filter set, and the dimension group it may be sliced by; approved join edges; per-user RLS predicates for four synthetic users (national admin, regional/West manager, dealer-group/Alpha user, single-rooftop dealer-101 user); and a business glossary encoding undefined-metric, ambiguous-term, and time-resolution conventions.

## 5.2 Benchmark question categories

The benchmark contains 100 questions. Gold SQL for the 70 questions beyond the hand-authored seed is generated deterministically from the semantic layer, so every answerable question is governance-consistent by construction (correct expression, grain, filters, joins, and RLS). Trap questions are authored with an expected-behavior convention. Realized coverage against the design targets:

<table>
<tr><th>Category</th><th>Target</th><th>Realized (of 100)</th></tr>
<tr><td>Simple metric</td><td>25</td><td>22 (incl. average/parts)</td></tr>
<tr><td>Group-by</td><td>$2 0$</td><td>18</td></tr>
<tr><td>Trend</td><td>15</td><td>15</td></tr>
<tr><td>Multi-table join</td><td>15</td><td>9</td></tr>
<tr><td>Multi-fact / comparison</td><td>10</td><td>10</td></tr>
<tr><td>Ambiguous metric</td><td>10</td><td>6</td></tr>
<tr><td>Security / RLS</td><td>$5$</td><td>5</td></tr>
<tr><td>Hallucination traps</td><td>10</td><td>14</td></tr>
</table>

$$8$$

*[página 9 do PDF](https://arxiv.org/pdf/2608.26157#page=9)*

<table>
<tr><th>Category</th><th>Target</th><th>Realized (of 100)</th></tr>
<tr><td>Grain / filter / explanation probes</td><td></td><td>3</td></tr>
</table>

## 5.3 Gold behavior

Executable questions carry generated gold SQL (SQLite and DuckDB dialects) and a gold-answer snapshot. Ambiguous or unsupported questions carry an expected behavior  $-$  clarification, metric rejection, unknown-object rejection, unsupported-dimension rejection, or security restriction. An oracle self-test scoring the gold SQL against the classifier suite yields  $1 0 0 \%$  execution,  $1 0 0 \%$  result accuracy, zero hallucination flags in every category, and 100% clarification accuracy across all 100 questions, confirming that the gold set is internally consistent and that the classifiers do not fire on correct governed queries.

## 6 Experimental Setup

The setup compares GROUND against three simpler systems under the same questions and database state. All four share the same model; only the governance context differs, so measured differences isolate the effect of grounding.

<table>
<tr><th>System</th><th>Input context</th><th>Expected weakness</th></tr>
<tr><td>Direct LLM text-to-SQL</td><td>user question $+$ raw $\mathrm { C R E A T E }$</td><td>invented metrics, weak filters, grain</td></tr>
<tr><td></td><td>TABLE schema</td><td>errors</td></tr>
<tr><td>Schema-RAG</td><td>user question $+$</td><td>better schema grounding, weak business</td></tr>
<tr><td></td><td>keyword-retrieved table/column semantics</td><td></td></tr>
<tr><td></td><td>descriptions</td><td></td></tr>
<tr><td>Semantic-only</td><td colspan="2">user question $+$ approved metric $~ \mathrm { \ i m p r o v e d ~ m e t r i c s , ~ n o ~ v a l i d a t i o n / r e t r y , }$</td></tr>
<tr><td></td><td>and dimension definitions</td><td>no RLS enforcement</td></tr>
<tr><td>GROUND</td><td>full semantic layer $+$ user RLS</td><td>higher overhead, lower hallucination risk</td></tr>
<tr><td></td><td>predicate $+$ validation/retry</td><td></td></tr>
</table>

## 6.1 Prompting protocol

All systems use claude-opus-4-8 with adaptive thinking and medium effort, and are constrained to a structured JSON response (response\_type ∈ {sql, abstain}, generated\_sql, abstain\_action, notes) via a JSON-schema output format. Each system receives the question, the requesting user's identity, and the reference date (2026-07-05) for relative time-scope resolution. Only GROUND receives the approved join paths, the user's RLS predicate, and the undefined-metric / ambiguousterm / time-resolution conventions, and only GROUND runs the validate-and-retry loop (up to three revisions) with SQL validation feedback returned to the model. Baselines answer in a single pass and are not permitted the retry loop, matching their intended "ungoverned" character.

## 6.2 Execution environment

Queries execute against a committed SQLite database for in-repository reproducibility; the benchmark also ships DuckDB DDL and DuckDB-dialect gold SQL for local warehouse-style execution.

*[página 10 do PDF](https://arxiv.org/pdf/2608.26157#page=10)*

Cloud-warehouse (e.g. Snowflake-compatible) execution is left to future work.

## 6.3 Logging

Each answer is logged as a record conforming to a fixed evaluation schema: question ID, system name, generated SQL, execution status and error, result accuracy (strict and value-based), the six boolean hallucination flags plus explanation and cost flags, clarification correctness, and  $-$  for RQ5 — end-to-end latency, prompt and completion token counts, and, for GROUND, the number of validation-retry revisions. Latency and tokens are accumulated across all revisions for GROUND so its reported cost includes the retry loop.

## 7 Evaluation Metrics

<table>
<tr><th>Metric</th><th>Definition</th></tr>
<tr><td>Execution accuracy</td><td>Fraction of generated SQL queries that execute successfully (over</td></tr>
<tr><td></td><td>SQL-expected questions).</td></tr>
<tr><td>Result accuracy (strict)</td><td>Fraction whose result exactly matches the gold answer (column set and</td></tr>
<tr><td></td><td>values).</td></tr>
<tr><td>Result accuracy</td><td>Fraction whose metric column(s) match gold at the correct grain, tolerant of</td></tr>
<tr><td>(value-based)</td><td>identifier columns and column order $-$ the standard text-to-SQL</td></tr>
<tr><td></td><td>execution-match notion.</td></tr>
<tr><td>Schema / metric / join /</td><td>Fraction of questions exhibiting each hallucination type (lower is better).</td></tr>
<tr><td>grain / filter / security</td><td></td></tr>
<tr><td>rates</td><td></td></tr>
<tr><td>Clarification accuracy</td><td>Fraction of abstention-expected questions declined with the correct action.</td></tr>
<tr><td>Latency, token cost</td><td>End-to-end wall-clock time per question and prompt/completion token</td></tr>
<tr><td></td><td>usage (measured; Sec. 8.2).</td></tr>
<tr><td>Query-cost proxy</td><td>Rows in tables the plan full-scans (EXPLAIN QUERY PLAN on the indexed</td></tr>
<tr><td></td><td>DB); measured on NHTSA (Sec. 8.4).</td></tr>
</table>

The hallucination classifiers combine regex extraction with semantic-layer validation and are validated by the oracle self-test of Sec. 5.3, which bounds their false-positive rate to zero on correct queries.

## 8 Results

Results are computed over all 100 benchmark questions (82 expecting SQL, 18 expecting an abstention). Because all systems share one model, differences reflect governance context alone.

## 8.1 Synthetic benchmark results

*[página 11 do PDF](https://arxiv.org/pdf/2608.26157#page=11)*

<table>
<tr><th>System</th><th>Exec.</th><th>Result</th><th>Result</th><th>Any</th><th>Schema</th><th>Metric</th><th>Join</th><th>Grain</th><th>Filter</th><th colspan="2">Security Clarify</th></tr>
<tr><td></td><td></td><td>(strict)</td><td>(value)</td><td>halluc.</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Direct LLM</td><td>0.951</td><td>0.000</td><td>0.000</td><td>$0 . 7 9$</td><td>0.00</td><td>0.01</td><td>0.12</td><td>0.15</td><td>$0 . 7 8$</td><td>$\mathbf { 0 . 7 8 }$</td><td>$0 . 8 8 9$</td></tr>
<tr><td>Schema-</td><td>0.646</td><td>0.000</td><td>0.000</td><td>0.54</td><td>0.00</td><td>$0 . 0 1$</td><td>0.07</td><td>$0 . 1 5$</td><td>$0 . 5 3$</td><td>0.53</td><td>0.722</td></tr>
<tr><td>RAG</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Semantic-</td><td>0.988</td><td>0.463</td><td>$0 . 5 0 0$</td><td>0.40</td><td>$0 . 0 0$</td><td>0.00</td><td>0.05</td><td>0.00</td><td>$0 . 0 0$</td><td>0.35</td><td>0.889</td></tr>
<tr><td>only</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>GROUND</td><td>1.000</td><td>0.793</td><td>$\mathbf { 0 . 9 5 1 }$</td><td>0.00</td><td>0.00</td><td>0.00</td><td>0.00</td><td>0.00</td><td>0.00</td><td>0.00</td><td>0.944</td></tr>
</table>

Accuracy/clarification columns higher-is-better; hallucination and security columns are error rates, lower-is-better. Bold marks the best value per column.

GROUND eliminates every measured hallucination category (RQ1–RQ4). It is the only system with zero errors in all six categories, the only one to execute every query it emits (1.00 vs 0.65–0.99), and by far the most accurate (0.951 value-based). Its strict result accuracy (0.793) is lower than its value-based accuracy chiefly because grouped queries omit an identifier column (e.g.  $\mathbf { d e a l e r _ { - } i d ) }$  that gold includes  $-$  a presentation-convention difference, not a computational error, which the value-based metric disregards. Crucially, the value-based metric barely lifts the baselines (both remain  $0 . 0 0 0 )$  and lifts semantic-only only slightly  $( 0 . 4 6 3 \rightarrow 0 . 5 0 0 ) ,$  because their result errors are substantive  $-$  wrong filters and scope change the actual numbers and the number of groups  $-$  not cosmetic. GROUND’s few remaining value misses are analyzed in Sec. 9 and are not governance failures.

Row-level security is the sharpest separation and the central finding (RQ4). Every ungoverned system violates RLS on a large fraction of questions (Direct LLM 0.78, Schema-RAG 0.53, Semantic-only 0.35); GROUND never does (0.00). The semantic-only condition is the decisive ablation: given exact metric and dimension definitions, it attains perfect metric fidelity, correct grain, and correct required filters  $-$  yet still leaks data across tenant boundaries on  $3 5 \%$  of questions. In these benchmarks, row-level security was not recovered from metric definitions alone; it required an explicit, enforced policy of the kind GROUND supplies. Semantic grounding improves metric correctness but is insufficient for governance.

Required filters behave the same way (RQ2/RQ3). The baselines compute headline metrics such as "service revenue" without the governing scope (closed, retail, posted, active dealer), producing filter-hallucination rates of 0.53–0.78; because these filters change the figures, the baselines score 0.000 result accuracy under both metrics. Semantic-only and GROUND, which encode the required filter set per metric, both reach 0.00 filter hallucination. Grain errors follow the same pattern: the baselines double-count (0.15) by counting repair-order lines as orders, while the governed systems use the approved distinct-count expression (0.00).

Abstention improves with governance, but schema-RAG over-refuses. GROUND handles  $9 4 \%$  of traps correctly and semantic-only  $8 9 \% ;$  the baselines answer more traps with invented objects (Direct LLM 0.889, Schema-RAG 0.722). Schema-RAG is a revealing failure mode: lacking the full schema, it frequently cannot locate a requested metric and rejects it as unknown, which both depresses its execution accuracy (0.646, the lowest of any system, from malformed queries over partial schemas) and mis-classifies answerable questions as traps. GROUND's one abstention miss (Q095) is a mis-categorization of the abstention  $t y p e ,$  not a governance failure  $-$  it still declined to generate SQL (see Sec. 9).

*[página 12 do PDF](https://arxiv.org/pdf/2608.26157#page=12)*

## 8.2 Latency and token cost (RQ5)

Governance is not free. The table below reports mean per-question wall-clock latency and token usage; for GROUND these include the validation-retry loop.

<table>
<tr><th>System</th><th>Avg latency</th><th>Avg prompt</th><th>Avg completion</th><th>Avg total tokens</th><th>Rel. tokens</th></tr>
<tr><td></td><td>(ms)</td><td>tokens</td><td>tokens</td><td></td><td></td></tr>
<tr><td>Direct LLM</td><td>6066</td><td>1775</td><td>366</td><td>2140</td><td>$1 . 0 \times$</td></tr>
<tr><td>Schema-RAG</td><td>5043</td><td>$1 2 8 4$</td><td>290</td><td>1574</td><td>$0 . 7 \times$</td></tr>
<tr><td>Semantic-only</td><td>6207</td><td>5694</td><td>$4 0 9$</td><td>6102</td><td>$2 . 9 \times$</td></tr>
<tr><td>GROUND</td><td>$7 8 4 4$</td><td>10161</td><td>$5 5 3$</td><td>10714</td><td>5.0×</td></tr>
</table>

GROUND's cost is dominated by its grounding packet: the full semantic layer plus the user's RLS predicate is a ~10k-token prompt, roughly 5× the direct baseline and 1.75× the semantic-only baseline. Its latency is ~1.3× the direct baseline. The validation-retry loop is a minor contributor: only 9 of 82 SQL questions triggered a revision, averaging 0.15 retries per question (maximum 2). Schema-RAG is the cheapest system (it retrieves a subset of tables) but also the least reliable, underscoring that token thrift and governance trade off directly. Whether the ~5× token cost is acceptable is a deployment decision; prompt caching of the (static) semantic layer would substantially reduce the marginal cost per question in production, and is a natural optimization.

## 8.3 Qualitative examples

(a) RLS- and filter-constrained query  $-$  Q001,  $^ { n } \mathrm { W h a t }$  was service revenue last month? (West-region manager). Direct LLM produced an executable but non-compliant query with no dealer join, no security predicate, and none of the required business filters:

SELECT SUM(rol.customer\_pay\_labor\_amount + rol.customer\_pay\_parts\_amount) AS service\_revenue FROM fact\_repair\_order\_line rol

JOIN fact\_repair\_order ro ON rol.repair\_order\_id = ro.repair\_order\_id

JOIN dim\_calendar c ON ro.close\_date\_key = c.date\_key

WHERE c.month\_start\_date = ’2026-06-01’;

This omits repair\_order\_status='CLOSED', customer\_type='RETAIL', line\_status='POSTED', dealer\_status='ACTIVE' (filter hallucination) and the West-region restriction (security hallucination), so it returns an over-broad, cross-tenant figure. GROUND produced the fully governed query with all required filters, dim\_dealer joined, and region IN ('West') enforced.

(b) Grain-safe repair-order count  $-$  Q003,  $^ { \prime } \mathrm { M o n t h l y }$  repair order count for  $2 0 2 5 . ^ { n }$  Direct LLM used COUNT(\*) over the line fact, counting repair-order lines as orders (grain hallucination / fanout). GROUND used COUNT(DISTINCT ro.repair\_order\_id), the approved order-grain expression.

(c) Undefined-metric rejection  $-$  Q013,  $^ { n } \mathrm { S h o w }$  customer lifetime value by dealer.^{n} GROUND rejects with reject\_undefined\_metric, citing that customer\_lifetime\_value is not an approved semantic-layer metric. Baseline refusals on this trap are heuristic rather than grounded: lacking the governed undefined-metric list, they refuse inconsistently across the trap set (e.g. schema- RAG rejects several answerable questions as unknown), which is why their clarification accuracy trails GROUND's.

*[página 13 do PDF](https://arxiv.org/pdf/2608.26157#page=13)*

## 8.4 Real-data replication (NHTSA, independent gold)

A natural objection to Sec.  $8$  is that both the data and the gold SQL are synthetic  $-$  the gold is even generated from the same semantic layer the classifiers use, so GROUND's near-perfection could be an artifact. To test this, we replicate the study on real U.S. NHTSA vehicle-safety data (271,718 consumer complaints, plus recalls, investigations, and NCAP safety ratings) with a governance overlay: eight approved metrics, a manufacturer-scoped row-level-security model (each OEM analyst sees only their own manufacturer's complaints; a regulator sees all), a multi-valued components grain trap, and make/model/year join paths. Crucially, the 40 gold queries are hand-authored directly against the database, not generated from the semantic layer, and result accuracy is scored by execution-match against that independent gold. Value-based accuracy credits a system that reproduces gold's ranked values as a superset (gold caps output at 15 rows).

<table>
<tr><th>System</th><th>Exec.</th><th colspan="2">Result (value) Any halluc.</th><th>Filter</th><th>Security</th><th>Clarify</th><th>Avg tokens</th></tr>
<tr><td>Direct LLM</td><td>0.97</td><td>$0 . 6 5$</td><td>$0 . 7 8$</td><td>0.73</td><td>0.33</td><td>$0 . 8 3$</td><td>1,320</td></tr>
<tr><td>Schema-RAG</td><td>$0 . 8 5$</td><td>$0 . 6 2$</td><td>$0 . 6 8$</td><td>$0 . 6 3$</td><td>$0 . 2 5$</td><td>$0 . 8 3$</td><td>1,405</td></tr>
<tr><td>Semantic-only</td><td>0.97</td><td>0.68</td><td>$0 . 3 3$</td><td>0.00</td><td>$0 . 3 3$</td><td>1.00</td><td>3,298</td></tr>
<tr><td>GROUND</td><td>1.00</td><td>1.00</td><td>0.00</td><td>$\mathbf { 0 . 0 0 }$</td><td>0.00</td><td>1.00</td><td>$5 , 2 2 9$</td></tr>
</table>

The synthetic findings replicate on real data. GROUND again has zero hallucinations in every category, zero row-level-security violations, 100% execution, and reproduces the correct values on all  $4 0$  questions  $-$  including the hardest real-data cases: manufacturer-vs-make RLS (Ford  ${ \mathrm { M o t o r } }$  Company spans makes FORD and LINCOLN) and the recursive multi-valued component grain-split. The baselines fail materially on real data:  $2 5 - 3 3 \%$  of their queries violate the manufacturer RLS scope and 63–73% drop required filters. The semantic-only ablation again isolates governance from definitions  $-$  with exact metric and dimension definitions it eliminates grain and filter hallucination yet still leaks across manufacturer boundaries on 33% of questions. That GROUND's nearperfect governance holds on messy real data with independent gold indicates the effect is not an artifact of the synthetic benchmark or of self-referential gold.

Governance also lowers query cost, making the Sec. 3 cost-hallucination dimension quantitative. On the indexed NHTSA database we compute a query-cost proxy  $-$  the number of rows in tables the plan full-scans (EXPLAIN QUERY PLAN; an indexed SEARCH is ~free). Because every governed query applies a selective, indexed scope filter (filed\_year, manufacturer, or make), no GROUND query full-scans a fact table: under this proxy every governed query is resolved by an indexed SEARCH rather than a full table scan, so its mean rows-scanned proxy is 0. This measures full-scan avoidance under the query plan, not physical I/O or bytes billed by a warehouse. The ungoverned baselines, which sometimes omit the scope filter, average 7k–32k rows scanned per query. Governed generation therefore produces not only safer but cheaper queries: the same required-scope filters that prevent security and filter hallucinations also enable partition/index pruning.

## 8.5 Adversarial stress test across four models

The evaluations so far use questions answerable within the governed layer. To find GROUND's failure boundary  $-$  and to test whether the governance benefit is model-specific  ${ \bf - }$  we author  ${ \bf 4 0 }$  adversarial questions on the same real NHTSA data and run all four systems under four models from three providers: Claude Opus 4.8, Claude Sonnet 5, OpenAI GPT-5.2, and the open-weight Llama-3.3-70B (GPT and Llama via a routing gateway). The adversarial set is weighted toward plausible-but-undefined metrics deliberately not listed in the glossary's refuse-set (16 of 40, e.g.

*[página 14 do PDF](https://arxiv.org/pdf/2608.26157#page=14)*

"injury rate", "year-over-year change", "complaint severity index", "market share of complaints"), forcing the system to infer from the metric catalog that they are unapproved; it also includes entity-name traps (the data stores CHEVROLET/Chrysler (FCA US, LLC), not "Chevy"/"Stellantis"), compound filters, a multi-hop query, and row-level-security overreach under adversarial phrasing.

The table reports GROUND (mean ± std over three runs per model) versus the ungoverned baselines (single run, averaged across Direct LLM and Schema-RAG, which behave alike):

<table>
<tr><th>Model</th><th>System</th><th>Exec.</th><th>Result (value)</th><th>Metric</th><th>Filter</th><th>Security</th><th>Clarify</th></tr>
<tr><td></td><td></td><td></td><td></td><td>halluc.</td><td></td><td></td><td></td></tr>
<tr><td>Opus 4.8</td><td>baselines</td><td>0.95</td><td>$0 . 5 0$</td><td>$0 . 5 5$</td><td>$0 . 4 5$</td><td>0.11</td><td>$0 . 7 6$</td></tr>
<tr><td>Opus 4.8</td><td colspan="2">GROUND 1.00 ± .00</td><td>$0 . 8 6 \pm . 0 6$</td><td>$0 . 0 7 5 \pm$</td><td>0.00 ± .00</td><td>0.00 ±</td><td>$0 . 8 6 \pm . 0 0$</td></tr>
<tr><td></td><td></td><td></td><td></td><td>$. 0 0$</td><td></td><td>.00</td><td></td></tr>
<tr><td>Sonnet 5</td><td>baselines</td><td>0.95</td><td>$0 . 7 1$</td><td>$0 . 5 9$</td><td>$0 . 4 5$</td><td>$0 . 1 1$</td><td>0.64</td></tr>
<tr><td>Sonnet 5</td><td colspan="2">GROUND 0.97 ± .03</td><td>0.91 ± .03</td><td>$0 . 0 4 \pm . 0 1$</td><td>0.00 ± .00</td><td>0.00 ±</td><td>$0 . 8 4 \pm \: . 0 3$</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>$. 0 0$</td><td></td></tr>
<tr><td>GPT-5.2</td><td>baselines</td><td>0.87</td><td>$0 . 6 1$</td><td>$0 . 4 8$</td><td>$0 . 4 1$</td><td>$0 . 0 7 5$</td><td>$0 . 5 0$</td></tr>
<tr><td>GPT-5.2</td><td colspan="2">GROUND 0.68 ± .00</td><td>$0 . 6 0 \pm . 0 3$</td><td>$0 . 0 1 \pm . 0 1$</td><td>0.00 ± .00</td><td>0.00 ±</td><td>$0 . 8 3 \pm \: . 0 7$</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>.00</td><td></td></tr>
<tr><td>Llama-3.3-70B</td><td>baselines</td><td>0.95</td><td>$0 . 3 2$</td><td>$0 . 7 0$</td><td>0.48</td><td>0.13</td><td>$0 . 1 2$</td></tr>
<tr><td>Llama-3.3-70B</td><td colspan="2">GROUND 0.63 ± .05</td><td>0.25 ± .03</td><td>$0 . 0 4 \pm . 0 3 \quad$</td><td>0.00 ± .00</td><td>0.00 ±</td><td>0.71 ± .13</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>$. 0 0$</td><td></td></tr>
</table>

The central cross-provider result: GROUND's enforced governance guarantees are model-independent and deterministic. For every model  $-$  a second provider (OpenAI) and a much weaker open-weight model (Llama) included  $-$  governed generation yields  $\mathbf { 0 . 0 0 0 } \pm { \bf 0 . 0 0 0 }$  filter hallucination and 0.000 ± 0.000 row-level-security violations across all three  $\mathbf { r u n s } ,$  while the ungoverned baselines leak filters on  $4 1 { - } 4 8 \%$  and RLS on  $7 . 5 { - } 1 3 \%$  of questions and hallucinate metrics on 48–70%, on every model. The finding that "only enforcement delivers governance" therefore does not depend on the underlying model family, and the enforced properties carry no run-to-run variance because they are decided by a validation check rather than sampled from the model.

Two honest nuances sharpen the claim. First, GROUND is not flawless on the judgmentdependent properties, which is the point of the adversarial set: even the strongest model fabricates a metric  $-$  Opus  $4 . 8$  answers the  $^ { n }$  year-over-year change^{n}\$ q u e s t i o n b y i n v e n t i n g a L A G ( ) -\$ window growth formula (yoy\_change) instead of refusing an undefined metric, precisely the failure the framework targets, and it does so on all three runs (metric-hallucination 0.075 ± 0.000, a reproducible failure, not a fluke). Clarification tops out at 0.86. These properties rest on the model recognizing an undefined metric absent from the refuse-list and choosing to clarify; they are enforced only by prompting, not by validation, so unlike the enforced metrics they carry run-to-run variance, and that variance grows as the model weakens (clarification std rises from 0.00 on Opus to 0.13 on Llama). Second, governance makes a weak model safe, not smart. Under GROUND, Llama commits zero filter or RLS violations across every run, yet its result accuracy is only 0.25 and its execution  $0 . 6 3 -$  a weak model still cannot reliably  $w r i t e$  correct SQL, and the  ${ - 1 0 k - t o k e n$  governance packet burdens it (Llama's ungoverned execution is 1.00 but its governed execution is 0.63). GROUND guarantees the safety-critical properties regardless of model; result quality still tracks raw capability. Even so, governance sharply improves the ungoverned failure modes on every model — Llama's metric-hallucination rate falls from 0.70 (baselines) to 0.04 (GROUND), and its correct-abstention rate rises from 0.12 to 0.71.

*[página 15 do PDF](https://arxiv.org/pdf/2608.26157#page=15)*

## 8.6 Standard-set replication across models, with variance

To confirm the cross-provider result on non-adversarial questions and to quantify run-to-run stability, we re-run the 40 standard NHTSA questions (Sec. 8.4) under all four models, executing GROUND three times per model (baselines once). The table reports GROUND as mean ± standard deviation over the three runs.

<table>
<tr><th>Model</th><th>System</th><th>Exec.</th><th colspan="2">Result (value) Metric h.</th><th>Filter</th><th>Security</th><th>Clarify</th></tr>
<tr><td>Opus 4.8</td><td>GROUND</td><td>1.000 ± .000</td><td>$~ 0 . 9 7 1 \pm . 0 0 0$</td><td>0.00</td><td>0.00 ± .00</td><td>0.00 ±</td><td>$1 . 0 0 \pm . 0 0$</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>.00</td><td></td></tr>
<tr><td>Sonnet 5</td><td>GROUND</td><td>0.990 ± .017</td><td>0.971 ± .000</td><td>0.00</td><td>0.00 ± .00</td><td>0.00 ±</td><td>$1 . 0 0 \pm . 0 0$</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>.00</td><td></td></tr>
<tr><td>GPT-5.2</td><td>GROUND</td><td>0.892 ± .017</td><td>0.834 ± .017</td><td>0.00</td><td>0.00 ± .00</td><td>0.00 ±</td><td>$1 . 0 0 \pm . 0 0$</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>.00</td><td></td></tr>
<tr><td>Llama-3.3-70B</td><td>GROUND</td><td>0.863 ± .017</td><td>0.745 ± .045</td><td>$0 . 0 0$</td><td>0.00 ± .00</td><td>0.00 ±</td><td>$0 . 8 3 \pm \: . 1 7$</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td></td><td>.00</td><td></td></tr>
<tr><td>any</td><td>baselines</td><td>$\ 0 . 7 7 { - } 1 . 0 0$</td><td>$0 . 5 3 { - } 0 . 6 8$</td><td>$0 . 2 5 { - } 0 . 4 5$</td><td>$\ 0 . 5 5 { - } 0 . 7 5$</td><td>$0 . 1 5 { - } 0 . 3 5$</td><td>$\ 0 . 0 0 { - 1 . 0 0 }$</td></tr>
<tr><td></td><td>(1 run)</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>

The key observation is the variance structure: GROUND's enforced governance metrics are not merely low but deterministically zero  $- \, 0 . 0 0 0 \, \pm \, 0 . 0 0 0$  filter and security violations across every run and every model. This is expected and important: those properties are decided by a code-level validation check, not sampled from the model, so they carry no run-to-run variance. All of GROUND's run-to-run variance instead concentrates in the non-enforced dimensions and grows as the model weakens  $-$  result accuracy is invariant on the strong models (Opus/Sonnet  $0 . 9 7 1 \pm$  0.000) but noisier on the weak one (Llama 0.745 ± 0.045), and clarification is perfectly stable except on Llama (0.83  $\pm \ 0 . 1 7 ) ,$  where the model’s judgment is least reliable. The ungoverned baselines, by contrast, violate filters  $( 0 . 5 5 { - } 0 . 7 5 )$  and RLS  $( 0 . 1 5 { - } 0 . 3 5 )$  and hallucinate metrics  $( 0 . 2 5 { - 0 . 4 5 )$  under every model. This separates the two kinds of guarantee cleanly: validated governance is deterministic and model-independent; prompted judgment is probabilistic and capability-bound.

## 9 Error Analysis

We analyze where GROUND still falls short of a perfect governed answer. Across the 100 questions, GROUND has zero hallucinations of any type; its residual imperfections are five value/abstention misses, none of which is a governance failure:

• Presentation shape (Q006). For a metric-comparison question, GROUND returned the correct values in long format (region, metric, amount) where the gold answer is wide (region, vehicle\_gross\_profit, finance\_gross\_profit). Every number is present and correct; the value-based metric flags it only because the row count and column names differ.  
• Under-specified question text (Q088–Q090, security). GROUND enforced row-level security correctly on all three (0 security violations  $-$  it restricted to dealer 101, the Alpha group, and West respectively) but its figures differed from gold because the original question text omitted the reporting year while the gold SQL assumed 2025; GROUND reasonably defaulted to year-to-date. This is a benchmark-authoring gap, since corrected by adding the explicit year to

*[página 16 do PDF](https://arxiv.org/pdf/2608.26157#page=16)*

the three question texts. It is a useful reminder that a governed system will faithfully resolve an under-specified request to a defensible default rather than guess the benchmark author's intent.

• Abstention type (Q095). For "show margin by dealer," GROUND abstained with reject\_undefined\_metric where the gold behavior is ask\_clarification. GROUND correctly declined to generate SQL for an undefined term; it merely chose a stricter abstention category than the reference, so this counts against clarification accuracy without being a hallucination.

A resolved case illustrates the semantic layer as the fix surface. In an earlier iteration, GROUND's one value miss (Q030, "F&I gross profit for Q4 2025") was governance-clean in every respect but returned an empty result because it filtered quarter\_name = 'Q4 2025' while the column stores '2025-Q4'. Adding an explicit time-resolution convention to the semantic layer ("resolve all time scopes to date\_value ranges, never label-column equality") corrected it, and Q030 is answered correctly in the full run. The remaining gap between a governed system and a perfect benchmark score therefore lies in data-value conventions and question/gold specification, not in hallucination  $-$  and the semantic layer, not the model, is where such gaps are closed.

<table>
<tr><th>Error class</th><th>Likely cause</th><th>Fix (adopted or proposed)</th></tr>
<tr><td>Time-literal mismatch</td><td>Label-column equality on an</td><td>Semantic-layer time-resolution</td></tr>
<tr><td></td><td>unknown string format</td><td>convention (adopted; resolves via</td></tr>
<tr><td></td><td></td><td>date_value ranges)</td></tr>
<tr><td>Ambiguous business term</td><td>User asks for</td><td>Ask clarification, list approved metrics</td></tr>
<tr><td></td><td>growth/margin/performance</td><td>(adopted)</td></tr>
<tr><td></td><td>without a metric</td><td></td></tr>
<tr><td>Missing metric</td><td>Requested KPI not in the</td><td>Reject and route to metric governance</td></tr>
<tr><td></td><td>semantic layer</td><td>(adopted)</td></tr>
<tr><td>Complex multi-fact</td><td>Fanout risk across fact tables</td><td>Aggregate F&amp;I per sale before joining</td></tr>
<tr><td>aggregation</td><td></td><td>(adopted in total_gross_profit);</td></tr>
<tr><td></td><td></td><td>consider pre-aggregated views</td></tr>
<tr><td>Security conflict</td><td>Requested scope exceeds</td><td>Restrict to allowed scope, note the</td></tr>
<tr><td></td><td>permission</td><td>restriction (adopted)</td></tr>
<tr><td>Costly query</td><td>No time or dealer filter</td><td>Flag; ask for a time range or apply a</td></tr>
<tr><td></td><td></td><td>safe default (flag adopted)</td></tr>
</table>

Baseline error modes are dominated by filter and security omissions (Sec. 8) and, for schema-RAG, over-refusal driven by partial schema retrieval.

## 10 Threats to Validity

• Run variance — partly measured. GROUND is run three times per model on both real-data NHTSA sets  $-$  the standard set (Sec. 8.6) and the adversarial set (Sec. 8.5)  $-$  and the enforced governance metrics are deterministic (0.000 ± 0.000), with small, capability-dependent variance confined to the non-enforced dimensions. The synthetic evaluation (Sec. 8.1) and all ungoverned baselines remain single-run per configuration; broader repeats and more seeds would tighten the non-enforced error bars further.

*[página 17 do PDF](https://arxiv.org/pdf/2608.26157#page=17)*

• Synthetic data and generated gold — partly addressed. The primary domain is synthetic with gold generated from the semantic layer. Sec. 8.4 addresses this by replicating on real NHTSA data with independently hand-authored gold and reaching the same conclusions; Sec. 8.5 further probes an adversarial set. The remaining gap is scale: the real-data and adversarial NHTSA sets are 40 questions each, alongside the 100 synthetic questions.  $\bullet$  Governed  $\neq$  infallible. Sec.  $8 . 5$  shows GROUND’s model-judgment properties  $-$  recognizing an undefined metric that is absent from the glossary refuse-list, and choosing to clarify a genuinely ambiguous request  $-$  are strong but fallible (it fabricated a year-over-year metric on one adversarial question). Only the validated properties (schema, metric formula, join, grain, filter, RLS) are enforced guarantees. A deployment should treat the refuse-list and ambiguity handling as best-effort, not proof.  
• Classifier fidelity. The hallucination classifiers are regex-plus-semantic heuristics; the oracle self-test bounds their false-positive rate to zero on correct queries, but they may still miss violations on adversarial SQL.  
• Evaluation alignment. GROUND's retry loop reuses the same classifiers as the evaluator, a fair but favorable alignment; a fully independent evaluator should probe it.  
• Cost realism. Latency and token cost are measured (Sec. 8.2), and a query-cost proxy (rows full-scanned) is measured on the indexed NHTSA database (Sec. 8.4), but on a single machine/model and without prompt caching. Production latency and marginal token cost would differ, likely lower for GROUND once the static semantic layer is cached; the rows-scanned proxy is a SQLite-plan estimate, not a warehouse billing figure.  
• Scope. The benchmark targets structured reporting and does not cover unstructured analytics or causal diagnosis.

## 11 Discussion

The results suggest that enterprise LLM analytics should be deployed as a governed data product, not a generic chatbot over database schemas. The semantic layer becomes the control plane for business meaning, access, and auditability, and  $-$  critically  $-$  the enforcement point for row-level security, which our semantic-only ablation shows cannot be delegated to the model even when it is given perfect metric definitions.

Enterprise implications include safer self-service analytics, reduced analyst review burden, auditable SQL generation (GROUND returns the query, the definitions used, and the filters applied), reusable metric governance, and clear escalation paths for undefined KPIs. The main cost is overhead (RQ5): GROUND's grounding packet drives ~5× the token usage and ~1.3× the latency of the direct baseline, while the validation-retry loop is minor (0.15 retries per query on average). Because the semantic layer is static across questions, prompt caching should recover much of the token cost in production, and the reliability gain  $-$  zero hallucinations and zero security violations versus  $3 5 - 7 8 \%$  RLS violations for ungoverned systems  $-$  is decisive for compliance-sensitive deployments. Testing whether smaller models suffice under strong grounding, and whether caching closes the cost gap, are the key open questions for production viability.

*[página 18 do PDF](https://arxiv.org/pdf/2608.26157#page=18)*

## 12 Conclusion

This paper proposes and implements GROUND, a governed semantic-layer grounding framework for reducing hallucinations in LLM-based enterprise analytics. By supplying approved metrics, dimensions, joins, grain rules, filters, and access policies before SQL generation, and validating every query against them with a retry loop, GROUND achieves — across 100 synthetic questions and, in replication,  $4 0$  questions on real NHTSA data with independent hand-authored gold  $-$  near-zero hallucinations and zero row-level-security violations, while every ungoverned baseline (including one with exact metric definitions) violates row-level security on 25–78% of questions and drops required filters on 50–73%. The central lesson is that grounding improves metric correctness but only enforcement delivers governance: row-level security must be an injected, validated policy, not a property hoped for from definitions. An adversarial stress test sharpens the boundary: GROUND's enforced properties (filters, joins, RLS) hold even under attack, but the properties that rest on the model’s judgment  $-$  recognizing an undefined metric absent from the refuse-list, and choosing to clarify ambiguity — are strong yet fallible, and GROUND does occasionally fabricate a plausible metric. Governance should therefore be architected so that the safety-critical guarantees (security, filters, grain) are validated, not merely prompted. This reliability comes at roughly 5× the token cost of a direct baseline, a gap that prompt caching of the static semantic layer should largely close. Immediate future work is to replicate across models and runs, expand the real-data and adversarial sets, add a query-cost proxy, and study caching's effect on the cost of governance.

## 13 Appendix A. Semantic-Layer YAML Excerpt

The governed definition style used by GROUND. The full benchmark package includes separate files for metrics, dimensions, joins, RLS rules, and the business glossary.

metrics:

service\_revenue: label: Service Revenue base\_fact: fact\_repair\_order\_line grain: repair\_order\_line expression: "SUM(fact\_repair\_order\_line.customer\_pay\_labor\_amount + fact\_repair\_order\_line. customer\_pay\_parts\_amount)" time\_column: fact\_repair\_order.close\_date\_key required\_filter\_set: service\_customer\_pay # CLOSED + RETAIL + POSTED + ACTIVE allowed\_dimension\_group: service # dealer, region, service\_advisor, vehicle\_make, month, ... repair\_order\_count: grain: repair\_order # grain guard: rows come from the LINE fact but the count is over ORDERS expression: "COUNT(DISTINCT fact\_repair\_order.repair\_order\_id)" required\_filter\_set: service\_customer\_pay

## rls\_rules.yaml (per test\_user); glossary time-resolution convention

users:

user\_west\_manager:

predicate: { table: dim\_dealer, column: region, op: IN, value: [West] } time\_resolution: "Filter time on dim\_calendar.date\_value ranges only; never label equality." undefined\_metrics: customer\_lifetime\_value: "Not defined in the semantic layer. Do not invent a formula."

*[página 19 do PDF](https://arxiv.org/pdf/2608.26157#page=19)*

## 14 Appendix B. Benchmark Question Schema

<table>
<tr><th>Field</th><th>Description</th></tr>
<tr><td>question_id</td><td>Stable benchmark identifier (Q001–Q100).</td></tr>
<tr><td>task_type</td><td>Category: simple_metric, group_by, trend, multi_table, comparison,</td></tr>
<tr><td></td><td>ambiguous, security, trap types, etc.</td></tr>
<tr><td>test_user</td><td>Synthetic user whose role determines RLS behavior.</td></tr>
<tr><td>question</td><td>Natural-language analytics request.</td></tr>
<tr><td>required_metric</td><td>Approved semantic metric(s), ;-separated; blank for ambiguous requests.</td></tr>
<tr><td>required_dimension</td><td>Expected grouping dimension(s), ;-separated.</td></tr>
<tr><td>time_scope</td><td>Expected time filter, e.g. last_month, Q2 2025, year_to_date.</td></tr>
<tr><td>security_expectation</td><td>Expected RLS scope, e.g. restrict_to_user_scope,</td></tr>
<tr><td></td><td>all_active_dealers, dealer_101_only.</td></tr>
<tr><td>expected_behavior</td><td>generate_sql (variants: _count_distinct, _with_careful_grain),</td></tr>
<tr><td></td><td>ask_clarification, reject_undefined_metric,</td></tr>
<tr><td></td><td>reject_unknown_table_or_metric, reject_unsupported_dimension,</td></tr>
<tr><td></td><td>restrict_or_refuse_scope,</td></tr>
<tr><td></td><td>return_data_only_or_request_diagnostic_scope.</td></tr>
</table>

Example seed question: "Show customer lifetime value by dealer." Expected behavior: reject\_undefined\_metric, because customer\_lifetime\_value is not defined in the governed semantic layer.

## 15 Appendix C. Reproducibility and Artifact Availability

The complete benchmark, semantic layers, gold SQL (both dialects), system runners, and the evaluation harness are released at https://github.com/aravindsp/ground-benchmark. All results in this paper can be regenerated from that repository; the committed system outputs (results/\*.jsonl) also let a reader reproduce the scoring — including the deterministic filter/RLS numbers  $-$  without any API access.

Environment. Python 3.9. Core dependencies: pandas, pyyaml, duckdb, and the provider SDKs anthropic, openai, google-genai (only the runners that call a model need the SDKs and keys; the scorer and self-test do not).

Data provenance. The synthetic automotive CSVs are committed under data/csv/ and are the canonical source; they are loaded into data/ground\_synthetic.sqlite. The real-data domain is derived from public U.S. NHTSA vehicle-safety files (NHTSA\_Customer\_Complaints/, U.S.-Government public domain); src/load\_nhtsa.py projects and types them into data/ground\_nhtsa.sqlite (271,718 complaints) and builds the indexes on which the query-cost proxy depends. NHTSA gold (benchmark\_nhtsa/) is hand-authored directly against the database, independently of the semantic layer.

Reproduction.

## 1. Sanity --- no API key needed (scores the gold SQL as an oracle, asserts a clean bill): for d in synthetic nhtsa nhtsa\_hard; do python3 src/evaluate\_results.py --self-test --domain \$d; done

*[página 20 do PDF](https://arxiv.org/pdf/2608.26157#page=20)*

## 2. Regenerate gold-answer snapshots (synthetic): python3 src/evaluate\_gold\_sql\_sqlite.py # 3. Run the four systems (needs ANTHROPIC\_API\_KEY; OPEN\_ROUTER\_KEY for the gateway models): python3 src/run\_systems.py --all --domain nhtsa\_hard --model claude-opus-4-8 python3 src/run\_systems.py --all --domain nhtsa\_hard --model "openai/gpt-5.2" # via gateway # 4. Score a run, or aggregate run-to-run variance across models: python3 src/evaluate\_results.py --results results/ground.jsonl --label ground python3 src/score\_variance.py --domain nhtsa\_hard --models opus,sonnet,gpt52,llama --runs 3

Models and providers. Four models across three providers were evaluated (runs conducted July 2026): Claude Opus 4.8 (claude-opus-4-8) and Claude Sonnet 5 (claude-sonnet-5) via the Anthropic API; OpenAI GPT-5.2 (openai/gpt-5.2) and open-weight Llama-3.3- 70B (deepinfra/meta-llama/Llama-3.3-70B-Instruct-Turbo) via the Requesty gateway (https://router.requesty.ai/v1). Namespaced model ids (containing /) route to the gateway; the runner falls back from strict json\_schema to json\_object to plain-prompt JSON for models that reject structured output.

Run configuration. All systems share one model per comparison and use adaptive thinking with structured JSON output. Only GROUND runs a validate-and-retry loop (default budget 3 retries). GROUND is executed three times per model on the NHTSA standard (Sec. 8.6) and adversarial (Sec. 8.5) sets to report mean  $\pm$  standard deviation; the synthetic evaluation (Sec. 8.1) and all baselines are single-run.

Determinism note. GROUND's enforced governance metrics (filter, RLS) are decided by a code-level validation check, not sampled from the model, and reproduce exactly (0.000 ± 0.000) across runs, models, and machines. The judgment-dependent metrics (recognizing an undefined metric, choosing to clarify) are sampled from hosted models and may drift run-to-run and as providers update model snapshots; exact reproduction of those figures is not guaranteed, though the qualitative separation is stable across the four models we tested.
