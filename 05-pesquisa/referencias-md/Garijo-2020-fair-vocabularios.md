---
titulo: "Garijo-2020-fair-vocabularios"
title: "boas práticas para publicar vocabulários e ontologias FAIR"
sidebar_label: "Garijo-2020-fair-vocabularios"
type: Extracted Text
resource: "https://arxiv.org/pdf/2003.13084"
sources:
  - resource: "https://arxiv.org/pdf/2003.13084"
  - resource: "https://arxiv.org/abs/2003.13084"
  - resource: "https://doi.org/10.48550/arXiv.2003.13084"
  - resource: ../referencias-pdf/Garijo-2020-fair-vocabularios.pdf
generated:
  by: pdf_para_markdown.py
  at: 2026-11-27
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2003.13084"
pdf-local: ../referencias-pdf/Garijo-2020-fair-vocabularios.pdf
pdf-versionado: nao
pdf-drive: "https://drive.google.com/file/d/1gnkOrw80x2sL7TVTYiMeT9S3Uxz1l36u/view"
url-inferida: nao
sha256-pdf: c36569f64ee6aa18246d105ed40061979e87fed88a3afcf0763740e414dce155
paginas: 16
paginas-com-texto: 16
imagens-unicas: 0
paginas-com-tabela-em-colunas: []
tabelas-html: 5
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-11-27
---

# boas práticas para publicar vocabulários e ontologias FAIR

> **PDF original:** [https://arxiv.org/pdf/2003.13084](https://arxiv.org/pdf/2003.13084) · **DOI:** [https://doi.org/10.48550/arXiv.2003.13084](https://doi.org/10.48550/arXiv.2003.13084) · **Página do artigo:** [https://arxiv.org/abs/2003.13084](https://arxiv.org/abs/2003.13084) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Garijo-2020-fair-vocabularios.pdf` · **Cópia no Drive (acesso restrito):** [abrir](https://drive.google.com/file/d/1gnkOrw80x2sL7TVTYiMeT9S3Uxz1l36u/view) · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (16 páginas); 5 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/2003.13084#page=1)*

## Best Practices for Implementing FAIR Vocabularies and Ontologies on the Web

Daniel Garijo1r0000´0003´0454´7145s and

arXiv:2003.13084v1 [cs.DL] 29 Mar 2020

$$\mathrm { M a r i a } \mathrm { P o v e d a - V i l l a l o n ^ { 2 [ 0 0 0 0 - 0 0 0 3 - 3 5 8 7 - 0 3 6 7 ] }$$

 $^ { 1 }$  Information Sciences Institute, University of Southern California [e-mail omitido]  $^ 2$  Ontology Engineering Group, Universidad Politecnica de Madrid [e-mail omitido]

Abstract. With the adoption of Semantic Web technologies, an increasing number of vocabularies and ontologies have been developed in different domains, ranging from Biology to Agronomy or Geosciences. However, many of these ontologies are still difficult to find, access and understand by researchers due to a lack of documentation, URI resolving issues, versioning problems, etc. In this chapter we describe guidelines and best practices for creating accessible, understandable and reusable ontologies on the Web, using standard practices and pointing to existing tools and frameworks developed by the Semantic Web community. We illustrate our guidelines with concrete examples, in order to help researchers implement these practices in their future vocabularies.

Keywords: Ontology metadata · Ontology publication · Ontology access · FAIR principles · Linked Data principles.

## 1 Introduction

In the last decade, a series of initiatives for open data, transparency and open science have led to the development of a myriad of datasets and linked Knowledge Graphs on the Web.3 Ontologies and vocabularies have been developed accordingly to represent the contents of these datasets and Knowledge Graphs and help in their integration and linking. However, while significant effort has been spent on making data Findable, Accessible, Interoperable and Reusable (FAIR) [18], ontologies and vocabularies are often difficult to access, understand and reuse. This may be due to several reasons, including a lack of definitions of ontology classes and properties; deprecated or unavailable imported ontologies, non-resolvable ontology URIs, lack of examples and diagrams in the documentation, or having scientific publications describing an ontology without any reference to its implementation.

The scientific community has started to acknowledge the need for ontologies to be properly documented, versioned, published and maintained following the  $^ { \, 3 }$  ht tps://1od-c1oud.net/

*[página 2 do PDF](https://arxiv.org/pdf/2003.13084#page=2)*

Linked Data Principles [6] and adapting the FAIR principles for data [8]. But these recommendations do not include guidelines on how to implement them for a target vocabulary. In this chapter we address this issue by describing how to make an ontology or vocabulary comply with the FAIR principles, including examples summarizing best practices from the community and our own experience; and pointing to popular existing tools and frameworks.

Our guidelines are aimed at ontology engineers, and therefore the paper is structured according to their ontology development processes: Section 2 describes several design decisions for an ontology URI (naming conventions, versioning, permanent URIs); Section 3 describes how to create a documentation that is easy to reuse and understand by others (minimum metadata, diagrams to include); Section 4 illustrates how to make an ontology accessible and findable in the Web; Section 5 points to existing end-to-end frameworks that support the ontology publication process; and Section 6 concludes our paper. We consider the design and development of an ontology out of the scope of this paper, as it has been covered by methodologies for ontology development (e.g., LOT4 or NeOn [14]).

## 2 Accessible Ontology URI Design

Ontologies are digital artifacts, and therefore their URIs should follow the Linked Data Principles,5 and use a URI namespace under the developer’s control. The rationale is simple: only in a domain under our control we will be able to serve the right serialization of the ontology.

When creating an ontology, it is also important to think carefully about its name, prefix and URI design. Well engineered ontologies are costly to produce, and therefore they should be accessible to other potential users (e.g., by avoiding complex URIs) and easy to differentiate from existing vocabularies.

In this section we describe our proposed best practices for designing URIs for ontologies to make them unique, easy to remember, and easy to maintain. We acknowledge that naming conventions may be subjective, but these practices reflect our experience in ontology development over a wide range of domains (smart cities, open science, meteorology, neuroscience, etc.) and therefore provide a good starting point. We divide our guidelines over four main key points for accessible ontology URI design: how to select a name and prefix (Section 2.1), whether to use hash or slash namespaces (Section 2.2), whether to use opaque URIs (Section 2.3), how to incorporate semantic versioning in your ontology URI (Section 2.4) and how to make your ontology URI permanent (Section 2.5).

For illustrating purposes, we will be using an example ontology throughout this paper, with the following URI: https://w3id.org/example#.

## 2.1 Ontology name and prefix

The name and prefix of an ontology are in most cases related to its application domain. Short and simple names will help others remember your ontology 4 https://lot.linkeddata.es/

5 https://www.w3.org/DesignIssues/LinkedData.html

*[página 3 do PDF](https://arxiv.org/pdf/2003.13084#page=3)*

easily. An extended practice is to use acronyms to abbreviate the title of longer ontologies, as in  $^ { \cdot \mathrm { T h e } }$  Data Catalog Ontology’’6 (with prefix  $\mathbf { d c a t } )$  or the “Friend of a Friend Ontology”7 (with prefix foaf).

Another aspect to consider when designing the name of your ontology is to avoid overlapping with other existing vocabularies. While it is possible to overload existing prefixes by assigning them a different URI, this often confuses potential re-users that are already familiar with the state of the art. A good strategy to prevent this problem is to look for existing prefixes in common vocabulary registries such as prefix.cc,8 Linked Open Vocabularies (LOV) [15] or Bioportal [17]. In our example ontology, by doing a quick search LOV and Bioportal, we can see that our example ontology URI has not been defined. However, the prefix “example” has already been registered to refer to “example.org”, a namespace defined to create sample URIs. Therefore we decide on exo (derived from example ontology) as our namespace prefix.

## 2.2 Hash versus slash URIs

When designing the URI of an ontology, it is important to determine whether the trailing element will be a hash (#) or a slash (/). On the one hand, using a hash makes serving the ontology easier,9 as the client looking at the URI strips only the part of the URI before the hash symbol. Everything after the hash symbol is interpreted as a fragment identifier, and may be ignored or used by browsers to refer to the right section of the HTML documentation (if available). W3C standards usually follow the hash convention, and we will follow it in our example as well.

On the other hand, using a slash allows treating each element of the ontology as a separate entity that may be described in an independent manner. This can be useful for organizational purposes when the ontology is big (thousands of classes) and returning a full serialization or rendering a single HTML documentation may be deemed too slow, showing instead each class and property separately. The Open Biomedical Ontology network^{10}\$ i s a n e x a m p l e o f t h i s c o n v e n t i o n .\$

## 2.3 Opaque URIs for classes and properties

Opaque URIs obfuscate the name of classes and properties that are part of your ontology. For instance, let us assume we have an “ExampleClassA” in our example ontology. In order to use opaque URIs, instead of using “ExampleClassA” we would associate the class with an identifier such as “EXO C0001”, and use it as part of its URI. This has two main advantages: First, if we decide to change the name of the class in the future, the URI of the class would not be affected by it.

6 https://www.w3.org/TR/vocab-dcat-2/ 7 http://xmlns.com/foaf/spec/ 8 http://prefix.cc 9 https://www.w3.org/wiki/HashVsSlash 10 http://www.obofoundry.org/

*[página 4 do PDF](https://arxiv.org/pdf/2003.13084#page=4)*

Second, identifiers are language agnostic. For instance, someone using another alphabet (e.g., chinese, cyrillic, etc.) would be able to refer to the same URI with the corresponding label. Examples of ontologies that follow this convention can be found in the Open Biomedical Ontologies, but it is also followed by commonly used knowledge graphs such as Wikidata [16].

The main drawback of using opaque URIs is the difficulty of interpreting properly classes and properties, which usually requires additional tooling for displaying the right labels. For this reason, we will not use them in our example.

## 2.4 Ontology versioning

Ontologies often have multiple versions, and these should be appropriately annotated as part of the ontology metadata (e.g., with the property owl:versionIRI and owl:versionInfo).We recommend using semantic versioning11 as a guideline for identifying the different versions of an ontology, as it has become a common practice in software engineering. In semantic versioning, each version id should follow the format X.Y.Z, where X represents a major version (e.g., defining a set of classes and properties to support new use cases), Y represents a minor version (e.g., adding a single property or class), and Z represents patches or quick bug fixes (updating a label, adding examples, etc.). In our example ontology, the first version is 1.0.0 (first major release), with the IRI “https&#58;//w3id.org/example/1.0.0”, which we would represent in the ontology as follows:

&lt;https&#58;//w3id.org/example> rdf:type owl:Ontology ; owl:versionIRI &lt;https&#58;//w3id.org/example/1.0.0> ; owl:versionInfo "1.0.0"@en .

As shown in the example, the version IRI is independent from the URI of the ontology (’https://w3id.org/example\#’’). It is  $\mathbf { d i s c o u r a g e d }$  to include version numbers as part of the ontology URI, as it would deeply affect interoperability of its instances. For example, consider we had used  $^ { \cdot }$  https://w3id.org/example/1.0.0\#’’ as the ontology URI, and we had populated a Knowledge Graph with two instances of “ExampleClassA”:

@prefix exo: &lt;https&#58;//w3id.org/example/1.0.0#> . @prefix ex-inst: &lt;https&#58;//example.org/instance/> . ex-inst:instance1 a exo:ExampleClassA . ex-inst:instance2 a exo:ExampleClassA .

If we now released another version of the ontology (1.0.1), all the URIs of ExampleClassA would change (highlighted in blue below):

@prefix exo2: &lt;https&#58;//w3id.org/example/1.0.1#> . @prefix ex-inst: &lt;https&#58;//example.org/instance/> . ex-inst:instance1 a exo2:ExampleClassA . ex-inst:instance2 a exo2:ExampleClassA . 11 https://semver.org/

*[página 5 do PDF](https://arxiv.org/pdf/2003.13084#page=5)*

This is an undesired behavior, because it makes ex-inst:instance1 and exinst:instance2 instances of two different classes (exo:ExampleClassA and exo2:exampleClassA) instead of a single one. Instead, we want all the instances of a class to be compatible across different ontology versions:

@prefix exo: &lt;https&#58;//w3id.org/example#> . @prefix ex-inst: &lt;https&#58;//example.org/instance/> . ex-inst:instance1 a exo:ExampleClassA . ex-inst:instance2 a exo:ExampleClassA .

By following this convention, we can continue doing ontology releases with appropriate versioning, while keeping the classes and properties consistent in terms of their URI.

## 2.5 Using permanent URIs

When publishing an ontology on the Web, it is recommended to think about its long term sustainability, specifically if it gets widely adopted. For example, what will happen to the domain used for the namespace URI of an ontology after several years? (i.e., when the funding for the related research project is over). Likewise, if the ontology is hosted on a server in a university or company, what will happen if the server name changes; or if the person in charge of maintaing it needs to move the ontology hosting to another institution?

Permanent URIs services are community driven initiatives designed to address these issues. The idea behind them is simple: instead of minting a URI for a resource, users may use these services to create a proxy URI which can then be redirected to wherever the target resource is stored at any point in time. That way, if the target resource is moved, developers just have to update its location without changing its permanent URL. There are several open, free services to create permanent URLs on the Web, among which purl.org12 (now hosted by the Internet Archive) and w3id13 (created by the W3C Permanent Identifier Community Group and supported by several companies) are perhaps the most commonly used. We recommend using permanent URIs in ontologies in order to support their long term sustainability. In fact, our example ontology uses a w3id: https://w3id.org/example. Creating a w3id is as simple as forking a GitHub repository and following the instructions in the readme file.14 An advantage of w3id versus purl.org is that you have control on how to redirect the ontology to its different serializations (a full example is available in Section 4).

## 3 Generating Reusable Ontology Documentation

We refer to “ontology documentation” as the collection of documents and explanatory comments generated during the entire ontology building process [14].

 $^ { 1 2 }$  https://archive. org/servi ces/pur1/ 13 https://w3id.org/ 14 https://github.com/perma-id/w3id.org

*[página 6 do PDF](https://arxiv.org/pdf/2003.13084#page=6)*

These documents are critical for helping others understand an ontology: documentation provides context, accurate definitions and examples of the different concepts that are included. In fact, an important part of the documentation is usually provided within the ontology itself through ontology metadata and natural language annotations. However, some of the documents may be external to the ontology, such as the ontology requirements document, other sources used during the knowledge acquisition phase, the conceptualization diagrams, examples of use, etc.

In this section we describe our recommended best practices to generate ontology metadata and human oriented documentation, including diagramming guidelines to show the relationships between classes in a visual manner.

## 3.1

## Ontology Metadata

When creating an ontology, it is crucial to describe it with appropriate metadata for others to understand it correctly. For example, if some of the classes are ambiguously defined, other researchers may misinterpret their meaning when incorporating them into their work. We distinguish two main categories of metadata in an ontology: the metadata associated with the ontology itself and the metadata associated with its elements (classes, object properties, datatype properties and individuals).

The metadata associated to the ontology itself is important to provide an overview and identify an ontology, understand its usage conditions and understand its provenance. Table 1 shows our recommended and optional annotation properties for describing ontologies, along with candidate properties that can be reused from existing vocabularies and standards.15 The recommended properties are license (critical for others to know how the ontology may be used; we recommend a CC-BY license); creator, contributor, creation date and previous version to track the provenance of the ontology and compare against earlier versions; namespace URI and version IRI to properly identify the ontology; and prefix,  $t i t l e$  and  $d e s c r i p t i o n$  to provide a quick overview on what the ontology does and how to properly refer to it. Finally, a citation is recommended for letting other users know how to attribute the authors of the ontology. For the rest of the section, we will be using the following namespaces:16

rdfs owl bibo foaf &lt;http&#58;//www.w3.org/2000/01/rdf-schema#> &lt;http&#58;//www.w3.org/2002/07/owl#> &lt;http&#58;//purl.org/ontology/bibo/> &lt;http&#58;//xmlns.com/foaf/0.1/> dcterms &lt;http&#58;//purl.org/dc/terms/> vaem &lt;http&#58;//www.linkedmodel.org/schema/vaem> vann sw &lt;http&#58;//purl.org/vocab/vann/> &lt;http&#58;//www.w3.org/2003/06/sw-vocab-status/ns#> 15 Other vocabularies (e.g., https://schema.org) are alternatives to the ones proposed. See https://w3id.org/widoco/bestPractices for additional suggestions. 16 For reference, the TTL version of our example ontology is available at https://dgarijo.github.io/example/release/1.0.1/ontology.ttl

*[página 7 do PDF](https://arxiv.org/pdf/2003.13084#page=7)*

Best Practices for FAIR Vocabularies

Table 1. Recommended and optional metadata for describing ontologies

<table>
<tr><th>Property name</th><th>Annotation Property</th><th>Rationale</th><th>Guideline</th></tr>
<tr><td>License</td><td>dcterms:license</td><td>Usage conditions</td><td>Recommended</td></tr>
<tr><td>Creator</td><td>dcterms:creator</td><td colspan="2">Provenance and attribution Recommended</td></tr>
<tr><td>Contributor</td><td>dcterms:contributor</td><td colspan="2">Provenance and attribution Recommended</td></tr>
<tr><td>Creation date</td><td>dcterms:created</td><td>Provenance</td><td>Recommended</td></tr>
<tr><td>Previous version</td><td>owl:priorVersion</td><td colspan="2">Provenance and comparison Recommended</td></tr>
<tr><td>Namespace URI</td><td>vann:preferredNamespaceUri</td><td>Identifying the ontology</td><td>Recommended</td></tr>
<tr><td>Version IRI</td><td>owl:versionIRI</td><td>Versioning</td><td>Recommended</td></tr>
<tr><td>Prefix</td><td colspan="2">vann:preferredNamespacePrefix Identifying the ontology</td><td>Recommended</td></tr>
<tr><td>Title</td><td>dcterms:title</td><td>Understanding</td><td>Recommended</td></tr>
<tr><td>Description</td><td>dcterms:description</td><td>Understanding</td><td>Recommended</td></tr>
<tr><td>Citation</td><td>dcterms:bibliographicCitation</td><td>Credit</td><td>Recommended</td></tr>
<tr><td>Abstract</td><td>dcterms:abstract</td><td>Additional information</td><td>Optional</td></tr>
<tr><td>See also</td><td>rdfs:seeAlso</td><td>Additional information</td><td>Optional</td></tr>
<tr><td>Status</td><td>sw:status</td><td>Maturity information</td><td>Optional</td></tr>
<tr><td colspan="2">Backward compatibility owl:backwardCompatibility</td><td>Version compatibility</td><td>Optional</td></tr>
<tr><td>Incompatibility</td><td>owl:incompatibleWith</td><td>Version compatibility</td><td>Optional</td></tr>
<tr><td>Modification Date</td><td>dcterms:modified</td><td>Provenance and timeliness</td><td>Optional</td></tr>
<tr><td>Issued date</td><td>dcterms:issued</td><td>Provenance and timeliness</td><td>Optional</td></tr>
<tr><td>Source</td><td>dcterms:source</td><td>Provenance</td><td>Optional</td></tr>
<tr><td>Publisher</td><td>dcterms:published</td><td>Provenance</td><td>Optional</td></tr>
<tr><td>DOI</td><td>bibo:doi</td><td>Bibliographic information</td><td>Optional</td></tr>
<tr><td>Logo</td><td>foaf:logo</td><td>Identifying the ontology</td><td>Optional</td></tr>
<tr><td>Diagram</td><td>foaf:depiction</td><td>Visual documentation</td><td>Optional</td></tr>
</table>

The optional properties included in Table 1 are not critical to identify or reuse a target ontology, but provide additional insight and ease its understanding. These properties include having an abstract and see also with an additional overview of the ontology and links to related resources; a status to describe its maturity (first draft, specification, etc.); information about the backward compatibility or other incompatible versions of the ontology; the modification and issue dates; the original source that led to the definition of the ontology (requirement document, use cases, etc.); information about the publisher organization supporting the ontology; the DOI to accessed to a publication about the ontology; and information about the logo and diagrams that can be used as a visual aid for the ontology.

Table 2 shows the recommended and optional metadata properties for classes, properties, data properties and individuals. Recommended metadata properties include a human-readable label to identify the term (using as many languages as needed); and a definition for the ontology term that is as accurate as possible. Definitions should be clear and illustrative, as classes and property names may have different meanings to different researchers.

The rest of the properties in Table 2 are nice to have to improve the understanding of ontology terms. These include examples that illustrate how to use a term; its status (e.g., deprecated, under discussion, etc.); the rationale for including a term in the ontology (which may reflect consensus from a discussion); and the source material that motivated the inclusion of the term.

*[página 8 do PDF](https://arxiv.org/pdf/2003.13084#page=8)*

Table 2. Recommended and optional properties for describing ontology terms

<table>
<tr><th colspan="3">Property name Annotation Property Rationale</th><th>Guideline</th></tr>
<tr><td>Label</td><td>rdfs:label</td><td>Readibility</td><td>Recommended</td></tr>
<tr><td>Definition</td><td>rdfs:comment</td><td colspan="2">Understanding Recommended</td></tr>
<tr><td>Example</td><td>vann:example</td><td colspan="2">Understanding Optional</td></tr>
<tr><td>Status</td><td>sw:term status</td><td colspan="2">Understanding Optional</td></tr>
<tr><td>Rationale</td><td>vaem:rationale</td><td colspan="2">Understanding Optional</td></tr>
<tr><td>Source</td><td>dcterms:source</td><td>Provenance</td><td>Optional</td></tr>
</table>

## 3.2

## Creating a Human-Readable Documentation

Ontologies are usually designed in editors and then exported in formats (Turtle, RDF/XML, JSON-LD, etc.) that are difficult to navigate by humans. Researchers often address this issue by pointing to an associated paper or report, but these usually describe a scientific contribution rather than the definitions of each ontology concept in detail. A better solution is to create a documentation for all the terms in the ontology. Since this can be a time-consuming task, the Semantic Web community has developed tools to help ontology documentation. Given an OWL file as input, these tools generate an HTML documentation from the metadata included in the ontology itself (by retrieving the annotation properties recommended in Section 3.1), creating sections for all classes, properties, data properties and named individuals. Popular tools for ontology documentation include WIDOCO [3] (an evolution of the Live OWL Documentation Environment [12] that includes automated visualization diagrams through the WebVowl tool [9]), Parrot [2] or OwlDoc17 (integrated with the Prot´eg´e Ontology editor [11]).

We recommend creating an HTML documentation for ontologies, as it makes them easier for others to understand and navigate on the Web. The tools introduced above are a good starting point for documentation generation, but we recommend expanding their results with additional motivation and context for the target ontology, pointers to the requirements and rationale; and custom diagrams with examples that illustrate how to use ontologies in practice.

## 3.3

## Ontology visualization

Graphical representations of ontologies help users understand their structure, relationships and usage. Since there is no standard convention for ontology diagrams, developers have adopted several approaches, such as UML-alike diagrams in the SAREF ontologies;^{18}\$ s e m a n t i c n e t w o r k o r i e n t e d d i a g r a m s i n t h e S S N O n -\$ tology;^{19}\$ o r c u s t o m d i a g r a m s a s i n t h e P r o v e n a n c e O n t o l o g y . ^ { 2 0 }\$

17 https://protegewiki.stanford.edu/wiki/OWLDoc 18 See the SAREF4AGRI extension https://w3id.org/def/saref4agri 19 Semantic Sensor Network Ontology https://www.w3.org/TR/vocab-ssn/ 20 PROV-O: The PROV Ontology http://www.w3.org/TR/prov-o/

*[página 9 do PDF](https://arxiv.org/pdf/2003.13084#page=9)*

<table>
<tr><th></th><th>las</th><th></th></tr>
<tr><td>Class2</td><td>Class1</td><td>Class2</td></tr>
<tr><td></td><td>Claesi</td><td>conteuralentiase? Classe</td></tr>
<tr><td>subClassOf&gt;&gt; dfs</td><td></td><td></td></tr>
<tr><td>Class2 Class2</td><td></td><td></td></tr>
<tr><td>Clas</td><td>ass</td><td></td></tr>
</table>

Fig. 1. Recommended notation for classes.

In the last years, conventions for ontology diagrams have been proposed (e.g., VOWL [10] and Graffoo21) but none have been standardized yet. In this section we suggest guidelines for generating ontology diagrams based on the UML.Ont profile proposed at [4].22 The rationale for our recommendation is that UML is commonly used in software engineering, and it is familiar to software developers.

Figure 1 depicts our proposed graphical representations for classes, class restrictions and class axioms. Named classes are represented by labelled boxes (1.a); while class restrictions or anonymous classes are represented by empty boxes (1.b). Intersection class descriptions are represented either by using an empty circle with the &lt;&lt;owl: intersectionOf>> stereotype (1.c.i); or an icon including the symbol “r” (1.c.ii). Similarly, union class descriptions may use an empty circle with the &lt;&lt;owl:union0f>> stereotype (1.d.i); or an icon including the symbol “U” (1.dii).

Subclasses are represented using the generalization arrow used in UML (1.e.i) or with a dependency arrow with the &lt;&lt;rdfs:subClassOf>> stereotype (1.e.ii); and equivalent classes are represented with double-sided UML depen- 21 Specification available at https://essepuntato.it/graffoo/specification 22 The original UMLLOnt profile uses custom labels and dependencies to cover OWL 1 constructs. Here labels are mapped to the OWL and RDF(S) constructs.

*[página 10 do PDF](https://arxiv.org/pdf/2003.13084#page=10)*

dency arrows with the &lt;&lt;owl:equivalentClass>> (1.f.i) stereotype or by a circle including the symbol  $^ { , \prime } \! \equiv \! ’$  (1.f.ii). Lastly,  $\mathbf { d i s j o i n t }$  classes may be represented with double-sided UML dependency arrows, using the &lt;&lt;owl:disjointWith>> stereotype (1.g.i) or with a circle including the symbol “K” (1.g.ii).

Figure 2 illustrates guidelines on how to represent object properties. When the domain or range are not known (2.a), properties can be represented with dotted arrows (2.a.i); or with a diamond with the &lt;&lt;owl:ObjectProperty>> stereotype (2.a.ii). Subproperties may be represented with the UML dependency arrow with the &lt;&lt;owl:subPropertyOf>> stereotype linking the arrows that represent the involved object properties (2.b.i) or with an UML dependency unidirectional arrow with the &lt;&lt;owl:subPropertyOf>> stereotype linking the diamonds that represent the involved object properties (2.b.ii). When domain and range are known, properties can be represented with a solid line between source and target classes (2.c.i) or with a labelled diamond accompanied by dotted arrows labelled with &lt;&lt;rdfs:domain>> and &lt;&lt;rdfs:range>> respectively (2.c.ii). Equivalent (2.d) and inverse object properties (2.e) can be represented by using a bidirectional arrow with the &lt;&lt;owl:equivalentProperty>> and &lt;&lt;owl:inverseOf>> stereotypes between the lines (2.d.i and 2.e.i) or using diamond shapes (2.d.ii and 2.e.ii). Lastly, functional (2.f), transitive (2.g) and symmetric (2.h) object properties can be represented using a shared notation: either by adding the first initial of the property type (F, T or S) to the object property label attached to the arrow that represents the object property; or by a labelled diamond, which represents the object property itself, including the corresponding stereotype (e.g., &lt;&lt;owl:FunctionalProperty>>).

Figure 3 shows how to represent datatype properties. When the domain or range are not known (3.a) datatype properties may be represented as labelled dashed boxes attached to boxes representing classes (3.a.i); or as a diamond with &lt;&lt;owl:DatatypeProperty>>. Subproperties for datatypes may be represented with a UML dependency arrow with the &lt;&lt;owl:subPropertyOf>> stereotype linking the diamonds that represent the involved datatype properties (3.b). When the domain and/or range are known, the box representing the datatype property may be depicted with a solid line indicating that the domain of the datatype property is the attached class and the range may be included following the characters “::” after the datatype label (3.c.i). Alternatively, a labelled diamond may be used accompanied by dotted arrows labelled with the &lt;&lt;rdfs:domain>> and &lt;&lt;rdfs:range>> stereotypes respectively (3.c.ii). Equivalent datatype properties may be represented by a UML dependency bidirectional arrow with the &lt;&lt;owl:EquivalentProperty>> stereotype linking the diamonds that represent the datatype properties (3.d). Functional datatype properties may be represented by adding “(F)” to the datatype property label (3.e.i) or by a labelled diamond including the &lt;&lt;owl:FunctionalProperty>> stereotype (3.e.ii).

Finally, Figure 4 proposes how to represent individuals and class membership. Individuals or instances may be represented by labelled boxes with underlined names or identifiers (4.a). Class membership may be represented with labelled

*[página 11 do PDF](https://arxiv.org/pdf/2003.13084#page=11)*

<table>
<tr><th>2.a) Object property</th><th colspan="2">2.b) Subproperty for object properties</th><th></th></tr>
<tr><td>2.a.i</td><td>objectProperty2</td><td></td><td>2.b.i</td></tr>
<tr><td></td><td>&lt;&lt;owl:subPropertyOf&gt;&gt;</td><td></td><td></td></tr>
<tr><td>Class2 Class1 objectProperty1</td><td>objectProperty2</td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>2.b.</td></tr>
<tr><td>&lt;&lt;owl:ObjectProperty&gt;&gt;</td><td>&lt;&lt;owl:ObjectProperty&gt;&gt;</td><td></td><td></td></tr>
<tr><td>objectProperty1</td><td>objectProperty1</td><td></td><td></td></tr>
<tr><td></td><td colspan="3">&lt;&lt;owl:subPropertyOf&gt;&gt;</td></tr>
<tr><td>2.c) Domain and Range for object properties</td><td></td><td></td><td></td></tr>
<tr><td>2.c.i</td><td></td><td>&lt;&lt;owl:ObjectProperty&gt;&gt; objectProperty2</td><td></td></tr>
<tr><td>Class2 objectProperty1 Class1</td><td></td><td></td><td></td></tr>
<tr><td></td><td colspan="2">2.d) Equivalent object properties</td><td></td></tr>
<tr><td>2.c.ii</td><td>objectProperty1</td><td>•</td><td>2.d.i</td></tr>
<tr><td>&lt;&lt;owl:ObjectProperty&gt;&gt;</td><td></td><td></td><td></td></tr>
<tr><td>objectProperty1</td><td colspan="2">&lt;&lt;owl:equivalentProperty&gt;&gt;</td><td></td></tr>
<tr><td>&lt;&lt;rdfs:domain&gt;&gt; &lt;&lt;rdfs:range&gt;&gt;</td><td>objectProperty2</td><td></td><td></td></tr>
<tr><td>V S</td><td></td><td></td><td></td></tr>
<tr><td>Class1 Class2</td><td></td><td></td><td></td></tr>
<tr><td></td><td>&lt;&lt;owl:ObjectProperty&gt;&gt; objectProperty1</td><td></td><td>2.d.i</td></tr>
<tr><td>2.e) Inverse object properties</td><td></td><td></td><td></td></tr>
<tr><td>2.e.i objectProperty1</td><td></td><td></td><td></td></tr>
<tr><td>N</td><td>&lt;&lt;owl:equivalentProperty&gt;&gt;</td><td></td><td></td></tr>
<tr><td>&lt;&lt;owl:inverseOf&gt;&gt;</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td>&lt;&lt;owl:ObjectProperty&gt;&gt;</td><td></td></tr>
<tr><td>objectProperty2</td><td></td><td>objectProperty2</td><td></td></tr>
<tr><td>&lt;&lt;owl:ObjectProperty&gt;&gt; objectProperty1</td><td colspan="2">2.f) Functional object property</td><td></td></tr>
<tr><td></td><td>objectProperty1 (F)</td><td></td><td>2.f.i</td></tr>
<tr><td>&lt;&lt;owl:inverseOf&gt;&gt;</td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td>2.f.i</td></tr>
<tr><td>&lt;&lt;owl:ObjectProperty&gt;&gt;</td><td colspan="2">&lt;&lt;owl:FunctionalProperty&gt;&gt;</td><td></td></tr>
<tr><td>objectProperty2</td><td>objectProperty1</td><td></td><td></td></tr>
<tr><td>2.g) Transitive object property</td><td colspan="2">2.h) Symmetric object property</td><td></td></tr>
<tr><td>objectProperty1 (T)</td><td>objectProperty1 (S)</td><td></td><td></td></tr>
<tr><td>l:Tra ropert</td><td>wl:Sym</td><td></td><td></td></tr>
<tr><td></td><td>objec</td><td>ty</td><td></td></tr>
</table>

Fig. 2. Recommended notation for object properties.

boxes containing the individual name followed by the character “:” and the class name, all underlined (4.b.i); by a linking the individual box with the class using a unidirectional UML dependency arrow with the stereotype &lt;&lt;rdf:type>> (4.b.ii) or with a underlined labelled box for the individual attached to the class.

## 4 Ontology Publication on the Web

Once an ontology is fully implemented and documented, it is time to make it accessible and findable in the Web. In this section we briefly describe the best

*[página 12 do PDF](https://arxiv.org/pdf/2003.13084#page=12)*

Garijo and Poveda-Villal´on

dat owl:DatatypeProperty>> datatypeProperty1

dataty

Fig. 3. Recommended notation for datatype properties.

<table>
<tr><th>4.a) Individual</th><th></th><th>.b) Class</th></tr>
<tr><td>Individual1</td><td>4.b.i</td><td>Class1</td></tr>
<tr><td></td><td>Individual1:Class1</td><td>Class1</td></tr>
<tr><td></td><td></td><td>Individual1 Individual1</td></tr>
</table>

Fig. 4. Recommended notation for individuals.

practices to perform content negotiation to serve a target ontology in multiple formats (Section 4.1) and registries for describing new ontologies (Section 4.2).

4.1 Ontology Accessibility in Multiple Interoperable Formats Ontologies should be made available in both human and machine readable manner using a single identifier: the ontology URI. This way we can make any ontology resolve to its HTML documentation when accessed by a user in a browser; and resolve to a standard RDF serialization when importing it in an ontology editor. In order to distinguish the target resource to serve (HTML or RDF serialization), we must implement a 303 See Other redirect, 23 a common practice in the Semantic Web community for doing content negotiaiton over URIs. This  $^ { 2 3 }$  https : //too1s . ietf .org/htm1/rf c7231\#page-57

*[página 13 do PDF](https://arxiv.org/pdf/2003.13084#page=13)*

type of redirect indicates the location of a target resource in the server based on the received request, but has to be appropriately configured on the server where we are hosting the ontology. Fortunately, there are W3C best practices (recipes) on how to configure an Apache HTTP server -a commonly used type of server for serving files- for hash ended and slash ended ontologies.24 Here we expand these practices with our example ontology to illustrate: 1) How to support multiple serializations of an ontology (HTML and Turtle); 2) how to support version redirection, as we would like all the versions of the ontology to be appropriately available, not only the latest; 3) How to specify if a serialization is not supported (for example, requests for JSON-LD will return a 406 non-acceptable code, rather than an RDF/XML serialization); and 4) how to implement a default response in case the user agent doing the request does not specify a target in the request (by default we return Turtle). The htaccess file to be placed in the server (in an “/example” folder) would look as follows:

## Turn off MultiViews (Apache-specific command)

Options -MultiViews # Directive to specify supported types besides html and xml # Standard RDF serialization formats include Turtle, RDF/XML, N-Triples and JSON-LD AddType text/turtle .ttl RewriteEngine on # Rewrite rule for accessing the latest version. RewriteCond %{HTTP\_ACCEPT} !application/rdf\+xml.\*(text/html|application/xhtml\+xml) RewriteCond %{HTTP\_ACCEPT} text/html [OR] RewriteCond %{HTTP\_ACCEPT} application/xhtml\+xml [OR] RewriteCond %{HTTP\_USER\_AGENT} ^Mozilla/.\* RewriteRule ^\$ https://dgarijo.github.io/example/release/1.0.1/index-en.html [R=303,L] # Rewrite rule to serve the Turtle serialization from the vocabulary URI (latest version) RewriteCond %{HTTP\_ACCEPT} text/turtle [OR] RewriteCond %{HTTP\_ACCEPT} text/\\* [OR] RewriteCond %{HTTP\_ACCEPT} \\*/turtle RewriteRule ^\$ https://dgarijo.github.io/example/release/1.0.1/ontology.ttl [R=303,L] # Rewrite rules for retrieving a particular version. RewriteCond %{HTTP\_ACCEPT} !application/rdf\+xml.\*(text/html|application/xhtml\+xml) RewriteCond %{HTTP\_ACCEPT} text/html [OR] RewriteCond %{HTTP\_ACCEPT} application/xhtml\+xml [OR] RewriteCond %{HTTP\_USER\_AGENT} ^Mozilla/.\* RewriteRule ^(.+)\$ https://dgarijo.github.io/example/release/ $1/index-en.html [R=303,L] # Rewrite rule to serve Turtle serialization of a particular version RewriteCond %{HTTP_ACCEPT} text/turtle [OR] RewriteCond %{HTTP_ACCEPT} text/\* [OR] RewriteCond %{HTTP_ACCEPT} \*/turtle RewriteRule ^(.+)$  https://dgarijo.github.io/example/release/ $1/ontology.ttl [R=303,L] # Rewrite rule for other non accepted formats RewriteCond %{HTTP_ACCEPT} .+ RewriteRule ^(.*)$  https://dgarijo.github.io/example/release/1.0.1/406.html [R=406,L] # Rewrite rule to serve the Turtle content from the vocabulary URI by default RewriteRule ^\$https://dgarijo.github.io/example/release/1.0.1/ontology.ttl [R=303,L]

In order to test the redirection, the easiest way is just to paste the URI of the ontology in Prot´eg´e or in your browser and check that both load the right  $^ { 2 4 }$  ht tp : //www . w3 . org/TR/swbp-vocab-pub/

*[página 14 do PDF](https://arxiv.org/pdf/2003.13084#page=14)*

serialization. Another possibility is to use a  $c u r l$  command,^{25}\$ e . g . , t o r e t r i e v e t h e\$ Turtle serialization:

## curl -sH "Accept: text/turtle" -L https://w3id.org/example#

If interested in a particular version, we can use its version IRI. For example, for the documentation of version 1.0.0:

## curl -sH "Accept: text/html" -L https://w3id.org/example/1.0.0

## 4.2 Making an Ontology Findable on the Web

Once an ontology is published in the Web, the next step is to ensure it can be easily found by others. There are three main activities that can help the visibility of an ontology:

1. Register the namespace prefix: prefix.cc,26 is a crowdsourced registry where users can vote the most popular URL for a given prefix.  
2. Register the ontology: There are a number of existing metadata registries that can be used for browsing existing ontologies [15][17]. Our recommendation is to look first for domain-specific registries (e.g., Bioportal [17] in the biomedical domain, Agroportal [7] in Agronomy, etc.) commonly used by the target community of interest. When domain-specific registries do not exist, we suggest registering the ontology in a domain-generic metadata registry, such as Linked Open Vocabularies [15] (which has a manual curation process to ensure that minimum metadata is provided) or FAIRsharing.27  
3. In-document annotations to help crawlers understand the metadata of the ontology when publishing it on the Web. For instance, annotations can be added in your HTML documentation through JSON-LD snippets:28

&lt;!-- Annotations for the example ontology --> &lt;script type="application/ld+json">{ "@context":"http://schema.org", "@type":"WebPage", "url":"https://w3id.org/example", "name":"The example ontology", "datePublished":"4-2-2020", "version":"1.0.1" "license":"http://creativecommons.org/licenses/by/2.0/", "author":[{"@type":"Person","name":"Daniel Garijo"}, }&lt;/script> {"@type":"Person","name":"Maria Poveda"}],

26 http://prefix.cc 27 https://fairsharing.org/standards/ 28 https://www.w3.org/TR/json-ld11/

 $^ { 2 5 }$  ht tps ://cur1 .haxx. se/

*[página 15 do PDF](https://arxiv.org/pdf/2003.13084#page=15)*

## 5 Ontology Documentation and Publication Frameworks

Semantic Web researchers and practitioners have developed methods and tools for easing ontology engineering, development, publication and exploitation. A number these tools have already been mentioned in the corresponding sections of this chapter, however, they are not always integrated as part of an end-to-end framework, and researchers have to use them separately.

More recently, frameworks inspired in the software continuous integration practices have arisen to support ontology engineering activities in collaborative environments. These frameworks offer end-to-end solutions that support ontology engineers documenting, visualizing, testing and publishing their ontologies; and we recommend them as an entry point to adopt some of the practices described in this chapter. One example is OnToology [1], a web application29 that orchestrates ontology documentation, evaluation and publication on the Web with permanent URLs. Another similar approach is VoCol [5], which provides ontology developers with feedback on syntax and other errors and gives access to a human-readable presentation of a target ontology. Finally, PoolParty [13] is a commercial solution that also includes publication of thesauri, taxonomies and ontology management among other features.

## 6 Conclusions

In this chapter we have described implementation guidelines and recommendations for making ontologies findable (through metadata registries and annotations); accessible (through good practices in URI design and content negotiation), interoperable (showing how to serve ontologies in different standard serializations) and reusable (by describing the metadata and diagram guidelines needed for proper understanding) on the Web while following the Linked Data principles. A distinct feature of our guidelines is that we have illustrated how to carry out our recommendations with an example ontology and pointers to usable tools developed by the Semantic Web community in the last decade. Our recommendations reflect years of experience on ontology engineering and also summarize community discussions for ontology design and publication. Hence, we believe these guidelines are a comprehensive starting point for ontology developers who aim to make their ontologies FAIR and available on the Web.

## References

1. Alobaid, A., Garijo, D., Poveda-Villal´on, M., Santana-Perez, I., Fern´andez- Izquierdo, A., Corcho, O.: Automating ontology engineering support activities with OnToology. Journal of Web Semantics (2018)  
2. Alonso, C.T., Berrueta, D., Polo, L., Fernndez, S.: Current practices and perspectives for metadata on web ontologies and rules. International Journal of Metadata, Semantics and Ontologies 7(2), 93 (2012)

$$^ { 2 9 }$ http ://ontoo1ogy.1inkeddata . $\mathbf { e s } /$$

*[página 16 do PDF](https://arxiv.org/pdf/2003.13084#page=16)*

3. Garijo, D.: WIDOCO: A Wizard for Documenting Ontologies. In: The Semantic Web ISWC 2017, vol. 10588, pp. 94–102. Cham (2017)  
4. Haase, P., Brockmans, S., Palma, R., Euzenat, J., d’Aquin, M.: D1.1.2 updated version of the networked ontology model. Tech. rep., Universit¨at Karlsruhe (2009), NeOn Project. http://www. neon-project. org  
5. Halilaj, L., Petersen, N., Grangel-Gonz´alez, I., Lange, C., Auer, S., Coskun, G., Lohmann, S.: Vocol: An integrated environment to support version-controlled vocabulary development. In: 20th International Conference on Knowledge Engineering and Knowledge Management - EKAW 2016, Bologna, Italy. Lecture Notes in Computer Science, vol. 10024, pp. 303–319 (2016)  
6. Janowicz, K., Hitzler, P., Adams, B., Kolas, D., Vardeman II, C.: Five stars of Linked Data vocabulary use. Semantic Web 5(3), 173–176 (2014)  
7. Jonquet, C., Toulet, A., Arnaud, E., Aubin, S., Yeumo, E.D., Emonet, V., Graybeal, J., Laporte, M.A., Musen, M.A., Pesce, V., Larmande, P.: Agroportal: A vocabulary and ontology repository for agronomy. Computers and Electronics in Agriculture  $\mathbf { 1 4 4 , \ 1 2 6 - 1 4 3 }$  (2018)  
8. Le Franc, Y., Parland-von Essen, J., Bonino, L., Lehvslaiho, H., Coen, G., Staiger, C.: D2.2 fair semantics: First recommendations (Mar 2020), https://doi.org/10.5281/zenodo.3707985  
9. Lohmann, S., Link, V., Marbach, E., Negru, S.: WebVOWL: Web-based visualization of ontologies. In: Proceedings of EKAW 2014 Satellite Events. LNAI, vol. 8982, pp. 154–158. Springer (2015)  
10. Lohmann, S., Negru, S., Haag, F., Ertl, T.: VOWL 2: User-oriented visualization of ontologies. In: Proceedings of the 19th International Conference on Knowledge Engineering and Knowledge Management (EKAW ’14). LNAI, vol. 8876, pp. 266–  
281. Springer (2014)  
11. Musen, M.A.: The Prot´eg´e project: a look back and a look forward. AI Matters 1(4), 4–12 (Jun 2015)  
12. Peroni, S., Shotton, D., Vitali, F.: The Live OWL Documentation Environment: A Tool for the Automatic Generation of Ontology Documentation. In: Knowledge Engineering and Knowledge Management, vol. 7603, pp. 398–412. Springer Berlin Heidelberg, Berlin, Heidelberg (2012)  
13. Schandl, T., Blumauer, A.: Poolparty: Skos thesaurus management utilizing linked data. In: Extended Semantic Web Conference. pp. 421–425. Springer (2010)  
14. Surez-Figueroa, M.C.: NeOn Methodology for building ontology networks: specification, scheduling and reuse. Ph.D. thesis, Facultad de Informatica, Universidad Politcnica de Madrid (2010)  
15. Vandenbussche, P.Y., Atemezing, G.A., Poveda-Villaln, M., Vatant, B.: Linked Open Vocabularies (LOV): A gateway to reusable semantic vocabularies on the Web. Semantic Web 8(3), 437–452 (Jan 2017)  
16. Vrandei, D., Krtzsch, M.: Wikidata: a free collaborative knowledgebase. Communications of the ACM 57(10), 78–85 (Sep 2014)  
17. Whetzel, P.L., Noy, N.F., Shah, N.H., Alexander, P.R., Nyulas, C., Tudorache, T., Musen, M.A.: BioPortal: enhanced functionality via new Web services from the National Center for Biomedical Ontology to access and use ontologies in software applications. Nucleic Acids Research 39(suppl), W541–W545 (Jul 2011)  
18. Wilkinson, M.D., Dumontier, M., Aalbersberg, I.J., Appleton, G., Axton, M., Baak, A., Blomberg, N., et.al.: The FAIR Guiding Principles for scientific data management and stewardship. Scientific Data 3, 160018 (Mar 2016)
