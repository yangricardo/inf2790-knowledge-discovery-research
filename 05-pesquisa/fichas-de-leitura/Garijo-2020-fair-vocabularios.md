---
titulo: Ficha de leitura: Garijo e Poveda-Villalón (2020), boas práticas para publicar vocabulários e ontologias FAIR
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Garijo e Poveda-Villalón (2020), boas práticas para publicar vocabulários e ontologias FAIR"
description: "Texto de orientação (o próprio texto se chama de capítulo; versão do arXiv) sobre como publicar um vocabulário ou uma ontologia na Web de modo que siga os princípios FAIR (sigla em inglês para…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2003.13084"
  - resource: "https://doi.org/10.48550/arXiv.2003.13084"
  - resource: ../referencias-md/Garijo-2020-fair-vocabularios.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Garijo e Poveda-Villalón (2020), boas práticas para publicar vocabulários e ontologias FAIR

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2003.13084](https://arxiv.org/pdf/2003.13084) · **DOI:** [https://doi.org/10.48550/arXiv.2003.13084](https://doi.org/10.48550/arXiv.2003.13084) · **Página do artigo:** [https://arxiv.org/abs/2003.13084](https://arxiv.org/abs/2003.13084)
>
> **Texto extraído:** [`referencias-md/Garijo-2020-fair-vocabularios.md`](../referencias-md/Garijo-2020-fair-vocabularios.md) (marker-fast; 16 páginas, 5 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Garijo-2020-fair-vocabularios.pdf`, SHA-256 `c36569f64ee6…`
>
> **Palavras-chave** declaradas pelo artigo: Ontology metadata; Ontology publication; Ontology access; FAIR principles; Linked Data principles; arXiv cs.DL · inferidas da leitura: Hash versus slash URIs; Opaque URIs; ontology versioning; permanent URIs; ontology visualization; ontology documentation; w3id
<!-- estudo:fim -->

Texto de orientação (o próprio texto se chama de capítulo; versão do arXiv) sobre como publicar um vocabulário ou uma ontologia na *Web* de modo que siga os princípios FAIR (sigla em inglês para achável, acessível, interoperável e reutilizável); está na proposta como apoio à sugestão de publicar a ontologia de emendas como produto de uso público sob licença Creative Commons Atribuição (CC BY).

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Best Practices for Implementing FAIR Vocabularies and Ontologies on the Web*. Daniel Garijo (Information Sciences Institute, University of Southern California) e María Poveda-Villalón (Ontology Engineering Group, Universidad Politécnica de Madrid). arXiv:2003.13084v1 [cs.DL], 29/03/2020; 16 páginas | `[V]` PDF p. 1 |
| Link (DOI, arXiv ou página oficial) | [arXiv 2003.13084](https://arxiv.org/abs/2003.13084). O [INDEX](../referencias-pdf/INDEX.md) registra também o DOI do arXiv, 10.48550/arXiv.2003.13084, não conferido nesta leitura | `[V]` (identificador do arXiv); `[NV]` (DOI) |
| PDF local | `../referencias-pdf/Garijo-2020-fair-vocabularios.pdf` (fora do git; link original e sha256 no manifesto e no INDEX) | `[V]` INDEX |
| Estado da evidência | Versão do arXiv de um texto que se apresenta como capítulo (p. 1); o PDF não nomeia livro nem editora e não diz se houve revisão por pares. É guia de boas práticas, sem estudo empírico | `[V]` pp. 1 e 15; `[NV]` (veículo e revisão) |
| Licença do próprio artigo | O INDEX registra CC BY 4.0 no registro do arXiv; o texto lido não traz essa declaração e a página não foi reconsultada. É a licença do artigo, não a recomendação que ele faz | `[NV]` |
| Leitura | Texto extraído e `pdftotext` das 16 páginas; Tabelas 1 e 2, Figuras 1 a 4 e os trechos de código das pp. 13 e 14 conferidos na página renderizada | `[V]` |

## 2. O que foi avaliado

**Nada foi avaliado.** O texto não tem tarefa, base de dados, modelo, métrica, comparação medida nem execuções `[V]` (ausência no texto: a busca por *evaluat*, *assess*, *experiment*, *user study* e *survey* só acha *evaluation* como função de uma ferramenta, p. 15).

- **Objeto.** Diretrizes para tornar acessíveis, compreensíveis e reutilizáveis ontologias na *Web*, com práticas padrão e ferramentas existentes (p. 1), voltadas a engenheiros de ontologia (p. 2). `[V]`
- **Problema que o motiva** (p. 1): ontologias difíceis de achar, acessar e reutilizar por falta de definições, importações indisponíveis, identificadores que não resolvem, falta de exemplos e diagramas, ou publicações científicas que descrevem uma ontologia sem referência à implementação. `[V]`
- **Escopo** (p. 2): projeto do identificador (IRI, do inglês *Internationalized Resource Identifier*; o texto escreve em geral URI), documentação, publicação na *Web* e ferramentas de ponta a ponta. O projeto e o desenvolvimento da ontologia ficam **fora** (o texto remete às metodologias LOT e NeOn). `[V]`
- **Exemplo condutor.** Uma ontologia fictícia em `https://w3id.org/example#` (p. 2). `[V]`

## 3. Os números e o que cada um mede

O texto não traz número de resultado. A tabela reúne o que ele **recomenda ou sugere**. Todos os itens são **orientação sem avaliação empírica**: a base declarada é a experiência dos autores e discussões da comunidade (pp. 2 e 15), às vezes com um argumento ou um exemplo.

| Tema | O que o texto recomenda ou sugere | Razão dada no texto | Onde |
|---|---|---|---|
| Espaço de nomes | IRI sob controle de quem desenvolve, seguindo os princípios de *Linked Data* (dados ligados) | só num domínio sob controle se serve a serialização certa | p. 2 `[V]` |
| Nome e prefixo | Curtos e simples; não repetir prefixo já usado (consultar prefix.cc, *Linked Open Vocabularies*, ou LOV, e BioPortal) | lembrar e não confundir quem reutiliza | pp. 2-3 `[V]` |
| `#` ou `/` | Escolha a fazer: `#` facilita servir (o exemplo o adota, como os padrões do W3C); `/` ajuda em ontologia grande, de milhares de classes | desempenho e organização | p. 3 `[V]` |
| Identificadores opacos | Apresentados como opção, não recomendação: sobrevivem a mudança de nome e não dependem de língua; são difíceis de ler. O exemplo não os usa | custo de interpretação | pp. 3-4 `[V]` |
| Versionamento | Recomenda versionamento semântico X.Y.Z (maior, menor e correção), anotado com `owl:versionIRI` e `owl:versionInfo`; o IRI de versão, como `https://w3id.org/example/1.0.0`, é separado do IRI da ontologia; **desaconselha** pôr o número de versão no IRI da ontologia | com a versão no IRI, instâncias antigas e novas ficam em classes diferentes (exemplo, pp. 4-5) | pp. 4-5 `[V]` |
| IRI persistente | Recomenda serviço de identificador permanente: purl.org ou w3id; o w3id permite controlar o redirecionamento por serialização e se cria por *fork* de um repositório no GitHub | o domínio, o servidor ou o responsável podem mudar | p. 5 `[V]` |
| Licença | Metadado recomendado (`dcterms:license`); entre parênteses, **recomenda uma licença CC-BY, sem dizer a versão** | quem usa precisa saber como pode usar a ontologia | pp. 6-7 `[V]` |
| Metadados da ontologia | Recomendados: licença, criador, contribuidor, data de criação, versão anterior, IRI do espaço de nomes, IRI de versão, prefixo, título, descrição e citação. Opcionais: resumo, *see also*, estado, compatibilidade e incompatibilidade, datas de modificação e emissão, fonte, publicador, DOI, logotipo e diagrama | visão geral, condições de uso, proveniência e crédito | pp. 6-7, Tabela 1 `[V]` |
| Metadados dos termos | Recomendados: rótulo (em quantas línguas for preciso) e definição tão precisa quanto possível. Opcionais: exemplo, estado, justificativa e fonte | nomes de classe e propriedade têm leituras diferentes | pp. 7-8, Tabela 2 `[V]` |
| Documentação legível | Recomenda documentação em HTML, gerável a partir do OWL (WIDOCO, Parrot, OwlDoc), **ampliada** com motivação, contexto, requisitos, justificativas e diagramas próprios com exemplos | facilita entender e navegar; artigo descreve a contribuição, não cada conceito | p. 8 `[V]` |
| Diagramas | Sugere notação baseada no perfil UML Ont para classes, propriedades de objeto, propriedades de dado e indivíduos; não há padrão (VOWL e Graffoo foram propostas, não padronizadas) | UML é conhecida por quem faz software | pp. 8-12, Figuras 1-4 `[V]` |
| Acesso | Um único IRI que entrega HTML ao navegador e serialização RDF ao editor, por negociação de conteúdo com redirecionamento 303; receita para servidor Apache, com redirecionamento por versão, resposta 406 para formato não aceito e Turtle por padrão; teste no Protégé, no navegador ou com `curl` | leitura por pessoa e por máquina | pp. 12-14 `[V]` |
| Registro em catálogos | Registrar o prefixo no prefix.cc; registrar a ontologia primeiro num catálogo do domínio (por exemplo, BioPortal ou AgroPortal) e, sem ele, num genérico (LOV, com curadoria manual de metadados mínimos, ou FAIRsharing) | ser achada | p. 14 `[V]` |
| Anotação na página | Anotações em JSON-LD dentro do HTML da documentação | rastreadores entenderem os metadados | p. 14 `[V]` |
| Ferramentas de ponta a ponta | Recomenda, como porta de entrada, OnToology ou VoCol; cita o PoolParty como solução comercial | integrar documentação, teste e publicação | p. 15 `[V]` |

O texto não traz imagem embutida: as Figuras 1 a 4 (pp. 9, 11 e 12) são desenhos vetoriais da notação proposta, sem dado numérico. Na extração em Markdown elas viraram tabelas truncadas ou texto solto, e os símbolos de interseção, união e disjunção do texto das pp. 9-10 saíram trocados por letras `[V]` (os símbolos certos foram vistos na Figura 1, na página renderizada).

## 4. O que é comparado

O texto contrapõe alternativas **por argumento**, sem critério medido:

- `#` contra `/` no espaço de nomes (p. 3); identificador opaco contra legível (pp. 3-4). `[V]`
- Versão no IRI de versão contra versão no IRI da ontologia (pp. 4-5). `[V]`
- purl.org contra w3id, com vantagem apontada ao segundo no controle do redirecionamento (p. 5). `[V]`
- Notações de diagrama existentes (pp. 8-9); catálogo de domínio contra genérico (p. 14). `[V]`
- **Não comparado:** CC-BY com outra licença ou dedicação ao domínio público; ferramentas de documentação entre si; ontologia que segue as práticas contra ontologia que não segue. `[V]` (ausência no texto)

## 5. Limites declarados pelos autores

Não há seção de limites nem de trabalhos futuros `[V]` (ausência no texto). As reservas aparecem em frases soltas:

- o projeto e o desenvolvimento da ontologia estão fora do escopo (p. 2); `[V]`
- as convenções de nomes podem ser subjetivas; refletem a experiência dos autores em vários domínios e são propostas como bom ponto de partida (p. 2); `[V]`
- há outros vocabulários de anotação como alternativa aos propostos (p. 6, nota de rodapé 15); `[V]`
- não há convenção padrão para diagramas de ontologia (pp. 8-9); `[V]`
- as recomendações refletem anos de experiência e resumem discussões da comunidade; os autores as veem como ponto de partida abrangente (p. 15). `[D]`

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

- Tipo: guia ou norma. Abordagem: não se aplica.
- Não trata de: avaliação.

O capítulo apresenta boas práticas para criar, documentar e publicar vocabulários e ontologias na Web de forma acessível e reutilizável, seguindo os princípios FAIR e Linked Data. O material são diretrizes ilustradas com uma ontologia de exemplo e com ferramentas da comunidade Semantic Web.

### Conclusões do estudo

- Recomenda diretrizes para tornar ontologias encontráveis, acessíveis, interoperáveis e reutilizáveis na Web, seguindo Linked Data. (p. 15: «In this chapter we have described implementation guidelines and recommendations for making ontologies findable (through metadata registries and annotations); accessible (through good practices in URI design and content»)
- Recomenda ampliar com motivação e contexto a documentação que as ferramentas geram. (p. 8: «The tools introduced above are a good starting point for documentation generation, but we recommend expanding their results with additional motivation and context»)
- Recomenda licença CC-BY para as ontologias. (p. 6: «license (critical for others to know how the ontology may be used; we recommend a CC-BY license)»)

### Subpergunta 1: tarefas e automação

- Dado um arquivo OWL, ferramentas de documentação geram HTML a partir dos metadados da própria ontologia. (p. 8: «Given an OWL file as input, these tools generate an HTML documentation from the metadata included in the ontology itself»)
- Frameworks de engenharia de ontologias oferecem solução ponta a ponta para documentar, visualizar, testar e publicar ontologias. (p. 15: «These frameworks offer end-to-end solutions that support ontology engineers documenting, visualizing, testing and publishing their ontologies»)

### Subpergunta 2: arquiteturas

- As URIs das ontologias devem seguir os princípios de Linked Data. (p. 2: «Ontologies are digital artifacts, and therefore their URIs should follow the Linked Data Principles»)
- Para servir HTML ou RDF pelo mesmo URI, é preciso configurar um redirecionamento 303. (p. 12: «In order to distinguish the target resource to serve (HTML or RDF serialization), we must implement a 303 See Other redirect»)
- Serviços de URI permanente criam um URI proxy que pode ser redirecionado depois, em vez de um URI direto para o recurso. (p. 5: «instead of minting a URI for a resource, users may use these services to create a proxy URI which can then be redirected»)

### Subpergunta 3: papel das pessoas

- Os autores recomendam ampliar a documentação gerada pelas ferramentas com motivação e contexto. (p. 8: «The tools introduced above are a good starting point for documentation generation, but we recommend expanding their results with additional motivation and context»)
- Pesquisadores costumam apontar um artigo ou relatório, que em geral descreve a contribuição e não cada definição de conceito. (p. 8: «Researchers often address this issue by pointing to an associated paper or report, but these usually describe a scientific contribution rather than the definitions»)

### Subpergunta 4: qualidade e proveniência

- Metadados de autoria, data de criação e versão anterior servem para rastrear a proveniência e comparar com versões antigas. (p. 6: «creator, contributor, creation date and previous version to track the provenance of the ontology and compare against earlier versions»)
- Versões da ontologia devem ser anotadas nos próprios metadados da ontologia. (p. 4: «Ontologies often have multiple versions, and these should be appropriately annotated as part of the ontology metadata»)

### Subpergunta 6: lacunas

- Segundo o próprio texto, muitas ontologias ainda são difíceis de achar, acessar e entender por falta de documentação e problemas de URI e de versão. (p. 1: «these ontologies are still difficult to find, access and understand by researchers due to a lack of documentation, URI resolving issues, versioning problems»)
- As ferramentas de ontologias nem sempre estão integradas em um arcabouço ponta a ponta, e o pesquisador as usa separadamente. (p. 15: «they are not always integrated as part of an end-to-end framework, and researchers have to use them separately»)

### Limites

- Os autores admitem que as convenções de nomes podem ser subjetivas; as práticas refletem a experiência deles. (p. 2: «We acknowledge that naming conventions may be subjective, but these practices reflect our experience»)
- O projeto e o desenvolvimento da ontologia ficam fora do escopo do capítulo, que remete a outras metodologias. (p. 2: «We consider the design and development of an ontology out of the scope of this paper»)
- URIs opacos dificultam interpretar classes e propriedades e costumam exigir ferramentas para mostrar os rótulos. (p. 4: «The main drawback of using opaque URIs is the difficulty of interpreting properly classes and properties, which usually requires additional tooling for displaying the right labels»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
