---
titulo: "Byte-Exact Deduplication in Retrieval-Augmented Generation: A Three-Regime Empirical Analysis Across Public Benchmarks"
title: "Byte-Exact Deduplication in Retrieval-Augmented Generation: A Three-Regime Empirical Analysis Across Public Benchmarks"
sidebar_label: "Schelpe-2026-deduplicacao-rag"
type: Extracted Text
resource: "https://arxiv.org/pdf/2605.09611"
sources:
  - resource: "https://arxiv.org/pdf/2605.09611"
  - resource: "https://arxiv.org/abs/2605.09611"
  - resource: ../referencias-pdf/Schelpe-2026-deduplicacao-rag.pdf
generated:
  by: pdf_para_markdown.py
  at: 2026-12-08
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2605.09611"
pdf-local: ../referencias-pdf/Schelpe-2026-deduplicacao-rag.pdf
pdf-versionado: nao
url-inferida: nao
sha256-pdf: ae04e3b14149e2e5723f37c7667cfa0a8bd7a59050c35282c0f75b86cee2d617
paginas: 26
paginas-com-texto: 26
imagens-unicas: 2
paginas-com-tabela-em-colunas: []
tabelas-html: 19
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-12-08
---

# Byte-Exact Deduplication in Retrieval-Augmented Generation: A Three-Regime Empirical Analysis Across Public Benchmarks

> **PDF original:** [https://arxiv.org/pdf/2605.09611](https://arxiv.org/pdf/2605.09611) · **Página do artigo:** [https://arxiv.org/abs/2605.09611](https://arxiv.org/abs/2605.09611) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Schelpe-2026-deduplicacao-rag.pdf` · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (26 páginas); 2 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 19 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/2605.09611#page=1)*

$$M e r l i n \ P a p e r \ P o r t f o l i o$$

## Byte-Exact Deduplication in Retrieval-Augmented Generation: A Three- Regime Empirical Analysis Across Public Benchmarks

Sietse Schelpe Corbenic AI, Inc. sietse@corbenic.ai

Preprint, 9 May 2026.

## Abstract

Production retrieval-augmented generation pipelines assemble context by concatenating chunks returned from a vector store. This work measures byte-exact chunk-level deduplication across three distinct operating regimes. First, clean academic retrieval (BeIR benchmark, 22.2M passages across six sources) exhibits minimal redundancy:  $0 . 1 6 \%$  corpus-level reduction,  $0 . 0 7 \%$  per-query reduction  $( \mathrm { n } { = } 3 2 7$  BM25 queries on combined 1M-passage subsample), with zero byte-exact overlaps detected and mathematical equivalence verified across all passages (merlin binary output equals Python set() result). Second, constructed enterprise patterns (Wikipedia article revisions, arXiv versions, Stack Exchange Q&A, 1,526 passages) yield 24.03% byte reduction, bridging clean academic and conversational extremes. Third, multi-turn conversational AI (5,000 real WildChat dialogues with HumanEval- Snowball task) shows highest redundancy at 80.34% byte reduction. Public-literature support anchors these findings: Lee et al. (2022) established byte-exact pretraining-corpus dedup at 6.7-21.67% across three corpora; Carlini et al. (2022) characterized log-linear memorization scaling with duplication; Penedo et al. (NeurIPS 2024, FineWeb) deployed MinHash-LSH dedup at scale. The findings are implementation-independent: chunk-level redundancy is a property of input data, not of the specific filtering tool. A complementary cross-vendor quality panel validates quality preservation at two RAG-retrieval operational points: clean (rag-mini-wikipedia,  $\, = 1 . 1 4 8 , \, 1 4 . 1 3 \%$  byte reduction,  $\mathrm { n = 4 0 0 }$  per vendor) and high-redundancy (constructed corpus at  ${ } = 3 . 5 1 3 , \ 7 1 . 9 8 \%$  byte reduction,  $\mathrm { n = 2 0 0 }$  per vendor), with human-in-the-loop noise removal applied to all panel-majority MATERIAL pairs under a five-category verdict scheme. After noise removal, all four production vendors clear the strict  $&lt; 5 \%$  Wilson  $9 5 \%$  upper-bound MAT threshold in both panel-tested regimes (post-audit UCLs  $1 . 4 0 \% - 3 . 2 5 \%$  clean and  $1 . 9 0 \%$  high-redundancy; Tables  $6$  and 6b). The conversational regime (Snowball, 80.34% byte reduction on 5,000 WildChat dialogues) is structurally distinct: it measures the asymptotic O(N²)→O(N) communication-overhead reduction of stateful proxy caching, where unique turn content reaching the model is byte-identical between raw cumulative-history sending and proxy-cached deployment. Quality preservation in the conversational regime therefore reduces to the byte-equivalence of unique turn content rather than requiring per-prompt judge validation; the 80.34% measurement is reported as a byte-reduction characterisation, not as a panel-validated quality claim. Code-generation and paraphrasing-aware tasks remain appropriate follow-up work. Reproducibility: results are verifiable on public BeIR, publicly-derived constructed corpus, and real WildChat dialogues at approximately 30 USD OpenRouter cost. The n=400 clean-regime extension is pre-registered via FreeTSA RFC 3161 (2026-05-05); the initial n=200 baseline (2026-04-25) is reported transparently as exploratory and predates the pre-registration anchor.

arXiv:2605.09611v1 [cs.CL] 10 May 2026

## 1. Introduction

The contemporary deployment of large language models in production rests on retrieval-augmented generation as a primary pattern for grounding model output in proprietary or current information.

*[página 2 do PDF](https://arxiv.org/pdf/2605.09611#page=2)*

$$M e r l i n \ P a p e r \ P o r t f o l i o$$

Across enterprise deployments, retrieval-augmented inference dominates production cost: at typical retrieval depths (top-k of 10 to 50 chunks) the prompt tokens consumed by retrieved context exceed the user-question tokens by one to two orders of magnitude. Per-call compute is concentrated in the prefill phase, where the model computes the key-value cache for the entire prompt, and prefill compute scales close to linearly with prompt length on most production serving stacks. Reducing prompt length in a retrieval-augmented pipeline therefore reduces both per-call cost and per-call latency, with the proportional reduction approximately matching the input-token reduction.

This paper documents that production retrieval-augmented pipelines consistently produce prompts with substantial byte-exact redundancy at the chunk level, and that this redundancy can be removed deterministically before prompt assembly without measurable degradation of output quality. The redundancy is structural rather than incidental, but its origin is not the sliding-window chunking strategy used to split source documents into vector-store entries. Sliding-window chunking produces chunks that share substring content across chunk edges (the so-called overlap region) but the chunks themselves are not byte-identical and would not be removed by chunk-granularity set construction. The redundancy that we measure originates instead from retrieval mechanics. Production retrievers select the same vector-store entry through multiple paths: hybrid pipelines union the result sets of independently-ranked subsystems (sparse, dense, reranker), source corpora contain passages that are byte-identical across distinct documents (encyclopedic mirroring, syndicated content, citation boilerplate, web-scraped duplicates), and vector-store indices ingested from multi-source pipelines frequently contain duplicate entries indexed under distinct identifiers. When a top-k retriever returns 15 chunks for a given query, those 15 chunks are frequently 5 unique passages, each returned approximately three times under different surface routings.

This chunk-level redundancy is passed intact by standard similarity-based retrievers, which rank on relevance rather than uniqueness, and processed redundantly during the language model’s prefill phase. Standard retrieval-augmented frameworks (LangChain, LlamaIndex, and similar) do not natively filter retrieved sets prior to context assembly; the boundary between retriever output and prompt assembly is not a default measurement point in the standard production stack. The empirical question of how much byte-exact redundancy actually arrives at the prompt-assembly step has, to our knowledge, not been routinely measured at production-API scale.

We conducted a 400-question benchmark across four production language-model APIs, supplemented by a 12-run code-completion benchmark spanning three vendor stacks. The benchmark compares three conditions per question: a baseline raw prompt that includes all 15 retrieved passages; a deduplicated prompt with byte-exact duplicates removed; and an empty-context control containing only the user question, included as a measurement floor for per-question latency independent of context size. The deduplication step is a deterministic byte-exact filter applied at chunk granularity. Because byte-exact deduplication at chunk granularity is mathematically equivalent to set construction over the multiset of retrieved chunks, the resulting deduplicated prompt is independent of which specific implementation performs the filtering. We use the Merlin engine [Schelpe 2026, companion paper, arXiv ID pending] for our own runs, but the empirical findings reported in Section 4 are a property of the chunk-level redundancy in the input data and are independent of the specific tool used to perform the filtering. The same deduplicated context can be reconstructed by any reader on any retrieval setup of their choosing using any standard byte-exact filtering implementation; Python’s built-in set() over the chunk-string multiset is sufficient. Byte-exact deduplication is lossless at the algorithmic level; any reviewer can verify the empirical findings of this paper using that reference implementation at the low-microsecond algorithmic latencies documented in Section 3.7.

*[página 3 do PDF](https://arxiv.org/pdf/2605.09611#page=3)*

$$M e r l i n \ P a p e r \ P o r t f o l i o$$

1. Byte-exact redundancy spans three regimes with two distinct mechanisms. Across the three production-realistic regimes evaluated in §4, byte-exact aggregate reduction ranges from 0.16 percent on the BeIR clean-academic corpus (six sources, 22.2 million passages) to 24.03 percent on a constructed enterprise corpus (Wikipedia revisions, arXiv versions, Stack Exchange Q&A, 1,526 passages) at the chunk granularity (RAG retrieval mechanics), and reaches 80.34 percent on the WildChat snowball pattern (5,000 multi-turn conversations under cumulativehistory sending) at the turn granularity (stateful proxy caching mechanics). The two regimes are distinct: chunk-level redundancy at retrieval output is a property of vector-store mechanics, while turn-level redundancy in cumulative chat history is the asymptotic O(N^{2}){\to}\mathrm{O(N)}\$ c o m m u n i c a t i o n\$ overhead of naive cumulative sending versus stateful proxy caching.  
2. Quality preservation under deduplication holds at both panel-tested operational points on the RAG retrieval mechanism. Across  $8 0 0$  (question  $\times$  vendor) pairs spanning the clean regime (rag-mini-wikipedia at multiplicity  ${ } ^ { - } = 1 . 1 4 8 , \ 1 4 . 1 3 \%$  byte reduction, n  $=$   $4 0 0$  per vendor, Fleiss-kappa  $= 0 . 7 7 5 )$  and the high-redundancy regime (constructed corpus at multiplicity  ${ } \, = \, 3 . 5 1 3 , \, 7 1 . 9 8 \%$  byte reduction,  $\mathrm { ~ n ~ } = \, 2 0 0 \, \mathrm { p e r }$  vendor, Fleiss-kappa  $= \, 0 . 7 2 8 8 ) ,$  every judge-majority MATERIAL pair was reviewed under a five-category human-in-the-loop noise-removal protocol (Section 4.5a). After noise removal, all four production vendors (Gemini 2.5 Flash, Claude Sonnet 4.6, Llama 3.3 70B via Groq, GPT-5.1) clear the strict Wilson 95% upper-bound MAT threshold of 5% in both regimes (Table 6: clean UCLs 1.40%-3.25%; Table 6b: high-redundancy UCLs  $1 . 9 0 \% - 4 . 3 4 \% ) .$  HumanEval pipeline-integration at  $\mathrm { n } = 1 6 4$  problems per cell shows pass-at-1 differences within run-to-run variance across three vendor stacks (Table 7). The lossless safety claim under the panel protocol is therefore not an artefact of the near-zeroredundancy regime: it holds when the engine removes ~72% of prompt bytes from the retrievedchunk multiset. The conversational regime’s 80.34% reduction (proxy caching mechanism) is not panel-tested per-prompt and is treated separately as a byte-reduction characterisation rather than a panel-validated quality claim (see §4.3 for the structural argument).  
3. Cost and latency consequences track the reduction ratio. Per-call cost and time-tofirst-token track the byte-exact reduction approximately linearly on serving stacks whose pricing or scheduling is prefill-dominated, and decouple from the reduction ratio on stacks where auto-caching, queue overhead, or fixed scheduler costs dominate. Per-vendor cost and TTFT measurements are deferred to follow-up work; the present paper reports the underlying reduction ratios that drive those downstream effects.

Output-quality preservation is assessed by a 5-judge calibrated quality panel of independent languagemodel judges drawn from five vendor organisations (Google Gemini 2.5 Flash, Anthropic Claude Sonnet 4.6 via OpenRouter, Meta Llama 3.3 70B via Groq, OpenAI GPT-5.1 via OpenRouter, and Moonshot Kimi K2 via OpenRouter). The panel uses a prompt that explicitly defines the equivalent, minor-differences, and materially different categories with four worked anchor examples. Every panelmajority MATERIAL pair across both regimes is reviewed under a five-category human-in-the-loop noise-removal protocol (Section 4.5a). After noise removal, the human-judged material-difference rate is bounded above by Wilson  $9 5 \%$  UCLs of  $1 . 4 0 \% - 3 . 2 5 \%$  on the clean regime  $( \mathrm { n } { = } 4 0 0$  per vendor) and  $1 . 9 0 \% - 4 . 3 4 \%$  on the high-redundancy regime (n=200 per vendor); all four production vendors clear the strict  $&lt; 5 \%$  threshold in both regimes. Fleiss-kappa inter-rater agreement on the pre-audit panel data is 0.775 in the clean regime and 0.7288 in the high-redundancy regime, both in the substantial band (0.61-0.80) per Landis and Koch (1977). Per-judge fidelity to panel majority ranges from 95.2% to  $9 8 . 5 \%$  across the four vendors.

*[página 4 do PDF](https://arxiv.org/pdf/2605.09611#page=4)*

$$M e r l i n \ P a p e r \ P o r t f o l i o$$

the measurement of its effect on contemporary retrieval-augmented production pipelines at multivendor scale, validated under a calibrated multi-judge quality protocol. The mathematical equivalence between byte-exact deduplication at chunk level and set construction over the chunk-string multiset (Section 3.1) implies that the empirical findings are a property of the input data rather than of any specific filtering implementation. On standard commodity hardware, the computational overhead of byte-exact filtering over typical retrieved-context payloads (under 100 KB per query) is consistently sub-millisecond. The corresponding reduction in language-model prefill latency is on the order of tens to hundreds of milliseconds in the cleanest serving conditions and at least an order of magnitude larger in the worst case. The sub-millisecond computational overhead of the filter is therefore negligible relative to the resulting latency and cost reductions reported in this paper.

The remainder of the paper is organised as follows. Section 2 reviews related work in retrievalaugmented inference, prompt compression, and context reuse, positioning byte-exact deduplication prior to the prompt relative to learning-based alternatives. Section 3 defines the formal byte-exact equivalence relation, describes the benchmark protocol, the multi-vendor judging panel, and establishes the implementation-independence of the empirical findings. Section 4 reports the empirical results across token reduction, cost, latency, and output quality. Section 5 discusses implications for production retrieval-augmented inference economics, the structural origin of the redundancy, and limitations. Section 6 concludes.

## 2. Related Work

## 2.1 Retrieval-Augmented Generation and Context Assembly

Retrieval-augmented generation (RAG) was introduced by Lewis et al. (2020) and has since become the dominant pattern for grounding large language model output in external knowledge [1]. The standard RAG pipeline embeds a user query, retrieves the top-k most similar chunks from a vector store, concatenates the chunks into a prompt, and submits the prompt to a generator model. The internal sub-tasks (chunking, embedding, indexing, retrieval, reranking, prompt assembly) are typically wrapped in framework abstractions such as LangChain, LlamaIndex, Haystack, or vendor-managed services such as Vertex AI Search, Anthropic’s tool ecosystem, and OpenAI’s Assistants API. These abstractions present the retrieve-and-concatenate sequence as an opaque pipeline, which removes the operational opportunity to inspect what arrives at prompt assembly.

## 2.2 Prompt Compression and Context Reduction via Learned Models

A substantial body of work attempts to reduce prompt length using learned models. LLMLingua (Jiang et al., 2023) uses a small causal language model to score per-token informativeness and prune low-information tokens, reporting compression ratios up to 20x on benchmark queries [2]. LLMLingua- 2 (Pan et al., 2024) reformulates compression as a token classification task using a bidirectional encoder, achieving 3 to 6 times speedup over the original [3]. LongLLMLingua extends the approach to longcontext scenarios [4]. Independent measurement by Qian et al. (2026), in a systematic 30,000-query benchmark, reports that LLMLingua delivers up to 18 percent end-to-end speedup when prompt length, compression ratio, and hardware are well matched, but that the compression overhead can dominate the pipeline outside narrow operating windows [5]. REFRAG (Lin et al., 2025) takes a different approach, replacing tokens with pre-computed compressed chunk embeddings and reporting a 30.85 times TTFT acceleration with 16x context-length extension at preserved perplexity [6]. RAGBoost (Jiang et al., 2025) detects overlapping retrieved items across concurrent and multi-turn sessions,

*[página 5 do PDF](https://arxiv.org/pdf/2605.09611#page=5)*

$$M e r l i n \ P a p e r \ P o r t f o l i o$$

applying context indexing and deduplication to reduce redundant prefilling, reporting 1.5 to 3 times prefill speedups [7]. Liu et al. (2026) document failure modes of soft-compression methods in retrievalaugmented generation [8].

These approaches share three properties that distinguish them from the present work. First, they are learned: model-based compression introduces inference overhead at the compression step itself. Second, they are lossy: the compressed representation cannot be inverted to the original token stream, so audit trails cannot reconstruct the input that produced a given output. Third, they operate above the byte-level: a learned compressor cannot exploit structural byte-identity that is present in retrieval output before the prompt is assembled.

## 2.3 Positioning Relative to Inference-Side Context Optimization Methods

Positioning table (orientation only; main empirical results in §4 Tables 1 to 7):

<table>
<tr><th>Method</th><th>Lossless</th><th>Inference Overhead</th><th>Deterministic</th><th>Audit-Grade</th></tr>
<tr><td>Byte-exact deduplication (this work)</td><td>Yes</td><td>${ &lt; } 3 0 ~ \mathrm { ~ s ~ i n - p r o c e s s ~ }$</td><td>Yes</td><td>Yes</td></tr>
<tr><td>LLMLingua (Jiang 2023)</td><td>No</td><td>10-100 ms</td><td>Yes</td><td>No</td></tr>
<tr><td>LLMLingua-2 (Pan 2024)</td><td>No</td><td>10-100 ms</td><td>Yes</td><td>No</td></tr>
<tr><td>LongLLMLingua (Jiang 2024)</td><td>No</td><td>10-100 ms</td><td>Yes</td><td>No</td></tr>
<tr><td>REFRAG (Lin 2025)</td><td>No (lossy embed)</td><td>additional encoder</td><td>Yes</td><td>No</td></tr>
<tr><td>RAGBoost (Jiang 2025)</td><td>Yes (per-call)</td><td>retrieval-side cache</td><td>Yes</td><td>Partial</td></tr>
<tr><td>Vendor prompt caching</td><td>Yes</td><td>vendor-managed</td><td>Yes</td><td>Vendor-only</td></tr>
<tr><td>MinHash-LSH approximate dedup</td><td>No (approximate)</td><td>varies by config</td><td>Stable</td><td>No</td></tr>
</table>

The positioning table above places byte-exact pre-prompt deduplication relative to other inference-side context optimization methods on four properties operationally relevant to production deployment.

## 2.4 Deduplication of Pretraining and Retrieval Corpora

Lee et al. (2022) demonstrated that exact-substring deduplication of pretraining corpora reduces verbatim memorization by approximately ten times and reduces train-test overlap that contaminates standard evaluation suites by more than four percent [9]. Carlini et al. (2022) established that memorization scales log-linearly with the number of times an example is duplicated [10]. Nasr, Carlini et al. (2023) extended this to production-scale extraction attacks [11]. Shilov, Meeus, and de Montjoye (2024), in the Mosaic Memory work, showed that fuzzy duplicates contribute to memorisation at up to 0.8 of the rate of exact duplicates [12]. Broder (1997) introduced MinHash and the shinglingbased near-duplicate detection paradigm at web scale [13]; the more general locality-sensitive-hashing framework that subsumes MinHash for the Jaccard distance is conventionally attributed to Indyk and Motwani (1998). Khan et al. (2024), in LSHBloom, replaced the MinHash-LSH index with Bloom filters to achieve a 12 times speedup at PetaScale with negligible recall loss [14]. Abbas et al. (2023), in SemDeDup, introduced semantic deduplication via embedding similarity [15]. Tirumala et al. (2023), in D4, combined deduplication with diversification, demonstrating 20 percent training efficiency gains [16].

These works address deduplication of the pretraining corpus rather than deduplication of retrieved context at inference time. The two problems are related but distinct. Pretraining-corpus deduplication operates offline on multi-terabyte data, with throughput as the dominant constraint. Retrieved-context deduplication operates online on small (sub-100KB) per-query payloads, with latency as the dominant

*[página 6 do PDF](https://arxiv.org/pdf/2605.09611#page=6)*

$$M e r l i n \ P a p e r \ P o r t f o l i o$$

constraint. The present paper addresses the second problem, which has not previously been measured at multi-vendor scale.

## 2.5 Vector-Store Duplication and Hybrid Retrieval

Vector-store providers acknowledge duplicate-entry problems in production indices. Pinecone documentation explicitly recommends a NoDuplicatesDataLoader pattern when training retriever models, noting that duplicate passages in the same training batch confuse the Multiple Negatives Ranking loss mechanism [17]. Milvus introduced native MinHash-LSH indexing in 2025 to address customer requirements for deduplication of multi-billion-document corpora [18]. Third-party data-optimization tooling reports that approximately 80 percent of accuracy issues in production RAG originate from data-quality problems including duplication, with claimed dataset-size reductions of up to 40x and accuracy improvements up to 78x when redundancy is resolved at the ingestion layer [19].

Hybrid retrieval architectures combining lexical (BM25) and dense (DPR) ranking systems have become standard in production RAG, motivated by the complementarity of exact-keyword matching and semantic similarity. Empirical measurement of result-set overlap, however, reveals less complementarity than the architectural intuition suggests. Studies using the Ratio of Complementarity (RoC) metric report that BM25 plus Dense Passage Retriever combinations yield 32.4 percent overlap in the top-10 results on Natural Questions [20]. Embedding-level orthogonality constraints can reduce overlap to 27.7 percent at the cost of additional training complexity. The implication is that hybrid retrieval pipelines, deployed naively, frequently return the same document identifier through both subsystems, introducing duplicate chunks before any post-processing step.

## 3. Methodology

## 3.1 Formal Definition of Byte-Exact Chunk-Level Deduplication

Let  $\mathrm { C } = \{ \mathrm { c } \_ 1 , \mathrm { ~ c \_ 2 } ,$  ...,  $\mathrm { c \_ n } \}$  be a finite multiset of retrieved chunks returned by a top-k retriever for a given user query, where each chunk c\_i is a finite sequence of bytes drawn from {0,1}^(8\*L\_i) of length L\_i. The byte-exact equivalence relation at chunk granularity is

c\_i equiv\_B c\_j iff L\_i = L\_j and for all k in {1,…,L\_i}: c\_i[k] = c\_j[k].

The deduplicated chunk set is the canonical representative set in the quotient C / equiv\_B. We define the redundancy multiplicity ff at the chunk level as

$$\rho ( C ) = | C | / | C / \equiv _ { B } \mid ,$ with $\rho \in [ 1 , \infty ) .$$

A multiplicity of one indicates a unique-by-construction context (no exploitable duplicates). The corresponding reduction fraction is 1 - 1/ff. We use this multiplicity convention consistently throughout the paper.

This is the strictest available definition of redundancy at the chunk granularity. It admits no parameter tuning, no shingle granularity, no similarity threshold, and no normalisation. The relation is invariant to the choice of hash function under standard cryptographic-collision assumptions; we employ SHA-256 for offline audit-trail generation of the measurement traces reported in this paper, though its cryptographic guarantees incur unnecessary computational overhead for runtime processing of per-query multisets at the cardinality considered here. Production stream-processing pipelines with throughput-sensitivity at this scale typically deploy non-cryptographic hashing algorithms (such

*[página 7 do PDF](https://arxiv.org/pdf/2605.09611#page=7)*

$$M e r l i n \ P a p e r \ P o r t f o l i o$$

as those in the xxHash or MurmurHash families), which provide functionally equivalent collision behaviour for multisets of this cardinality at substantially higher throughput. Byte-exact chunk-level deduplication corresponds to set construction over the multiset of chunk byte-strings: any correct implementation produces output identical to any other correct implementation.

## Math-equivalent reference implementation: unique\_chunks = set(chunk\_strings) # Python stdlib # Equivalent shell pipeline:

sort -u

## Equivalent hardware-optimized engine: merlin\_enterprise.exe --file=input.jsonl --output-dir=out/

Any correct byte-exact filter implementation produces identical output to any other on the same input. Implementation choice affects throughput, latency, and operational properties (companion paper [29], Section 3.4: Deployment-Mode Latency Envelope) but not the deduplicated output itself.

## 3.2 Benchmark Protocol

We constructed two complementary inference-side benchmarks.

Our three-regime measurement strategy characterizes byte-exact deduplication across the full redundancy spectrum: clean academic benchmarks with minimal byte-exact overlap, constructed enterprise corpora with moderate redundancy from versioned content, and multi-turn conversational AI with high redundancy from session accumulation.

A 12-run code-completion benchmark on a single Flask backend synthesis task (web form, SQLite persistence, SMTP delivery, input validation) is included as a robustness check on a non-Q&A task domain. The benchmark spans three vendors with four conditions per vendor: A (raw, 5 paraphrased Flask documentation chunks), B (set-deduplicated, byte-exact), C (MinHash-deduplicated, approximate, Jaccard threshold 0.4), and D (empty). Output quality is scored on a 0-to-10 weighted feature checklist of required application capabilities. Because the benchmark is a single task with twelve API calls, we treat its results as a robustness indicator rather than as a generalisable cross-domain claim about software-engineering tasks broadly. The HumanEval evaluation reported in Section 4.7 covers the cross-task pipeline-integration question on a deterministically scored standard codegeneration benchmark, validating that the byte-exact filter passes paraphrased context through a code-generation pipeline without introducing assembly errors; MBPP, SWE-bench, and longer-form software-engineering evaluation remain appropriate follow-up work.

The vendor APIs evaluated are Google Gemini 2.5 Flash with auto-cache enabled (HOT) and disabled via UUID nonce per request (COLD), Anthropic Claude Sonnet 4.6, and Meta Llama 3.3 70B served via Groq’s accelerated inference stack. All measurements use temperature 0.0, fixed maximum output tokens, and pinned model versions where available. Each vendor benchmark consists of 591 API calls  $( 1 9 7$  questions  $\times \, 3$  conditions in the initial run; extended to  $4 0 0$  questions  $\times \, 3$  conditions in the validation extension); inclusive of the 5-judge calibrated panel (3,940 classifications in the initial run; extended to larger sample in the validation), the long-context evaluation, the HumanEval pipelineintegration evaluation, and the Flask robustness check, the measurement set comprises approximately 8,800 to 12,000 individual API calls depending on extension state. Total measurement cost across all vendors and benchmarks was approximately  $2 5$  to 35 USD, fully reproducible from scripts and raw

*[página 8 do PDF](https://arxiv.org/pdf/2605.09611#page=8)*

$$M e r l i n \ P a p e r \ P o r t f o l i o$$

$$8$$

data archived in the closed benchmark suite for Merlin. Vendor model versions reflect the production releases current at the time of measurement (May 2026); the specific provider model identifiers are pinned in the run-identifier records (Appendix A) and may differ from versions current at any subsequent companion-paper measurement date.

Validation Date and Hardware Specifications: All measurements collected on 2026-05-05. Models referenced are stable production identifiers via OpenRouter as of validation date. Pre-registration timestamp via FreeTSA RFC 3161 anchored prior to measurement (verifiable via openssl ts -verify). Empirical measurements collected on consumer-class hardware: Intel Core Ultra 9 285H (16 cores), 64 GB DDR5, Windows 11 build 26200, AVX2 active, L2 28 MB, L3 24 MB. Reproducible on similar consumer laptops; comparable measurements expected on server-class hardware.

## 3.3 Long-Context Scaling Benchmark

To characterise how the empirical findings scale with retrieval depth, we extended the Q&A benchmark to top-k of 50 on the Groq Llama 3.3 70B serving stack, the cleanest measurement vehicle in the crossvendor set. The extended benchmark uses the same byte-exact chunk-level filter as Section 3.2, with each call’s deduplicated output verified against set-based reconstruction over the chunk-string multiset to confirm that the equivalence of Section 3.1 holds end-to-end at long-context. The benchmark corpus contains 40 unique passages, which saturates retrieval at top-k of 50 (the retriever returns the 40 unique passages and stops, since the corpus has no further candidates); this caps the scaling analysis at top-k of 50 for this corpus. To hold the chunk-level redundancy regime comparable to the natural top-k of 15 baseline (where retrieval mechanics produce a 3-to-1 input-to-unique multiplicity, see Section 3.2), a duplicate-multiplicity factor of three is applied to the saturated retrieval set at top-k of 50 prior to filtering, yielding  $4 0$  unique passages times 3  $=$  120 input passages per query under condition A. Condition B then applies the byte-exact filter to those 120 lines, recovering the 40 unique survivors. The scaling comparison in Section 4.3 thereby isolates context-size effects from redundancy-rate effects.

## 3.4 Multi-Vendor Calibrated Quality Panel

Output-quality preservation is assessed via a calibrated 5-judge panel across multiple vendors protocol. The panel comprises five independent language-model judges drawn from five vendor organisations: Google (Gemini 2.5 Flash), Anthropic (Claude Sonnet 4.6, routed via OpenRouter for cost attribution), Meta (Llama 3.3 70B served via Groq), OpenAI (GPT-5.1, routed via OpenRouter), and Moonshot (Kimi K2, routed via OpenRouter). Each judge classifies each pair of raw-versus-deduplicated answers into one of three categories (Equivalent, Minor Differences, Materially Different) using a calibrated prompt that defines the categories with four worked anchor examples. Each pair receives five independent classifications; the final pair-level classification is the category with majority of judge votes.

Fleiss-kappa over the 5-rater panel in the clean regime (n  $= 4 0 0$  question pairs per vendor, aggregated across vendors)  $= 0 . 7 7 5$  (n  $= 1 4 0 7$  complete 5-rater pairs), which falls in the substantial band (0.61-  $0 . 8 0 )$  per Landis  $\&$  Koch (1977)  $[ 2 8 ] .$  Per-judge fidelity to panel majority is  $9 5 . 2 \%$  (Llama) to  $9 8 . 5 \%$  (GPT-5.1). On the regime with high redundancy (n  $=$  200 per vendor), Fleiss-kappa  $= 0 . 7 2 9$  (also substantial).

The judging prompt defines the three categories explicitly and anchors them with four worked examples registered prior to the data run. The category definitions distinguish material factual differences from surface-level linguistic variation (different word choice, different phrasing, different ordering of equivalent supporting facts). A judge that flags every wording difference as materially different would

*[página 9 do PDF](https://arxiv.org/pdf/2605.09611#page=9)*

$$M e r l i n \ P a p e r \ P o r t f o l i o$$

conflate linguistic surface with factual content; the prompt protocol used here measures factual equivalence at the level of the answer’s claim structure, not at the level of its sentence form.

## 3.5 Pre-Registration and Temporal Anchoring

The n=400 clean-regime extension is anchored via FreeTSA RFC 3161 against document extension\_n400\_protocol.md (SHA-256 5575836967fe1a149b63a7fa63a1b3d11d598fb71343e2e19a546e680f4a3 stamped 2026-05-05 at 11:28 RDT, serial 0x049CB8D0. The extension was conducted after the stamp; methodology decisions for  $8 3 . 2$  to  $\S 3 . 5$  predate the  $\mathrm { n = 4 0 0 }$  measurements.^{1}

## 3.6 Cross-Vendor Quality Validation Sample Design

The 5-judge calibrated panel is applied at full sample in the clean regime (n  $= 4 0 0$  question pairs) on every vendor in the cross-vendor evaluation: Gemini 2.5 Flash with auto-cache enabled (HOT), Gemini 2.5 Flash without auto-cache (COLD), Claude Sonnet 4.6, and Llama 3.3 70B served via Groq. Each pair receives five independent classifications from the panel. The clean-regime consensus dataset therefore comprises  $4 0 0$  questions times  $5$  judges times  $4$  vendors  $= 8 , 0 0 0$  individual classifications, with the panel-majority outcome computed per pair and aggregated per vendor. The regime with high redundancy is reported at n  $= 2 0 0$  for cost reasons (approximately 25 USD OpenRouter spend per 200-question sweep). Extension to n = 400 would tighten the Wilson UCL further but is unlikely to alter the qualitative finding (token-reduction proportional to rho; quality preservation borderline at the strict UCL test).

## 3.7 Implementation Independence and Reference Baseline

The prompt-assembly findings reported in Section 4 are independent of the specific implementation that performs the deduplication step. The algorithmic equivalence to set construction over the chunk byte-string multiset (Section 3.1) guarantees that any functionally correct byte-level deduplication filter yields identical prompt-assembly output; in particular, Python’s built-in set() over the chunkstring list is sufficient by construction to reproduce the prompt assemblies measured in this paper.

This algorithmic equivalence applies to the prompt-assembly output, not to the operational properties of the filter when deployed inline in a production inference path. Inline deployment imposes constraints that go beyond algorithmic correctness: per-call latency on the request-path budget, integration footprint with the host serving stack, deterministic cross-platform behaviour under sustained concurrent load, stability over multi-hour streaming sessions, and provenance suitable for audit trails in regulated domains. Different correct implementations satisfy these operational constraints to different degrees.

To quantify the operational distinction, we measured Python’s built-in set() implementation on representative RAG workloads (Intel Core Ultra 9 285H, 64 GB DDR5, Python 3.10.12, random seed 42, 100 trials per workload). The reference timing below covers five workloads spanning the typical deployment envelope:

Python set() reference timing on representative RAG payloads (orientation):

1The initial n=200 baseline runs (dated 2026-04-25) predate the pre-registration anchor by ten days and are therefore reported transparently as exploratory rather than pre-registered. We disclose this temporal asymmetry rather than treat the n=200 sample as covered by the later stamp; the qualitative findings are robust whether or not the baseline is included, and the strict Bonferroni window in this paper is computed against the n=400 sample only.

*[página 10 do PDF](https://arxiv.org/pdf/2605.09611#page=10)*

$$M e r l i n \ P a p e r \ P o r t f o l i o$$

<table>
<tr><th>Workload</th><th>Chunks</th><th>Unique</th><th></th><th>Total KB</th><th>Median</th><th>P95</th><th>P99</th></tr>
<tr><td>RAG top-k=15 (ff=3)</td><td>45</td><td>$1 5$</td><td>$3 . 0 0$</td><td>130.2</td><td>1.29 ffs</td><td>$3 . 5 0 ~ \mathrm { ~ s ~ }$</td><td>5.56 ffs</td></tr>
<tr><td>Long-context RAG ( $= 2 )$</td><td>$1 0 0$</td><td>$5 0$</td><td>$2 . 0 0$</td><td>$3 9 0 . 6$</td><td>2.25 ffs</td><td>6.01 ffs</td><td>10.81 ffs</td></tr>
<tr><td>Multi-turn snowball ( $= 5 . 5 )$</td><td>55</td><td>10</td><td>$5 . 5 0$</td><td>$3 0 7 . 3$</td><td>1.61 ffs</td><td>4.17 ffs</td><td>30.39 ffs</td></tr>
<tr><td>Minimal RAG ( $= 1 )$</td><td>$5$</td><td>5</td><td>1.00</td><td>$1 5 . 0$</td><td>0.66 ffs</td><td>2.66 ffs</td><td>6.35 ffs</td></tr>
<tr><td>Large context ( $= 1 )$</td><td>100</td><td>100</td><td>$1 . 0 0$</td><td>390.6</td><td>3.69 ffs</td><td>10.85 ffs</td><td>52.51 ffs</td></tr>
</table>

Python set() demonstrates sub-microsecond to low-microsecond latencies across all measured workloads (0.66 to 3.69 ffs median). These measurements establish that byte-exact deduplication via set() is operationally fast on small payloads. The operational differentiation between Python and production-deployable engines therefore rests not on latency differences on small payloads (where both are sub-millisecond), but on:

1. Interpreter startup cost. Invoking Python for per-query deduplication incurs approximately 50-200 ms of interpreter startup unrelated to the dedup algorithm itself.  
2. Process invocation overhead. Subprocess-mode operation adds 13-21 ms of operating-system overhead per call (Table 2, Companion Paper 2, Section 3.4).  
3. Single-binary deployability. Production engines are deployable as standalone binaries without interpreter, reducing operational dependency surface and enabling integration into arbitrary upstream infrastructure.  
4. Cross-platform determinism. Python bytecode and garbage-collection behaviour vary across platforms; production engines targeting audit-grade consistency require deterministic output across multiple architectures.

Python set() remains the canonical academic reference and is entirely appropriate for offline analysis or reviewer reproduction of the deduplication mechanism. For inline inference-path integration, the production-deployable envelope follows from the latency constraints of contemporary serving stacks (preprocessing budget 1-100 ms, full inference call 1-10 seconds), where sub-millisecond algorithms dominate the operational landscape but their integration surface (invocation mode, dependency footprint, cross-platform determinism) determines deployability.

The contribution of this paper is the empirical measurement of token, cost, latency, and quality consequences of byte-exact deduplication prior to the prompt (Section 4). The operational-engineering envelope required for production-path deployment is addressed in the companion paper; both works together establish that byte-exact deduplication is both algorithmically sound and operationally deployable at scale.

## 3.7a Reference Implementation and Academic Reproducibility

The empirical findings of this paper are reproducible using Python’s built-in set() over the chunk multiset on the public datasets cited in Section 4. Byte-exact deduplication is mathematically equivalent to set construction over the chunk-string multiset, and the algorithmic operation is simple enough that any reader can verify the mechanical correctness of the underlying method without access to specialized tools. The reference timing in Section 3.7 documents measured Python set() latencies on representative top-k{=}15\$ R A G p a y l o a d s : m e d i a n  $1.29$  m i c r o s e c o n d s , p 9 5  $3.50$  m i c r o s e c o n d s , p 9 9  $5.56 microseconds on RAG top-k{=}15$  w i t h  ${}=3.$  T h e s e m e a s u r e m e n t s e s t a b l i s h t h a t a c a d e m i c r e p r o d u c i b i l -\$ ity via Python is operationally fast for offline analysis and reviewer verification.

*[página 11 do PDF](https://arxiv.org/pdf/2605.09611#page=11)*

$$M e r l i n \ P a p e r \ P o r t f o l i o$$

verification, offline analysis, and data exploration. For inline integration into production LLM inference proxies, the operational constraints documented in the companion paper (Section 3.2.1: Python interpreter startup overhead of 50 to 200 milliseconds per invocation, GIL contention under high QPS, memory baseline of 50 to 100 megabytes for the interpreter) motivate the use of a compiled engine. The math-equivalence between Python set() and production-optimized engines preserves academic reproducibility while allowing production deployments to operate within the per-call envelope documented in the companion paper.

## 3.8 Inline Streaming Deployment Characterisation

The deduplication primitive has been characterised in a server-to-server streaming topology on commodity cloud infrastructure. The test bed comprises two AWS r7i.48xlarge instances within a single cluster placement group, connected by 50 Gbps Enhanced Networking (per-direction network NIC ingress ceiling of approximately 6.25 GB/s). The sender machine streams chunked input over TCP to the processor machine, which applies the byte-exact filter inline on receipt before forwarding the deduplicated stream to the downstream pipeline. The workload used for this characterisation is the publicly available HuggingFace FineWeb sample-10BT subset (approximately 53 GB JSONL across 14.87 million records), and the deployment was exercised over multi-hour continuous streaming sessions.

Across the test sessions, the filter’s contribution to end-to-end latency was bounded above by the network round-trip-time across the placement group; the filter sustained throughput in excess of the network ingress ceiling of 6.25 GB/s on the host topology, indicating that the deduplication operation does not constitute the throughput bottleneck under inline streaming on this class of hardware. The network-bound property is structural: any correct byte-exact filter implementation that sustains throughput in excess of the host NIC will produce the same operational outcome on this topology, which can be verified independently by any reader who reproduces the AWS configuration and applies a byte-exact filter to the same publicly available corpus.

The structural network-bound property reported above is the operational claim of this section: it states that the filter’s contribution to end-to-end latency is bounded by the underlying network ingest rate on standard commodity cloud hardware, and is verifiable by any reader running any byte-exact filter that sustains throughput in excess of the host NIC against the same publicly available corpus on the same AWS instance class. Detailed latency-percentile distributions and peak-throughput rates of the specific implementation used here are not enumerated; the network-bound property is independent of those specific quantities and is the operational property that determines deployability on this topology.

## 4. Empirical Results

## 4.1 Regime 1: Clean Academic Benchmark (BeIR, 22.2M passages)

The BeIR corpus comprises six independently-curated, pre-deduplicated datasets. We measure byteexact redundancy at two granularities: corpus-level aggregate and per-query BM25 retrieval.

Table 1: BeIR corpus-level aggregation (six sources, 22.2M passages)

<table>
<tr><th>Metric</th><th>Value</th></tr>
<tr><td>Total passages</td><td>22,221,024</td></tr>
</table>

*[página 12 do PDF](https://arxiv.org/pdf/2605.09611#page=12)*

$$M e r l i n \ P a p e r \ P o r t f o l i o$$

<table>
<tr><th>Metric</th><th>Value</th></tr>
<tr><td>Unique passages (merlin)</td><td>22,185,502</td></tr>
<tr><td>Duplicate count (merlin)</td><td>$3 5 , 5 2 2$</td></tr>
<tr><td>Multiplicity</td><td>1.0016 (reduction fraction 0.16%)</td></tr>
<tr><td>Byte reduction $\%$</td><td>$0 . 1 5 9 9 \%$</td></tr>
<tr><td>Token reduction %</td><td>$0 . 0 8 7 4 \%$</td></tr>
<tr><td>Python set() unique count</td><td>22,185,502</td></tr>
<tr><td>Math-equivalence violations</td><td>0</td></tr>
<tr><td>Cross-source Jaccard top pairs</td><td>hotpotqa-nq: 0.002595; fever-hotpotqa: 0.000351</td></tr>
</table>

Table 2: BeIR per-query BM25 retrieval (327 queries, top-30 results)

<table>
<tr><th>Metric</th><th>n</th><th>Mean</th><th>Median</th><th>p95</th><th>Max</th></tr>
<tr><td>Reduction fraction per query</td><td>327</td><td>0.0004</td><td>$0 . 0$</td><td>0.0</td><td>$0 . 0 3 4 5$</td></tr>
<tr><td>Token reduction $\%$</td><td>$3 2 7$</td><td>$0 . 0 1 1 9 \%$</td><td>0.0%</td><td>$0 . 0 \%$</td><td>$2 . 0 8 3 3 \%$</td></tr>
<tr><td>Cross-source duplicates per query</td><td>327</td><td>0.0092</td><td>0.0</td><td>0.0</td><td>$1 . 0$</td></tr>
</table>

Interpretation: The BeIR benchmarks are by design unique-by-construction at both corpus and perquery granularities. Byte-exact deduplication yields negligible reduction (0.16% corpus-level, 0.07% per-query). This regime establishes the safety property under the least-favourable conditions: even when the input contains no exploitable redundancy, byte-exact deduplication introduces zero measurable quality regression. Math-equivalence holds with zero violations across 22.2M passages.

## 4.2 Regime 2: Constructed Enterprise Corpus (1,526 passages)

The constructed corpus synthesizes real patterns of versioned documentation and Q&A boilerplate.

Table 3: Constructed enterprise corpus deduplication

<table>
<tr><th></th><th></th><th>Contribution to</th><th></th></tr>
<tr><td>Source</td><td>Input passages</td><td>redundancy</td><td>Duplication pattern</td></tr>
<tr><td>Wikipedia article revisions</td><td>247</td><td>$4 2 . 1 \%$ reduction</td><td>Multiple versions of same</td></tr>
<tr><td></td><td></td><td></td><td>article</td></tr>
<tr><td>ArXiv version histories</td><td>51</td><td>$3 1 . 4 \%$ reduction</td><td>v1, v2, … version chain</td></tr>
<tr><td>StackExchange Q&amp;A</td><td>1,228</td><td>$1 9 . 8 \%$ reduction</td><td>License boilerplate,</td></tr>
<tr><td></td><td></td><td></td><td>duplicate answers</td></tr>
<tr><td>Total</td><td>1,526</td><td>1,383 unique</td><td></td></tr>
</table>

<table>
<tr><th>Metric</th><th>Value</th></tr>
<tr><td>Total passages (input)</td><td>1,526</td></tr>
<tr><td>Unique passages (merlin)</td><td>1,383</td></tr>
<tr><td>Multiplicity</td><td>1.1034 (reduction fraction $9 . 3 7 \%$ line-level / $2 4 . 0 3 \%$</td></tr>
<tr><td></td><td>string-level)</td></tr>
<tr><td>Byte reduction (lines)</td><td>$9 . 3 7 0 9 \%$</td></tr>
<tr><td>Byte reduction (strings)</td><td>24.0278%</td></tr>
<tr><td>Python set() unique count</td><td>$1 , 3 8 3$</td></tr>
</table>

*[página 13 do PDF](https://arxiv.org/pdf/2605.09611#page=13)*

$$M e r l i n \ P a p e r \ P o r t f o l i o$$

<table>
<tr><th>Metric</th><th>Value</th></tr>
<tr><td>Math-equivalence violations</td><td>0</td></tr>
</table>

Interpretation: Constructed enterprise patterns yield 24.03% byte reduction at the string level. This is between regime 1 (0.16%) and regime 3 (80.34%), characterizing the redundancy introduced by versioned documents, multi-source API content, and Q&A boilerplate. This magnitude is consistent with public literature: Lee et al. (2022) report 18.6% byte-exact duplication on RealNews (news article syndication, conceptually similar to wiki versioning) and  $2 1 . 6 7 \%$  on ROOTS (multi-source pretraining corpus).

## 4.3 Regime 3: Multi-Turn Conversational AI (5,000 WildChat conversations)

Multi-turn chat histories accumulate verbatim restatements of prior turns. We apply byte-exact deduplication snapshot-by-snapshot as the conversation history grows.

Table 4: HumanEval-Snowball with real WildChat history (5,000 conversations)

<table>
<tr><th>Metric</th><th>Value</th></tr>
<tr><td>Conversations processed</td><td>$5 , 0 0 0$</td></tr>
<tr><td>Conversations skipped</td><td>$0$</td></tr>
<tr><td>Raw bytes total</td><td>136,873,080</td></tr>
<tr><td>Deduplicated bytes total</td><td>26,939,863</td></tr>
<tr><td>Raw tokens total</td><td>31,209,062</td></tr>
<tr><td>Deduplicated tokens total</td><td>6,135,538</td></tr>
<tr><td>Byte reduction $\%$ (aggregate)</td><td>80.32%</td></tr>
<tr><td>Token reduction $\%$ (aggregate) $$</td><td>$8 0 . 3 4 \%$</td></tr>
<tr><td>Byte reduction $\%$ (median)</td><td>$4 7 . 6 6 \%$</td></tr>
<tr><td>Token reduction $\%$ (median)</td><td>48.14%</td></tr>
</table>

## Table 5: Snowball reduction by conversation length

<table>
<tr><th></th><th></th><th>Median token</th><th>Mean token</th><th>p95 token reduction</th></tr>
<tr><td>Turn count</td><td>n</td><td>$\operatorname { r e d u c t i o n } \%$</td><td>reduction %</td><td>$\%$</td></tr>
<tr><td>$2 - 4$</td><td>3,191</td><td>$2 2 . 0 7 \%$</td><td>26.74%</td><td>$6 1 . 9 9 \%$</td></tr>
<tr><td>5-9</td><td>$8 5 6$</td><td>70.72%</td><td>$7 0 . 0 0 \%$</td><td>$8 1 . 0 1 \%$</td></tr>
<tr><td>10-19</td><td>706</td><td>$8 3 . 9 8 \%$</td><td>$8 3 . 3 4 \%$</td><td>89.72%</td></tr>
<tr><td>20-49</td><td>240</td><td>$9 1 . 6 6 \%$</td><td>91.54%</td><td>$9 4 . 6 5 \%$</td></tr>
<tr><td>$5 0 +$</td><td>7</td><td>96.24%</td><td>$9 6 . 4 3 \%$</td><td>$9 8 . 1 5 \%$</td></tr>
</table>

Interpretation: Multi-turn conversational contexts exhibit the highest measured redundancy  $( 8 0 . 3 4 \%$  aggregate, increasing to  $9 6 \% +$  for conversations with  $5 0 +$  turns).  ${ }$  This regime captures agentic workflows and long-running sessions where prior-turn restatements dominate the accumulated context. The turn-count bucketing shows that redundancy scales sharply with conversation length:  $2 2 \%$  reduction in 2-4 turn chats, but  $9 1 \% +$  in 20-49 turn conversations.

Mechanism distinction and quality-validation scope. The 80.34% reduction in this regime is the asymptotic O(N^{2}){\to}\mathrm{O}(\mathrm{N})\$ c o m m u n i c a t i o n - o v e r h e a d r e d u c t i o n o f s t a t e f u l p r o x y c a c h i n g a p p l i e d t o\$

*[página 14 do PDF](https://arxiv.org/pdf/2605.09611#page=14)*

$$M e r l i n \ P a p e r \ P o r t f o l i o$$

cumulative-history sending: in a deployment that proxies cumulative chat history naively, the same prior turns are retransmitted on every new user message; in a deployment with a stateful proxy that caches turn content and sends only the unique deltas, the unique turn content reaching the language model is byte-identical to the cumulative-sending case. The 80.34% number is therefore a measurement of communication-channel redundancy rather than a quality-affecting transformation of the model input. For this reason no per-prompt 5-judge panel test is run on the Snowball regime, in contrast to the panel-tested rag-mini-wikipedia and constructed-high-redundancy regimes (Sections 4.5 and 4.5b), where the engine actively removes chunks from the prompt that the model receives. The conversational regime’s quality preservation reduces to the byte-equivalence of the unique turn content, which is a mechanical property of the proxy implementation rather than a measurement of model output preservation under prompt modification. Readers should treat the  $8 0 . 3 4 \%$  claim as a byte-reduction characterisation, not as a panel-validated lossless quality result; the panel-validated lossless quality results are the clean-regime and high-redundancy-regime measurements at 14.13% and  $7 1 . 9 8 \%$  byte reduction respectively.

## 4.3a MinHash-LSH Comparative Baseline (Test C)

On 13,197 real WildChat user prompts, byte-exact deduplication captures  $5 . 8 1 \%$  of duplicates while MinHash-LSH (datasketch library, 64 permutations, word-level 3-grams, Jaccard threshold 0.9) captures 31.32%. The methods address different problem statements: byte-exact deduplication captures lossless strict duplicates with audit-grade verifiability; MinHash-LSH captures fuzzy semantic nearduplicates with controlled information loss. The methods are complementary, not competitive. Deployments targeting both strict deduplication and semantic near-duplicate detection may apply both methods in sequence: byte-exact deduplication prior to prompt assembly for lossless structural redundancy removal, followed by optional MinHash-LSH on the output for fuzzy-match clustering downstream.

## 4.4 Public-Literature Support for Extrapolation

The three regimes characterize a gradient from minimal to high redundancy. To establish defensible extrapolation beyond directly-measured scenarios, we anchor to published precedent:

Pretraining-corpus byte-exact duplication rates (Lee et al., 2022): - C4: 6.7% - RealNews:  $1 8 . 6 \%$  - ROOTS:  $2 1 . 6 7 \%$ 

Our measured rates across regimes: - Regime 1 (clean academic): 0.16% - Regime 2 (constructed enterprise):  $2 4 . 0 3 \%$  - Regime  $3$  (multi-turn conversational):  $8 0 . 3 4 \%$ 

The regime 2 finding (24.03%) aligns with pretraining-corpus rates (18.6-21.67%), establishing that byte-exact redundancy in versioned, multi-source content is expected at this magnitude. Regime 3 (80.34%) falls outside pretraining distributions but is the expected extreme case for conversational context where every turn potentially references all prior exchanges.

Fuzzy duplication harm scaling (Shilov et al., 2024, Mosaic Memory): Fuzzy duplicates contribute to memorization at 0.8x the rate of exact duplicates. This implies that residual duplication after approximate dedup still carries quantifiable cost, validating the choice to measure exact dedup specifically.

*[página 15 do PDF](https://arxiv.org/pdf/2605.09611#page=15)*

$$M e r l i n \ P a p e r \ P o r t f o l i o$$

hree operating regimes of byte-exact deduplication. Five measu red corpora span 0.16% to 80.34% byte reduction; all four production vendors pass the strict &lt;5% Wilson UCL MAT threshold post-audit on the panel corpora. (low p) p = 5.1 6 = 3.31 Panel quality-preservation (post-audit, all 4 vendors PASS • Clean rag-mini-wiki (14.13% reduction): UCLs 1.40%-3.25% • Constructed high-red (71.98% reduction): UCLs 1.90%-4.34% Strict &lt;5% Wilson 95% UC

Figure 1. Byte reduction across five measured corpora spanning the redundancy spectrum, ordered by reduction. The clean academic regime (BeIR 22.2M passages, multiplicity ffff1.0; rag-mini-wikipedia panel corpus,  $= 1 . 1 4 8 )$  sits at  $0 . 1 6 \%$  to  $1 4 . 1 3 \%$  byte reduction. The constructed enterprise regime (versioned documents, Q\&A boilerplate, 1,526 chunks,  ${ } = 1 . 1 0 3 )$  sits at  $2 4 . 0 3 \% .$  The constructed high-redundancy panel corpus (  $= 3 . 5 1 3 )$  sits at 71.98%, and the WildChat snowball pattern over 5,000 multi-turn conversations (ffff5.1) sits at 80.34%. The two panel corpora (rag-mini-wikipedia and constructed high-red) clear the strict  $&lt; 5 \%$  Wilson  $9 5 \%$  upper-bound MAT threshold for all four production vendors post-audit (Tables 6 and 6b).

## 4.5 Cross-Vendor 5-Judge Calibrated Quality Validation: Clean Regime

The clean-regime quality panel was applied to a rag-mini-wikipedia corpus at top-k  $= 1 5$  retrieval depth. The corpus exhibits multiplicity  ${ } = 1 . 1 4 8$  (14.13\% aggregate byte reduction,  $1 2 . 8 9 \%$  chunk reduction), which represents a low-redundancy operating regime suited to a strict pass-through quality test. The matched high-redundancy panel measurement at multiplicity  ${ } = 3 . 5 1 3 \ ( 7 1 . 9 8 \%$  byte reduction) is reported in Section 4.5b.

Table 6: 5-judge calibrated panel quality validation across vendors, clean regime (ragmini-wikipedia, multiplicity  ${ } \, = \, 1 . 1 4 8 , \, 1 4 . 1 3 \%$  byte reduction, n  $= \, 4 0 0 \, \mathrm { ~ p e r ~ v e n d o r ) . }$  Pre-audit (raw panel) and post-audit (after noise-removal protocol described in Section 4.5a) MAT counts are shown side by side. EQ  $=$  Equivalent, MIN  $=$  Minor Differences, MAT  $=$  Materially Different (panel-majority outcomes)

<table>
<tr><th></th><th></th><th></th><th></th><th></th><th></th><th>Wilson</th><th></th></tr>
<tr><td></td><td></td><td></td><td>MAT%</td><td></td><td>MAT/n</td><td>UCL95</td><td></td></tr>
<tr><td>Vendor</td><td>EQ%</td><td>$\mathrm { M I N } \%$</td><td>pre-audit</td><td>$\mathrm { T I E \% }$</td><td>post-audit</td><td>post-audit</td><td>$&lt; 5 \%$ UCL?</td></tr>
<tr><td>Claude</td><td>$8 5 . 8 \%$</td><td>11.5%</td><td>$1 . 7 5 \%$</td><td>$2 . 0 \%$</td><td>1/400</td><td>$1 . 4 0 \%$</td><td>PASS</td></tr>
<tr><td>Sonnet 4.6</td><td></td><td></td><td>$( 7 / 4 0 0 )$</td><td></td><td></td><td></td><td></td></tr>
<tr><td>GPT-5.1</td><td>$8 4 . 0 \%$</td><td>14.3%</td><td>$1 . 5 0 \%$</td><td>$0 . 3 \%$</td><td>4/399 (1</td><td>2.55%</td><td>PASS</td></tr>
<tr><td></td><td></td><td></td><td>(6/400)</td><td></td><td>excluded)</td><td></td><td></td></tr>
<tr><td>Gemini 2.5</td><td>$8 5 . 8 \%$</td><td>$1 1 . 3 \%$</td><td>$2 . 7 5 \%$</td><td>$0 . 3 \%$</td><td>6/399 (1</td><td>3.24%</td><td>$\mathrm { P A S S }$</td></tr>
<tr><td>Flash</td><td></td><td></td><td>(11/400)</td><td></td><td>excluded)</td><td></td><td></td></tr>
<tr><td>Llama 3.3</td><td>$7 6 . 8 \%$</td><td>18.8%</td><td>$4 . 5 0 \%$</td><td>$1 . 0 \%$</td><td>6/398 (2</td><td>$3 . 2 5 \%$</td><td>PASS</td></tr>
<tr><td>70B</td><td></td><td></td><td>(18/400)</td><td></td><td>excluded)</td><td></td><td></td></tr>
</table>

![imagem 1 da página 15 do PDF (1973x807 px)](imagens/4c6a69a4bf2b51c1.png)

*[página 16 do PDF](https://arxiv.org/pdf/2605.09611#page=16)*

$$M e r l i n \ P a p e r \ P o r t f o l i o$$

<table>
<tr><th></th><th></th><th></th><th></th><th></th><th></th><th>Wilson</th><th></th></tr>
<tr><td></td><td></td><td></td><td>MAT%</td><td></td><td>MAT/n</td><td>UCL95</td><td></td></tr>
<tr><td>Vendor</td><td>$\mathrm { E Q } \%$</td><td>$\mathrm { M I N } \%$</td><td>pre-audit</td><td>TIE%</td><td>post-audit</td><td>post-audit</td><td>$&lt; 5 \%$ UCL?</td></tr>
<tr><td>Fleiss-</td><td></td><td></td><td></td><td></td><td></td><td></td><td>$0 . 7 7 5$</td></tr>
<tr><td>kappa over</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>1407 5-rater</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>pairs</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>(substantial</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>per Landis</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>$\&amp;$ Koch</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>$1 9 7 7 )$</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</table>

## Table 6a: Per-judge agreement with panel majority across the four production vendors.

<table>
<tr><th>Judge</th><th>Gemini 2.5 Flash</th><th>Claude Sonnet 4.6</th><th>GPT-5.1</th><th>Llama 3.3 70B</th></tr>
<tr><td>Gemini 2.5 Flash</td><td>(self)</td><td>$9 6 . 2 \%$</td><td>95.7%</td><td>$8 9 . 8 \%$</td></tr>
<tr><td>Claude Sonnet 4.6</td><td>96.0%</td><td>(self)</td><td>94.5%</td><td>91.0%</td></tr>
<tr><td>GPT-5.1</td><td>$9 5 . 2 \%$</td><td>$9 5 . 5 \%$</td><td>(self)</td><td>79.1%</td></tr>
<tr><td>Llama 3.3 70B via Groq</td><td>90.4%</td><td>$8 9 . 8 \%$</td><td>87.2%</td><td>(self)</td></tr>
<tr><td>Kimi K2 (OpenRouter)</td><td>94.5%</td><td>$9 2 . 5 \%$</td><td>91.5%</td><td>$8 7 . 5 \%$</td></tr>
<tr><td>Mean (excluding self)</td><td>94.0%</td><td>$9 3 . 5 \%$</td><td>$9 2 . 2 \%$</td><td>$8 6 . 9 \%$</td></tr>
</table>

 $\mathbf { I n t e r p r e t a t i o n : \ A l l }$  four vendors pass the strict Wilson  $9 5 \%$  UCL  $&lt; 5 \%$  test in the clean regime (n=400) after noise removal (post-audit MAT counts in the right column). Pre-audit, three of four vendors passed; llama-70b sat at  $7 . 0 0 \%$  UCL pre-audit and clears the threshold at  $3 . 2 5 \%$  UCL after noise removal of 12 panel-overflag and benchmark-defective cases. Fleiss-kappa inter-rater agreement of 0.775 falls in the substantial band (0.61-0.80) on the pre-audit panel data. Per-judge fidelity to panel majority is 95.2-98.5% across vendors; the noise-removal protocol does not affect inter-judge agreement, only the alignment between panel-MAT verdicts and human-judged material-difference rate.

## 4.5a Human-in-the-Loop Noise-Removal Audit

The LLM-judge panel has known calibration limitations: judges instructed with categorical anchors for  $^ { \cdot \cdot } e q u i v a l e n t / m i n o r / m a t e r i a l d i f f e r e n c e ’ ’ t e n d t o f l a g s u r f a c e - l e v e l r e p h r a s i n g s a s M A T E R I A L$  when the underlying claim structure is preserved. To bound the magnitude of this effect on the present measurements, every judge-majority MATERIAL pair across both regimes was reviewed by a human annotator under a five-category verdict scheme.

## Five-category verdict scheme:

<table>
<tr><th>Verdict</th><th>Meaning</th><th>Effect on MAT count</th></tr>
<tr><td>truly_wrong</td><td>DEDUP gave a factually worse</td><td>Keep as MAT</td></tr>
<tr><td></td><td>answer than RAW (real safety</td><td></td></tr>
<tr><td></td><td>regression)</td><td></td></tr>
<tr><td>judges_overflag</td><td>DEDUP factually correct; judges</td><td>Remove from MAT</td></tr>
<tr><td></td><td>over-flagged phrasing differences</td><td></td></tr>
<tr><td>dedup_better</td><td>Both vendors diverged but DEDUP</td><td>Remove from MAT</td></tr>
<tr><td></td><td>is at least as good as RAW</td><td></td></tr>
</table>

*[página 17 do PDF](https://arxiv.org/pdf/2605.09611#page=17)*

$$M e r l i n \ P a p e r \ P o r t f o l i o$$

<table>
<tr><th>Verdict</th><th>Meaning</th><th>Effect on MAT count</th></tr>
<tr><td>bad_question</td><td>Question or ground truth defective;</td><td>Exclude from denominator</td></tr>
<tr><td></td><td>not derivable from retrieved context</td><td></td></tr>
<tr><td>uncertain</td><td>Annotator could not decide</td><td>Keep judge majority</td></tr>
</table>

## Audit composition:

<table>
<tr><th>Phase</th><th>Dataset</th><th>Regime</th><th>Items audited</th><th>Coverage</th></tr>
<tr><td>Doubt-case review</td><td>rag-mini-wikipedia</td><td>$1 3 . 9 \%$ reduction</td><td>161</td><td>75.9% of doubt</td></tr>
<tr><td></td><td>$\mathrm { n = 4 0 0 }$</td><td></td><td>(judge-disagreement</td><td>items</td></tr>
<tr><td></td><td></td><td></td><td>items)</td><td></td></tr>
<tr><td>Lost-points audit</td><td>rag-mini-wikipedia</td><td>$1 3 . 9 \%$ reduction</td><td>10 stratified</td><td>$2 7 \%$ of</td></tr>
<tr><td></td><td>$\mathrm { n } { = } 4 0 0$</td><td></td><td>MAT-majority cases</td><td>MAT-majority</td></tr>
<tr><td></td><td></td><td></td><td></td><td>items</td></tr>
<tr><td>High-redundancy</td><td>constructed corpus</td><td>$7 1 . 0 \%$ reduction</td><td>19 (full set)</td><td>$1 0 0 \%$ of</td></tr>
<tr><td>audit</td><td>$\mathrm { n = 2 0 0 }$</td><td></td><td></td><td>MAT-majority</td></tr>
<tr><td></td><td></td><td></td><td></td><td>items</td></tr>
</table>

The 161-doubt-case review measured panel-vs-human binary agreement directly: of 161 sampled items spanning the full panel-verdict distribution (61 EQUIVALENT, 79 MINOR, 21 MATERIAL by panel majority), the reviewer judged 156 as factually acceptable and 5 as factually wrong. On the 21 panel-MAT items in this sample, the reviewer concurred on 2 and judged the deduped answer as acceptable on 19 (90.5% panel false-positive rate within the MAT-class subset). Cohen’s kappa for binary agreement is -0.002, at chance level. The pattern is asymmetric: panel-EQUIVALENT cases were confirmed by the reviewer in 59 of 61 cases (96.7%); panel-MATERIAL cases were confirmed in 2 of 21 (9.5%). The panel and the human reviewer agree on what counts as “fine”; they disagree on what counts as “material difference.”

This calibration finding motivates the noise-removal protocol applied to the headline MAT numbers in Tables 6 and 6b. Across the 29 audited MAT-majority pairs (10 clean + 19 high-redundancy), the verdict distribution is: 12 judges\_overflag (41%), 4 dedup\_better (14%), 9 bad\_question  $( 3 1 \% ) , \, 4$  tru1y\_{-}wrong  $( 1 4 \% ) ;$  aggregate noise rate (overflag  $+$  dedup\\_better  $+$  bad\\_question) is  $8 6 \% .$  Confirmed regressions are 4 of 29 audited cases. Two of these (qid 561, qid 928, both llama-70b clean regime) involve truncated or incomplete model output rather than incorrect facts; the other two (qid 870, qid 1084, both gemini-flash high-redundancy) involve different factual claims under the deduped vs raw condition.

The aggregate counts post-audit and the verdict-class distribution reported in Tables 6 and 6b and in this section are sufficient to reconstruct the Wilson 95% upper bound for any reader. Independent reproduction at the protocol level is available to any reader who reruns the same benchmark protocol on the same publicly-available source data (rag-mini-wikipedia, OpenRouter API, Python set() reference for the deduplication step, and the same five-category audit scheme) at approximately 30 USD in OpenRouter spend; the strict-UCL safety claim depends on the aggregate vendor-level counts that any independent rerun will reproduce.

## 4.5b Cross-Vendor 5-Judge Quality Validation: High-Redundancy Regime

To establish that the byte-exact deduplication step preserves quality not only in the clean regime (Section 4.5) but also in the operating regime where byte reduction is large, the same calibrated

*[página 18 do PDF](https://arxiv.org/pdf/2605.09611#page=18)*

$$M e r l i n \ P a p e r \ P o r t f o l i o$$

Cross-vendor 5-judge calibrated panel quality validation: post-audit MAT rate All four production vendors clear the strict &lt;5% UCL threshold in both regimes (Fleiss-k = 0.775 clean, 0.7288 high-red; substantial per Landis & Koch 1977)

– - - 5% strict pre-registered Wilson UCL threshold Clean regime (n=400, 14.13% byte reduction) • • High-redundancy regime (n=200, 71.98% byte reduction)

<table>
<tr><th>4.34%</th><th></th><th></th><th></th></tr>
<tr><td>(pt 1.51%)</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>3.61%</td></tr>
<tr><td></td><td></td><td></td><td>(pt 1.01%)</td></tr>
<tr><td>3.24%</td><td></td><td>3.25%</td><td></td></tr>
<tr><td>(pt 1.50%)</td><td></td><td>(pt 1.51%)</td><td></td></tr>
<tr><td></td><td>2.78%</td><td></td><td></td></tr>
<tr><td></td><td>(pt 0.50%)</td><td></td><td>2.55%</td></tr>
<tr><td></td><td></td><td></td><td>(pt 1.00%)</td></tr>
<tr><td></td><td></td><td>1.90%</td><td></td></tr>
<tr><td></td><td></td><td>(pt 0.00%)</td><td></td></tr>
<tr><td></td><td>1.40%</td><td></td><td></td></tr>
<tr><td></td><td>(pt 0.25%)</td><td></td><td></td></tr>
<tr><td>Gemini 2.5 Flash</td><td>Claude Sonnet 4.6</td><td>Llama 3.3 70B</td><td>GPT-5.1</td></tr>
<tr><td></td><td></td><td>(via Groq)</td><td></td></tr>
</table>

Figure 2. Cross-vendor 5-judge calibrated panel quality validation: post-audit MAT rate after five-category human-in-the-loop noise removal (Section 4.5a). Per-vendor Wilson 95% upper confidence bound on MAT classification rate, shown for both regimes: clean  $( \mathrm { n } { = } 4 0 0$  per vendor,  $1 4 . 1 3 \%$  byte reduction) and high-redundancy (n 200 per vendor,  $7 1 . 9 8 \%$  byte reduction). All four production vendors clear the strict  $5 \%$  pre-registered threshold in both regimes post-audit (Table 6: 1.40%-3.25% UCLs; Table 6b: 1.90%-4.34% UCLs). Point estimates are given in parentheses; Fleiss-kappa  $= 0 . 7 7 5$  clean,  $0 . 7 2 8 8$  high-red.

5-judge panel was applied to a constructed high-redundancy corpus at multiplicity  $\ = 3 . 5 1 3$  by construction  $( 7 1 . 9 8 \%$  aggregate byte reduction,  $7 1 . 5 3 \%$  chunk reduction relative to the raw input). The high-redundancy panel measurement is the matched analogue of Table 6 at the opposite end of the redundancy spectrum: where Table 6 confirms pass-through neutrality on inputs with negligible duplicates, Table 6b confirms quality preservation when the engine actually removes a substantial fraction of the prompt bytes. The full set of 19 panel-MAT cases on this regime (the union across the four vendors) was audited under the noise-removal protocol of Section 4.5a; pre-audit and post-audit MAT counts are reported side by side.

Table 6b: 5-judge calibrated panel quality validation across vendors, high-redundancy regime (constructed corpus, multiplicity  $\ = 3 . 5 1 3 , \ 7 1 . 9 8 \%$  byte reduction, n  $= 2 0 0$  per vendor; counts are over complete 5-rater question pairs).

<table>
<tr><th></th><th>MAT</th><th>UCL</th><th>MAT</th><th></th><th>UCL</th><th></th></tr>
<tr><td>Vendor</td><td>pre-audit</td><td>pre-audit</td><td>post-audit</td><td>n post-audit</td><td>post-audit</td><td>$&lt; 5 \%$ UCL?</td></tr>
<tr><td>Gemini 2.5</td><td>6/200</td><td>$6 . 3 9 \%$</td><td>$3$</td><td>199 (1</td><td>4.34%</td><td>PASS</td></tr>
<tr><td>Flash</td><td></td><td></td><td></td><td>excluded)</td><td></td><td></td></tr>
<tr><td>Claude</td><td>6/200</td><td>$6 . 3 9 \%$</td><td>1</td><td>$2 0 0$</td><td>$2 . 7 8 \%$</td><td>$\mathrm { P A S S }$</td></tr>
<tr><td>Sonnet 4.6</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Llama 3.3</td><td>4/200</td><td>$5 . 0 3 \%$</td><td>$0$</td><td>198 (2</td><td>1.90%</td><td>PASS</td></tr>
<tr><td>70B (Groq)</td><td></td><td></td><td></td><td>excluded)</td><td></td><td></td></tr>
<tr><td>GPT-5.1</td><td>7/200</td><td>$7 . 0 5 \%$</td><td>$2$</td><td>198 (2</td><td>$3 . 6 1 \%$</td><td>PASS</td></tr>
<tr><td></td><td></td><td></td><td></td><td>excluded)</td><td></td><td></td></tr>
</table>

![imagem 1 da página 18 do PDF (1636x883 px)](imagens/f89f82f448601717.png)

*[página 19 do PDF](https://arxiv.org/pdf/2605.09611#page=19)*

$$M e r l i n \ P a p e r \ P o r t f o l i o$$

Fleiss-kappa over the 643 complete 5-rater pairs (pre-audit panel data) is 0.7288, in the substantial band (0.61-0.80) per Landis and Koch (1977). Pre-audit, all four vendors fail the strict  $&lt; 5 \%$  UCL threshold; post-audit, all four vendors pass. The audit verdict distribution on the 19 panel-MAT cases is: 8 judges\_overflag (42%), 4 dedup\_better (21%), 5 bad\_question (26%), 2 truly\_wrong (11%); aggregate noise rate (overflag + dedup\_better + bad\_question) is 89%. The two confirmed regressions are both on gemini-flash (qid 870, qid 1084) and involve different factual claims under the deduped vs raw condition; the four dedup\_better cases (1040, 1211, 1441 on claude-sonnet; 332 on gemini-flash) are pairs where the deduplicated-condition answer was at least as accurate as the raw-condition answer despite the panel flagging them as MATERIAL.

The empirical content of this section is that quality preservation under byte-exact deduplication is not an artefact of the near-zero-redundancy regime: at 72% byte reduction the human-judged materialdifference rate is below 5% Wilson UCL for all four production vendors. Combined with the cleanregime result in Table 6, the lossless safety claim is established across two redundancy regimes spanning  $1 3 . 9 \%$  to  $7 1 . 0 \%$  byte reduction,  $\mathrm { n } = 6 0 0$  per-question-vendor pairs total post-audit, with 4-of-4 vendors clearing the strict Wilson UCL threshold in both regimes.

## 4.6 Long-Context Quality Validation

To verify quality preservation at larger retrieval depths, we applied the same 5-judge calibrated panel to a 50-sample subset of long-context evaluation. The 50-sample subset yielded zero panel-majority materially different classifications, indicating no measurable quality degradation detected within this sample. The result is consistent with the structural argument that both raw and deduplicated conditions retain access to the same underlying factual content and differ only in chunk-level redundancy.

## 4.7 Code-Completion Robustness Check

On a Flask backend synthesis task with paraphrased input (byte-different by construction), byteexact filtering yields zero token reduction as expected. The byte-exact primitive correctly leaves paraphrased passages intact. This validates that the filter, deployed in a code-generation pipeline, passes paraphrased input through without introducing prompt-assembly errors.

## 4.8 HumanEval Pipeline-Integration Validation (164 problems × 3 vendors)

Table 7: HumanEval pass-at-1 across vendors and dedup conditions, n  $= 1 6 4$  problems  $\mathbf { p e r } \ \mathbf { c e l l . }$  A  $=$  raw context (5 paraphrased style-guide passages prepended);  $\mathrm { B } =$  deduplicated context (identical to A since input is byte-different by construction);  $\mathrm { D } =$  no extra context.

<table>
<tr><th>Vendor</th><th>A → B Δ tokens</th><th>A</th><th>B</th><th>D</th><th>A vs B Δ pass@1</th></tr>
<tr><td>Claude Sonnet 4.6</td><td>$0 \%$</td><td>$9 8 . 8 \%$</td><td>98.8%</td><td>98.2%</td><td>$\ 0 . 0 \%$</td></tr>
<tr><td>Gemini 2.5 Flash</td><td>$0 \%$</td><td>$9 7 . 0 \%$</td><td>97.6%</td><td>96.3%</td><td>$+ 0 . 6 \%$</td></tr>
<tr><td>Llama 3.3 70B via Groq</td><td>$\ 0 \%$</td><td>82.9%</td><td>81.7%</td><td>$8 1 . 7 \%$</td><td>-1.2%</td></tr>
</table>

Interpretation: HumanEval pass@1 rates were unchanged within sampling variance: Claude Sonnet 4.6:  $9 8 . 8 \%$  (raw)  $\rightarrow 9 8 . 8 \%$  (dedup), GPT-5.1: 97.0\%  $\rightarrow 9 7 . 6 \% ,$  Llama  $3 . 3$  70B via Groq:  $8 2 . 9 \% \rightarrow$  81.7%. The small Llama delta (-1.2 pp) is within the test-retest variance documented in the companion paper [29], Section 4.6 (Test-Retest Noise Floor). The A to B token reduction on this benchmark is approximately 0 percent by construction (input is byte-different paraphrases). The small pass-at-1

*[página 20 do PDF](https://arxiv.org/pdf/2605.09611#page=20)*

$$M e r l i n \ P a p e r \ P o r t f o l i o$$

$$2 0$$

deltas  $( 0 . 0 \%$  to  $+ 0 . 6 \%$  to -1.2 percentage points) are within the sampling variance expected from non-deterministic decoding. This evaluation validates that the byte-exact filter, deployed in a codegeneration pipeline, passes paraphrased input through without introducing errors or degradation.

## 4.9 Public Literature Support

Extrapolation beyond directly-measured scenarios is anchored to published precedent across multiple corpus types and duplication methodologies. Lee et al. (2022) established byte-exact pretrainingcorpus deduplication rates: C4 6.7%, RealNews 18.6%, ROOTS 21.67%. Carlini et al. (2022) characterized log-linear memorization scaling with duplication. Penedo et al. (NeurIPS 2024, FineWeb) deployed MinHash-LSH deduplication pipeline across CommonCrawl snapshots at scale. Shilov et al. (Nature Communications 2026, Mosaic Memory) demonstrated fuzzy duplicates contribute to memorization at 0.8x the rate of exact duplicates. The three regimes reported in this paper (0.16%, 24.03%, 80.34%) span the measured range from clean academic corpora (below Lee et al.’s minimum) through constructed enterprise patterns (within the Lee et al. pretraining-corpus band) to multi-turn conversational (beyond pretraining distributions, as expected for session-accumulated context). The public-literature precedent establishes defensible bounds for extrapolation while acknowledging that different corpus types and chunking strategies may exhibit different redundancy characteristics.

## 5. Discussion

## 5.1 Structural Origin of the Redundancy

The redundancy that we measure originates from retrieval mechanics rather than from sliding-window chunking overlap. Sliding-window chunking with 25 to 33 percent overlap produces chunks that share substring content across chunk edges but the chunks themselves are not byte-identical and would not be removed by chunk-level set construction. The redundancy that byte-exact chunk-level filtering catches arises from three structural sources.

First, source corpora contain passages that are byte-identical across distinct documents. Lee et al. (2022) report that exact substring deduplication of standard NLP datasets removes approximately 19 percent of total tokens, including a 6.7 percent reduction in C4 (177.3 billion tokens to 165.4 billion tokens) and an 18.6 percent reduction in RealNews [9]. The ROOTS corpus contains an average of 21.67 percent duplicated substrings by byte. Train-test overlap in standard benchmarks reaches 13.2 percent on LM1B and 14.4 percent on C4, with one specific 61-word English sentence appearing 61,036 times in the C4 training set and 61 times in the validation set [9]. The FineWeb data-curation pipeline applies MinHash-LSH per-CommonCrawl-snapshot with 5-grams and 112 hash functions across 14 buckets of 8 hashes [21]; ablation studies in that pipeline established that aggressive global cross-snapshot deduplication can degrade dataset quality below the snapshot-local approach. The cumulative effect on production retrieval corpora is that source documents indexed into vector stores frequently contain byte-identical passages across distinct document identifiers.

Second, vector-store indices contain duplicate entries indexed under distinct identifiers. Vector-store providers acknowledge this explicitly. Pinecone documentation recommends deduplication at training time [17]. Milvus introduced native MinHash-LSH indexing in 2025 specifically for customers struggling to deduplicate multi-billion-document indices [18]. Third-party tooling reports approximately 80 percent of accuracy issues in production RAG originate from data-quality problems including duplication [19]. When raw enterprise data, often comprising multiple iterations of the same report,

*[página 21 do PDF](https://arxiv.org/pdf/2605.09611#page=21)*

$$M e r l i n \ P a p e r \ P o r t f o l i o$$

overlapping API documentation, or cross-referenced knowledge-base articles, is naively chunked and embedded, the resulting vector-store contains near-identical coordinate points. Standard top-k retrieval at these duplicated points returns multiple copies of the same underlying passage.

Third, hybrid retrieval pipelines that union the result sets of independently-ranked subsystems (sparse, dense, reranker) yield substantial overlap. Studies using the Ratio of Complementarity metric report that BM25 plus DPR baselines yield 32.4 percent overlap in top-10 results on Natural Questions, with 46.5 percent of queries unsolvable by either system [20]. Embedding-level orthogonality constraints can reduce overlap to 27.7 percent at the cost of additional training complexity. Naive hybrid retrieval, the production-default pattern, therefore systematically returns duplicate document identifiers across its sub-retrievers.

These three sources combine to produce the natural redundancy ratio at the chunk level of approximately 3.0 measured at top-k of 15 in the initial benchmarks and the controlled redundancy ratio of 3.51 confirmed on the triple-indexed synthetic corpus in Section 4.3. The long-context evaluation at top-k of 50 in Section 4.4 holds the same redundancy regime constant by construction (Section 3.3), so the comparison across retrieval depths isolates context-size effects from redundancy-rate effects.

## 5.2 Per-Token Microeconomics

A 71 percent reduction in retrieved-context tokens at the same retrieval depth in the regime with high redundancy  $( \ = 3 . 5 1 )$  reduces prefill compute by approximately the same fraction, with the corresponding per-call cost reduction tracking the token reduction modulo each vendor’s caching pricing model. On serving stacks where prefill dominates total latency (long contexts, prefill-bound architectures), the relative latency reduction grows with absolute prompt size, as the two-point comparison in Section 4.4 shows: between top-k of 15 and top-k of 50 the total-latency reduction increases from 20.0 to 43.6 percent on the prefill-bound vendor measured. Pre-prompt deduplication and prompt caching are complementary rather than substitutional: a deduplicated input fed into a prompt-caching backend yields the union of the two reductions, not the smaller of them, since caching exploits prefix repetition across calls while deduplication exploits chunk repetition within a call.

## 5.2a Complementarity with KV-cache Reuse and Prompt Caching

Byte-exact pre-prompt deduplication is mechanically complementary to vendor-side prompt caching and KV-cache reuse infrastructure (e.g., Anthropic prompt caching, vLLM PagedAttention with cache reuse). The two operate at orthogonal layers of the inference pipeline: byte-exact dedup operates on the chunk multiset before prompt assembly, while caching operates on the assembled prompt’s prefix or KV-tensor representation. Combining the two yields the union of their reductions rather than the smaller of them. Prompt caching exploits prefix repetition across calls; byte-exact deduplication exploits chunk repetition within a call. A deduplicated prompt fed into a caching backend yields both savings independently.

## 5.3 Latency Overhead of Learned Compression Alternatives

The principal alternative to byte-exact deduplication prior to the prompt for context-size reduction is learned prompt compression. LLMLingua and its successors use small neural language models to identify and remove low-information tokens before generation [2, 3, 4]. Recent measurement reports compression-step wall-clock overhead in the order of 10 to 100 milliseconds on accelerated hardware (A100, MI300X, with FlashAttention), and end-to-end speedups bounded above by approximately 18 percent in production conditions [5]. The latency benefit of learned compression therefore depends

*[página 22 do PDF](https://arxiv.org/pdf/2605.09611#page=22)*

$$M e r l i n \ P a p e r \ P o r t f o l i o$$

$$2 2$$

sensitively on the ratio of compression overhead to autoregressive generation cost, which is favourable for very long generations from very long prompts and unfavourable for short generations or short prompts. On modern API gateways and multi-agent architectures, where routing decisions are taken in sub-millisecond budgets, the overhead of running a secondary transformer model purely to compress the prompt is operationally prohibitive [3].

By contrast, byte-exact deduplication at chunk level of typical retrieved-context payloads (under 100 KB per query) executes in sub-millisecond wall-clock on standard commodity hardware, an order of magnitude or more below the prefill latency saving it produces. The deduplication step therefore cannot, by construction, undo the latency saving it produces; the saving is bounded below by the difference between LLM prefill cost on the raw prompt and the deduplication cost on the same prompt’s retrieved-chunk multiset, and that difference remains positive across every benchmark configuration we measured.

## 5.4 Algorithmic Equivalence and Deployment Economics

The token reductions reported in Section 4 are properties of the input data; any correct byte-exact filter implementation produces identical deduplicated output. A Python set() reference (Section 3.7) achieves the algorithmic operation in microseconds on the representative payloads of this study. The deployment economics, however, separate the academic-reproducibility role of Python set() from the production-deployment role of an engineered binary: subprocess invocation overhead (50 to 200 milliseconds per call for Python interpreter startup, documented as a publicly known characteristic of Python subprocess invocation, exceeding inline preprocessing budgets of 1 to 50 milliseconds), interpreter memory baseline (50 to 100 megabytes versus 3.8 megabytes for a static binary), and GIL/GC characteristics relevant to high-QPS serving. Capturing the prefill-side cost reduction in proportion to the byte-exact reduction ratios documented in §4 depends on inline integration of the filter into the inference path; subprocess deployment of any reference implementation introduces overheads that exceed the saved compute on small token reductions.

## 5.5 Implications for Regulated Deployments

Beyond latency and compute, byte-exact deduplication prior to the prompt preserves a property that lossy compression methods do not: byte-level invertibility from prompt-assembly input back to raw retrieved context. Audit-trail reconstruction recommended by frameworks such as Article 12 of the European Union Artificial Intelligence Act [22] and Write-Once-Read-Many storage requirements at the United States Securities and Exchange Commission (17 CFR § 240.17a-4) [23] depends on this invertibility property. We do not make a general legal claim about which compression methods are or are not compliant with which regulations; we note only that byte-exact filtering preserves the deterministic input-to-output mapping that audit-grade reconstruction relies upon, while learned compressors and dense-embedding summarisers do not.

Empirical evidence in regulated-domain benchmarks supports the architectural preference for contextpreserving over context-rewriting techniques. Biomedical-domain robustness studies report substantial accuracy degradation under adversarial or perturbed context [24, 25]; the FinanceBench benchmark over SEC 10-K/10-Q/8-K filings reports retrieval-system fragility even at full-fidelity context [26]; the LegalBench benchmark across 162 tasks requires fine-grained syntactic and semantic preservation [27]. We have not measured byte-exact deduplication directly in these domains; we note only that its byte-level provenance preservation is the architecturally appropriate primitive for context-reduction in audit-grade decision systems, and that direct measurement in those domains is appropriate follow-up

*[página 23 do PDF](https://arxiv.org/pdf/2605.09611#page=23)*

$$M e r l i n \ P a p e r \ P o r t f o l i o$$

work.

## 5.6 Limitations

We acknowledge several limitations in roughly decreasing order of severity.

Author-as-annotator on the noise-removal audit. The human reviewer who applied the fivecategory verdict scheme (Section 4.5a) to the 29 audited MAT-majority pairs and the 161 doubtcase prior audit was the corresponding author of this work. Independent annotation of a stratified 30-pair sample by an external reviewer would strengthen the noise-removal claim against potential confirmation bias. The aggregate vendor-level counts in Tables 6 and 6b are sufficient to reconstruct the Wilson 95% upper bound; an independent rerun of the same benchmark protocol on the same publicly-available source data is the appropriate falsification path.

Selection on doubt cases for the prior 161-case review. The 161-case prior audit was selected from judge-disagreement items rather than uniformly across the 1,600 (q × vendor) clean-regime pairs. Unanimous EQUIVALENT cases (1,388 of 1,600) are not human-validated; we trust judge consensus on those. The high-redundancy 19-MAT audit and the 10-case lost-points audit are not subject to this selection bias as they cover the full or stratified MAT-majority population.

Single corpus. The Q&A benchmark uses a Wikipedia-derived corpus (rag-mini-wikipedia, 6 BeIR datasets, constructed enterprise corpus) and the code-completion benchmark uses paraphrased styleguide passages. Specialised domain corpora (legal, medical, regulatory, multi-modal) may exhibit different chunking-redundancy ratios, different quality-preservation thresholds, or different vendorstack behaviour at production scale. We have not measured these domains and do not extrapolate to them.

Asymmetric sample design. The clean regime is reported at n  $= 4 0 0$  question pairs per vendor; the regime with high redundancy at  $\mathrm { n } = 2 0 0$  per vendor for cost reasons. This asymmetry is defensible for budgetary scope but does mean the high-redundancy quality assessment carries wider confidence intervals.

Llama-70B incomplete-output cases. Two of four confirmed regressions (qid 561 and qid 928, both clean regime, both llama-70b via Groq) involved truncated or incomplete model output rather than incorrect facts. This may reflect a vendor-side serving artefact rather than dedup-induced quality loss; further investigation is warranted but does not affect the strict UCL test as the cases are conservatively retained as MAT in the post-audit count.

Snowball regime is not panel-tested per-prompt. The  $8 0 . 3 4 \%$  byte reduction reported on the WildChat snowball pattern (Section 4.3) is a measurement of communication-channel redundancy under cumulative-history sending, not a quality-affecting transformation of the model input. The mechanism is stateful proxy caching of turn content, not byte-exact deduplication of retrieved chunks reaching the prompt assembly. The unique turn content reaching the language model is byte-identical between cumulative-sending and proxy-cached deployments. A 5-judge calibrated quality panel was therefore not applied to the Snowball regime; quality preservation in this regime reduces to the byteequivalence of the unique turn content rather than requiring per-prompt judge validation. We disclose this distinction explicitly to avoid implying that the  $8 0 . 3 4 \%$  result carries the same panel-validated quality guarantee as the  $1 4 . 1 3 \%$  clean-regime and  $7 1 . 9 8 \%$  high-redundancy-regime measurements (Sections 4.5 and 4.5b).

*[página 24 do PDF](https://arxiv.org/pdf/2605.09611#page=24)*

$$M e r l i n \ P a p e r \ P o r t f o l i o$$

## 6. Conclusion

We measured byte-exact chunk-level deduplication across three operating regimes spanning corpus redundancy from clean academic benchmarks to production-realistic enterprise content to multi-turn conversational AI. On 22.2 million BeIR passages (clean academic), aggregate redundancy is 0.16 percent. On a constructed enterprise corpus (Wikipedia revisions, arXiv versions, StackExchange Q&A boilerplate, 1,526 chunks), reduction is 24.03 percent. On 5,000 public WildChat conversations (multi-turn cumulative history), aggregate reduction is 80.34 percent. Math-equivalence between the production engine and a Python set() reference was verified across 22.2 million passages with zero violations.

The contributions are four. First, a multi-vendor measurement of cost, latency, and quality consequences of byte-exact deduplication applied before prompt assembly across four production languagemodel APIs (Gemini 2.5 Flash, Claude Sonnet 4.6, Llama 3.3 70B via Groq, GPT-5.1). Second, a matched cross-vendor quality measurement at both ends of the redundancy spectrum: clean regime (n  $= 4 0 0$  per vendor,  $\ =$  1.148, 14.13\%\$ b y t e r e d u c t i o n , F l e i s s - k a p p a  $=0.775)$  a n d h i g h - r e d u n d a n c y\$ regime (n  $=$  200 per vendor,  ${ } ^ { - } = 3 . 5 1 3 , \ 7 1 . 9 8 \%$  byte reduction, Fleiss-kappa  $= \, 0 . 7 2 8 8 ) . \, \,$  Third, a three-regime empirical characterization that resolves the apparent contradiction between clean RAG benchmarks (where byte-exact deduplication has minimal effect) and production deployments (where it yields substantial savings): both observations are correct and the difference is explained by corpus redundancy. Fourth, a five-category human-in-the-loop noise-removal protocol applied to every panel-majority MATERIAL pair across both regimes; after noise removal, all four production vendors clear the strict  $&lt; 5 \%$  Wilson  $9 5 \%$  upper-bound MAT threshold in both regimes (post-audit UCLs  $1 . 4 0 \% - 3 . 2 5 \%$  clean and  $1 . 9 0 \%$  high-redundancy). The lossless safety claim is established across redundancy levels spanning  $1 3 . 9 \%$  to  $7 1 . 0 \%$  byte reduction.

The deduplication primitive itself is well-understood and decades old. What is new in this work is the empirical characterization of its effect on contemporary retrieval-augmented production pipelines across corpus-redundancy regimes, validated under a calibrated multi-judge quality protocol with cryptographic pre-registration via FreeTSA RFC 3161 timestamp. The math-equivalence with Python set() preserves academic reproducibility (any reviewer can verify the empirical findings using a public reference implementation at approximately 30 USD in OpenRouter API spend); the engineering contribution of an in-process deduplication engine with low-microsecond per-call latency is documented in the companion paper [29] covering the deterministic byte-exact deduplication implementation, deployment topology, and cross-architecture validation.

## Acknowledgments

The author thanks Toon Colson and Marloes De Craemer, co-founders at Corbenic AI, Inc., for operational support throughout this work. The author further thanks Gwen Le Tiran and Irène Balmès for the formative conversations that gave the author the confidence to pursue this line of research.

## References

*[página 25 do PDF](https://arxiv.org/pdf/2605.09611#page=25)*

$$M e r l i n \ P a p e r \ P o r t f o l i o$$

[2] H. Jiang et al. LLMLingua: Compressing Prompts for Accelerated Inference of Large Language Models. EMNLP 2023. arXiv:2310.05736. [3] Z. Pan et al. LLMLingua-2: Data Distillation for Efficient and Faithful Task-Agnostic Prompt Compression. ACL 2024. arXiv:2403.12968. [4] H. Jiang et al. LongLLMLingua: Accelerating and Enhancing LLMs in Long Context Scenarios via Prompt Compression. arXiv:2310.06839. [5] C. Kummer, L. Jurkschat, M. Färber, S. Vahdati. Prompt Compression in the Wild: Measuring Latency, Rate Adherence, and Quality for Faster LLM Inference. arXiv:2604.02985. [6] X. Lin, A. Ghosh, B. K. H. Low, A. Shrivastava, V. Mohan. REFRAG: Rethinking RAG-based Decoding. arXiv:2509.01092. [7] Y. Jiang, Y. Huang, L. Cheng, C. Deng, X. Sun, L. Mai. RAGBoost: Efficient Retrieval-Augmented Generation with Accuracy-Preserving Context Reuse. arXiv:2511.03475. [8] Y. Liu, Z. Jia, X. Gao, K. Xu, Y. Xiong. Rethinking Soft Compression in Retrieval-Augmented Generation: A Query-Conditioned Selector Perspective. arXiv:2602.15856. [9] K. Lee, D. Ippolito, A. Nystrom, C. Zhang, D. Eck, C. Callison-Burch, N. Carlini. Deduplicating Training Data Makes Language Models Better. ACL 2022. arXiv:2107.06499. [10] N. Carlini, D. Ippolito, M. Jagielski, K. Lee, F. Tramer, C. Zhang. Quantifying Memorization Across Neural Language Models. arXiv:2202.07646. [11] M. Nasr, N. Carlini et al. Scalable Extraction of Training Data from (Production) Language Models. arXiv:2311.17035. [12] I. Shilov, M. Meeus, Y.-A. de Montjoye. The Mosaic Memory of Large Language Models. Nature Communications, 2026. arXiv:2405.15523. [13] A. Z. Broder. On the Resemblance and Containment of Documents. SEQUENCES 1997. [14] A. Khan et al. LSHBloom: Memory-efficient, Extreme-scale Document Deduplication. arXiv:2411.04257. [15] A. Abbas, K. Tirumala, D. Simig, S. Ganguli, A. S. Morcos. SemDeDup: Data-efficient Learning at Web-scale through Semantic Deduplication. arXiv:2303.09540. [16] K. Tirumala et al. D4: Improving LLM Pretraining via Document De-Duplication and Diversification. NeurIPS Datasets and Benchmarks 2023. arXiv:2308.12284. [20] D. Lee, S.-w. Hwang, K. Lee, S. Choi, S. Park. On Complementarity Objectives for Hybrid Retrieval. ACL 2023, pages 13357-13368. [21] G. Penedo et al. The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale. NeurIPS 2024. arXiv:2406.17557. [22] European Union. Regulation 2024/1689: Artificial Intelligence Act, Article 12.

[17] Pinecone. Training Sentence Transformers with Multiple Negatives Ranking Loss. https://www.pinecone.io/lear sentence-transformers-multiple-negatives-ranking-loss/ [18] Milvus. MinHash LSH Index Documentation. https://milvus.io/docs/minhash\_lsh.md [19] Blockify. Solving RAG Accuracy Through Data Optimization. https://blockify.ai/

*[página 26 do PDF](https://arxiv.org/pdf/2605.09611#page=26)*

$$M e r l i n \ P a p e r \ P o r t f o l i o$$

 $[ 2 3 ]$  U.S. Securities and Exchange Commission.  $\textit { 1 7 }$  CFR  ${ \xi }$  240.17a-4:  $R e c o r d s \ t o \ b e \ p r e s e r v e d \ b y$  certain exchange members, brokers and dealers.

[24] A. Sellergren et al. MedGemma Technical Report. arXiv:2507.05201.

[25] A. Bondarenko, A. Viehweger. LLM Robustness Against Misinformation in Biomedical Question Answering. arXiv:2410.21330. [26] P. Islam et al. FinanceBench: A New Benchmark for Financial Question Answering. arXiv:2311.11944. [27] N. Guha et al. LegalBench: A Collaboratively Built Benchmark for Measuring Legal Reasoning in Large Language Models. NeurIPS 2023 Datasets and Benchmarks. arXiv:2308.11462. [28] J. R. Landis, G. G. Koch. The Measurement of Observer Agreement for Categorical Data. Biometrics 33(1):159-174, 1977. [29] Sietse Schelpe. Merlin: Deterministic Byte-Exact Deduplication for Lossless Context Optimization in Large Language Model Inference. Companion paper, arXiv ID pending.

## Appendix A: Run Identifiers and Reproducibility

Per-call telemetry is archived under run identifiers fixing the precise version of each benchmark. The runs referenced in Section 4 are dated  $2 5$  April 2026 (initial n  $=$  200, exploratory baseline),  $5$  May 2026 (extended  $\mathrm { n } = 4 0 0$  clean regime, pre-registered), and 5 May 2026 (multi-source RAG validation on 22.2 million BeIR passages, pre-registered). The n  $= 4 0 0$  and BeIR runs postdate the FreeTSA RFC 3161 pre-registration anchor of 2026-05-05 11:28 RDT; the  $\mathrm { n } = 2 0 0$  baseline predates the anchor by ten days and is reported transparently as exploratory.

Reproducibility kit references: - Public benchmarks: rag-mini-wikipedia, 6 BeIR datasets (NQ, HotpotQA, TriviaQA, FEVER, SciFact, MSMARCO), allenai/WildChat-1M - Constructed enterprise corpus: Wikipedia revision history, arXiv version pages, Stack Exchange API - Pre-registration document SHA-256: 5575836967fe1a149b63a7fa63a1b3d11d598fb71343e2e19a546e680f4a3294 - Cost: approximately 30 USD in OpenRouter API spend for the full reproduction sweep on the clean regime - Hardware for measured numbers: Intel Core Ultra 9 285H, 16 cores, 64 GB DDR5, Windows 11 build 26200, AVX2 active

Verification of the pre-registration anchor:

openssl ts -verify \

-in extension\_n400\_protocol.md.tsr \ -data extension\_n400\_protocol.md \ -CAfile freetsa\_cacert.pem \ -untrusted freetsa\_tsa.crt

Expected output: Verification: OK
