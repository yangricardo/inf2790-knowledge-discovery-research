---
titulo: "Sharma-2024-og-rag"
title: "OG-RAG: ontology-grounded retrieval-augmented generation for large language models"
sidebar_label: "Sharma-2024-og-rag"
type: Extracted Text
resource: "https://arxiv.org/pdf/2412.15235"
sources:
  - resource: "https://arxiv.org/pdf/2412.15235"
  - resource: "https://arxiv.org/abs/2412.15235"
  - resource: "https://doi.org/10.18653/v1/2025.emnlp-main.1674"
  - resource: ../referencias-pdf/Sharma-2024-og-rag.pdf
  - resource: ../fichas-de-leitura/Sharma-2024-og-rag.md
generated:
  by: pdf_para_markdown.py
  at: 2026-11-18
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2412.15235"
pdf-local: ../referencias-pdf/Sharma-2024-og-rag.pdf
pdf-versionado: nao
pdf-drive: "https://drive.google.com/file/d/1KcLOyKEbGCePVspUUCqdauzpwYUHcfmJ/view"
url-inferida: nao
sha256-pdf: 2d468b9505eed20a5c8e4dfa3d2fdd749c98da42bc7cd9418ea2f330d21d626b
paginas: 22
paginas-com-texto: 22
imagens-unicas: 0
paginas-com-tabela-em-colunas: []
tabelas-html: 12
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-11-18
ficha: ../fichas-de-leitura/Sharma-2024-og-rag.md
---

# OG-RAG: ontology-grounded retrieval-augmented generation for large language models

> **PDF original:** [https://arxiv.org/pdf/2412.15235](https://arxiv.org/pdf/2412.15235) · **DOI:** [https://doi.org/10.18653/v1/2025.emnlp-main.1674](https://doi.org/10.18653/v1/2025.emnlp-main.1674) · **Página do artigo:** [https://arxiv.org/abs/2412.15235](https://arxiv.org/abs/2412.15235) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Sharma-2024-og-rag.pdf` · **Cópia no Drive (acesso restrito):** [abrir](https://drive.google.com/file/d/1KcLOyKEbGCePVspUUCqdauzpwYUHcfmJ/view) · **Ficha de leitura:** [Sharma-2024-og-rag.md](../fichas-de-leitura/Sharma-2024-og-rag.md) · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (22 páginas); 12 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/2412.15235#page=1)*

## OG-RAG: ONTOLOGY-GROUNDED RETRIEVAL-AUGMENTED GENERATION FOR LARGE LANGUAGE MODELS

A PREPRINT

Kartik Sharma, Peeyush Kumar, Yunqing Li

Microsoft Research

Seattle

December 23, 2024

$$\mathbf { A B S T R A C T }$$

This paper presents OG-RAG, an Ontology-Grounded Retrieval Augmented Generation method designed to enhance LLM-generated responses by anchoring retrieval processes in domain-specific ontologies. While LLMs are widely used for tasks like question answering and search, they struggle to adapt to specialized knowledge, such as industrial workflows or knowledge work, without expensive fine-tuning or sub-optimal retrieval methods. Existing retrieval-augmented models, such as RAG, offer improvements but fail to account for structured domain knowledge, leading to suboptimal context generation. Ontologies, which conceptually organize domain knowledge by defining entities and their interrelationships, offer a structured representation to address this gap. OG-RAG constructs a hypergraph representation of domain documents, where each hyperedge encapsulates clusters of factual knowledge grounded using domain-specific ontology. An optimization algorithm then retrieves the minimal set of hyperedges that constructs a precise, conceptually grounded context for the LLM. This method enables efficient retrieval while preserving the complex relationships between entities. OG-RAG applies to domains where fact-based reasoning is essential, particularly in tasks that require workflows or decision-making steps to follow predefined rules and procedures. These include industrial workflows in healthcare, legal, and agricultural sectors, as well as knowledge-driven tasks such as news journalism, investigative research, consulting and more. Our evaluations demonstrate that OG-RAG increases the recall of accurate facts by 55% and improves response correctness by  $4 0 \%$  across four different LLMs. Additionally, OG-RAG enables  $3 0 \%$  faster attribution of responses to context and boosts fact-based reasoning accuracy by 27% compared to baseline methods.

Keywords Retrieval Augmented Generation, Knowledge Graphs, Factual Deduction, Context Attribution, Ontology Grounded Retrieval

arXiv:2412.15235v1 [cs.CL] 12 Dec 2024

## 1 Introduction

Large language models (LLMs) have advanced the capabilities of question-answering systems, search engines, and taskoriented chatbots [Perplexity, 2024, ChatGPT, 2024, Achiam et al., 2023]. However, they face significant challenges with fact-based adaptation, particularly in domains that rely on precise, domain-specific data [Cascella et al., 2023, Thirunavukarasu et al., 2023, Singhal et al., 2023, Guha et al., 2024, Wang et al., 2024, Balaguer et al., 2024]. Consider a precision agriculture system where real-time changes in soil moisture and weather data must influence irrigation decisions. A general-purpose LLM might suggest irrigation plans based on broad knowledge but fail to account for specific soil conditions or plant requirements in that region. This lack of adaptability means the LLM’s recommendation could be inaccurate, potentially leading to overwatering or under-irrigation, which can harm crops. Such scenarios highlight a core limitation: the inability of LLMs to reliably adapt to domain-specific decision-making, where accuracy and specialized knowledge are paramount [Rudin, 2019, Sharma et al., 2020].

To overcome these limitations, off-the-shelf LLMs can be either fine-tuned for specific domains [Bommasani et al., 2021] or paired with external tools or documents [Lewis et al., 2020, Zhuang et al., 2023, Schick et al., 2024].

*[página 2 do PDF](https://arxiv.org/pdf/2412.15235#page=2)*

<table>
<tr><td>A</td><td>tions [9, 18, 27]</td></tr>
</table>

<table>
<tr><th>Domain-agnostic</th><th></th></tr>
<tr><td>retrieval</td><td></td></tr>
<tr><td></td><td>Hard to attribute</td></tr>
<tr><td></td><td>Can ’t deduce</td></tr>
<tr><td>uous chunks</td><td>response to new facts</td></tr>
<tr><td>ary clustering)</td><td>context</td></tr>
<tr><td>Releva Query</td><td>n</td></tr>
<tr><td></td><td>Better factual</td></tr>
<tr><td></td><td>deduction</td></tr>
<tr><td>Fact-based retrieva</td><td>Easy and fast</td></tr>
<tr><td>through ontologies</td><td>context attribution</td></tr>
<tr><td>d</td><td></td></tr>
</table>

Figure 1: Comparison of the proposed OG-RAG with existing retrieval-augmented generation (RAG) solutions.

However, fine-tuning is computationally expensive and requires extensive data curation, making it a less practical solution [Balaguer et al., 2024, Ovadia et al., 2023]. On the other hand, retrieval-based approaches, such as RAG Lewis et al. [2020], Sarthi et al. [2024], Zhang et al. [2024], Borgeaud et al. [2022], Karpukhin et al. [2020], Edge et al. [2024], use domain-agnostic embeddings to retrieve query-relevant information from domain-specific documents and use the retrieved information for answering. Although promising, these methods fail to capture the deep conceptual relationships and nuanced facts required for accurate domain-specific retrieval.

Each domain organizes its knowledge and terminology in distinct ways, which cannot be generalized across different fields [Mernik et al., 2005]. For example, in industrial workflows, facts and relationships are carefully curated and structured into domain-specific frameworks, while in knowledge work and investigative research, ontologies serve as templates for organizing and analyzing facts and concepts [Jackson, 1990, Guarino et al., 2009]. Current LLMs struggle to adapt to these diverse structures, limiting their accuracy and effectiveness in specialized domains. Another major issue is that users often struggle to trace generated responses back to the relevant context. Furthermore, many specialized domains follow strict procedural rules, and the current techniques fail to reliably deduce accurate conclusions based on this established domain knowledge. This gap presents a major challenge to the wider applicability of LLMs in specialized workflows.

In this paper, we present OG-RAG (Ontology-Grounded Retrieval Augmented Generation) that bridges this gap of existing LLMs by integrating domain-specific ontologies for fact-based adaptation. Ontologies, which define key entities and their relationships within a domain, provide structured representation that is essential for adapting to complex and evolving information landscapes. As shown in Figure 1, OG-RAG leverages these ontologies to enhance LLM responses by grounding retrieval within structured domain knowledge, leading to improved response accuracy, supporting flexible fact-based adaptation, and enabling verifiable context attribution. A key feature of OG-RAG is its use of hypergraph representations of domain documents, which is a more sophisticated and multi-faceted way to model relationships than traditional retrieval approaches. Each hyperedge in the hypergraph represents a collection of related factual knowledge based on the corresponding ontology. Using a greedy algorithm, the engine retrieves a minimal set of hyperedges for a given query that forms a compact context for the LLM. Unlike traditional retrieval approaches, this method effectively distills complex relationships and domain-specific knowledge into a structured context, adapting LLMs to generate context-aware responses without adding significant computational overhead.

OG-RAG applies to a wide set of domains where fact-based adaptation is essential. These include industrial workflows in healthcare, legal, and agricultural sectors, as well as knowledge work such as news journalism, web based investigative research, consulting, and more. Our evaluations of OG-RAG within the agriculture and news domains demonstrate that OG-RAG increases the recall of accurate facts by 55%, and improves the overall correctness of generated responses by 40% across four different LLMs. Our user study shows that attributing LLM responses to the context retrieved by OG-RAG is  $3 0 \%$  faster and better. Finally, in a fact-based reasoning task, we find that LLM responses are  $2 7 \%$  more

*[página 3 do PDF](https://arxiv.org/pdf/2412.15235#page=3)*

correct when applying pre-defined rules over OG-RAG’s context compared to other methods. These results highlight OG-RAG’s effectiveness in providing more reliable, fact-based answers in specialized workflows.

## 2 Related Work

Fine-tuning. One approach to overcome the limitations of LLMs is fine-tuning on domain-specific data [Bommasani et al., 2021]. Fine-tuning allows models to adapt to the nuances of a specific domain by retraining the model on specialized datasets. However, this method is computationally expensive, requiring significant resources and extensive data curation, which makes it impractical for many real-world applications [Kumar et al., 2022]. OG-RAG addresses this shortcoming by eliminating the need for costly fine-tuning through retrieval-based solutions.

Hallucination mitigation. LLMs are prone to generating hallucinations, i.e., outputs that are factually incorrect or irrelevant to the input [Ji et al., 2023a]. These hallucinations are especially problematic in domains that require precision, such as scientific research or industrial workflows [Thirunavukarasu et al., 2023]. Existing systems have attempted to mitigate hallucinations through post-generation correction methods and factuality checks, but these often require additional layers of computation and are not foolproof [Ji et al., 2023b, Madaan et al., 2024, Welleck et al., 2024]. OG-RAG reduces hallucinations by transforming data-mapped ontologies into hypergraphs and uses optimized retrieval of relevant fact clusters, ensuring LLM responses are grounded in domain-specific facts.

Retrieval methods In addition to the traditional retrieval augmented generation (RAG) [Lewis et al., 2020], graph-based approaches have also been proposed. These include GraphRAG [Edge et al., 2024], RAPTOR [Sarthi et al., 2024], and other knowledge graph-based frameworks such as Langchain [lan] and Neo4J [neo]. They have advanced LLM performance by leveraging structured knowledge graphs to organize and retrieve contextually relevant information. GraphRAG excels in semantic clustering by organizing entities and relationships, allowing for more efficient handling of complex queries, while RAPTOR uses a hierarchical structure for multi-level abstraction, improving contextual understanding across large documents. However, these approaches rely on ad-hoc extraction of entities and domainspecific information, often without grounding in domain expertise. This results in overly complex workflows for generating the correct structured representation, while still leaving significant gaps in precision. It also leads to weaker context attribution, making it more difficult to trace conclusions back to relevant facts. Improving on these approaches, OG-RAG’s hyperedge construction offers a compact fact representation that enhances transparency through better context attribution, while its hypergraph retrieval mechanism selects optimal fact clusters precisely tailored to the query. Attribution. To enhance the interpretability and reliability of the LLM responses, it is important to attribute their generation to trustworthy sources. One way is to generate text with citations but prior work has shown limitations of existing zero-shot approaches [Gao et al., 2023] and specially-trained models [Khalifa et al., 2024]. Furthermore, other forms of attribution are also explored since citations require users to search over a full page to verify the claims in the generated response, which is undesirable. Thus, locally-attributable methods [Slobodkin et al., 2024] and human-in-the-loop Kamalloo et al. [2023] strategies have also been proposed. While these approaches provide sentence-level attribution, complementary benefits can be achieved through interpretable RAG contexts. OG-RAG provides easy-to-attribute contexts that require only a little effort from the users to trace the generation of the response.

Deductive reasoning. Traditional rule-based reasoning systems provide interpretable and easily controllable ways to deduce novel conclusions from a given input [Jackson, 1990, Saparov et al., 2023]. However, they lack the flexibility and generalization capabilities of neural models like LLMs. On the other hand, LLMs are prone to arbitrary hallucinations in deductive reasoning, which can be problematic in structured workflows [Wang et al., 2024, Saparov et al., 2023]. OG-RAG combines the structured precision of fact-based reasoning with neural flexibility by anchoring unstructured text to domain-specific vocabulary, enabling LLMs to more effectively apply domain-specific rules while maintaining scalability across multiple domains.

## 3 Summary of Key Contributions

This paper presents several key contributions that address the challenges of fact-based reasoning and hallucination reduction in large language models (LLMs):

• Fact-based Context Retrieval Enabling Domain Adaptation: OG-RAG is a novel framework that integrates domain-specific ontologies into the LLM retrieval process, facilitating precise, fact-based adaptation across domains. OG-RAG achieves this through two core mechanisms: (a) formalization of facts by transforming data-mapped ontologies into a hypergraph, and (b) using an optimization-based hypergraph retrieval to extract compact clusters of facts that precisely align with domain-specific queries, resulting in more contextually accurate responses.

*[página 4 do PDF](https://arxiv.org/pdf/2412.15235#page=4)*

<table>
<tr><th></th><th>JS335, 00</th></tr>
<tr><td>Flattened Hypergraph Documents</td><td></td></tr>
</table>

Figure 2: OG-RAG: Ontology-Grounded Retrieval-Augmented Generation

• Factual Deduction: OG-RAG enables factual deduction by leveraging domain-adapted facts to infer conclusions based on established knowledge and relationships. This enables the system to generate accurate, domain-specific conclusions dynamically, improving reasoning over complex factual contexts and enhancing the precision of LLM responses.  
• Improved Context Attribution: OG-RAG enhances response verification by providing precise, fact-based context attribution. This enables both humans and machines to accurately trace conclusions back to their underlying facts, ensuring reliable and transparent fact-checking in domain-specific queries.

Section 6 presents extensive evaluations to support each of the enumerated contributions.

## 4 OG-RAG

Ontology Grounded Retrieval Augmented Generation (OG-RAG) is a novel framework which integrates ontologies—formal representations of domain-specific concepts and their relationships—into the retrieval process. Unlike existing retrieval-augmented generation (RAG) systems or other ontology based approaches, which rely on generalpurpose embeddings or ad-hoc context generation without grounding in domain expertise, OG-RAG leverages ontologydriven hypergraph retrieval to dynamically adapt LLMs to structured knowledge bases and complex domain-specific queries. Figure 2 shows the high-level pipeline of the proposed method while we describe each component in more detail below.

## 4.1 Hypergraph Construction

The first part includes mapping the general domain-specific documents  $\mathcal { D }$  onto a given ontology  $\mathcal { O }$  and converting the available information into a usable format for retrieval.

## 4.1.1 Ontology

Different domains organize decision-making by following specific rules and procedures tailored to their unique workflows. In agriculture, for instance, factual information is organized differently depending on the task. Crop cultivation relies on facts like soil quality, weather patterns, and pest management strategies, where decisions follow a series of steps based on phenotype and environmental data. On the other hand, agricultural budgeting uses the same foundational facts—such as farm size or crop type—but applies them through financial models and cost projections, which require a different decision-making framework.

An ontology is a formal representation of key entities and their relationships within a domain. For example, in the agriculture domain, entities like crops, soil, and weather conditions are defined, along with relationships such as "crop is grown in a region" or "soil has moisture level." By defining these entities and relationships, the ontology provides a consistent and clear framework for organizing domain knowledge [Guarino et al., 2009, Jackson, 1990]. It differs from taxonomy or classifications as it allows for richer relationships between entities that need not be hierarchical. More formally,

*[página 5 do PDF](https://arxiv.org/pdf/2412.15235#page=5)*

$\mathbf { D e f i n i t i o n 1 }$  (Ontology)  $A n \; o n t o l o g y \; \mathcal { O } \subseteq \mathcal { S } \times ( \mathcal { S } \cup \{ \phi \} ) \; c o n s i s t s \; o f \; a \; s e t \; o f \; t r i p l e s \; t h a t \; r e l a t e \; a \; s e t \; o f e n t i t i e s$  S using a set of attributes A, where (s, a, v) ∈ O denotes that the subject entity s has an attribute a, and the value  $v : = v _ { \mathcal { O } } ( s , a ) \ i s \ e i t h e r .$ 

• Another entity s ′ ∈ S, or  
• An unspecified domain value, denoted by ϕ.

Here, v := vO(s, a) represents the value of the attribute a for entity s, which is either another entity within the ontology or an undefined (unspecified) text or data.

For example, consider a subject entity  $s =$  ’Crop’’, that can have the attribute  $a _ { 1 } = { } ^ { \cdot } { \mathrm { i s } }$  grown in’, which maps it to another object entity  $v _ { \mathcal { O } } ( s , a _ { 1 } ) = s ^ { \prime } =$  ’’Crop Region’’. Additionally, the same entity  $s$  can have another attribute  $a _ { 2 } =$  “has name”, which maps it to an arbitrary text, denoted as vO(s, a2) = ϕ, indicating that this value is unspecified and can be any relevant text or name in the domain.

Extracting factual information from domain-specific documents D is challenging due to their specialized language and often underspecified structure. Moreover, relevant facts are frequently scattered across various unrelated documents. An ontology O provides a structured way to organize key terms and their relationships within a domain.

To address this, we propose leveraging the explicit relationships defined in the ontology to extract factual information from these documents. We claim that since domain-specific facts are often grounded in the underlying ontology, enforcing these relationships can help enrich and disambiguate the information contained in the documents. In particular, we use the documents to find values for attributes by extracting relevant domain-specific text or values from the documents themselves  $( i . e . ,$  when  $v _ { \mathcal { O } } ( s , a ) = \phi ) .$  Since domain-specific documents may contain a variety of facts, this value assignment does not have to be unique across all documents. Instead, different parts of the documents may provide distinct yet valid text/data value related to the same ontology entity.

Therefore, we model the extracted information  $\mathcal { I } : = \mathcal { D } ( \mathcal { O } )$  using a set of self-contained  $f a c t u a l - b l o c k s \ F \in { \cal D } ( { \cal O } ) ,$  where each  $f a c t u a l - b l o c k \ F$  consists of relationships that map ontology entities to either a unspecfied domain text  $\in \mathcal { V }$  or another entity within the same factual-block  $F .$  More formally,

Definition 2 (Ontology-mapped data) Ontology-mapped data I := D(O) is information derived from the documents D using the ontology O. It consists of a set of factual-blocks, where each factual-block F represents a set of ontology  $r e l a t i o n s h i p s . ~ F o r ~ a n y ~ r e l a t i o n s h i p ~ ( s , a , v ) \in F , ~ t h e ~ v a l u e ~ v ~ i s ~ d e r i v e d ~ a s f o l l o w s : ~ I f v a l u e ~ v _ { O } ( s , a ) = \phi ~ t h e n ~ v \in \mathcal { V } i s$   $e x t r a c t e d f o m \ t h e \ d o c u m e n t \ t e x t ; \ o t h e r w i s e \ v = v _ { \cal O } ( s , a ) \ i s \ t h e \ v a l u e \ p r o v i d e d \ b y \ t h e \ o n t o l o g y .$ 

Thus, ontology-mapped data represents self-contained and ontology-grounded information extracted from domainspecific documents.  ${ }$  For example, a factual-block  $F$  might represent that: a term  $s \, = \, { } ^ { \mathrm { ~ s ~ } } \mathrm { ~ c ~ o p ’ }$  v(s, a1) =“Soybean” is a2 = “is grown in” v(s, a2) = ( s ′ =“Crop Region”, which a3 = “has a name” of v(s ′ , a3) = “Northwest Region” ).

We can apply various pattern-matching heuristics, rule-based strategies, or embedding similarity to generate this ontology-mapped data [Otero-Cerdeira et al., 2015, Jackson, 1990]. However, with the powerful capabilities of LLMs, we leverage their natural language understanding capabilities to map these ontology entities to corresponding document text more effectively [Babaei Giglou et al., 2023]. We perform this task by prompting the LLM to generate the mapped information in JSON-LD format. The complete prompt is provided in Appendix B.1.

One limitation of this method is that domain-specific ontologies may not always be available or sufficiently comprehensive. To address this, we are developing an ontology learning method that can automatically generate a robust baseline ontology. This provides domain experts with a starting point, making it easier for them to edit and refine an existing ontology rather than building one from scratch. Additionally, in many fields, rich pre-existing ontologies are already available due to decades of research in data modeling and ontology development, which can be directly leveraged by this method. The details of this work are beyond the scope of the current paper, so we omit them.

## 4.1.2 Hypergraph Transformation

Due to the nested structure of the definitions in the factual-block  $F \in { \mathcal { D } } ( { \cal O } ) ,$  directly processing the information in these blocks is challenging. The combinatorial nature of the multi-layered relationships and dependencies make it difficult to efficiently extract or attribute information, which hampers our goal of providing compact and accurate context attribution. To address this, we flatten the structure so that each factual-block  $F$  in the ontology-mapped data  $\mathcal { I }$  is converted into a set of flattened factual-blocks  $\overline { { F } } ,$  making the information easier to handle without significant loss of detail. Algorithm 1 outlines the flattening process, which is also illustrated in Figure 2.

*[página 6 do PDF](https://arxiv.org/pdf/2412.15235#page=6)*

## Algorithm 1 Flattening a factual block

 $\mathbf { R e q u i r e : \ F a c t u a l \ b l o c k \ F , }$  Concatenation operator  $\oplus .$   $\mathbf { E n s u r e : \ A }$  set of flattened factual-blocks  $\overline { { F } } \gets$  FLATTEN(F) flattens any nested information present in  $F .$  1:  $\textbf { p r o c e d u r e }$  FLATTEN(F) 2:  $\overline { { F } } \gets \{ \}$  3: F0 ← {(s ⊕ a, v) : (s, a, v) ∈ F, v ∈ V,(s ′ , a′ , s) ∈/ F}. 4:  $\overline { { F } } \gets \overline { { F } } \cup \{ \overline { { F } } _ { 0 } \} .$  ▷ no dependencies, can be directly flattened 5:  $\mathbf { f o r } \ ( s , a , s ^ { \prime } ) \in F \backslash \overline { { F } } _ { 0 } \ \mathbf { d o } .$  6: 7: 8: if s ′ ∈ S then Fs ′ ← F0 ∪ {(s ⊕ a ⊕ s ′ ⊕ a ′ , v′ ) : (s ′ , a′ , v′ ) ∈ F}.  $\overline { { F } } \gets \overline { { F } } \cup \operatorname { F L A T T E N } ( F _ { s ^ { \prime } } ) .$  9: end if  $\triangleright$  flatten nesting of  $s ^ { \prime }$  10: 11: end for return F 12: end procedure

We define each flattened factual-block as a hyperedge  $e \in { \mathcal { E } } ,$  where a hyperedge  $e$  connects multiple hypernodes  $\{ n _ { i } \in \mathcal { N } \} ,$  where each hypernode  $n _ { i } \in \overline { { F } }$  is a primitive set in the flattened-block that can be represented as a key-value pair. Importantly, this flattening process maintains the integrity of the information without introducing data loss. This allows OG-RAG to capture multi-dimensional relationships between facts, unlike simpler graph-based models that only handle pairwise connections. We can now convert the extracted information from the ontology into a more structured hypergraph, defined as follows:

Definition 3 (Hypergraph) A hypergraph H := (N , E) consists of hypernodes N and hyperedges E, such that each hyperedge e ∈ E is a set of nodes with arbitrary length. Defining P(X) as the power set of X and LX as the set that is formed by concatenating the strings within each element of the set X, we have the hyperedges E ⊆ P(N ) and the  $h y p e r n o d e s \mathcal { N } \subseteq [ \bigoplus \mathcal { P } ( \mathcal { S } \times \mathcal { A } ) ] \times \vec { \nu } , \, w h e r e \times i s \ t h e \ c a r t e s \tilde { u } n \, p r o d u c t .$ 

Thus, the set of all flattened factual-blocks extracted from the ontology-mapped documents I thus can be seen as a hypergraph. We call this simply H(I). With this definition, a hypernode is essentially a key-value pair and we declare a hyperedge to be a true fact grounded in domain-specific data. Mathematically,

Definition 4 (Fact) A fact is a logical assertion between two entities - subject and object, through a functional attribute, which can be evidentially verified to be either true or false. Formally, it can be expressed as a logical assertion that  $c a n \; b e \; v e r i f i e d \; t o \; h a v e \; a \; v a l u e \; o f \; T u e \; o r \; F a l s e . \; F o r \; e x a m p l e , \; c o n s i d e r \; t h e \; a s s e r t i o n : \; h a s C r o p Y i e l d ( F a r m \; A ) = 5 0 0$  tons, where hasCropYield is the functional attribute mapping a farm (subject) to a crop yield (value), and which can be evidentially verified to be either True or False.

Therefore, in OG-RAG a hyperedge can be viewed as a representation of a complex fact. Without loss of generality, consider two hypernodes,  $n _ { 1 } ( s _ { 1 } \oplus a _ { 1 } , v _ { 1 } ) = ( \mathrm { C r o p }$  has name, Soybean) and  $n _ { 2 } ( p _ { 2 } \in \mathbb { P } ( \mathcal { S } \times \mathcal { A } ) , v _ { 2 } ) = ( C r o p h a s$  growing zone CropGrowingZone with name, Northwest) forming an hyperedge  $e = ( ( C r o p h a s n a m e , S o y b e a n ) , ( C r o p$  has growing zone CropGrowingZone with name, Northwest)) can be represented as a simplified fact:

$$\ h a s G r o w i n g Z o n e ( C r o p$ has name Soybean) $= N o r t h w e s t ,$$

which can be evidentially verified to be True or False.

In this way, the OG-RAG hypergraph construction enables a compact and accurate representation of facts that are adapted to the specific domain. This structure facilitates fact verification by allowing users to inspect the hyperedges, which encapsulate the relationships and dependencies between entities.

## 4.2

## Hypergraph-based retrieval

With the hypergraph constructed on domain-specific information, i.e., H(I(D, O)), OG-RAG is now ready to retrieve relevant context based on user query Q that can support the LLM in generating accurate, domain-specific responses.

*[página 7 do PDF](https://arxiv.org/pdf/2412.15235#page=7)*

## Algorithm 2 Ontology-grounded Retrieval Augmented Generation

 $\mathbf { R e q u i r e : }$  Query  $Q ,$  Domain-specific Ontology  $\mathcal { O } ,$  Documents  $\mathcal { D } ,$  Sentence embedding function Z, LLM  $\mathcal { M } _ { 0 } ,$  Maximum length  $L$ 

Ensure: Retrieved context CH(Q) is grounded in the ontology and relevant to the query

 $\triangleright$  See Definition 2

3:  $\qquad \mathcal { H } ( \mathcal { I } ) \gets$  Hypergraph with edges  $\bigcup _ { F \in \mathcal { I } }$  FLATTEN(F).

1: procedure OG-PREPROCESS(O, D,M0) 2: I ←LLM M0(Ontology Map (D, O)

4: end procedure 5: procedure OG-RETRIEVE(Q, H(I), Z, k, L) NS(Q) ← top-k arg max(s,a,v)∈N ⟨Z(s ⊕ a), Z(Q)⟩. 6:  $\qquad \mathcal { N } , \mathcal { E } \gets$  nodes and edges of the hypergraph  $\mathcal { H } ( \mathcal { I } ) .$  7:  $8 : \qquad \mathcal { N } _ { V } ( Q ) \gets \mathrm { t o p - k } \arctan _ { ( s , a , v ) \in \mathcal { N } } \langle \mathbf { Z } ( v ) , \mathbf { Z } ( Q ) \rangle .$   $9 : \qquad \mathcal { N } ( Q ) \gets \mathcal { N } _ { S } ( Q ) \cup \mathcal { N } _ { V } ( Q ) .$  10: 11: 12: 13:  $\mathcal { C } _ { \mathcal { H } } ( Q ) \gets \{ \bar { \} }$   $\textbf { w h l e } ( | \mathcal { N } ( Q ) | > 0 ) \vee ( | \mathcal { C } _ { \mathcal { H } } ( Q ) | &lt; L ) \mathbf { d o }$   $\quad \mathcal { C } _ { \mathcal { H } } ( Q ) \leftarrow \mathcal { C } _ { \mathcal { H } } ( Q ) \cup \operatorname { a r g m a x } _ { e \in \mathcal { E } } | \{ n \in \mathcal { N } ( Q ) : n \in e \} |$  end while 14:  $\mathrm { ~ \bf ~ r e t u r n ~ } \mathcal { C } _ { \mathcal { H } } ( Q )$  15: end procedure

## 4.2.1

## Relevant Nodes

We first identify the set of hypernodes relevant to a given query. Using Definition 3, a hypernode  $n \in \mathcal { N }$  can be represented as a key-value pair that comes from the elements in the sets S, A, V. A hypernode can then be considered relevant to a query if: (1) the query pertains to an attribute a of the term s, or (2) the query focuses on an object with specific values v. In other words, a hypernode is relevant if either the similarity between the key (representing concatenated entities and attributes) and the query  $Q$  is high, or the similarity between  $v$  (the value) and the query  $Q$  is high. OG-RAG finds two sets of query-relevant hypernodes: NS(Q) and NV (Q) to represent the two sets respectively. In particular,  $\mathcal { N } _ { S } ( Q )$  denotes the top  $k$  hypernodes with the highest similarity between their attributed term,  $1 . e . , \, s \oplus a$  and the query  $Q$  in the vector space  $\mathbf { Z } .$  Similarly,  $\mathcal { N } _ { V } ( Q )$  represents the top  $k$  hypernodes with the highest similarity between their value  $v$  and the query  $Q .$  Thus, for each query, we extract  $2 \cdot k$  relevant hypernodes.

## 4.2.2

## Relevant Hyeredges as Context

We form the relevant context as the set of hyperedges  $\mathcal { C } _ { \mathcal { H } } ( Q ) \, \subset \, \mathcal { E }$  that minimally cover the relevant hypernodes,  $\mathcal { N } ( Q ) = \mathcal { N } _ { S } ( Q ) \cup \mathcal { N } _ { V } ( Q ) .$  This is formulated as an optimization problem and solved in a greedy manner. Since the objective of minimizing the number of hyperedges is linear under a matroid constraint, the solution can be shown to be optimal IKorte et al., 2011l. Specifically, we maintain a dictionary that maps each hypernode  $n \in \mathcal { N }$  to the set of hyperedges that it is a part of,  $i . e . , \, \mathcal { E } ( n ) ,$  where  $e \in \mathcal { E } ( n ) \ \implies n \in e .$  In each iteration, we add the hyperedge that covers the largest number of uncovered nodes to the context and remove those nodes from further consideration. This process is repeated until either we have L hyperedges or all the relevant nodes are covered. In this way, the context is constructed as a collection of up to L hyperedges representing facts relevant to the given query. By organizing information into hyperedges, OG-RAG is able to group related facts together, ensuring that the retrieved context is both compact and comprehensive, capturing all necessary facts to support accurate LLM responses, while optimizing for efficiency.

## 4.2.3

## Retrieval-Augmented Generation

Finally, given a user query Q and the relevant context as found above, we prompt the LLM M to use this context to answer the query as  $\mathcal { M } ( \mathcal { P } ( Q , \mathcal { C } _ { \mathcal { H } } ( Q ) ) ,$  where  $\mathcal { P }$  denotes the corresponding textual prompt:

Given the context below, generate the answer to the given query. Note that the context is provided as a list of valid facts in a dictionary format.

*[página 8 do PDF](https://arxiv.org/pdf/2412.15235#page=8)*

## 4.3 Complexity Analysis

Algorithm 2 outlines the full procedure of the proposed method which consists of two main components: (1) OG- PREPROCESS, applied to the set of documents once, and (2) OG-RETRIEVE, used to retrieve the relevant context for each query.

## 4.3.1 Query Complexity

Assume the context size for the LLM  $\mathcal { M } _ { 0 }$  is  $N _ { C } .$  The ontology  $\mathcal { O } ,$  which can be written in a JSON-LD or textual format, has a length |O|, where the attributes are mapped to their corresponding ranges in the natural language vocabulary. OG-PREPROCESS phase may involves several LLM calls depending on the number of document chunks, specifically,  $( | \mathcal { D } | + | \mathcal { O } | ) / N _ { C }$  number of calls. We do not make any additional LLM calls during the querying time in the OG-RETRIEVE procedure.

## 4.3.2 Time Complexity

We ignore the time taken by LLM calls while calculating the time complexity, as this is accounted for under query complexity. Thus, the time complexity of the OG-PREPROCESS step only involves the hypergraph transformation by flattening the mapped data. Let us assume we have |I| factual-blocks derived from the documents, and each factual-bloc\bar{k}\$ h a s a m a x i m u m l e n g t h o f  $|F|_{max}=O(|\mathcal{O}|).$  W e c o n s i d e r t w o c a s e s : ( 1 ) M i n i m a l  $\mathbf{or}$  N e s t i n g : I n t h i s\$ case, the time complexity is determined by step  $4$  in the algorithm, leading to a complexity of  $O ( | { \cal O } | | { \cal I } | ) ,$  (2)  $\mathbf { M a x i m u m }$   $\mathbf { N e s t i n g : }$  In this scenario, step  $4$  may result in an empty set. Thus, each factual-block  $F$  can be recursively flattened  $\log | \mathcal { O } |$  times while searching through the entire set, leading to a time complexity of  $O ( | \mathcal { I } | | \mathcal { O } | ) .$ 

## 4.3.3 Space Complexity

The only storage required is for the hypergraph structure H(I), which is directly proportional to the number of  $\mathrm { h y p e r e d g e s ~ } | \mathcal { E } | = | \overline { { \mathcal { I } } } | .$ 

## 5 Experimental Setup

Datasets. We evaluate OG-RAG across two distinct domain categories that involve specialized workflows: (a) Industrial workflows, with a focus on the agriculture domain, where precise, data-driven decisions are critical for crop management and resource allocation, and (b) Knowledge work, where we evaluate it on research and analysis tasks in the news domain. We avoid general domains like Wikipedia to mitigate potential data contamination in LLM training. For the agriculture domain, we utilize two proprietary high-quality datasets comprising of 85 documents prepared by agriculture experts, focusing on the crop cultivation of Soybean and Wheat in India. For the news domain, we use the publicly available dataset from Multi-hop RAG [Tang and Yang, 2024], filtered for 149 long-form articles (each over 2,000 words) focused on multi-faceted, complex news stories requiring detailed, contextually rich analysis. Please refer to Appendix A for exemplary excerpts from the datasets.

Ontology. We use a semi-automated approach to construct the ontology for both domains, which reflects the broader applicability of OG-RAG in specialized workflows. For the agriculture domain, the ontology was generated using a proprietary ontology learning module, which was then reviewed and verified by multiple experts specializing in crop cultivation. For the news domain, we modify the existing Simple News and Press (SNaP) ontology1 . Specifically, we simplify its structure by excluding certain classes, such as those related to images, videos, and the "stuff" hierarchy. Instead, we allow an asset to be linked to multiple events, and each event can be associated with multiple organizations and persons. The complete ontologies for both domains are provided in Appendix B.2.

Large Language Models. We consider 4 large language models for zero-shot query answering while adding the retrieved context from different methods: 2 closed-box models 2 (GPT-4o-mini and GPT-4o) and 2 open-source models 3 (Llama-3.1-8B and Llama-3.1-70B). These models have been chosen for their remarkable understanding and ability to reason in natural language. We consider 4096 completion tokens and a temperature of 0.

Baselines. We compare OG-RAG against three leading retrieval-based methods, representing state-of-the-art approaches to context retrieval and generation, to demonstrate its effectiveness.

1 https://iptc.org/thirdparty/snap-ontology/ 2 https://openai.com/index 3 https://ai.meta.com/blog/meta-llama-3-1/

*[página 9 do PDF](https://arxiv.org/pdf/2412.15235#page=9)*

Table 1: Quality of contexts retrieved by different methods for domain-specific query-answering. We found the 95% confidence interval to be  $\leq 0 . 0 5$  for all metrics, representing small margin of error. It is not reported here. The symbol ‘-’ denotes that the computation did not complete within 1 day.

<table>
<tr><th>Method</th><th></th><th></th><th>Soybean</th><th></th><th></th><th></th><th></th><th>Wheat</th><th></th><th></th><th></th><th></th><th>News</th><th></th><th></th></tr>
<tr><td></td><td>C-Rec</td><td>C-ERec</td><td>A-Corr</td><td>A-Sim</td><td>A-Rel</td><td>C-Rec</td><td>C-ERec</td><td>A-Corr</td><td>A-Sim</td><td>A-Rel</td><td>C-Rec</td><td>C-ERec</td><td>A-Corr</td><td>A-Sim</td><td>A-Rel</td></tr>
<tr><td>RAG</td><td>$0 . 2 2$</td><td>0.08</td><td>0.31</td><td>0.62</td><td>0.29</td><td>0.14</td><td>0.04</td><td>0.29</td><td>$0 . 6 9$</td><td>$0 . 2 8$</td><td>0.01</td><td>$0 . 0 1$</td><td>0.27</td><td>0.67</td><td>$0 . 2 0$</td></tr>
<tr><td>RAPTOR</td><td>0.54</td><td>0.19</td><td>$0 . 3 4$</td><td>0.68</td><td>0.68</td><td>0.85</td><td>0.29</td><td>0.59</td><td>0.79</td><td>$0 . 8 9$</td><td>0.82</td><td>0.46</td><td>$0 . 5 8$</td><td>0.84</td><td>$0 . 7 6$</td></tr>
<tr><td>GraphRAG</td><td>0.41</td><td>0.14</td><td>0.26</td><td>0.63</td><td>0.63</td><td>$0 . 7 8$</td><td>0.05</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>OG-RAG</td><td>0.84</td><td>0.41</td><td>0.48</td><td>0.72</td><td>0.79</td><td>0.95</td><td>0.34</td><td>0.62</td><td>0.79</td><td>0.79</td><td>0.82</td><td>0.52</td><td>0.66</td><td>0.86</td><td>$0 . 7 3$</td></tr>
</table>

1. RAG [Lewis et al., 2020]: RAG (Retrieval-Augmented Generation) retrieves query-relevant document chunks by embedding them into a vector space and then finding the context based on the maximum chunk-query similarity.  
2. RAPTOR [Sarthi et al., 2024]: RAPTOR clusters document chunks into hierarchical structures and uses an LLM to summarize the clusters as additional context. For this experiment, we set the tree depth to 3 and use the collapsed-tree retrieval strategy.  
3. GraphRAG [Edge et al., 2024]: GraphRAG retrieves from a knowledge graph constructed using an LLM by extracting entities and relationships and clustering them into semantic communities. We use default graph construction prompts and local search with community level as 2 for retrieval.

We use the text-embedding-3-small 2 as the sentence embedding function across all retrieval methods and GPT-4o as the LLM (i.e., M0) for pre-processing. For each method, we find {2, 5} similar contexts and select the one with the highest performance.

Metrics. Building on the RAGAS framework [RAGAS, 2024], we use the following metrics to assess the quality of the retrieved context and the generated responses while using text-embedding-3-small as the embedding model and GPT-4o as the LLM.

1. Context Recall (C-Rec): Proportion of claims in the ground-truth answer that can be attributed to the information present in the retrieved context.  
2. Context Entity Recall (C-ERec): Proportion of entities in the ground-truth answer that are present in the retrieved context.  
3. Answer Similarity (A-Sim): Similarity between the generated response and the ground-truth answer in the embedding space.  
4. Answer Correctness (A-Corr): A combination of answer similarity (defined above) and factual similarity, which is the F1-score between the claims in the ground-truth answer and those in the generated response.  
5. Answer Relevance (A-Rel): Measures how easily the original question can be inferred from the generated response.

Ethics Consideration. The survey was conducted in compliance with ACM’s Publications Policy on Human Research.

No personal data was collected, and all responses were anonymized. For the agriculture and news domain experiments, only publicly available or proprietary datasets were used, with no sensitive data involved, adhering to ethical research standards.

## 6

## Experiments

## 6.1 Query answering

## 6.1.1 Question Generation

We generate a set of question/answer pairs using the RAGAS framework [RAGAS, 2024] to validate the factual accuracy of our proposed method. RAGAS prompts off-the-shelf LLM to generate questions of varying difficulty, each with the corresponding ground-truth answers and contexts. Specifically, we generate up to 100 unique questions from RAGAS focused on multi-hop reasoning abilities, which is commonly required in specialized domain tasks. Examples of these generated questions, along with their ground-truth answers, are provided in Appendix C.

## 6.1.2 Does OG-RAG help in retrieving useful contexts?

A context is deemed useful for a query if it provides sufficient information to derive the ground-truth response. We evaluate this using Context Recall and Context Entity Recall. Table 1 compares the performance of different retrieval

*[página 10 do PDF](https://arxiv.org/pdf/2412.15235#page=10)*

Table 2: Quality of the answers generated by different LLMs using different retrieval methods. We found the 95% confidence interval to be  $\leq 0 . 0 5$  for all metrics, so it is not reported here. The symbol  $^ { \cdot \cdot }$  denotes that the computation did not complete within 1 day.

<table>
<tr><th>Method</th><th></th><th></th><th>Soybean</th><th></th><th></th><th></th><th></th><th>Wheat</th><th></th><th></th><th></th><th>News</th><th></th><th></th><th></th></tr>
<tr><td></td><td>C-Rec</td><td>C-ERec</td><td>A-Corr</td><td>A-Sim</td><td>A-Rel</td><td>C-Rec</td><td>C-ER</td><td>A-Corr</td><td>A-Sim</td><td>A-Rel</td><td>C-Rec</td><td>C-ERec</td><td>A-Corr</td><td>A-Sim</td><td>A-Rel</td></tr>
<tr><td>Llama-3-8B</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>RAG</td><td>0.22</td><td>$0 . 0 7$</td><td>$0 . 2 6$</td><td>0.59</td><td>0.22</td><td>0.14</td><td>$0 . 0 5$</td><td>0.26</td><td>0.65</td><td>0.23</td><td>$0 . 0 1$</td><td>$0 . 0 1$</td><td>0.15</td><td>0.52</td><td>$0 . 0 8$</td></tr>
<tr><td>RAPTOR</td><td>0.56</td><td>0.20</td><td>0.34</td><td>0.66</td><td>$0 . 5 9$</td><td>0.84</td><td>0.35</td><td>0.54</td><td>$\mathbf { 0 . 7 6 }$</td><td>$0 . 6 7$</td><td>0.82</td><td>$0 . 4 7$</td><td>0.53</td><td>0.74</td><td>0.68</td></tr>
<tr><td>GraphRAG</td><td>0.46</td><td>0.11</td><td>0.26</td><td>0.63</td><td>0.52</td><td></td><td></td><td>0.43</td><td>0.35</td><td>0.27</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>OG-RAG</td><td>0.82</td><td>0.40</td><td>0.40</td><td>0.65</td><td>0.60</td><td>0.95</td><td>$0 . 3 3$</td><td>0.54</td><td>0.73</td><td>0.72</td><td>0.81</td><td>0.51</td><td>0.52</td><td>0.76</td><td>$0 . 6 9$</td></tr>
<tr><td>Llama-3-70B</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>RAG</td><td>$0 . 2 4$</td><td>$0 . 0 6$</td><td>0.27</td><td>$0 . 5 9$</td><td>0.19</td><td>0.14</td><td>0.03</td><td>$0 . 2 6$</td><td>0.65</td><td>0.14</td><td>$0 . 0 1$</td><td>$0 . 0 1$</td><td>0.17</td><td>$0 . 5 8$</td><td>0.09</td></tr>
<tr><td>RAPTOR</td><td>0.55</td><td>$0 . 2 3$</td><td>$0 . 4 1$</td><td>$0 . 7 0$</td><td>0.64</td><td>0.85</td><td>0.39</td><td>$0 . 5 8$</td><td>0.77</td><td>0.75</td><td>0.82</td><td>$0 . 4 7$</td><td>0.39</td><td>0.72</td><td>0.64</td></tr>
<tr><td>GraphRAG</td><td></td><td></td><td>$0 . 3 0$</td><td>0.65</td><td>0.55</td><td></td><td></td><td>$0 . 4 7$</td><td>$0 . 3 7$</td><td>0.29</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>OG-RAG</td><td>0.84</td><td>0.41</td><td>0.54</td><td>0.75</td><td>0.56</td><td>0.95</td><td>$0 . 3 1$</td><td>$\mathbf { 0 . 6 3 }$</td><td>0.77</td><td>0.73</td><td>$0 . 7 0$</td><td>0.69</td><td>0.51</td><td>$\mathbf { 0 . 7 7 }$</td><td>$0 . 6 7$</td></tr>
<tr><td>GPT-4o-mini</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>RAG</td><td>$0 . 2 4$</td><td>0.07</td><td>$0 . 2 9$</td><td>0.66</td><td>$0 . 5 9$</td><td>0.14</td><td>$0 . 0 5$</td><td>$0 . 3 3$</td><td>0.73</td><td>0.66</td><td>0.01</td><td>$0 . 0 1$</td><td>0.34</td><td>$0 . 7 3$</td><td>0.64</td></tr>
<tr><td>RAPTOR</td><td>0.59</td><td>$0 . 2 3$</td><td>$0 . 3 4$</td><td>0.68</td><td>0.85</td><td>0.84</td><td>$0 . 3 6$</td><td>$0 . 5 1$</td><td>$0 . 7 7$</td><td>0.88</td><td>0.842995</td><td>0.364377</td><td>$0 . 5 1$</td><td>$0 . 7 7$</td><td>0.88</td></tr>
<tr><td>GraphRAG</td><td>0.42</td><td>0.13</td><td>$0 . 2 5$</td><td>0.63</td><td>0.65</td><td>$0 . 7 8$</td><td>$0 . 0 5$</td><td>$0 . 3 5$</td><td>$0 . 7 0$</td><td>085</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>OG-RAG</td><td>0.83</td><td>0.41</td><td>0.48</td><td>0.72</td><td>0.77</td><td>0.95</td><td>$0 . 3 3$</td><td>0.62</td><td>$\mathbf { 0 . 7 8 }$</td><td>0.85</td><td>0.81</td><td>0.51</td><td>0.62</td><td>0.78</td><td>0.85</td></tr>
<tr><td>$G P T { - } 4 o$</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>RAG</td><td>0.22</td><td>0.08</td><td>$0 . 3 1$</td><td>0.62</td><td>0.29</td><td>0.14</td><td>0.04</td><td>0.29</td><td>0.69</td><td>0.28</td><td>0.01</td><td>0.01</td><td>$0 . 2 7$</td><td>$0 . 6 7$</td><td>0.20</td></tr>
<tr><td>RAPTOR</td><td>0.54</td><td>0.19</td><td>0.34</td><td>0.68</td><td>0.68</td><td>0.85</td><td>0.29</td><td>0.59</td><td>0.79</td><td>0.89</td><td>0.83</td><td>$0 . 4 6$</td><td>0.58</td><td>$0 . 8 4$</td><td>$\mathbf { 0 . 7 6 }$</td></tr>
<tr><td>GraphRAG</td><td>0.41</td><td>0.14</td><td>0.26</td><td>0.63</td><td>0.63</td><td>0.82</td><td>$0 . 5 2$</td><td>0.35</td><td>$0 . 7 0$</td><td>0.86</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>OG-RAG</td><td>0.84</td><td>0.41</td><td>0.48</td><td>0.72</td><td>0.79</td><td>0.95</td><td>0.34</td><td>$\mathbf { 0 . 6 2 }$</td><td>0.79</td><td>0.79</td><td>0.82</td><td>$0 . 5 2$</td><td>0.66</td><td>$\mathbf { 0 . 8 6 }$</td><td>0.73</td></tr>
</table>

methods across three datasets. OG-RAG outperforms the baselines in almost all cases, boosting the recall of correct claims by 55% and recall of correct entities by 110%. The only exception is the News dataset where OG-RAG matches the context recall performance of RAPTOR but still delivers better performance.

## 6.1.3 Does OG-RAG help generate factually accurate responses?

A useful context should lead to more factual and precise response when incorporated into the query for various LLMs. We evaluate this by comparing how closely the generated responses/answers align with the ground-truth answer when added as context across different LLMs. Table 2 presents the results of response correctness, similarity, and relevance for the 3 datasets. OG-RAG consistently outperforms the baselines, significantly improving answer correctness by 40%, and answer relevance by 16%. The only notable exception where OG-RAG slightly underperforms is in the Answer Relevance for Wheat and Soybean datasets in GPT-4o and Llama-3-70B. This is likely due to the broad scope of the retrieved context, which can sometimes introduce extraneous information. This can be possibly mitigated through further fine-tuning of the hypergraph retrieval mechanism, adjusting the level of detail to suit the complexity of the queries expected. We leave domain-specific optimization for future work, as the current approach already delivers good responses across all datasets.

## 6.1.4 Is OG-RAG efficient?

Finally, we demonstrate that OG-RAG is computationally efficient by comparing its pre-processing and per-query retrieval times with other methods across different datasets. Table 3 shows that OG-RAG performs nearly as efficiently as a simple RAG method, with only a minimal increase of at most 2 seconds during querying time despite being at least 100% better in factual accuracy. OG-RAG is also shown to have significantly lower computational time than more competitive baselines such as RAPTOR and GraphRAG at both the pre-processing and query stages, particularly highlighted by a 50% drop in the pre-processing times. This efficiency is particularly critical for real-time applications, such as agricultural monitoring systems, legal research, and automated news fact-checking, where quick retrieval and processing of domain-specific knowledge is essential.

## 6.2

## Context attribution

## 6.2.1 Survey design

To assess how effectively the proposed method aids humans in verifying facts within LLM-generated responses, we conduct a human study measuring the time taken to verify whether the given context supports the generated response. We randomly select 10 queries from the agriculture dataset and present the responses generated by GPT-4o using both RAG and OG-RAG, each paired with their respective contexts. We exclude RAPTOR due to its content similarity with RAG, and GraphRAG due to its prohibitive context length. Participants are asked to evaluate the level of factual support

*[página 11 do PDF](https://arxiv.org/pdf/2412.15235#page=11)*

Table 3: Efficiency of different retrieval methods on domain-specific query-answering.  $\, T _ { \mathrm { p r e } }$  and  $T _ { \mathrm { q u e r y } }$  denote the average pre-processing and query time in seconds. We found the variance to be within 5 seconds, so it is not reported here.

<table>
<tr><th>Method</th><th>Soybean</th><th></th><th></th><th>Wheat</th><th></th><th></th><th>News</th><th></th></tr>
<tr><td>$T _ { \mathrm { p r e } } \downarrow \quad$</td><td>$T _ { \mathrm { q u e r y } } \downarrow$</td><td>$| \mathcal { C } |$</td><td>Tpre ↓</td><td>Tquery ↓</td><td>$| \mathcal { C } |$</td><td>$T _ { \mathrm { p r e } } \downarrow$</td><td>Tquery ↓</td><td>|C|</td></tr>
<tr><td>11.41 RAG</td><td>2.49</td><td></td><td>10.55</td><td>2.36</td><td></td><td>449.21</td><td>$3 . 5 6$</td><td></td></tr>
<tr><td>71.66 RAPTOR</td><td>4.81</td><td></td><td>61.56</td><td>4.38</td><td></td><td>1513.57</td><td>5.45</td><td></td></tr>
<tr><td>GraphRAG 157.04</td><td>5.95</td><td></td><td>307.37</td><td>5.65</td><td></td><td>${ &gt; } 1$ day</td><td></td><td></td></tr>
<tr><td>OG-RAG 29.61</td><td>3.75</td><td></td><td>47.76</td><td>4.09</td><td></td><td>655.15</td><td>4.12</td><td></td></tr>
</table>

Table 4: Comparison of the ease with which humans can attribute generated responses to the contexts produced by RAG and OG-RAG, presented with 95% confidence intervals.

<table>
<tr><th>Method</th><th>Time taken ↓</th><th>Support [1-5] ↑</th></tr>
<tr><td>RAG</td><td>61.15 ± 28.48</td><td>$2 . 6 7 \pm 0 . 3 0$</td></tr>
<tr><td>OG-RAG</td><td>43.50 ± 18.08</td><td>$\ 3 . 4 6 \pm 0 . 1 9$</td></tr>
</table>

the context provides for the response on a scale of 1-5. We also track the time each participant takes to complete this task. Each participant is shown 10 questions, consisting of 5 random queries, each paired with both RAG and OG-RAG responses and contexts in a randomized order. To ensure fairness, each query is presented an equal number of times across all participants. Examples of the survey design can be found in Appendix D.

## 6.2.2 Results

A total of 16 participants, aged 18-34 and familiar with LLMs, took part in the survey. Table 4 presents the average time taken and the level of support participants attributed to the contexts. We observed that OG-RAG significantly reduced the time required by  $2 8 . 8 \%$  and increased the human-attributed support by  $2 9 . 6 \%$  on average. These results demonstrate that OG-RAG not only enables faster fact verification but also provides more robust and clear contexts, making the system more user-friendly and reliable for context fact attribution.

## 6.3 Factual Deduction

## 6.3.1 Deductive Facts

We assess OG-RAG’s ability to enhance deductive reasoning in LLMs by evaluating how well it can generate new conclusions based on a set of predefined facts. These facts, grounded in domain-specific ontologies, provide the framework for reasoning tasks that require multi-step logic. Specifically, for this experiment we use six agricultural facts to deduce CO2 emissions, as this information is not directly available in the documents. These facts are partially derived from industry sources on the relationship between fossil fuels, pesticides, and greenhouse gases. 4 :

1. Farm area in the North Eastern Hill zone is 1 hectare or ha.  
2. Farm area in North Plain Hill zone is 2 hectares or ha.  
3. Herbicide production is calculated by multiplying the farm area by the recommended herbicide quantity.  
4. 1 kg of herbicide production results in 18.22–26.63 kg of CO2e emissions.  
5. 1 kg of insecticide production results in 14.79–18.91 kg of CO2e emissions.  
6. 1 kg of fungicide production results in 11.94–29.19 kg of CO2e emissions.

## 6.3.2 Question Generation

To create the evaluation test set, we prompt GPT-4o following the RAGAS guidelines RAGAS [2024] to generate questions that require the application of deductive facts and a randomly sampled chunk from the ontology-mapped data to generate the responses. Specifically, we use the following prompt:

4Adapted in part from https://www.panna.org/news/linking-fossil-fuels-and-pesticides-to-greenhouse-gases

*[página 12 do PDF](https://arxiv.org/pdf/2412.15235#page=12)*

Table 5: Comparison of different retrieval methods in their ability to support deductive reasoning from different LLMs.

<table>
<tr><th>Method</th><th></th><th>Soybean</th><th></th><th></th><th>Wheat</th><th></th></tr>
<tr><td></td><td>A-Corr</td><td>A-Sim</td><td>A-Rel</td><td>A-Corr</td><td>A-Sim</td><td>A-Rel</td></tr>
<tr><td>GPT-4o-mini</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>RAG</td><td>0.46</td><td>0.89</td><td>0.66</td><td>0.41</td><td>0.92</td><td>0.64</td></tr>
<tr><td>RAPTOR</td><td>0.42</td><td>0.89</td><td>0.81</td><td>0.50</td><td>0.92</td><td>0.74</td></tr>
<tr><td>GraphRAG</td><td>0.44</td><td>0.91</td><td>0.83</td><td>0.49</td><td>0.93</td><td>$0 . 8 2$</td></tr>
<tr><td>OG-RAG</td><td>0.50</td><td>0.92</td><td>0.75</td><td>0.53</td><td>0.94</td><td>0.83</td></tr>
<tr><td>GPT-4o</td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>RAG</td><td>0.44</td><td>0.90</td><td>0.56</td><td>0.42</td><td>0.92</td><td>0.54</td></tr>
<tr><td>RAPTOR</td><td>0.01</td><td>0.11</td><td>0.03</td><td>0.41</td><td>0.91</td><td>0.74</td></tr>
<tr><td>GraphRAG</td><td>0.48</td><td>0.92</td><td>0.84</td><td>$0 . 4 4$</td><td>0.90</td><td>0.73</td></tr>
<tr><td>OG-RAG</td><td>0.56</td><td>0.92</td><td>0.75</td><td>0.47</td><td>0.94</td><td>0.83</td></tr>
</table>

Given the following data and a set of deductive rules, generate a hard question that requires the application of the rules on the data to generate the answer.

Data:

&lt; Domain-specific data >

Rules: &lt; Fixed set of rules >

Question:

Next, we make two additional LLM calls to generate the corresponding answer and assign a rating from 1 to 10, evaluating how well the question tests the application of the rules on the data to derive the answer. We select 10 questions that receive a rating of at least 7. A full list of generated questions is provided in Appendix C.

## 6.3.3

## Results

Table 5 presents the results of factual deductions across two agriculture datasets, using GPT-4o and GPT-4o-mini as the underlying LLMs. In all cases, except two, the OG-RAG context substantially improves the correctness, similarity, and relevance of the generated answers compared to baseline methods. This demonstrates that OG-RAG is more effective at supporting deductive reasoning from a fixed set of facts. One exception is in the Soybean dataset for answer relevance which again points to a slightly less pertinent answer due to a broader retrieved context by OG-RAG. Overall, these results confirm that OG-RAG provides a more robust context for deducing new facts than alternative retrieval methods.

## 7 Conclusion

In this work, we study the problem of domain adaptation of LLMs using ontology-grounded retrieval-augmented generation. We introduce OG-RAG, a novel hypergraph-based retrieval method that retrieves query-relevant context from documents by structuring their facts as a hypergraph using a domain-specific ontology. OG-RAG has wide applicability in domains which include industrial workflows in healthcare, legal, and agricultural sectors, among others as well as knowledge-driven tasks like news journalism, investigative research, consulting, and more. Through extensive experiments on two agriculture datasets and a news dataset, we demonstrate that OG-RAG significantly improves the factual accuracy of LLM-generated responses, while also enabling faster attribution of answers to their supporting context and more effectively deducing conclusions from domain facts. We recommend that LLMs have better ways to incorporate controlled vocabulary and structured evidence retrieval through fixed ontologies, as this not only enhances user comprehension of generated responses but also facilitates smoother integration of LLMs into industrial workflows and knowledge work. By offering greater flexibility and control over how context is retrieved and utilized, OG-RAG paves the way for more adaptable and reliable language systems. For future work we encourage to explore automated or

*[página 13 do PDF](https://arxiv.org/pdf/2412.15235#page=13)*

semi-automated ontology construction techniques to build these frameworks in an end-to-end fashion, ensuring broader applicability of retrieval-augmented models across diverse domains.

## References

Enhancing RAG-based application accuracy knowledge graphs blog.langchain.dev. and by constructing  $\qquad$  leveraging https://blog.langchain.dev/ enhancing-rag-based-applications-accuracy-by-constructing-and-leveraging-knowledge-graphs/. [Accessed 14-10-2024]. Using a Knowledge Graph to Implement a RAG Application — neo4j.com. https://neo4j.com/developer-blog/ knowledge-graph-rag-application/. [Accessed 14-10-2024]. Josh Achiam, Steven Adler, Sandhini Agarwal, Lama Ahmad, Ilge Akkaya, Florencia Leoni Aleman, Diogo Almeida, Janko Altenschmidt, Sam Altman, Shyamal Anadkat, et al. Gpt-4 technical report. arXiv preprint arXiv:2303.08774, 2023. Hamed Babaei Giglou, Jennifer D’Souza, and Sören Auer. Llms4ol: Large language models for ontology learning. In International Semantic Web Conference, pages 408–427. Springer, 2023. Angels Balaguer, Vinamra Benara, Renato Luiz de Freitas Cunha, Roberto de M Estevão Filho, Todd Hendry, Daniel Holstein, Jennifer Marsman, Nick Mecklenburg, Sara Malvar, Leonardo O Nunes, et al. Rag vs fine-tuning: Pipelines, tradeoffs, and a case study on agriculture.  $a r X i v \ e - p r i n t s ,$  pages arXiv-2401, 2024. Rishi Bommasani, Drew A Hudson, Ehsan Adeli, Russ Altman, Simran Arora, Sydney von Arx, Michael S Bernstein, Jeannette Bohg, Antoine Bosselut, Emma Brunskill, et al. On the opportunities and risks of foundation models. arXiv preprint arXiv:2108.07258, 2021. Sebastian Borgeaud, Arthur Mensch, Jordan Hoffmann, Trevor Cai, Eliza Rutherford, Katie Millican, George Bm Van Den Driessche, Jean-Baptiste Lespiau, Bogdan Damoc, Aidan Clark, et al. Improving language models by retrieving from trillions of tokens. In International conference on machine learning, pages 2206–2240. PMLR, 2022. Marco Cascella, Jonathan Montomoli, Valentina Bellini, and Elena Bignami. Evaluating the feasibility of chatgpt in healthcare: an analysis of multiple clinical and research scenarios. Journal of medical systems, 47(1):33, 2023. ChatGPT. https://chatgpt.com/, 2024. [Accessed 08-10-2024]. Darren Edge, Ha Trinh, Newman Cheng, Joshua Bradley, Alex Chao, Apurva Mody, Steven Truitt, and Jonathan Larson. From local to global: A graph rag approach to query-focused summarization. arXiv preprint arXiv:2404.16130, 2024. Tianyu Gao, Howard Yen, Jiatong Yu, and Danqi Chen. Enabling large language models to generate text with citations.  $\, a r X i v \, p r e p r i n t \; a r X i v : 2 3 0 5 . I 4 6 2 7 , \, 2 0 2 3 .$  Nicola Guarino, Daniel Oberle, and Steffen Staab. What is an ontology? Handbook on ontologies, pages 1–17, 2009. Neel Guha, Julian Nyarko, Daniel Ho, Christopher Ré, Adam Chilton, Alex Chohlas-Wood, Austin Peters, Brandon Waldon, Daniel Rockmore, Diego Zambrano, et al. Legalbench: A collaboratively built benchmark for measuring legal reasoning in large language models. Advances in Neural Information Processing Systems, 36, 2024. Peter Jackson. Introduction to expert systems. Addison-Wesley Longman Publishing Co., Inc., 1990. Ziwei Ji, Nayeon Lee, Rita Frieske, Tiezheng Yu, Dan Su, Yan Xu, Etsuko Ishii, Ye Jin Bang, Andrea Madotto, and Pascale Fung. Survey of hallucination in natural language generation. ACM Computing Surveys, 55(12):1–38, 2023a. Ziwei Ji, Tiezheng Yu, Yan Xu, Nayeon Lee, Etsuko Ishii, and Pascale Fung. Towards mitigating llm hallucination via self reflection. In Findings of the Association for Computational Linguistics: EMNLP 2023, pages 1827–1843, 2023b. Ehsan Kamalloo, Aref Jafari, Xinyu Zhang, Nandan Thakur, and Jimmy Lin. Hagrid: A human-llm collaborative dataset for generative information-seeking with attribution. arXiv preprint arXiv:2307.16883, 2023. Vladimir Karpukhin, Barlas Oguz, Sewon Min, Patrick Lewis, Ledell Wu, Sergey Edunov, Danqi Chen, and Wen-tau ˘ Yih. Dense passage retrieval for open-domain question answering. arXiv preprint arXiv:2004.04906, 2020. Muhammad Khalifa, David Wadden, Emma Strubell, Honglak Lee, Lu Wang, Iz Beltagy, and Hao Peng. Source-aware training enables knowledge attribution in language models. arXiv preprint arXiv:2404.01019, 2024. Bernhard H Korte, Jens Vygen, B Korte, and J Vygen. Combinatorial optimization, volume 1. Springer, 2011. Ananya Kumar, Aditi Raghunathan, Robbie Jones, Tengyu Ma, and Percy Liang. Fine-tuning can distort pretrained features and underperform out-of-distribution. arXiv preprint arXiv:2202.10054, 2022.

*[página 14 do PDF](https://arxiv.org/pdf/2412.15235#page=14)*

Patrick Lewis, Ethan Perez, Aleksandra Piktus, Fabio Petroni, Vladimir Karpukhin, Naman Goyal, Heinrich Küttler, Mike Lewis, Wen-tau Yih, Tim Rocktäschel, et al. Retrieval-augmented generation for knowledge-intensive nlp tasks. Advances in Neural Information Processing Systems, 33:9459–9474, 2020. Aman Madaan, Niket Tandon, Prakhar Gupta, Skyler Hallinan, Luyu Gao, Sarah Wiegreffe, Uri Alon, Nouha Dziri, Shrimai Prabhumoye, Yiming Yang, et al. Self-refine: Iterative refinement with self-feedback. Advances in Neural Information Processing Systems, 36, 2024. Marjan Mernik, Jan Heering, and Anthony M Sloane. When and how to develop domain-specific languages. ACM computing surveys (CSUR), 37(4):316–344, 2005. Lorena Otero-Cerdeira, Francisco J Rodríguez-Martínez, and Alma Gómez-Rodríguez. Ontology matching: A literature review. Expert Systems with Applications, 42(2):949–971, 2015. Oded Ovadia, Menachem Brief, Moshik Mishaeli, and Oren Elisha. Fine-tuning or retrieval? comparing knowledge injection in llms.  $a r X i v \, p r e p r i n t \ a r X i v : 2 3 I 2 . 0 5 9 3 4 ,$  2023. Perplexity. https://www.perplexity.ai/, 2024. [Accessed 08-10-2024]. RAGAS. https://docs.ragas.io/en/stable/, 2024. [Accessed 08-10-2024]. Cynthia Rudin. Stop explaining black box machine learning models for high stakes decisions and use interpretable models instead. Nature machine intelligence, 1(5):206–215, 2019. Abulhair Saparov, Richard Yuanzhe Pang, Vishakh Padmakumar, Nitish Joshi, Mehran Kazemi, Najoung Kim, and He He. Testing the general deductive reasoning capacity of large language models using ood examples. Advances in Neural Information Processing Systems, 36:3083–3105, 2023. Parth Sarthi, Salman Abdullah, Aditi Tuli, Shubh Khanna, Anna Goldie, and Christopher D Manning. Raptor: Recursive abstractive processing for tree-organized retrieval.  $a r X i v \ p r e p r i n t \ a r X i v . 2 4 0 l . I 8 0 5 9 ,$  2024. Timo Schick, Jane Dwivedi-Yu, Roberto Dessì, Roberta Raileanu, Maria Lomeli, Eric Hambro, Luke Zettlemoyer, Nicola Cancedda, and Thomas Scialom. Toolformer: Language models can teach themselves to use tools. Advances in Neural Information Processing Systems, 36, 2024. Abhinav Sharma, Arpit Jain, Prateek Gupta, and Vinay Chowdary. Machine learning applications for precision agriculture: A comprehensive review. IEEE Access, 9:4843–4873, 2020. Karan Singhal, Shekoofeh Azizi, Tao Tu, S Sara Mahdavi, Jason Wei, Hyung Won Chung, Nathan Scales, Ajay Tanwani, Heather Cole-Lewis, Stephen Pfohl, et al. Large language models encode clinical knowledge. Nature, 620(7972): 172–180, 2023. Aviv Slobodkin, Eran Hirsch, Arie Cattan, Tal Schuster, and Ido Dagan. Attribute first, then generate: Locallyattributable grounded text generation. arXiv preprint arXiv:2403.17104, 2024. Yixuan Tang and Yi Yang. Multihop-rag: Benchmarking retrieval-augmented generation for multi-hop queries. arXiv preprint arXiv:2401.15391, 2024. Arun James Thirunavukarasu, Darren Shu Jeng Ting, Kabilan Elangovan, Laura Gutierrez, Ting Fang Tan, and Daniel Shu Wei Ting. Large language models in medicine. Nature medicine, 29(8):1930–1940, 2023. Siyuan Wang, Zhongyu Wei, Yejin Choi, and Xiang Ren. Can llms reason with rules? logic scaffolding for stress-testing and improving llms. arXiv preprint arXiv:2402.11442, 2024. Sean Welleck, Amanda Bertsch, Matthew Finlayson, Hailey Schoelkopf, Alex Xie, Graham Neubig, Ilia Kulikov, and Zaid Harchaoui. From decoding to meta-generation: Inference-time algorithms for large language models. arXiv preprint arXiv:2406.16838, 2024. Tianjun Zhang, Shishir G Patil, Naman Jain, Sheng Shen, Matei Zaharia, Ion Stoica, and Joseph E Gonzalez. Raft: Adapting language model to domain specific rag. arXiv preprint arXiv:2403.10131, 2024. Yuchen Zhuang, Yue Yu, Kuan Wang, Haotian Sun, and Chao Zhang. Toolqa: A dataset for llm question answering with external tools. Advances in Neural Information Processing Systems, 36:50117–50143, 2023.

*[página 15 do PDF](https://arxiv.org/pdf/2412.15235#page=15)*

## Appendix

## A Dataset Examples

## A.1 Soybean

— title: SOYBEAN: AN INTRODUCTION Classification of States in six major Soybean ✬ ✩ growing zones: Soybean is majorly grown in the following areas  $-$  # SOYBEAN: AN INTRODUCTION Classification of States in six major Soybean growing zones: Soybean is majorly grown in the following areas ## TILLAGE  
• Deep ploughing is essential during summer, after harvesting the Rabi crop. This facilitates exposing the hibernating insects to extreme heat and predatory birds as well as movement of nutrients and infiltration of soil water. Therefore, one deep ploughing once in 3-4 years, otherwise one normal ploughing in summer followed by 2 criss-cross harrowing or cultivation for breaking of soil clods will make ideal seed bed for a good crop of soybean cultivation is recommended. Also, sub-soiling operation once in 4-5 years at an interval of 10 meter, break the compactness of the sub-soil and also facilitate infiltration of rainwater which is useful for un-interrupted crop growth even during drought period also. ✫

## A.2 Wheat

## ## CLIMATE ✬

Wheat crop has wide adaptability. It is primarily a temperate crop but is widely cultivated in subtropical regions and is grown even in some tropical countries.  
• Ideal temperature for germination of wheat seeds is around 20-23 o C though these can germinate in temperature range of 3.5 to 35 o C.  
• During the heading and flowering stages, excessively high or low temperatures and drought are harmful to wheat.  
• The temperature conditions at the time of grain filling and development are very crucial for yield.  
• Temperatures above 25 o C during grain filling and development period tend to depress grain weight. When temperatures are high, too much energy is lost through the process of transpiration by the plants and the reduced residual energy results in poorer grain formation and lower yields. ✫ ✪

## A.3 News

## Raiders vs. Lions live score, updates, highlights from NFL ’Monday Night Football’ game ✬ ✩ \*\*author\*\*: Dan Treacy \*\*source\*\*: Sporting News \*\*published\_at\*\*: 2023-10-30T22:20:03+00:00 \*\*category\*\*: sports \*\*url\*\*: https://www.sportingnews.com/us/nfl/news/ raiders-lions-live-score-highlightsmonday-night-football/d022b1d62b18af8a70c516f4 The Lions just needed to get themselves back in the win column after a blowout loss in Baltimore, and they did just that in front of their home fans on Monday night. Detroit rolled to a 26-14 victory over the Raiders in a game that felt much more one-sided than the score indicates. The Lions thoroughly outplayed the Raiders, out-gaining Las Vegas by 329 yards, but critical mistakes by Detroit left points on the board. The offense struggled to turn red zone opportunities into touchdowns in the first half, and two turnovers deep in Raiders territory – including a pick-six by Jared Goff – kept Las Vegas in the game in the second half. MORE: What to know about Lions’ retro ’Honolulu blue’ helmets ✫

*[página 16 do PDF](https://arxiv.org/pdf/2412.15235#page=16)*

## B Ontology

## B.1 Ontology Prompt

Here is a context definition for wheat crop cultivation ontology.

Context Definition:

{context\_definition}

Generate a JSON-LD using the following data and the above context definition for crop cultivation ontology.

Use ’@graph’ object namespace for the data in JSON-LD.

Be comprehensive and make sure to fill all of the data.

Keep nesting to the minimum and still be able to disambiguate.

If there are multiple subfields enumerated in a ’List’ namespace then do not combine them in a single subfield, keep them as separate subfields to disambiguate.

Ensure that you populate all items in the ’List’ namespace, do not leave any item.

Do not include any explanations or apologies in your response.

Do not add any other text other than the generated JSON-LD in your response.

Generate in Json format.

Data:

{data}

JSON-LD json:

## B.2 Examples

Figures 3 and 4 show agriculture and news ontologies used in the work.

## C Evaluation Questions

## C.1 Soybean

Question: Which pest can be controlled with Imidacloprid 48 FS pesticide in soybean crops?

OG-RAG Answer: The pest that can be controlled with Imidacloprid 48 FS pesticide in soybean crops is the White Grub.

Question: What type of soil should be avoided for growing soybeans due to its medium to high nutrient holding capacity and medium water holding capacity? RAPTOR Answer: The context does not explicitly mention a specific type of soil that should be avoided for growing soybeans due to its medium to high nutrient holding capacity and medium water holding capacity. However, it does provide recommendations for managing different soil types: - In saline soils (pH >7.5), gypsum at 150-200 kg/ha should be applied along with organic manure. - In acidic soils (pH &lt;6.5), lime at 600 kg/ha is recommended.

Based on this information, it can be inferred that while soybeans can be grown in various soil types, specific amendments are needed for saline and acidic soils to optimize growth. Therefore, no particular soil type is explicitly advised to be avoided, but appropriate soil management practices are necessary for different soil conditions. OG-RAG Answer: Sandy soil should be avoided for growing soybeans due to its medium to high nutrient holding capacity and medium water holding capacity.

Question: What is the name of the crop that requires seeds with a germination rate of at least 80%, should be harvested when 85-90% pods have turned brown and lost their green color, and should be stored in a cool, dry place using hermetic storage bags for long-term storage?

*[página 17 do PDF](https://arxiv.org/pdf/2412.15235#page=17)*

RAPTOR Answer: The context provided does not mention a crop that requires seeds with a germination rate of at least 80%, should be harvested when 85-90% pods have turned brown and lost their green color, and should be stored in a cool, dry place using hermetic storage bags for long-term storage. The context specifically discusses soybean harvesting, threshing, and storage practices, including a germination rate of at least 70%, harvesting when 95% of pods change color, and storage recommendations. Therefore, based on the given context, there is no crop that matches the criteria described in the question.

OG-RAG Answer: The name of the crop is Soybean.

Question: Which soybean crop is recommended for the Central Zone and has an early sowing time on January 1st, 2016?

RAPTOR Answer: The context provided does not mention any soybean crop recommended for the Central Zone with an early sowing time on January 1st, 2016. The recommended sowing times for the Central Zone are from 20th June to 5th July. Therefore, there is no soybean crop recommended for the Central Zone with a sowing time of January 1st, 2016.

OG-RAG Answer: The soybean crop recommended for the Central Zone with an early sowing time starting on

January 1st, 2016, is the variety "JS 20-69."

Question: What is the temperature range for soybean germination and how does it compare to the temperature requirements for flowering and grain filling?

RAPTOR Answer: The provided context does not specify the exact temperature range required for soybean germination, flowering, or grain filling. Therefore, based on general agronomic knowledge:

1. \*\*Soybean Germination\*\*: Soybeans typically germinate best at soil temperatures between 15°C to 30°C (59°F to 86°F). Optimal germination usually occurs around 25°C (77°F). 2. \*\*Flowering and Grain Filling\*\*: For flowering and grain filling, soybeans generally require slightly higher temperatures. The optimal temperature range for these stages is typically between 20°C to 30°C (68°F to 86°F). Temperatures above 30°C (86°F) can negatively impact these processes, especially if they are sustained over long periods.

In summary, while soybean germination can occur at a range of temperatures starting from around 15°C, the optimal conditions for flowering and grain filling are generally within a similar but slightly higher range, emphasizing the importance of maintaining moderate temperatures throughout the growing season for optimal yield.

OG-RAG Answer: The temperature range for soybean germination is 15-30°C. For flowering, the temperature requirement is 20-30°C, and for grain filling, it is also 20-30°C. This means that the temperature range for germination is slightly broader on the lower end compared to flowering and grain filling, which have the same temperature requirements.

## C.2 Wheat

Question: What is the recommended moisture level for harvesting wheat and how should the grain be dried before storage?

OG-RAG Answer: The recommended moisture level for harvesting wheat is 25%. Before storage, the grain should be dried by spreading it on tarpaulin plastic sheets in bright sunlight to a moisture level below 12

Question: Why conduct a seed germination test for wheat in relation to food production?

OG-RAG Answer: Conducting a seed germination test for wheat is essential to ensure a minimum germination rate of 85%. This is crucial for achieving an optimum plant population, which directly impacts the yield. By verifying the germination status of seeds, farmers can ensure that they plant seeds that are likely to grow successfully, leading to better food production and higher yields.

*[página 18 do PDF](https://arxiv.org/pdf/2412.15235#page=18)*

OG-RAG Answer: The recommended practices for harvesting and drying wheat grains in the North Western Plains (NEP) Zone before storage are as follows:

1. \*\*Harvesting:\*\* - Harvest when the moisture level of the grain is 25- Wheat should be harvested 4-5 days before it is dead ripe. - Morning is the best time for harvesting. - For quick harvesting, use a combine harvester to avoid losses due to shattering and lodging. - In case of manual harvesting, make bundles and dry them for 3-4 days before threshing with a thresher.

2. \*\*Drying:\*\* - Before storage, dry the grain by spreading it on tarpaulin plastic sheets in bright sunlight. - Ensure the moisture level is reduced to below 12% before storage.

Question: What are the recommended practices for harvesting and drying wheat grains in the Northern Hills Zone before storage?

OG-RAG Answer: In the Northern Hills Zone, the recommended practices for harvesting and drying wheat grains before storage are as follows:

1. \*\*Harvesting:\*\* - Harvest when the moisture level of the grain is 25- Wheat is generally manually harvested, but a combine harvester can be used for quick harvesting to avoid losses due to shattering and lodging. - Harvest 4-5 days before the wheat is dead ripe. - Morning is the best time for harvesting. - In case of manual harvesting, make bundles and dry them for 3-4 days before threshing with a thresher.  
2. \*\*Drying:\*\* - Before storage, dry the grain by spreading it on tarpaulin plastic sheets in bright sunlight to reduce the moisture level below 12%.

## C.3 News

Question: Which earbuds are stylish and see-through?

OG-RAG Answer: The earbuds that are stylish and see-through are the "Nothing Ear Stick."

Question: What else debuts with ’Hurricane Season’ on Netflix Nov. 1?

OG-RAG Answer: On Netflix Nov. 1, along with "Hurricane Season," the following titles debut:

- Locked In (Netflix Film) - Mysteries of the Faith (Netflix Documentary) - Nuovo Olimpo (Netflix Film) - Till Murder Do Us Part: Soering vs. Haysom (Netflix Documentary) - Wingwomen (Netflix Film) - 13 Going on 30 - 13 Hours: The Secret Soldiers of Benghazi - 60 Days In: Season 5 - The Addams Family - The Big Lebowski - The Change-Up - Desperado - Downsizing - Drag Me to Hell - Love in the Wild: Season 1 - Madea’s Family Reunion - The Mummy (2017) - Paul Blart: Mall Cop - Paul Blart: Mall Cop 2 - Pitch Perfect - The Scorpion King - Scott Pilgrim vs. the World - Sherlock Gnomes - Six Feet Under: Seasons 1-5 - Sixteen Candles - The Social Network - Ted 2 - Victorious: Season 3 - Whiplash

Question: How do price-match policies curb customer loss in big sales?

OG-RAG Answer: Price-match policies help curb customer loss during big sales by ensuring that customers can get the best price without needing to shop around at multiple retailers. By offering to match lower prices found elsewhere, retailers like Best Buy, Walmart, Dell, eBay, and Lowe’s aim to keep customers satisfied and loyal, preventing them from purchasing from competitors. This strategy is particularly effective during major sales events like Black Friday and Cyber Monday, when price competition is intense. By guaranteeing competitive pricing, retailers can maintain their customer base and potentially attract new customers who are looking for the best deals.

Question: Who wrote about AI risks and the creative class?

OG-RAG Answer: Daniel Tencer wrote about AI risks and the creative class.

*[página 19 do PDF](https://arxiv.org/pdf/2412.15235#page=19)*

Question: Who hit the Hawks’ game-winning buzzer-beater vs. the Taipans?

OG-RAG Answer: Tyler Harvey hit the Hawks’ game-winning buzzer-beater vs. the Taipans.

Question: Which Chrome extension by Steven Tey aids in sharing AI replies?

OG-RAG Answer: The Chrome extension by Steven Tey that aids in sharing AI replies is called "ShareGPT."

Question: Which artists thrived under Michelle Jubelirer at Capitol Music Group?

OG-RAG Answer: The artists that thrived under Michelle Jubelirer at Capitol Music Group include Ice Spice and The Beatles.

Question: Why are JLab earphones seen as a budget-friendly backup with EQ presets?

OG-RAG Answer: JLab earphones are considered a budget-friendly backup because they offer great value by including three different EQ presets directly into the earphones. This feature enhances the listening experience without a high cost, making them an attractive option for those seeking an affordable alternative to their main wireless earphones.

## C.4 Factual Deduction

Question: Calculate the total CO2e emissions from herbicide production for a farm located in the North Eastern Plains Zone, using the recommended herbicide for Phalaris minor. Assume the farm area is 1 hectare. Provide the range of CO2e emissions based on the given data and rules.

OG-RAG Answer: To calculate the total CO2e emissions from herbicide production for a farm located in the North Eastern Plains Zone, we need to follow these steps:

1. \*\*Identify the Recommended Herbicide and Quantity:\*\* - The recommended herbicide for Phalaris minor is Clodinafop. - The recommended quantity is 60 gm a.i. (active ingredient) per hectare. 2. \*\*Calculate the Total Herbicide Required:\*\* - Since the farm area is 1 hectare, the total herbicide required is 60 grams.

3. \*\*Convert Grams to Kilograms:\*\* - 60 grams is equivalent to 0.06 kilograms.  
4. \*\*Calculate CO2e Emissions:\*\* - The CO2e emissions for herbicide production range from 18.22 to 26.63 kg of CO2e per kilogram of herbicide. - For 0.06 kg of herbicide, the CO2e emissions are calculated as follows: - Lower bound:  $0 . 0 6$  kg  $^ { * }$  18.22 kg CO2e/kg  $= 1 . 0 9 3 2$  kg CO2e - Upper bound:  $0 . 0 6$  kg  $^ { * }$  26.63 kg CO2e/kg  $=$  1.5978 kg CO2e

Therefore, the total CO2e emissions from herbicide production for the farm are in the range of 1.0932 to 1.5978 kg CO2e.

Question: Calculate the total potential CO2e emissions from herbicide, insecticide, and fungicide production for a farm located in the North Plain zone, assuming the recommended herbicide quantity is 2 kg per hectare, insecticide quantity is 1.5 kg per hectare, and fungicide quantity is 1 kg per hectare. Use the average CO2e values for your calculations.

OG-RAG Answer: To calculate the total potential CO2e emissions from herbicide, insecticide, and fungicide production for a farm located in the North Plain zone, we need to follow these steps:

1. \*\*Determine the farm area\*\*: The farm area in the North Plain Hill zone is 2 hectares.

2.  $^ { * * } \mathrm { C a l c u l a t e }$  the total quantity of each type of chemical used’’: - Herbicide: 2 kg/ha  $\times$  2 ha  $= 4$  kg - Insecticide:

 $1 . 5 ~ \mathrm { k g / h a \times 2 }$  ha  $= 3$  kg - Fungicide: 1 kg/ha  $\times$  2 ha  $= 2$  kg

3. \*\*Use the average CO2e values for each type of chemical\*\*: - Herbicide: Average CO2e = (18.22 + 26.63) / 2  $= 2 2 . 4 2 5 ~ \mathrm { k g }$  CO2e/kg - Insecticide: Average  $=$  (14.79  $+$  18.91) / 2  $= 1 6 . 8 5 ~ \mathrm { k g }$  CO2e/kg - Fungicide:

Average CO2e  $=$  (11.94  $+$  29.19) / 2  $=$  20.565 kg CO2e/kg

*[página 20 do PDF](https://arxiv.org/pdf/2412.15235#page=20)*

4. \*\*Calculate the total CO2e emissions for each type of chemical\*\*: - Herbicide: 4 kg × 22.425 kg CO2e/kg =  $8 9 . 7$  kg CO2e - Insecticide: 3 kg \times 16.85 kg CO2e/kg  $= 5 0 . 5 5 ~ \mathrm { k g }$  CO2e - Fungicide: 2 kg \times 20.565 kg CO2e/kg  $=$  41.13 kg CO2e

5.  $^ { * * } \mathrm { C a l c u l a t e t h e t o t a l p o t e n t i a l C O 2 e e m i s s i o n s ’ ’ : }$  - Total CO2e  $= 8 9 . 7$  kg  $+$  41.13 kg  $= 1 8 1 . 3 8 \ k g$ 

CO2e

Therefore, the total potential CO2e emissions from herbicide, insecticide, and fungicide production for the farm in the North Plain zone is 181.38 kg CO2e.

Question: Calculate the total CO2e emissions from herbicide production for a farm in the North Eastern Hill zone, assuming the recommended herbicide quantity is 3 kg per hectare. Use the range provided for CO2e emissions per kg of herbicide to determine the minimum and maximum possible emissions.

OG-RAG Answer: To calculate the total CO2e emissions from herbicide production for a farm in the North

Eastern Hill zone, we need to follow these steps:

1. \*\*Determine the farm area\*\*: According to the context, the farm area in the North Eastern Hill zone is 1 hectare.

2. \*\*Calculate the total herbicide quantity\*\*: The recommended herbicide quantity is 3 kg per hectare. Therefore, for a 1-hectare farm, the total herbicide quantity is:

$$3 \, \mathrm { k g / h a \times 1 \, h a = 3 \, k g }$$

3. \*\*Calculate the CO2e emissions\*\*: The CO2e emissions per kg of herbicide range from 18.22 to 26.63 kg of CO2e. Therefore, the total CO2e emissions for 3 kg of herbicide are:

- \*\*Minimum emissions\*\*: 3 kg × 18.22 kg CO2e/kg = 54.66 kg CO2e

-  $^ { * * } \mathrm { M a x i m u m }$  emissions^{\*\*}: 3 kg  $\times$  26.63 kg CO2e/kg  $=$  79.89 kg CO2e

Therefore, the total CO2e emissions from herbicide production for the farm in the North Eastern Hill zone range from 54.66 kg to 79.89 kg of CO2e.

## D Survey design

Figure 5 shows the design of our survey with the introduction and one exemplary question.

*[página 21 do PDF](https://arxiv.org/pdf/2412.15235#page=21)*

<table>
<tr><th>Storage Guide</th><th></th><th></th><th></th><th></th></tr>
<tr><td>Harvesti</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>Stage</td><td></td></tr>
<tr><td></td><td></td><td></td><td>Quantity</td><td></td></tr>
<tr><td></td><td></td><td></td><td>Name</td><td></td></tr>
<tr><td></td><td></td><td></td><td>rbicideList</td><td></td></tr>
<tr><td></td><td></td><td></td><td>Stage</td><td></td></tr>
<tr><td></td><td></td><td></td><td>Quantity Herbicide</td><td></td></tr>
<tr><td></td><td></td><td></td><td>Name</td><td></td></tr>
<tr><td></td><td>ame</td><td></td><td></td><td></td></tr>
<tr><td></td><td>ication tage of Ap</td><td></td><td></td><td></td></tr>
<tr><td>Irriga</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>antity</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>HerbicideList</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>Stage</td><td></td></tr>
<tr><td></td><td>Herbicide</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>Herbicide</td><td>Quantity</td><td></td></tr>
<tr><td>Weed Manag</td><td>Weed Types</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>Name</td><td></td></tr>
<tr><td></td><td>Weed Name</td><td></td><td></td><td></td></tr>
<tr><td>Quantity</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Fungicide</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Name</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Method</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Crop</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Depth</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Seed Spacin</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Value</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Sowing Time</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>Soil Moisture</td><td></td><td></td><td></td></tr>
<tr><td>and Prepar</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Instructions</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>For Nutrients</td><td></td><td></td><td></td></tr>
<tr><td>For Water</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Soil R</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>Avoid Soil Type</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Soil Type Name</td><td></td><td></td><td></td></tr>
<tr><td></td><td>Negative Effects</td><td></td><td></td><td></td></tr>
<tr><td></td><td>For Flo wering</td><td></td><td></td><td>Fertilizer Application Requirements</td></tr>
<tr><td></td><td>For Germination</td><td></td><td>Seed Recommendations See</td><td>Seeding Rate</td></tr>
<tr><td>rowing Zone</td><td>gZones</td><td>CropGrowingZone</td><td>Regions</td><td>Late Sowing Time</td></tr>
<tr><td>CropType Types</td><td>Used For ame</td><td></td><td>Name</td><td>Early Sowing Time</td></tr>
<tr><td></td><td></td><td></td><td></td><td>Variety Name</td></tr>
<tr><td>Name</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td colspan="2">Figure 3: Agriculture ontology</td><td></td></tr>
</table>

*[página 22 do PDF](https://arxiv.org/pdf/2412.15235#page=22)*

## OG-RAG: Ontology-Grounded Retrieval-Augmented Generation For Large Language ModelsA PREPRINT

(Title) [Author] (Theme Summary (Created) (Has Thumbnail  $\overline { { \mathrm { E m b a r g o e d } } } \overline { { U n t i l } }$  (Modified) (Published) (Has Events) (EventList) (Event Tide) (Event Summary] (Theme) (Has Location) [Mentions Persons ] Event) (EventLis (Date of Birth) (Date of Death) Nam ocation) Mentions Organizations] (Sub Event Of) (Notably Associated With] OrganizationList] (Event) (Event) Organization OrganizationList] Alias (Notably Associated With]

## Figure 4: News ontology

<table>
<tr><th>Timing</th><th></th><th>Timing</th><th></th></tr>
<tr><td colspan="2">These page timer metrics will not be displayed to the recipient.</td><td colspan="2">These page timer metrics will not be displayed to the recipient.</td></tr>
<tr><td>First Click</td><td>4.763 seconds</td><td>First Click</td><td>O seconds</td></tr>
<tr><td>Last Click</td><td>4.763 seconds</td><td>Last Click</td><td>O seconds</td></tr>
<tr><td>Page Submit </td><td>O seconds</td><td>Page Submit </td><td>O seconds</td></tr>
<tr><td>Click Count</td><td>1 didks</td><td>Click Count</td><td>O didks</td></tr>
</table>

Given the query below, you are supposed to verify the claims in the response using the adjoining context. How old are you? Query: What is the name of the crop that requires seeds with a germination rate of at Under 18 least 80%, should be harvested when 85-90% pods have turned brown and lost their O green color, and should be stored in a cool, dry place using hermetic storage bags for long-term storage? 18-24 years old Response

O

## Soybean

<table>
<tr><th>25-34 years old</th><th></th></tr>
<tr><td>O</td><td>Context</td></tr>
<tr><td>HARVESTING &amp; THRESHNG</td><td></td></tr>
</table>

<table>
<tr><th>35-44 years old</th><th></th></tr>
<tr><td>o</td><td></td></tr>
<tr><td></td><td>• Optimun time of harvesting is very important for soybean as it causes yield loss due to shattering and</td></tr>
<tr><td></td><td>seed viability lossdue to field weathering. - Initiation of change of pod color (physiological matunty) of</td></tr>
<tr><td></td><td>soybeanis the right indication to go for harvesting. Atthis time, the moisture percentageof soybean seed</td></tr>
<tr><td>45-54 years old O</td><td>is mound 14-16%.</td></tr>
<tr><td></td><td>Hence, the famers are advised not to waittill the foliage/plant tums yellow. Harvesting can be done</td></tr>
<tr><td></td><td>when 95%pod changes color fiom green. → The harvested soybean crop, after sun drying for 2-3 days is</td></tr>
<tr><td>$5-64 years old O</td><td>ready for threshing. Because of sowing ofsubsequent crop if threshingis to be perfonned later, the-</td></tr>
<tr><td></td><td>harvestedsoybean should be collected prefemblyon threshing ffoor and covered with tarpoline to avoid</td></tr>
<tr><td></td><td>damage from min'shattering. To maintainviability of the seod and to avoidloss/mechanical damage,</td></tr>
<tr><td></td><td>treshing should be done at 350-400 rpm. • The threshedsoybean should again be allowed to sun drying</td></tr>
<tr><td>65+ years old</td><td>for 3-4 days in order to bringdown the moisture up to 10% which is essential to avoid fungal in fection</td></tr>
<tr><td>O</td><td>during stonge. + The stonge place should be cool with aention and insect free. The soybean bags should</td></tr>
<tr><td></td><td>be kept upright as far as possible. If stacking is tobe done it should be only upto 4-5 bags of not more-</td></tr>
<tr><td></td><td>than 5 feet height (using platfonm) in ooder to maintainthe viability/gemmination ofsoybean seod. • While</td></tr>
<tr><td></td><td>moving the seed bags tostonge house,it should be carefully placed at the appropriate place/platfonn.</td></tr>
<tr><td></td><td>The seed bags should not be in direct contact wih floor/wall. The moisture seepagein the walls/floor may</td></tr>
<tr><td></td><td>be a source of infection of diseases,hence can he avoided for storage.</td></tr>
<tr><td></td><td>SEED GERMINATION TEST</td></tr>
<tr><td>How familiar are you with language models?</td><td>Fammers are advised to check gemmination statusof seed purchased/awailable withthem before sowing. To</td></tr>
<tr><td></td><td>arsure optimumplant population and thereby good yield, minimun 70% gemmination is essential. This</td></tr>
<tr><td></td><td>an bedone throughsowing of 100 seeds in ImXIm plot and it is kept moist. From 5-8 days emergence</td></tr>
<tr><td>Notat all familiar</td><td>is counted everydaytill the count is stabilized. The gemmination test ean also bedone by placing 100.</td></tr>
<tr><td>O</td><td>seodsin between two newspaper sheets and rollingthem with a moist cloth.</td></tr>
<tr><td>Somewhat familiar but don't use them often</td><td></td></tr>
<tr><td>O</td><td>How useful is the context for verifying the claims of the response?</td></tr>
<tr><td>Quite familiar but don't use them often.</td><td>Notat all useful</td></tr>
<tr><td>O</td><td>O</td></tr>
<tr><td>Nery familiar and use them often</td><td>Can be useful but not spedificto the query</td></tr>
<tr><td>O</td><td></td></tr>
<tr><td></td><td>Provides support for some dalms</td></tr>
<tr><td></td><td>Provides support for all daims</td></tr>
</table>

Given the query below, you are supposed to verify the daims in the response using the adjoining context. Query: What is the name of the crop that requires seeds with a germination rate of at least 80%, should be harvested when 85-90% pods have turmed brown and lost their. green color, and should be stored in a cool, dry place using hermetic storage bags for long-term storage?

Soybean Response (scrollable) Context (both sides are true) Crop Name: Soybean Harvesting Guidelines: Harvest when85-90% podshave tumed brown andlost their green color. The moisture content of theseeds should be around 10-12%. Seed Fungicide Requirements: - Fungicide Name: Thiram - Fungicide Quantity: 2-3 g/kg, seod Seed Germina tion Test Requireme nts: Soods should have a gemmination mte of at least 80%. Storage Guidellines: Storein a cool, dry place. he hemetic storge bags for long-term stonge. Crop Name: Soybean Hervesting Guidelines: Hrvest when 85-90% pods tum brown and hard. Seed Fungicide Requir ements: - Fungicide Name: Thimm or Cabendazim - Fungicide Quantity: 2g perkg of seods Seed Germination Test Requirements: Soods should have more than 80% gemmination. Storage Guidelines: Store in a cool and dry pla ce.

How useful is the context for verifying the claims of the response?

Notat all useful Can be useful but not spedific to the query Provides support for some daims Provides support for all daims

(a) Introduction page

O

(b) RAG context attribution

O

Figure 5: Survey design

(c) OG-RAG context attribution

