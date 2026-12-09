---
titulo: 'Formulário Research KB Lab: respostas sugeridas'
trilha: PESQ
onda: 1
status: rascunho
atualizado: 2026-12-08
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Publication
title: "Formulário Research KB Lab: respostas sugeridas"
description: "Sugestões para preencher o formulário research-kb-lab.html, um aplicativo de uma página que guarda as respostas no navegador e gera um relatório em duas partes: a pesquisa e o modo como ela foi…"
tags: ["Pesquisa", "Publicações"]
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: 067fe3b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Formulário Research KB Lab: respostas sugeridas

Sugestões para preencher o formulário `research-kb-lab.html`, um aplicativo de uma página que guarda as respostas no navegador e gera um relatório em duas partes: a pesquisa e o modo como ela foi construída `[V]`. Nada aqui está decidido: o autor confere, corta e decide `[I]`.

## Como usar

- As seções seguem o menu do aplicativo.
- Copie só o texto da resposta. A linha "Fonte" e a etiqueta de evidência ficam neste documento.
- Cada item traz uma marca: **pronto** (sustentado por documento do repositório), **revisar** (rascunho do assistente), **decidir** (só o autor) ou **vazio** (não foi feito; deixe em branco).
- O que ficar vazio sai no relatório como ausente `[V]`.
- Importar um projeto substitui o que estiver no navegador. Exporte antes `[V]`.

Siglas: IA, inteligência artificial; LLM (*large language model*), grande modelo de linguagem; RAG (*retrieval-augmented generation*), geração aumentada por recuperação; API, interface de programação; DOI, identificador de objeto digital; KB (*knowledge base*), base de conhecimento; CRediT (*Contributor Roles Taxonomy*), taxonomia de papéis de autoria.

## O que só o autor decide

| Decisão | Onde pesa |
|---|---|
| Apoio à decisão clínica entra no escopo? | escopo, fórmulas, pesquisa futura |
| O que cada fórmula quer achar ([objetivos](../buscas/objetivos.toml) está vazio) | escopo, estratégia de busca |
| Há hipóteses a declarar? | perguntas e escopo |
| Que limitação do plano gratuito do Zotero citar | Zotero, limitações |
| Integrantes, papéis, CRediT e quem verificou | painel, contribuições |
| Autores centrais do campo (as [convenções](../../CONVENCOES.md) não admitem lista de nomes aqui) | mapeamento |
| Reflexões do grupo e perguntas ao professor | limitações, perguntas |
| Consultar o OpenAlex por DOI dentro do aplicativo (envia dados para fora) | referências, grafo bibliográfico |

## 1. Painel do projeto

**Título do projeto** (pronto)

Technology Outlook sobre a evolução dos processos de descoberta de conhecimento e curadoria de dados com os grandes modelos de linguagem: mapeamento inicial e agenda de pesquisa

**Tema de pesquisa** (pronto)

Curadoria de dados e descoberta de conhecimento em sistemas de apoio à decisão, antes e depois dos grandes modelos de linguagem (LLMs)

**Etapa atual** (revisar)

Escrita do relatório

A lista do aplicativo não tem "triagem". A identificação foi feita e a triagem não começou.

**Disciplina / turma** (pronto)

INF2790 – Tópicos em Interação Humano-Computador I: IA para produção científica (PUC-Rio, 2026.2)

**Descrição breve** (pronto)

Primeira etapa de um Technology Outlook sobre curadoria de dados e descoberta de conhecimento: desenho do estudo, quatro fórmulas de busca, coleta em quatro bases (16.773 registros, 8.729 obras) e o processo de pesquisa assistido por agentes de IA construído para manter a trilha do trabalho. A triagem não começou.

**Integrantes, papéis e e-mails** (decidir): preencha só no aplicativo.

Fonte: [resumo](latex/artigo-outlook/sections/resumo.tex) e [análise do corpus](../buscas/analise-do-corpus.md) `[D]`; a etapa atual é leitura do assistente `[I]`.

## 2. Maturidade da base de conhecimento

Avaliação provisória `[I]`. O aplicativo declara que o instrumento é pedagógico e não validado `[V]`.

| Nº | Pergunta | Resposta | Texto para o campo "Evidência" |
|--:|---|---|---|
| 1 | Perguntas de pesquisa explícitas | Sim | O artigo declara a pergunta central, sobre a transição entre os períodos pré e pós-LLM, e uma pergunta sobre o processo de pesquisa. |
| 2 | Escopo delimitado | Parcial | Critérios de inclusão e exclusão, janela de 2012 a 2026 e idiomas estão escritos no desenho; o protocolo não foi aprovado e a frente de apoio à decisão clínica está por decidir. |
| 3 | Corpus documentado | Parcial | Bases, fórmulas versionadas, datas e totais registrados até a junção de repetidos (16.773 registros, 8.729 obras, 212 pares a revisar). Sem contagem de triagem, exclusão ou inclusão. |
| 4 | Cada referência rastreável | Sim | As 83 referências do artigo trazem link, DOI, identificador do arXiv ou ISBN. Os 143 textos extraídos guardam a soma SHA-256 do PDF e, salvo 2, o endereço de origem; em 12 o endereço foi inferido. |
| 5 | Documentos organizados | Parcial | Índice de 147 estudos mantido por programa, todos com palavras-chave inferidas por agente; 35 também com a contribuição proposta, estas anotações com revisão superficial do grupo, e 79 herdados do repositório de origem, com o papel nesta pesquisa por definir. Os arquivos do grupo estão no Google Drive, em pastas por tema, com um catálogo em planilha sem edição desde 05/11. |
| 6 | Conceitos extraídos de forma sistemática | Parcial | Vocabulário em seis categorias e termos do corpus lidos no Voyant Tools e no VOSviewer; a extração a partir da leitura dos estudos não é sistemática: houve uma por IA, por subpergunta, nos 143 estudos com texto, com revisão superficial do grupo. |
| 7 | Relações com tipo e justificativa | Parcial | Há um grafo do repositório usado como índice, mapas de coocorrência sem tipo nem justificativa por ligação e um grafo conceitual de 15 nós e 14 relações com tipo e nota, montado pelo assistente; as notas dizem a página ou o que foi lido; o grupo as revisou por alto, sem conferência na fonte. |
| 8 | Afirmações com página ou trecho | Parcial | As fichas de leitura citam página, e as 64 referências do artigo que estão no índice têm ficha; a síntese preliminar cita a página, e as demais seções, em geral, a obra. |
| 9 | Achados conflitantes identificados | Parcial | A síntese preliminar registra quatro divergências entre estudos, apontadas por IA e revisadas por alto pelo grupo. |
| 10 | Síntese comparativa | Parcial | Há uma síntese preliminar de 68 estudos por subpergunta, gerada por IA, com revisão superficial do grupo e fora do protocolo; a triagem não começou. |
| 11 | Saídas de IA verificadas nas fontes | Parcial | Metadados conferidos no OpenAlex e números recalculados por rotina; as 117 fichas de leitura redigidas por agente tiveram revisão superficial do grupo (leitura por alto, sem conferência na fonte). |
| 12 | Tarefas humanas e de IA documentadas | Parcial | Declaração de uso de IA no artigo, tabela de sistemas e tarefas e paradas para decisão humana nas skills; o registro detalhado de uso não tem nenhum lançamento, e modelo e custo quase nunca foram anotados. |
| 13 | Decisões reprodutíveis | Parcial | Fórmulas versionadas, consultas guardadas e critérios de junção gravados; etapas feitas por modelo não são determinísticas, e prompts e parâmetros nem sempre foram registrados. |
| 14 | Cadeia fonte, afirmação, conclusão | Parcial | A trilha vai da fórmula à obra; a síntese preliminar liga afirmações à página, por máquina; a decisão de triagem ainda não foi exercida. |
| 15 | Histórico de versões | Sim | Documentos, rotinas e fórmulas sob controle de versão (git); uma fórmula usada não é reescrita, ganha versão nova. |
| 16 | Lacunas, questões abertas e limitações | Sim | O artigo registra quinze limitações e nove decisões em aberto. |

Com essas respostas o aplicativo calcula **nível 1 de 5, "Coleta"** `[V]`. O corte de cada nível é média de 0,67. No nível 2 entram as perguntas 2, 3 e 5: dois "Sim" e um "Parcial" passam; dois "Sim" e um "Não", ou um "Sim" e dois "Parcial", não passam, porque dois terços ficam abaixo de 0,67 `[V]`.

Fonte: [limitações](latex/artigo-outlook/sections/limitacoes.tex), [discussão](latex/artigo-outlook/sections/discussao.tex), [conclusão](latex/artigo-outlook/sections/conclusao.tex) e [índice de estudos](../referencias-md/indice.json).

## 3. Perguntas de pesquisa e escopo

**Pergunta principal** (pronto)

Como a transição do período pré-LLM para o pós-LLM modifica a gestão do ciclo de curadoria de dados e descoberta de conhecimento em sistemas de apoio à decisão?

**Perguntas secundárias** (a primeira linha está pronta; as seis seguintes são redação proposta, uma por tema que o grupo listou em 26/11, para o grupo revisar)

Como construir e operar um processo de pesquisa apoiado por agentes de IA que permaneça rastreável e reprodutível?
Como a transição modifica as tarefas e a automação em cada etapa do ciclo de curadoria e descoberta?
Que arquiteturas passaram a sustentar o ciclo, e o que orienta a escolha entre elas?
Que papel cabe às pessoas quando LLMs e agentes executam tarefas do ciclo?
Como mudam as exigências e os controles de qualidade e de proveniência?
Como as soluções são avaliadas em cada período, e com que evidência?
Que lacunas permanecem ou surgem depois dos LLMs?

**Objetivos** (pronto)

Mapear a evolução tecnológica, metodológica e de governança na gestão do ciclo de curadoria de dados e descoberta de conhecimento, da era pré-LLM à era dos LLMs e agentes
Comparar as abordagens dos dois períodos
Projetar a evolução do campo
Sintetizar evidências empíricas, lacunas abertas e critérios práticos de escolha para sistemas de apoio à decisão

**Hipóteses** (decidir)

O desenho não declara hipóteses `[D]`. Se o grupo quiser declarar uma, candidata `[H]`:

Exploratória, a testar na triagem: de 2023 em diante, modelos de linguagem, recuperação aumentada e grafos de conhecimento ganham participação, e ontologias e ligação de entidades perdem; parte do deslocamento pode vir das próprias fórmulas de busca.

**Escopo inicial** (revisar)

Em 8 de outubro: um método para construir bases de conhecimento orientadas por ontologias, aplicável a domínios de naturezas distintas, com Design Science Research (pesquisa que constrói e avalia um artefato), múltiplos casos e protótipo; a mineração de processos ficava como trabalho futuro. Depois, uma exploração com assistentes de pesquisa gerou um corpus-semente de 59 obras (53 estudos científicos e 6 verbetes da Stanford Encyclopedia of Philosophy), organizado em oito agrupamentos: ontologias e bases; integração e entidades; curadoria e qualidade; governança e proveniência; arquiteturas híbridas e memória; descoberta e conhecimento tácito; riscos epistêmicos e revisão com IA; camada epistemológica e histórico.

**Escopo atual** (pronto)

Gestão do ciclo de curadoria de dados e descoberta de conhecimento em sistemas de apoio à decisão, comparando o período até 2022 com o de 2023 em diante, na janela de 2012 a 2026. Só a identificação foi executada. A frente de apoio à decisão clínica, que entrou por uma das fórmulas, está por decidir.

**Critérios de inclusão** (pronto; propostos, ainda não aplicados)

Trata diretamente de curadoria, integração, descoberta ou gestão de conhecimento
Relaciona-se a sistemas de apoio à decisão
Apresenta método, arquitetura, aplicação ou síntese
Está no período e nos idiomas definidos
Tem resumo suficiente para a triagem

**Critérios de exclusão** (pronto; propostos, ainda não aplicados)

Duplicata
Menção apenas incidental a LLM ou ontologia
Sem relação com o ciclo de curadoria e descoberta
Fora do tipo, do idioma ou do período
Resumo sem evidência de pertinência, após checagem
Versão menos completa do mesmo trabalho

**População-alvo ou domínio** (pronto)

Publicações sobre curadoria de dados e descoberta de conhecimento em sistemas de apoio à decisão; cada obra é uma unidade, com pré-publicação e versão publicada ligadas

**Recorte temporal** (pronto)

2012–2026 (até 2022, pré-LLM; de 2023 em diante, pós-LLM)

**Recorte geográfico/linguístico** (pronto)

Sem recorte geográfico; inglês e português, com filtro de idioma aplicado só no Scopus; termos de busca em inglês

### Histórico da pergunta (revisar)

| Data | Tipo de modificação | Pergunta original | Pergunta revisada | Motivo |
|---|---|---|---|---|
| 05/11/2026 | Mudança de direção da pesquisa | Três propostas de 08/10: (1) Construção de bases de conhecimento orientada por ontologias: um método aplicável a domínios com naturezas de conhecimento distintas; (2) Como desenvolver ontologias para apoiar na gestão de bases de conhecimento combinando recursos provenientes de interações humano-computador e IA; (3) Como construir ontologias, com humanos e IA, que apoiem bases de conhecimento confiáveis em domínios distintos? | Quais abordagens, evidências e lacunas do estado da arte em curadoria de dados podem orientar a gestão do ciclo de vida de bases de conhecimento em sistemas de apoio à decisão? | Posterior ao retorno recebido em 22/10, que pedia tratar a gestão da base (manutenção e adaptação), olhar métodos além de ontologia e o uso de IA na curadoria |
| 25/11/2026 | Mudança de direção da pesquisa | Quais abordagens, evidências e lacunas do estado da arte em curadoria de dados podem orientar a gestão do ciclo de vida de bases de conhecimento em sistemas de apoio à decisão? | Como a transição pré e pós-LLMs redefine a gestão do ciclo de curadoria de dados e descoberta de conhecimento para sistemas confiáveis de apoio à decisão? | A apresentação registra a revisão para retirar o viés de tratar só de ontologias e declara o estudo sem protótipo; o motivo da comparação entre períodos não está registrado |
| 26/11/2026 | Esclarecimento terminológico | Como a transição pré e pós-LLMs redefine a gestão do ciclo de curadoria de dados e descoberta de conhecimento para sistemas confiáveis de apoio à decisão? | Como a transição do período pré-LLM para o pós-LLM modifica a gestão do ciclo de curadoria de dados e descoberta de conhecimento em sistemas de apoio à decisão? | Revisão de rota e aprimoramento do planejamento e da execução da pesquisa |
| 03/12/2026 | Expansão de escopo | Como a transição do período pré-LLM para o pós-LLM modifica a gestão do ciclo de curadoria de dados e descoberta de conhecimento em sistemas de apoio à decisão? | A pergunta central, sem mudança, e uma segunda: Como construir e operar um processo de pesquisa apoiado por agentes de IA que permaneça rastreável e reprodutível? | Lacuna operacional declarada no artigo: manter a trilha entre a busca e a afirmação quando agentes executam parte do trabalho |

**Reflexão sobre as mudanças** (revisar)

A pergunta mudou várias vezes entre 8 de outubro e 3 de dezembro. Começou como um método para construir bases de conhecimento orientadas por ontologias, com protótipo; depois voltou-se para o estado da arte em curadoria de dados e a gestão do ciclo de vida da base; no fim de novembro passou à comparação entre os períodos antes e depois dos LLMs, sem protótipo; em dezembro ganhou a pergunta sobre o processo de pesquisa. Perguntas secundárias de uma apresentação exploratória de outubro (quanto esforço um LLM local poupa, que proveniência basta para auditoria e como manter contratos e restrições semânticas sob evolução de esquema) ficaram fora da redação atual. O retorno de 22/10 pedia que a gestão da base, com manutenção e adaptação ao longo do tempo, aparecesse no trabalho: o desenho atual atende pouco a esse pedido.

Fonte: apresentações do grupo de 08/10 a 26/11, lidas pelo conector do Drive em 2026-12-08, e [introdução](latex/artigo-outlook/sections/introducao.tex) `[D]`; o tipo de cada modificação e a avaliação sobre o retorno de 22/10 são do assistente `[I]`. O motivo da versão de 26/11 não está nas apresentações; foi informado pelo autor em 08/12 `[D]`.

**A pergunta já foi respondida? Situação** (pronto): Não verificado

**Onde** (vazio)

**A pergunta continua relevante?** (pronto)

LLMs e agentes passaram a ser propostos para tarefas do ciclo, com riscos conhecidos: alucinação, citações fabricadas, ilusões de entendimento e degradação de modelos treinados com dados gerados. Se já existem comparações entre os períodos ao longo de todo o ciclo, só a triagem pode dizer.

Fonte: [introdução](latex/artigo-outlook/sections/introducao.tex), [desenho](latex/artigo-outlook/sections/desenho.tex) e apresentações do grupo (escopo inicial e temas das subperguntas) `[D]`.

## 4. Revisão de literatura e mapeamento

### Buscas (pronto)

| Base | Data | Fórmula | Resultados iniciais | Recuperados | Observação |
|---|---|---|--:|--:|---|
| Scopus | 01/12/2026 | 1 | 548 | 25 | primeira página, repetida no dia 2 |
| Scopus | 02/12/2026 | 1 | 548 | 548 | |
| Scopus | 02/12/2026 | 2 | 1.346 | 1.346 | |
| Scopus | 02/12/2026 | 3 | 1.080 | 1.080 | |
| OpenAlex | 02/12/2026 | 1 | 1.094 | 1.094 | tradução da fórmula |
| OpenAlex | 02/12/2026 | 2 | 3.127 | 3.127 | tradução da fórmula |
| OpenAlex | 02/12/2026 | 3 | 2.092 | 2.092 | tradução da fórmula |
| OpenAlex | 02/12/2026 | 4 | 1.584 | 1.584 | sem o filtro de tipo e com variações das palavras |
| arXiv | 02/12/2026 | 1 | 79 | 79 | tradução da fórmula |
| arXiv | 02/12/2026 | 2 | 705 | 705 | tradução da fórmula |
| arXiv | 02/12/2026 | 3 | 328 | 328 | tradução da fórmula |
| arXiv | 02/12/2026 | 4 | 204 | 204 | tradução da fórmula |
| Semantic Scholar | 02/12/2026 | 1 | 485 | 485 | tradução da fórmula |
| Semantic Scholar | 02/12/2026 | 2 | 1.744 | 1.744 | tradução da fórmula |
| Semantic Scholar | 02/12/2026 | 3 | 1.270 | 1.270 | tradução da fórmula |
| Semantic Scholar | 02/12/2026 | 4 | 1.062 | 1.062 | tradução da fórmula |
| Scopus | 06/12/2026 | 1 | 558 | 558 | exportada pelo site e importada por rotina; só no agrupamento exploratório |
| Scopus | 06/12/2026 | 2 | 1.381 | 1.381 | exportada pelo site e importada por rotina; só no agrupamento exploratório |
| Scopus | 06/12/2026 | 3 | 1.099 | 1.099 | exportada pelo site e importada por rotina; só no agrupamento exploratório |

As contagens do corpus são as das coletas de 1º e 2 de dezembro; as três exportações de 6 de dezembro não entram nelas.

Fórmulas: 1, curadoria, qualidade, ontologias e governança; 2, arquiteturas híbridas, memória e decisão; 3, integração semântica e riscos epistêmicos; 4, série aberta. O texto de cada uma está no [apêndice](#apêndice-strings-de-busca). Nas demais bases, escreva no campo da string "tradução da fórmula N para a sintaxe da base".

**Filtros, por base** (pronto)

- Scopus: título, resumo e palavras-chave; área de computação; inglês ou português; publicações desde 2012.
- OpenAlex: título e resumo; sem filtro de área nem de idioma; nas fórmulas 1 a 3, sem ano final.
- arXiv: título e resumo; 2012 a 2026; sem filtro de idioma.
- Semantic Scholar: título e resumo, com radical em inglês; 2012 a 2026; sem filtro de idioma.

Fonte: [registro de buscas](../buscas/registro-de-buscas.md) e [resultados](latex/artigo-outlook/sections/resultados.tex) `[D]`.

**Restrições de idioma** (pronto)

Inglês ou português no Scopus; sem filtro de idioma nas outras três bases

**Restrições temporais** (pronto)

A partir de 2012; nas fórmulas 1 a 3, sem ano final no Scopus e no OpenAlex (110 obras têm data de capa de 2027); a fórmula 4 vai de 2012 a 2026

**Outras estratégias** (revisar)

Exploração inicial com assistentes de pesquisa (LeapSpace, OpenResearch, Gemini Notebook e pesquisa aprofundada do Claude e do Gemini), sem fórmula registrada: cinco relatórios levaram a 349 referências importadas no Zotero e a 74 PDFs abertos lidos em lotes por modelos; pesquisa ampla na web com verificação por votos entre agentes, tratada como triagem; corpus-semente de 59 obras. Uma primeira fórmula no Scopus, restrita a 2025 (4.519 registros; 2.504 em computação; 2.457 em inglês ou português), foi substituída pelas fórmulas atuais. Não há registro de bola de neve.

Fonte: [gestão do conhecimento](latex/artigo-outlook/sections/conhecimento.tex) e apresentações do grupo de outubro e novembro (números da exploração e fórmula de 2025) `[D]`; a ausência de bola de neve é leitura do assistente `[I]`.

### Construtor de consultas (opcional)

| Campo | Valor |
|---|---|
| Conceito 1 | data curation, data stewardship, knowledge curation, knowledge graph construction, ontology evolution, ontology learning, data-centric AI, knowledge discovery, RAGOps |
| Conceito 2 | knowledge base, knowledge graph, ontology, retrieval-augmented generation, GraphRAG, personal knowledge base |
| Conceito 3 | provenance, governance, data quality, entity resolution, schema matching, human-in-the-loop, decision support, large language model |
| Termos a excluir | (vazio) |
| Sintaxe de destino | OpenAlex |

Fonte: [fórmulas](../buscas/formulas.toml), fórmula 4 `[D]`.

### Composição do corpus

| Campo | Valor | Marca |
|---|---|---|
| Documentos considerados | 16773 | pronto |
| Duplicatas removidas | 8044 | pronto |
| Recuperados (texto obtido) | (vazio) | vazio |
| Triados | 0 | pronto |
| Excluídos | 0 | pronto |
| Analisados em profundidade | (vazio) | vazio |
| Incluídos na síntese | 0 | pronto |
| Unidade de análise | publicação (obra, com pré-publicação e versão publicada ligadas) | pronto |
| Nível da revisão | Mapeamento amplo do campo | pronto |
| Motivos de exclusão | (vazio) | vazio |

As duplicatas somam 6.342 junções por DOI, 1.128 pelo número do arXiv, 161 pelo identificador na base e 413 por título, primeiro autor e ano; restam 8.729 obras e 212 pares a revisar. Fonte: [análise do corpus](../buscas/analise-do-corpus.md) `[V]`.

### Mapeamento do campo

**Principais áreas de pesquisa** (pronto)

Curadoria e governança de dados; engenharia de ontologias e bases de conhecimento; grafos de conhecimento; integração semântica e resolução de entidades; arquiteturas híbridas com LLMs; descoberta de conhecimento e apoio à decisão; riscos epistêmicos e revisão com IA

**Autores mais citados / centrais** (revisar)

Não analisado: não houve contagem de autores nem de citações. As obras que voltam nas apresentações do grupo estão listadas entre as publicações.

**Publicações importantes** (revisar: leitura seletiva do artigo, não é ordem de importância)

From data mining to knowledge discovery in databases (1996)
A theory for record linkage (1969)
The DCC curation lifecycle model (2008)
The FAIR guiding principles for scientific data management and stewardship (2016)
Datasheets for datasets (2021)
Knowledge graphs (2021)
Unifying large language models and knowledge graphs: a roadmap (2024)
Retrieval-augmented generation for large language models: a survey (2023)
From local to global: a Graph RAG approach to query-focused summarization (2024)
Artificial intelligence and illusions of understanding in scientific research (2024)
Também voltam em duas apresentações do grupo (recorrência ali, não centralidade no campo; sem leitura conferida): ProVe, verificação de proveniência (2022); KGCL, linguagem de mudanças em grafos (2025); CyclOps, ontologia e mapeamentos semiautomáticos (2026); DCA-Bench, agentes curadores (2025); MAGG, grafo governado, pré-publicação (2026); correspondência de entidades e de esquemas com LLMs, em Peeters e outros (2025) e Magneto (2025)

**Conceitos recorrentes** (pronto)

Nas palavras-chave de autor, presentes em 26% das obras: large language model (36% delas), knowledge graph (21%), retrieval augmented generation (12%) e ontology (8%). Parte disso reflete as próprias fórmulas de busca.

**Temas emergentes** (revisar)

De 2023 em diante: modelos de linguagem, recuperação aumentada, agentes, alucinação e ancoragem em evidência; o apoio à decisão clínica cresce em 2026. São sinais a verificar na triagem.

**Tendências metodológicas** (revisar)

No material recuperado, o vocabulário se desloca de ontologias e ligação de entidades para modelos de linguagem e recuperação aumentada; em 2026, crescem retrieval, reasoning, evidence e agentic. Como as fórmulas pedem muitos desses termos, o deslocamento pode refletir em parte o desenho da busca.

**Tradições teóricas** (revisar)

Descoberta de conhecimento em bases de dados; ciclo de vida da curadoria digital; princípios FAIR e documentação de dados; ontologias, grafos de conhecimento e proveniência; ligação de registros; automação e supervisão humana

**Lacunas de pesquisa** (pronto)

A lacuna que motivou o trabalho é operacional: manter a trilha entre a fórmula de busca, o registro recuperado, a obra, a decisão sobre ela e a afirmação que a cita, quando agentes executam parte do trabalho. No material já lido, sem triagem e com extração por máquina, as comparações com e sem LLM na mesma tarefa são poucas, e não encontramos medida do efeito sobre decisões nem de quanto a revisão humana apanha dos erros em curadoria.

**A pergunta já foi abordada de forma abrangente? Onde?** (pronto)

Não verificado: não houve revisão sistemática da literatura.

Fonte: [fundamentação](latex/artigo-outlook/sections/fundamentacao.tex), [introdução](latex/artigo-outlook/sections/introducao.tex), [resultados](latex/artigo-outlook/sections/resultados.tex) e apresentações do grupo (obras recorrentes) `[D]`; as tradições são síntese do assistente `[I]`.

## 5. Zotero e gestão bibliográfica

Alguns integrantes experimentaram o Zotero, e limitações do plano gratuito levaram o grupo a uma estratégia híbrida `[D]` (declarado pelo autor em 2026-12-08).

**Coleções** (revisar): substitua o texto de exemplo pelas pastas temáticas do Drive do grupo.

```text
00_Materiais_Curso
01_Projeto_e_Decisoes
02_Construcao_de_Ontologias
03_Integracao_e_Atualizacao_de_Dados
04_Origem_Memoria_e_Historico
05_Uso_de_IA_RAG_e_Agentes
06_Temas_Fora_do_Foco_Atual
07_Metodologia_e_Materiais_de_Apoio
```

**Vocabulário de tags** (revisar): são colunas do catálogo do acervo, e não tags do Zotero.

```text
tipo de material, tema/categoria, papel no projeto, relevância, status
```

**Biblioteca de grupo** (vazio): não há registro de biblioteca de grupo no Zotero.

**Observações** (revisar)

Na fase exploratória, o Zotero recebeu 349 referências saídas de cinco relatórios de assistentes de pesquisa (265 com metadados verificados); uma apresentação de 5 de novembro cita uma skill para baixar os estudos e organizá-los em coleções, e a de 25 de novembro aponta 44 registros pendentes. Essas coleções e essa skill não estão neste repositório.

Alguns integrantes experimentaram o Zotero. Limitações do plano gratuito levaram o grupo a uma estratégia híbrida: o Google Drive como repositório dos arquivos, com pastas por tema e uma planilha de catálogo do acervo, e o repositório versionado para o que se produz a partir dos PDFs — texto em Markdown, imagens com valor informativo, fichas de leitura e um índice mantido por programa.

Foram criadas skills para o agente de código, nascidas num repositório de outro tema e adaptadas aqui. A de estudo novo registra o PDF com o endereço original e a soma de verificação, converte texto, tabelas e figuras para Markdown, julga cada imagem (alto, médio, baixo ou descartar), lê em tamanho cheio as que trazem informação e escreve a primeira nota da ficha de leitura, com página e etiqueta de evidência. A de anotação, para palavras-chave inferidas e contribuição, rodou em 08/12 para 35 estudos. As fichas e as anotações passaram por revisão superficial do grupo (leitura por alto, sem conferência na fonte).

No Claude Code, o conector do Google Drive serve para consultar o acervo: buscar, listar e ler arquivos, metadados e permissões. As cópias dos PDFs subiram pelo Google Drive para computador, para uma pasta privada, por uma rotina que confere a soma de cada arquivo e não sobrescreve.

Cada texto extraído abre com um cabeçalho de proveniência: endereço original (quando há), soma SHA-256 do PDF, ferramenta, método e data da conversão, contagem de páginas, tabelas e imagens, e o link da cópia no Drive, de acesso restrito. O cabeçalho diz de que arquivo o texto saiu e como; não garante que a extração ou a leitura estejam certas.

**Passos marcados** (revisar)

| Passo | Marcar | Como é feito |
|---|---|---|
| Buscar publicações | sim | quatro bases, com fórmulas versionadas |
| Importar referências | não | os registros das buscas entram por rotina; o Zotero recebeu referências só na fase exploratória |
| Verificar metadados | sim | conferência no OpenAlex e rotinas de identificadores |
| Obter textos completos | sim | PDF registrado com endereço e soma, com cópia no Drive |
| Organizar coleções | sim | pastas por tema no Drive |
| Aplicar tags | não | o catálogo tem colunas de atributos, mas está sem edição desde 05/11 |
| Anotar trechos relevantes | não | não há anotação no leitor de PDF; as fichas citam a página |
| Registrar notas analíticas | sim | fichas de leitura, redigidas por agente, com revisão superficial do grupo |
| Exportar dados bibliográficos | não | a bibliografia do artigo é um arquivo BibTeX mantido à parte |
| Alimentar a base de conhecimento | sim | índice de estudos e grafo do repositório |

Fonte: uso do Zotero, decisão do grupo e números da fase exploratória (apresentações de outubro e novembro) `[D]`; nomes das pastas em [endereços do grupo](../enderecos-do-grupo.md), listados em 2026-12-03 `[D]`; colunas e data do catálogo lidas pelo conector do Drive em 2026-12-08 `[V]`; a marcação dos passos é leitura do assistente `[I]`.

### Do PDF à ficha de leitura

O que a skill [novo-estudo](../../.agents/skills/novo-estudo/SKILL.md) pede, e que apoia as respostas desta seção e da seção 6 `[V]`:

1. Registrar o PDF com o endereço original e a soma de verificação (SHA-256), depois de autorização para baixar. O PDF de terceiros fica fora do git, salvo o que não tem de onde ser baixado de novo.
2. Converter para Markdown com o Marker, com tabelas, marcas de página e figuras; imagem repetida é guardada uma vez.
3. Julgar cada imagem em folha de contato (alto, médio, baixo ou descartar), com o motivo, quem avaliou e quando.
4. Ler em tamanho cheio as imagens de valor alto, e as médias que trazem dado, transcrevendo o que está impresso, sem estimar valor sem rótulo.
5. Escrever a primeira nota da ficha de leitura, em dez seções, com página e etiqueta de evidência. Os documentos citam a ficha, e não o PDF.
6. Anotar palavras-chave inferidas e contribuição, com a skill [anotar-estudo](../../.agents/skills/anotar-estudo/SKILL.md).

Estado deste repositório em 2026-12-08 `[V]`: 144 estudos no índice, 143 com texto extraído, 117 com ficha (68 com a leitura das figuras) e 35 com anotação proposta por agente. Fichas, anotações e vereditos tiveram revisão superficial do grupo, sem conferência na fonte. Há 652 vereditos de imagem (110 alto, 149 médio, 128 baixo e 265 descartar) e 387 imagens guardadas, todas com veredito. Os números do artigo sobre a pesquisa de origem, até 3 de dezembro, não se somam a estes.

**Cópias no Drive e conector**

As cópias dos PDFs foram feitas por uma rotina que não vem neste repositório. Ela copia para uma pasta privada, sincronizada pelo Google Drive para computador, confere a soma antes e depois, não apaga nem sobrescreve e leva junto o manifesto; depois registra o identificador de cada arquivo, que vira o link do cabeçalho `[V]` (código da rotina, lido em 2026-12-08). A pasta não tem link público e não é a pasta compartilhada do grupo: o link só abre para quem tem permissão nela `[V]` (permissões consultadas em 2026-12-08).

Nas sessões do Claude Code, o conector do Google Drive foi usado só para leitura: buscar, listar e ler arquivos, metadados e permissões `[V]` (registros locais das sessões, conferidos em 2026-12-08). O que ele devolve é tratado como dado, e nomes de pessoas não são copiados para os documentos ([convenções](../../CONVENCOES.md), seção 7).

**Cuidados de proveniência nos cabeçalhos** `[V]`

| Onde | Campos | Para que serve |
|---|---|---|
| Texto extraído: origem | `resource`, `sources`, `fonte-pdf`, `url-inferida` | de onde o arquivo veio, e se o endereço foi inferido |
| Texto extraído: identidade | `sha256-pdf`, `pdf-local`, `pdf-versionado` | qual arquivo exato foi lido, e se ele está no git |
| Texto extraído: cópia | `pdf-drive` | link da cópia no Drive, gravado só quando a soma é a mesma |
| Texto extraído: conversão | `generated`, `metodo`, `formato-conversao`, `convertido-em` | o que converteu, como e quando |
| Texto extraído: completude | `paginas`, `paginas-com-texto`, `tabelas-html`, `imagens-unicas` | indícios de extração incompleta |
| Texto extraído: situação | `status: bruto` | o texto não foi revisado |
| Ficha de leitura | `sources` e o bloco gerado | ligação da nota à fonte original, ao texto extraído e à soma |
| Avaliação de imagem | `avaliado_por`, `avaliado_em`, `valor`, `motivo` | quem julgou a figura, quando e por quê |

No corpo do texto extraído, cada marca de página abre a página no endereço original, quando há um, e a rotina mascara os e-mails escritos na forma comum ([rotina de conversão](../../_rotinas/pdf_para_markdown.py)). Os campos não provam que a extração ou a leitura estão certas `[I]`.

**Referências** (revisar): o aplicativo importa [a bibliografia do artigo](latex/artigo-outlook-v2/refs.bib), com 55 entradas. Atenção: o importador lê o DOI só do campo `doi`, e nesse arquivo ele está no campo `note`; as entradas entram sem DOI `[V]`. Antes de importar, vale gerar uma cópia com o campo `doi`. No status, use "lida" só para o que uma pessoa leu.

## 6. Arquitetura da base de conhecimento

### Elementos presentes (revisar)

| Elemento | Situação | Onde ou como |
|---|---|---|
| Documentos-fonte | Presente | PDFs no computador, com cópia no Drive; texto extraído de 143 dos 147 estudos |
| Metadados bibliográficos | Presente | índice de estudos, bibliografia do artigo e catálogo do acervo no Drive |
| Trechos extraídos | Parcial | texto convertido e páginas citadas nas fichas; sem repositório de trechos |
| Conceitos | Presente | vocabulário em seis categorias |
| Entidades | Parcial | nós do grafo do repositório |
| Afirmações | Parcial | números e afirmações nas fichas; sem tabela de afirmações da pesquisa |
| Relações | Parcial | grafo do repositório, com ligações extraídas e inferidas |
| Evidências | Parcial | páginas nas fichas e etiquetas de evidência nos documentos |
| Atribuição de fonte | Presente | cabeçalho de proveniência em cada texto extraído, com soma de verificação e, quando há, o link original |
| Perguntas de pesquisa | Presente | pergunta central e pergunta do processo |
| Resumos analíticos | Parcial | 117 fichas, das quais 64 são de referências do artigo; uma síntese preliminar de 68 estudos |
| Contradições | Parcial | quatro divergências entre estudos na síntese preliminar, com revisão superficial do grupo |
| Questões não resolvidas | Presente | decisões em aberto no artigo |

### Etapas do processamento (revisar)

| Etapa | Situação | Ferramenta | Parâmetros | Descrição |
|---|---|---|---|---|
| Fontes de entrada | Implementado | Scopus, OpenAlex, arXiv, Semantic Scholar; PDFs | quatro fórmulas | consultas versionadas e obras baixadas |
| Ingestão | Implementado | rotinas em Python; Google Drive para computador | intervalo entre pedidos | guarda a resposta como chegou e o PDF registrado, com soma de verificação |
| Parsing e extração de texto | Implementado | Marker, pela skill de estudo novo | no próprio computador | PDF em Markdown com tabelas e figuras; cada imagem é julgada pelo valor |
| Segmentação (chunking) | Implementado | Marker e graphify | por página e por título de seção; sem recorte por tamanho | marcas de página no texto convertido; o grafo lê os documentos por seção |
| Extração de metadados | Implementado | rotinas; OpenAlex, Crossref, DataCite e arXiv | | índice e conferência de metadados |
| Geração de embeddings | Implementado | BAAI/bge-small-en-v1.5, qwen3-embedding e bge-m3 | no experimento de 06/12, um vetor de 384 dimensões por obra, UMAP e HDBSCAN | só em experimentos: o 9 foi inconclusivo; o 11 agrupou o corpus e aguarda decisão |
| Indexação | Implementado | índices em JSON; planilha no Drive | | índice de estudos mantido por programa e catálogo do acervo |
| Recuperação | Implementado | busca em texto e graphify | | perguntas que cruzam documentos |
| Extração de conhecimento | Implementado | agentes de código | amostra revista por modelo | fichas de leitura (64 são de referências do artigo) e extração com trecho e página para a síntese preliminar |
| Construção de grafo | Implementado | graphify | | grafo usado como índice, não como prova |
| Validação | Implementado | rotinas de coerência | | links, identificadores, números repetidos, dado pessoal |
| Geração de saídas | Implementado | LaTeX, PlantUML, Docusaurus | | artigo, diagramas e site |

**Descrição geral da arquitetura** (revisar)

Um repositório versionado reúne fórmulas de busca, registros das coletas, índice de estudos, fichas de leitura e documentos. Rotinas em Python coletam, juntam repetidos, analisam e conferem. Agentes de código executam tarefas descritas em skills, com paradas para decisão humana. Um grafo de conhecimento serve de índice, e nenhuma ligação dele vale como prova sem conferência no arquivo. Os arquivos ficam no Google Drive e o que se produz a partir deles fica no repositório; cada texto extraído traz um cabeçalho que diz de que arquivo saiu e como.

Fonte: [harness](latex/artigo-outlook/sections/harness.tex), [gestão do conhecimento](latex/artigo-outlook/sections/conhecimento.tex), [experimentos](../experimentos/README.md) e [fluxo de estudos](../fluxo-de-estudos.md) `[D]`; a classificação de cada etapa é do assistente `[I]`.

## 7. Laboratório de grafos

**Grafo conceitual** (revisar). Salve o bloco abaixo como arquivo `.json` e use "Importar JSON de grafo" `[V]`. As relações são leitura do assistente sobre o artigo e as fichas; cada nota diz a página ou o que foi lido da fonte, e o grupo fez só revisão superficial, sem conferência na fonte `[I]`.

```json
{
 "nodes": [
  {"id": "pergunta", "label": "Pergunta central", "type": "rq"},
  {"id": "curadoria", "label": "Curadoria de dados", "type": "concept"},
  {"id": "descoberta", "label": "Descoberta de conhecimento", "type": "concept"},
  {"id": "decisao", "label": "Apoio à decisão", "type": "concept"},
  {"id": "grafo", "label": "Grafo de conhecimento", "type": "concept"},
  {"id": "ontologia", "label": "Ontologia", "type": "concept"},
  {"id": "entidades", "label": "Resolução e ligação de entidades", "type": "method"},
  {"id": "llm", "label": "Grande modelo de linguagem (LLM)", "type": "concept"},
  {"id": "rag", "label": "Geração aumentada por recuperação (RAG)", "type": "method"},
  {"id": "graphrag", "label": "GraphRAG", "type": "method"},
  {"id": "proveniencia", "label": "Proveniência", "type": "concept"},
  {"id": "fair", "label": "Princípios FAIR", "type": "theory"},
  {"id": "supervisao", "label": "Supervisão humana", "type": "concept"},
  {"id": "riscos", "label": "Riscos epistêmicos", "type": "concept"},
  {"id": "green", "label": "green2022oversight", "type": "publication"}
 ],
 "edges": [
  {"source": "pergunta", "target": "curadoria", "type": "related", "note": "Termo da pergunta central do artigo."},
  {"source": "pergunta", "target": "descoberta", "type": "related", "note": "Termo da pergunta central do artigo."},
  {"source": "pergunta", "target": "llm", "type": "related", "note": "A pergunta compara os períodos antes e depois dos LLMs."},
  {"source": "descoberta", "target": "curadoria", "type": "depends", "note": "Distinção adotada pelo grupo: a curadoria governa os dados e a descoberta transforma a base em conhecimento útil (artigo, fundamentação)."},
  {"source": "decisao", "target": "descoberta", "type": "depends", "note": "Leitura do problema do artigo: decisão apoiada em conhecimento confiável."},
  {"source": "ontologia", "target": "grafo", "type": "related", "note": "hogan2021knowledge (arXiv v6), PDF p. 57: engenharia de ontologias."},
  {"source": "entidades", "target": "grafo", "type": "supports", "note": "fellegi1969linkage: modelo matemático de ligação de registros; só o resumo foi lido."},
  {"source": "llm", "target": "grafo", "type": "related", "note": "pan2024roadmap, pré-publicação lida, PDF pp. 1 e 5–6: união entre LLMs e grafos."},
  {"source": "rag", "target": "llm", "type": "extends", "note": "gao2023rag, PDF p. 1: a recuperação leva ao modelo conhecimento de bases externas."},
  {"source": "graphrag", "target": "rag", "type": "extends", "note": "edge2024graphrag, PDF pp. 2–3: variante sobre grafos."},
  {"source": "proveniencia", "target": "curadoria", "type": "supports", "note": "w3c2013provo, resumo e seção 1: representar e trocar informação de proveniência; a ligação com curadoria é leitura nossa."},
  {"source": "fair", "target": "curadoria", "type": "supports", "note": "wilkinson2016fair, PDF pp. 1–4; a relação é inferência nossa."},
  {"source": "riscos", "target": "llm", "type": "challenges", "note": "messeri2024illusions: ferramentas de IA na pesquisa em geral e ilusões de entendimento; só o resumo foi lido."},
  {"source": "green", "target": "supervisao", "type": "challenges", "note": "Examina 41 políticas para algoritmos de governo e argumenta que a evidência indica que as pessoas não cumprem a supervisão prescrita; a exigência então dá falsa sensação de segurança e dilui a responsabilidade. Propõe supervisão institucional (PDF pp. 1, 7 e 9)."}
 ]
}
```

**Grafo de trabalhos relacionados** (vazio): pede leitura que ainda não foi feita.

**Grafo bibliográfico** (decidir): sai das referências importadas. As citações reais dependem da consulta ao OpenAlex por DOI.

## 8. Conceitos e análise lexical

**Documentos** (vazio): não cole o corpus. O aplicativo guarda tudo no navegador e avisa quando chega perto de 5 MB `[V]`. Os resultados do Voyant Tools e do VOSviewer vão no texto de resultados do relatório (seção 17).

**Opções** (pronto): mantenha os valores iniciais, com palavras vazias em português e inglês.

**Categorias definidas pelo grupo** (pronto)

```text
Artefatos e bases: knowledge base, knowledge graph, ontology, data catalog, property graph, vector database, semantic layer, linked open data
Curadoria e qualidade: data curation, data stewardship, data quality, data cleaning, deduplication, ontology evolution, data-centric AI, metadata management
Integração e entidades: data integration, entity resolution, schema matching, ontology alignment, ontology-based data access, record linkage, data fusion, duplicate detection
Arquiteturas e pessoa no circuito: large language model, foundation model, generative AI, active learning, human-in-the-loop, machine learning, natural language processing, automated curation
Governança e proveniência: provenance, data lineage, data governance, FAIR principles, model cards, auditability, traceability, decision record
Descoberta e riscos: knowledge discovery, scientific discovery, decision support, tacit knowledge, question answering, literature-based discovery, competency question, organizational memory
```

Fonte: [grupos de busca](../vocabulario/grupos-de-busca.toml), com um recorte de termos por grupo `[D]`.

## 9. Leitura epistêmica, afirmações e auditoria

### Publicações lidas (revisar)

A tabela resume três das 35 referências do artigo com ficha. As fichas foram feitas com apoio de modelo `[V]`. Marque como leitura do grupo só depois de abrir o PDF.

| Campo | Princípios FAIR | Datasheets for Datasets | Knowledge Graphs |
|---|---|---|---|
| Pergunta central | Como orientar a gestão de dados científicos para o reúso por pessoas e máquinas? (redação do assistente) | Como documentar um conjunto de dados para quem o cria e para quem decide usá-lo? (redação do assistente) | Não há: é um tutorial |
| Pressupostos | A boa gestão de dados é o canal para descoberta, integração e reúso | Perguntas respondidas em cada fase ajudam a decidir o uso (pp. 1–2) | Adota definição inclusiva de grafo de conhecimento (p. 2) |
| Objetivos | Princípios de alto nível, independentes de domínio e anteriores à implementação | Apoiar criadores e consumidores de dados (pp. 2–3) | Introduzir criação, enriquecimento, qualidade, refinamento e publicação (pp. 1–4) |
| Metodologia | Artigo do tipo "Comment", fruto de oficina de 2014 e de grupo de trabalho | Proposta metodológica, refinada em cerca de dois anos (p. 3) | Tutorial com um exemplo hipotético (pp. 2–3) |
| Dados | Sem dados empíricos; exemplos em prosa | Dois conjuntos usados como teste (p. 3) | Sem dados empíricos |
| Amostra | Não se aplica | Dois conjuntos e equipes de duas empresas (p. 3) | Não se aplica |
| Principais achados | Quatro grupos de princípios, com 15 itens na contagem da ficha (p. 4) | Sete seções que acompanham o ciclo de vida (p. 4) | Qualidade como adequação ao propósito, em quatro grupos de dimensões (pp. 58–61) |
| Evidências | Não há avaliação de adesão | Processo de desenvolvimento e adoção relatada pelos autores; sem medida de efeito | Organização conceitual, sem comparação empírica |
| Limitações | Não são padrão nem especificação (p. 5); o adendo não está no arquivo lido | Nem toda pergunta se aplica; não resolve vieses sociais; custa tempo (pp. 4, 11) | Sem pretensão de profundidade; a cópia lida é uma pré-publicação (pp. 2–3) |
| Interpretações dos autores | Limiar de entrada baixo e adoção incremental (p. 4) | O preenchimento não deve ser automatizado (p. 3) | Convém começar por um núcleo e enriquecer aos poucos (p. 50) |
| Vieses potenciais | A preencher na leitura | A adoção é relatada pelos próprios autores | A preencher na leitura |
| Contradições com outras | Não verificado | Não verificado | Não verificado |
| Relevância para o grupo | Referência de governança e qualidade | Instrumento de documentação e de papel humano | Base conceitual de grafos, ontologias e qualidade |

Fonte: fichas [FAIR](../fichas-de-leitura/Wilkinson-2016-fair.md), [Datasheets](../fichas-de-leitura/Gebru-2021-datasheets.md) e [Knowledge Graphs](../fichas-de-leitura/Hogan-2021-knowledge-graphs.md) `[D]`; relevância, vieses e perguntas reformuladas são do assistente `[I]`.

### Rastreabilidade de afirmações (revisar)

Todas com o status "Pendente de revisão humana": a lista teve leitura superficial, sem conferência na fonte. Deixe o trecho vazio até abrir a fonte; o revisor é o autor.

| Afirmação | Fonte | Página | Tipo de evidência | Comentário |
|---|---|---|---|---|
| Os princípios FAIR orientam que dados científicos sejam localizáveis, acessíveis, interoperáveis e reutilizáveis | wilkinson2016fair | 4 | Teórica/conceitual | a ficha aponta o Quadro 2 |
| Fichas de dados são uma proposta para documentar conjuntos de dados | gebru2021datasheets | 4 | Teórica/conceitual | pré-publicação arXiv v8; a ficha aponta as sete seções |
| Os grafos de conhecimento têm métodos próprios para criar, enriquecer, avaliar, refinar e publicar | hogan2021knowledge | 1–4 | Revisão/secundária | páginas do PDF da pré-publicação arXiv v6 |
| Em 636 citações geradas, 55% das do GPT-3.5 e 18% das do GPT-4 eram fabricadas | walters2023fabrication | 1, 4 | Empírica quantitativa | ficha pronta |
| Ajustados o acaso e o desbalanceamento, o desempenho do GPT-4 na triagem ficou entre nenhum e moderado; com instruções muito confiáveis, a triagem de texto completo aproximou-se do humano | khraisha2024replace | 1 | Empírica quantitativa | ficha pronta; pré-publicação |
| Exigir supervisão humana de algoritmos de governo pode gerar falsa sensação de segurança | green2022oversight | 1, 7 | Teórica/conceitual | ficha pronta |

Fonte: [fundamentação](latex/artigo-outlook/sections/fundamentacao.tex) `[D]`.

### Auditoria de saída de IA (revisar, opcional)

| Campo | Valor |
|---|---|
| Data | 28 e 29/11/2026 |
| Sistema de IA e versão | gemma3:12b, modelo local, temperatura 0 e semente 7 |
| Tarefa | propor rótulos e sinônimos em português e inglês para cruzar palavras-chave de estudos |
| Revisor | um dos autores (julgou as amostras) |
| Prompt | o modelo recebeu só o termo e a definição do glossário ou o nome do grupo, sem as palavras dos estudos |
| Saída | o vocabulário alcançou mais palavras-chave; na segunda rodada, de 30 casamentos novos, 4 eram o mesmo conceito, 25 relacionados e 1 de outro assunto |
| Desacordos | termo contido numa palavra-chave maior contava como casamento, mas em geral nomeia algo mais específico |
| Decisão final | encerrado como não validado; o vocabulário segue como candidato, e o casamento é descrito como assunto relacionado |

Deixe as notas por critério como "Não avaliado". Fonte: [experimento 3](../experimentos/03-vocabulario-bilingue.md) `[D]`.

## 10. Ferramentas de IA e comparação de fluxos

### Experimento comparativo (pronto)

| Campo | Valor |
|---|---|
| Data | 29/11/2026 |
| Sistemas comparados | qwen2.5-coder:7b e gemma3:12b, modelos locais (Ollama 0.40.18), contra uma linha de base sem modelo |
| Documentos de entrada | 44 estudos da pesquisa de origem, sem a seção de palavras-chave |
| Perguntas idênticas | recuperar as palavras-chave declaradas pelos autores |
| Instruções | o pedido enviado está na rotina do experimento |
| Onde estão as respostas | guardadas com o experimento |
| Atribuição de fontes | não avaliada |
| Exatidão | precisão e revocação: linha de base 12,01% e 15,61%; primeiro modelo 23,78% e 30,80%; segundo 18,63% e 24,05% |
| Informação omitida | estudos sem nenhum acerto: 18 na linha de base, 8 no primeiro modelo, 15 no segundo |
| Contradições | não avaliadas |
| Conclusão | só o primeiro modelo atingiu a margem definida antes; a rodada parou antes do terceiro modelo, por custo; casamento exato é rigoroso e a amostra não foi sorteada |

Fonte: [experimento 4](../experimentos/04-modelo-local-palavras-declaradas.md) `[D]`.

**Divergências entre sistemas** e **similaridade entre duas saídas** (vazio)

### Matriz comparativa (revisar; base "observado")

| Ferramenta | Dimensão | Nota |
|---|---|---|
| Scopus | Descoberta de literatura | resumo em todos os registros e palavras-chave de autor; fórmulas restritas por área e idioma |
| OpenAlex | Descoberta de literatura | aberto e amplo; muitos depósitos em repositório; cota diária sem chave |
| arXiv | Limitações observadas | só o que foi depositado; um pedido a cada três segundos; quase sem DOI |
| Semantic Scholar | Limitações observadas | sem palavras-chave nos registros; recusas por limite de taxa |
| Assistentes de pesquisa | Rastreabilidade de citações | sem fórmula, data ou total, a consulta não se repete |
| Agente de código | Supervisão humana | exige revisão; não determinístico; custo pouco registrado |
| Modelos locais | Limitações observadas | o texto não sai do computador; qualidade desigual e rodadas demoradas |
| VOSviewer | Limitações observadas | o resultado depende do tesauro e dos cortes |
| graphify | Geração de grafo de conhecimento | cruza documentos; ligações inferidas e custo de tokens |
| Zotero | Limitações observadas | experimentado por alguns integrantes; o plano gratuito limitou o uso pelo grupo |
| Google Drive e seu conector no Claude Code | Limitações observadas | guarda arquivos e catálogo; o conector foi usado só para consulta; o acesso depende de compartilhamento |

Fonte: [discussão](latex/artigo-outlook/sections/discussao.tex) `[D]`; as linhas do Zotero e do Drive vêm da [seção 5](#5-zotero-e-gestão-bibliográfica).

## 11. Fluxo de pesquisa

### Etapas (revisar)

| Etapa | Situação | O que registrar |
|---|---|---|
| Escolha do tema | Concluída | tema definido pelo grupo |
| Desenvolvimento da pergunta | Concluída | versões de 08/10 a 03/12, no histórico |
| Mapeamento preliminar da literatura | Concluída | exploração com assistentes e corpus-semente de 59 obras |
| Estratégia de busca | Concluída | quatro fórmulas; segunda versão a decidir |
| Coleta bibliográfica | Concluída | quatro bases, 16.773 registros |
| Organização das referências | Em andamento | 8.729 obras; 212 pares a revisar; catálogo do acervo no Drive |
| Obtenção dos documentos | Em andamento | 147 estudos no índice, 143 com texto, não escolhidos a partir do corpus |
| Leitura epistêmica | Em andamento | 64 referências do artigo com ficha, revisadas por alto pelo grupo; leitura na fonte pendente |
| Extração de dados | Em andamento | exploratória, por IA: síntese sobre 68 estudos e, depois, extração nos 143 com texto; a matriz do protocolo não foi aplicada |
| Construção da base de conhecimento | Em andamento | índice, fichas e grafo |
| Extração de conceitos | Em andamento | vocabulário, Voyant Tools e VOSviewer |
| Construção de grafos | Em andamento | grafo do repositório e mapas de termos |
| Análise comparativa | Não iniciada | depende da triagem |
| Síntese | Em andamento | preliminar, por IA, fora do protocolo; a do protocolo depende da extração |
| Validação | Em andamento | rotinas de coerência; revocação das fórmulas não medida |
| Escrita do relatório | Em andamento | primeira versão do artigo em 03/12 e segunda em 09/12, data da entrega |

### Detalhe das etapas executadas (revisar)

**Estratégia de busca**

- Objetivo: cobrir curadoria, descoberta, integração e riscos, de 2012 em diante.
- Entrada: corpus-semente e vocabulário em seis categorias.
- Procedimentos: sementes, mineração de termos, calibração e formalização.
- Saída: quatro fórmulas versionadas.
- Tarefas humanas: definição das fórmulas pelo grupo.
- Tarefas de IA: exploração do vocabulário; tradução das fórmulas para outras bases.
- O que falhou: poucos termos sustentam cada fórmula; alguns não aparecem em nenhuma obra.
- Próximos passos: marcar relevância das obras conhecidas, medir a revocação e decidir a segunda versão.

**Coleta bibliográfica**

- Objetivo: trazer todos os registros de cada fórmula.
- Ferramentas: rotinas em Python e as APIs das bases; para o Scopus há um script próprio.
- Procedimentos: enviar a consulta, guardar a resposta, normalizar e registrar uma linha por busca.
- Saída: 16.773 registros.
- Tarefas humanas: autorização da coleta.
- Tarefas de IA: execução das rotinas e registro.
- O que funcionou: respostas guardadas com soma de verificação.
- O que falhou: recusas do Semantic Scholar; um defeito da rotina enviou quatro pedidos ao arXiv acima do limite.
- Como foi tratado: novas tentativas; a rotina passou a respeitar o intervalo.
- O que mudou: coleta no dia 2, um dia depois do previsto; sem os blocos de revisões e estudos primários; arXiv e Semantic Scholar acrescentados.
- Próximos passos: registrar os desvios numa nova versão do protocolo.

**Organização das referências**

- Objetivo: juntar repetidos sem apagar nada.
- Entrada: 16.773 registros.
- Procedimentos: junção por DOI, identificadores e título com autor e ano.
- Saída: 8.729 obras, com o critério de cada junção.
- O que falhou: 33 identificadores de obra repetidos em 109 linhas.
- Próximos passos: revisar os 212 pares e decidir o que excluir antes da triagem.

**Obtenção e leitura dos documentos**

- Objetivo: guardar cada estudo com a origem e deixá-lo legível para pessoas e agentes.
- Ferramentas: Marker, skills do repositório, Google Drive e seu conector.
- Entrada: PDFs de referência.
- Procedimentos: registrar, converter para Markdown, julgar e ler as imagens, escrever a primeira nota da ficha e indexar.
- Saída: 143 textos com cabeçalho de proveniência e 117 fichas.
- Tarefas humanas: autorização para baixar.
- Tarefas de IA: execução das rotinas, julgamento das imagens e redação das fichas.
- O que funcionou: cada texto diz de que arquivo saiu, pela soma SHA-256.
- O que falhou: o plano gratuito do Zotero não atendeu ao grupo; a revisão das fichas foi só superficial.
- Próximos passos: conferir na fonte as fichas das referências do artigo e escolher o que ler a partir do corpus.

**Extração de conceitos**

- Objetivo: ler o vocabulário do material recuperado.
- Ferramentas: Voyant Tools 2.6.19 e VOSviewer 1.6.21.
- Entrada: 7.775 obras no Voyant e 7.646 no VOSviewer.
- Saída: leituras no Voyant Tools e mapas de termos no VOSviewer, exploratórios.
- Tarefas de IA: preparação das entradas e do tesauro.
- O que falhou: o filtro de relevância do VOSviewer cortou temas centrais; o painel de expressões do Voyant esgotou a memória.
- Como foi tratado: seleção composta de termos; expressões buscadas uma a uma.
- Próximos passos: revisar o tesauro e repetir com um documento por obra.

**Validação**

- Objetivo: conferir o que é mecânico.
- Procedimentos: rotinas de links, identificadores, números repetidos e dado pessoal.
- Saída: relatórios das rotinas de coerência; a revocação das fórmulas não foi medida.
- Tarefas humanas: decisão antes de baixar, enviar, editar em lote e registrar versão.
- O que falhou: fichas redigidas por agente, com revisão humana só superficial.
- Próximos passos: triagem em dupla, com acordo calculado por programa.

### Fluxos alternativos (revisar)

| Nome | Situação | Avaliação |
|---|---|---|
| Exploração só com assistentes de pesquisa | parcialmente | rápida para começar; não se repete |
| Exportar no site da base e importar por rotina | parcialmente | usado em 06/12 nas três fórmulas do Scopus, para o agrupamento exploratório |
| Zotero como gestor de referências do grupo | parcialmente | recebeu 349 referências na fase exploratória; o plano gratuito limitou o uso, e o grupo passou à estratégia híbrida |
| Filtro de relevância do VOSviewer sem ajuste | abandonado | retirou temas centrais das buscas |
| Sinônimos propostos por modelo para dizer que dois termos são o mesmo conceito | abandonado | alcançou mais palavras, mas o acerto ficou abaixo da meta nas duas rodadas |
| Método orientado por ontologias, com Design Science Research, múltiplos casos e protótipo | abandonado | desenho de 08/10; deu lugar ao Technology Outlook sem protótipo, e a mineração de processos ficou como trabalho futuro |
| Selecionar pelas obras mais citadas e priorizar surveys | abandonado | critério de 05/11 que não está nos critérios atuais; motivo não registrado |
| Reduzir o corpus por grupos de embeddings antes da triagem | apenas considerado | o experimento de 06/12 atendeu ao critério escrito antes; a decisão está pendente |

**Quais etapas se beneficiaram da automação e quais exigiram intervenção humana?** (revisar)

A automação ajudou na coleta, na junção de repetidos, na conversão dos PDFs, na conferência mecânica e na redação em lotes. Exigiram decisão humana o escopo, os termos e as fórmulas, o envio de dados para fora e a aceitação de cada experimento. A avaliação de relevância e a interpretação ainda não foram exercidas.

Fonte: [gestão do conhecimento](latex/artigo-outlook/sections/conhecimento.tex), [harness](latex/artigo-outlook/sections/harness.tex) e [resultados](latex/artigo-outlook/sections/resultados.tex) `[D]`; a situação das etapas é leitura do assistente `[I]`.

## 12. Contribuições humanas e de IA

**Matriz** (decidir). Nas colunas das pessoas, o autor preenche. Na coluna da IA, a sugestão é "Auxiliou (IA)" em todas as categorias menos "Supervisão" `[I]`.

### Sistemas de IA usados (revisar)

| Sistema | Modelo e versão | Período | Papel e tarefas | Verificação |
|---|---|---|---|---|
| Claude Code, com subagentes | ver a declaração de uso de IA do artigo | novembro e dezembro de 2026 | busca e conferência de referências, redação, figuras, entradas e tesauro dos mapas, conferência de números, montagem em LaTeX; leitura de PDFs pelas skills e consulta ao Google Drive pelo conector (só leitura) | metadados no OpenAlex; rotinas; revisão por amostra, também por modelo |
| Subagentes para leitura em lote | ver a tabela de ferramentas e modelos do artigo | outubro a dezembro de 2026 | avaliação de figuras e fichas de leitura; na fase exploratória, leitura de 74 PDFs em lotes | revisão superficial do grupo |
| LeapSpace, OpenResearch, Gemini Notebook e pesquisa aprofundada do Claude e do Gemini | não registrado | fase exploratória | levantar vocabulário, obras e perguntas | sem fórmula, data ou total |
| Modelos locais (Ollama e fastembed) | qwen2.5-coder, gemma3, qwen3, tev1, d3, qwen3-embedding, bge-m3, BAAI/bge-small-en-v1.5 | experimentos de novembro e dezembro | palavras-chave, sinônimos, decisão, proximidade de termos e agrupamento de obras | critério escrito antes de rodar |
| Copilot do Edge e Antigravity | não registrado | experimentos de novembro | no experimento 8, o Copilot sugeriu cada veredito; nos experimentos 5 e 9, os dois aparecem só nas justificativas | um dos autores declara ter conferido todos os vereditos e decidido os rótulos |

**Prompts** (revisar): os modelos dos pedidos em lote (ficha, extração e figuras) e as skills estão no repositório; os pedidos avulsos da conversa não.

**Verificado por** (decidir)

**Declaração de uso de IA** (revisar)

Este trabalho foi redigido com apoio de um agente de código, a partir dos materiais do grupo, das medições registradas no repositório e das fontes citadas. Foram delegadas ao agente a busca e a conferência de referências, a redação, o redesenho de figuras por programa, a preparação das entradas e do tesauro dos mapas de termos (inclusive a escolha dos termos descartados, com revisão humana superficial), a conferência de números e a montagem do texto. Também foram delegados o julgamento e a leitura das figuras dos estudos, a primeira nota das fichas, a consulta ao Google Drive pelo conector, só para leitura, a reunião das versões anteriores da pergunta e a redação proposta das subperguntas. Parte da pesquisa de referências usou agentes com verificação por votos, tratada como triagem. Na exploração foram usados assistentes de pesquisa. Em 8 de dezembro, agentes também redigiram 36 fichas e as anotações de 35 delas, leram 68 estudos com um modelo menor (Claude Haiku), redigiram a síntese preliminar, revisada por alto pelo grupo, revisaram as citações, a língua e a coerência deste texto e aplicaram as correções aceitas por um dos autores. Em 8 de dezembro, o agente também inferiu palavras-chave dos estudos com o Claude Haiku. Em 9 de dezembro, propôs o título, os termos a acrescentar e a retirar, as fórmulas e os tópicos em estudo, contou as fórmulas no OpenAlex, no arXiv e no Semantic Scholar, buscou no OpenAlex os trabalhos desses tópicos, lendo só os resumos, e redigiu as seções de lacunas, de trabalhos futuros e a conclusão. A revisão do conteúdo e a responsabilidade por ele cabem aos autores.

A última frase só vale depois que os autores revisarem o texto. A segunda versão do artigo traz a mesma declaração.

**CRediT** (decidir). Papéis que o trabalho feito até aqui parece exigir: conceitualização, curadoria de dados, investigação, metodologia, software, validação, visualização, redação do rascunho, revisão e edição, administração do projeto e supervisão `[I]`. A atribuição a pessoas é do grupo.

Fonte: [declarações](latex/artigo-outlook/sections/declaracoes.tex) e [harness](latex/artigo-outlook/sections/harness.tex) `[D]`; os períodos são leitura do assistente `[I]`.

## 13. Problemas, limitações e ameaças à validade

### Reflexões por etapa (revisar; "o que o grupo aprendeu" é do grupo)

| Etapa | Funcionou | Não funcionou | Por quê | Tratamento | Mudou o desenho? | Aprendizado | Sem solução |
|---|---|---|---|---|---|---|---|
| Estratégia de busca | fórmulas versionadas, com data e total | um termo amplo trouxe uma frente clínica | "decision support" é o único termo do primeiro bloco em muitas obras | registrado | pede segunda versão | olhar o que cada termo traz antes de fixar a fórmula | revocação não medida |
| Coleta bibliográfica | respostas guardadas e conferíveis | recusas e um excesso de pedidos | limite de taxa e defeito da rotina | novas tentativas e correção | duas fontes a mais | registrar o desvio no protocolo | protocolo não atualizado |
| Organização das referências | junção por regras gravadas | identificadores repetidos | obras de mesmo título, sem DOI, não juntadas | defeito declarado | sem mudança | a junção precisa de revisão manual | 212 pares |
| Obtenção e leitura | texto com cabeçalho de proveniência | o plano gratuito do Zotero não atendeu; fichas com revisão só superficial | limitação do plano; volume e prazo | estratégia híbrida | mudou a forma de guardar | registrar a origem junto do texto | acesso do grupo às cópias dos PDFs |
| Extração de conceitos | leitura rápida do vocabulário | filtro do VOSviewer e memória do Voyant | critério do programa e documento único | seleção composta e buscas pontuais | mapas ficam exploratórios | presença de termo buscado não é achado | tesauro com revisão só superficial |
| Validação | rotinas e critérios antes dos testes | fichas com revisão só superficial | volume e prazo | limitação declarada | sem mudança | controle mecânico não julga relevância | triagem em dupla |

As colunas "Por quê" e "Aprendizado" são leitura do assistente `[I]`.

### Limitações (pronto)

| Categoria | Descrição | Impacto | Mitigação |
|---|---|---|---|
| Limitações do corpus | nada foi triado; 663 obras sem resumo; 291 volumes de anais; 2026 incompleto | as contagens descrevem o alcance das fórmulas | declarar; decidir exclusões antes da triagem |
| Limitações dos motores de busca | a mesma fórmula não é a mesma busca em cada base | contagens por base não comparáveis | comparar com ressalva |
| Viés de publicação | o conjunto exclusivo do OpenAlex tem muitos depósitos de 2026 | possível material sem revisão por pares | atenção na triagem |
| Restrições de idioma | termos em inglês; filtro de idioma só no Scopus | cobertura desigual | declarar |
| Limitações de recuperação | revocação não medida; a fórmula 2 e o ramo de riscos da fórmula 3 exigem termos da era dos LLMs | pode faltar literatura relevante e pesar mais o período recente | marcar obras conhecidas, medir e rever as fórmulas |
| Inconsistências de metadados | identificadores repetidos; 311 obras sem veículo | algumas contagens misturam obras | corrigir antes da triagem |
| Cobertura incompleta das fontes | bases de computação candidatas não coletadas | cobertura parcial | decidir se entram |
| Alucinações de IA | risco em texto e referências gerados, inclusive na síntese preliminar, extraída e redigida por modelos | afirmação sem suporte ou omissão | conferir na fonte |
| Limitações do modelo | etapas por modelo não são determinísticas; custo pouco registrado | repetição não dá o mesmo resultado | registrar modelo e parâmetros |
| Erros de anotação | fichas e vereditos de imagem feitos por agente, com revisão humana só superficial | erro pode se propagar | revisar por amostra com pessoa |
| Erros de extração de conceitos | tesauro com revisão só superficial | grupos dos mapas mudam com o corte | tratar como exploratório |
| Validação humana limitada | sem triagem, sem conferência humana das páginas citadas e sem conferência das fichas na fonte | trilha incompleta | piloto de conferência |
| Restrições técnicas | Voyant com o corpus num documento só; plano gratuito do Zotero; links do Drive de acesso restrito | não compara obras; sem biblioteca comum no Zotero; parte do grupo pode não abrir as cópias | um documento por obra; estratégia híbrida; decidir o compartilhamento |
| Limitações de reprodutibilidade | bases mudam; resumos das bases não são redistribuídos | refazer compara totais, não registros | guardar consultas e somas |

### Ameaças à validade (revisar)

| Tipo | Aplica-se? | Como se manifesta |
|---|---|---|
| Constructo | Sim | os termos podem não capturar os conceitos; "discovery" também designa descoberta científica automatizada |
| Interna | Sim | o deslocamento do vocabulário pode refletir as próprias fórmulas |
| Externa | Sim | quatro bases, termos em inglês; outras bases e idiomas podem mostrar outro quadro |
| Ecológica | Incerto | não se estudou uso em contexto real |
| Medição | Sim | frequência de palavra não mede importância; resumos-modelo repetidos inflam contagens |
| Confiabilidade | Sim | etapas com modelo variam entre execuções; bases mudam |
| Viés dos pesquisadores | Sim | um único repositório, e parte dos julgamentos teve apoio de IA |

Fonte: [limitações](latex/artigo-outlook/sections/limitacoes.tex), [discussão](latex/artigo-outlook/sections/discussao.tex) e [resultados](latex/artigo-outlook/sections/resultados.tex) `[D]`; impacto, mitigação e classificação por tipo são do assistente `[I]`.

## 14. Pesquisa futura e oportunidades (revisar)

| Direção | Tipo | Base | Achado que motiva | Lacuna | Método | Evidência |
|---|---|---|---|---|---|---|
| Responder à pergunta central | Pergunta não respondida | evidência | o corpus se concentra de 2023 em diante, e a síntese preliminar deixa pontos a verificar | não há triagem nem a extração do protocolo | triagem em dupla e matriz de extração | discussão do artigo |
| Medir a revocação das fórmulas | Lacuna metodológica | evidência | poucos termos sustentam cada fórmula | relevância não marcada | obras-semente marcadas | tabela de termos dos resultados |
| Rever o termo "decision support" | Lacuna metodológica | evidência | frente clínica numerosa | escopo indefinido | fórmulas propostas, a julgar por amostra | termos a retirar, nos trabalhos futuros |
| A proveniência volta como requisito de sistemas com LLM? | Conceito pouco explorado | especulativa | "provenance" sobe em 2026 no corpus | só contagem de palavras | leitura dos estudos | leitura no Voyant Tools |
| Mapas por período depois da triagem | Grafo de conhecimento mais sofisticado | evidência | mapa único colorido por ano médio | sem trajetória de termos | VOSviewer por período e Voyant por obra | resultados |
| Medir o efeito das skills e do harness | Lacuna metodológica | especulativa | processo rastreável até a obra | efeito não medido | comparação controlada | limitações |
| Escolher o que ler com julgamento às cegas | Oportunidade de automação | evidência | milhares de obras para ordenar | nenhum caso julgado | experimento já amostrado | experimento 10 |
| Comparar os períodos na mesma tarefa | Replicação possível | evidência | sete comparações na mesma tarefa no material lido | nenhuma cobre o ciclo inteiro | método anterior e método com LLM nos mesmos dados | tabela de lacunas |
| A revisão humana apanha os erros do modelo? | Pergunta não respondida | evidência | supervisão pedida e não medida em curadoria no material lido | não se sabe quanto o revisor encontra | erros plantados e conferência na fonte | tabela de lacunas |

Fonte: [conclusão](latex/artigo-outlook/sections/conclusao.tex) e [resultados](latex/artigo-outlook/sections/resultados.tex) `[D]`; a classificação é do assistente `[I]`.

## 15. Perguntas ao professor (decidir)

Rascunhos. Nada deve ser enviado sem decisão do grupo.

| Categoria | Pergunta | Etapa | Urgência |
|---|---|---|---|
| Avaliação | Um Technology Outlook que chegou só à identificação, com o protocolo proposto, atende à entrega? | Escrita do relatório | alta |
| Avaliação | O formulário e o relatório gerado por ele fazem parte da entrega? Em que formato? | Escrita do relatório | alta |
| Metodologia | Há preferência de guia de relato para este desenho: PRISMA-ScR, SEGRESS ou outro? | Estratégia de busca | normal |
| Zotero | Uma estratégia híbrida, com o Google Drive para os arquivos e o catálogo, e o repositório para texto, fichas e índice, é aceita no lugar de uma biblioteca de grupo no Zotero? | Organização das referências | normal |

O e-mail do professor fica só no aplicativo.

## 16. Comentários e observações (decidir)

| Categoria | Comentário sugerido |
|---|---|
| Uso do aplicativo | O importador de BibTeX só lê o DOI do campo `doi`; quem guarda o DOI em `note` perde o identificador. |
| Uso do aplicativo | A seção bibliográfica supõe o Zotero; um campo para dizer que outra ferramenta cumpre cada passo ajudaria quem usa outro arranjo. |
| Reflexões metodológicas | Com três perguntas num nível, o corte de 0,67 não aceita dois terços, o que vale a pena explicitar na tela. |

Fonte: leitura do código do aplicativo `[V]`.

## 17. Relatório final e infraestrutura

O laboratório de prompts não pede resposta, e a similaridade com o texto-fonte fica vazia.

### Textos do relatório (revisar)

**Título**: o mesmo do projeto.

**Resumo**

Este trabalho relata a primeira etapa de um Technology Outlook sobre como a passagem do período anterior aos grandes modelos de linguagem para o posterior modifica a gestão do ciclo de curadoria de dados e descoberta de conhecimento em sistemas de apoio à decisão, e o processo de pesquisa assistido por agentes de IA construído para conduzi-lo de forma rastreável. As coletas de 1º e 2 de dezembro de 2026 em quatro bases retornaram 16.773 registros, reduzidos a 8.729 obras, com 212 pares pendentes de revisão. Como a triagem não começou, as contagens descrevem o alcance das buscas, e não a literatura da área. Uma síntese preliminar de 68 estudos, por IA e com revisão superficial do grupo, indica pontos a verificar.

**Introdução**

LLMs e agentes de IA passaram a ser propostos para tarefas que antes dependiam de regras, de modelos específicos ou de trabalho manual. A mudança toca o caminho pelo qual dados se tornam conhecimento usado em decisões e vem acompanhada de riscos como alucinação, citações fabricadas e ilusões de entendimento. Saber o que mudou, o que permaneceu e com que evidência importa para quem projeta, opera ou audita sistemas de apoio à decisão.

**Problema de pesquisa**

Organizações e comunidades científicas acumulam volumes crescentes de dados heterogêneos — tácitos, normativos e fragmentados —, mas carecem de mecanismos contínuos e auditáveis para curá-los e convertê-los em conhecimento confiável para apoio à decisão sob o avanço acelerado dos LLMs.

**Fundamentação teórica**

A leitura é seletiva. Reúne a descoberta de conhecimento em bases de dados, o ciclo de vida da curadoria, os princípios FAIR, a documentação de conjuntos de dados, a proveniência, os grafos de conhecimento e a ligação de registros; a união entre LLMs e grafos e a geração aumentada por recuperação; os riscos epistêmicos e os limites da supervisão humana; e as diretrizes de relato de revisões e de uso de IA.

**Resultados**

Os 16.773 registros tornaram-se 8.729 obras, com 6.342 junções pelo DOI. Nenhuma base basta: 4.334 obras vêm de uma só fonte. O corpus é recente: 7.479 obras são de 2023 em diante e 1.250, de 2012 a 2022. Poucos termos sustentam cada fórmula. No material recuperado, o vocabulário se desloca de ontologias e ligação de entidades para modelos de linguagem e recuperação aumentada, e uma frente de apoio à decisão clínica entrou por um termo amplo. As leituras no Voyant Tools e os mapas no VOSviewer são exploratórios. Num agrupamento por embeddings, também exploratório, 7.260 obras com resumo formaram 41 grupos que seguem o domínio de aplicação e a tarefa e pouco coincidem com os quatro agrupamentos temáticos do corpus exploratório; usar esses grupos para reduzir o corpus está por decidir.

**Síntese crítica**

Não há a síntese crítica prevista no protocolo, porque a triagem não começou. Há uma síntese preliminar de 68 estudos já reunidos, gerada por IA, com revisão superficial do grupo. Ela sugere, como pontos a verificar, que a automação ganha alcance sem que as tarefas estejam resolvidas, que componentes explícitos passam a conferir o que o modelo gera, que o papel humano passa a revisar, e que a proveniência e a avaliação ganham exigências novas. No corpus das buscas, o vocabulário se desloca de ontologias e ligação de entidades para LLMs e recuperação aumentada, o que pode refletir em parte as fórmulas.

**Discussão**

A pergunta central não está respondida. A pergunta sobre o processo tem resposta parcial: fórmulas versionadas, respostas guardadas, uma linha de registro por busca, regras de junção gravadas, números recalculados por rotina, norma única e skills com paradas para decisão humana deram rastreabilidade até a obra. A decisão de triagem não foi exercida, e a ligação da obra à afirmação que a cita só o foi na síntese preliminar, por máquina.

**Conclusão**

O que se aprendeu até aqui é principalmente sobre o processo; sobre o tema há sinais de uma leitura preliminar, e a pergunta central não está respondida. As principais oportunidades são medir o efeito sobre decisões e se a revisão humana funciona e comparar os períodos na mesma tarefa. Os próximos passos são fechar o protocolo, conferir na fonte uma amostra da extração, decidir as fórmulas novas e triar o corpus em dupla.

**Desenvolvimento da base de conhecimento**

A base começou numa fase exploratória, sem fórmula registrada, em que cinco relatórios de assistentes levaram a 349 referências no Zotero e a 74 PDFs lidos em lotes por modelos, e passou a um processo explícito: índice de estudos mantido por programa, fichas de leitura, grafo como índice, norma única para os agentes, skills e buscas registradas. As práticas nasceram em um repositório de pesquisa de outro tema. Alguns integrantes experimentaram o Zotero; limitações do plano gratuito levaram a uma estratégia híbrida, com o Google Drive para os arquivos e o catálogo, e o repositório para o texto convertido, as fichas e o índice. Skills conduzem a passagem do PDF à primeira nota da ficha, com julgamento das figuras, e cada texto extraído leva um cabeçalho de proveniência.

**Procedimentos de validação**

Rotinas conferem links, identificadores, diagramas, números repetidos, arquivos gerados e dado pessoal; metadados foram conferidos no OpenAlex; experimentos têm critério escrito antes; decisões de escopo, termos, envio de dados e registro de versão são humanas. Na síntese preliminar, uma rotina conferiu que os trechos estão nas páginas e o assistente releu o que ela afirma. Faltam a triagem em dupla e a conferência por pessoa.

**Reprodutibilidade**

Consultas, contagens, rotinas e fórmulas versionadas permitem refazer o procedimento e comparar totais. As bases mudam, e as respostas e os resumos delas não são redistribuídos; os textos convertidos dos estudos e as imagens acompanham o repositório público, e os PDFs ficam fora dele; parte das fontes exige credencial ou assinatura, e as etapas feitas por modelo não são determinísticas. Cada texto extraído registra a soma do PDF, o método e a data da conversão e, quando há, o endereço de origem; as cópias dos PDFs, em uma pasta privada do Drive, têm acesso restrito. A base de conhecimento é compartilhada e versionada: o repositório está em https://github.com/yangricardo/inf2790-knowledge-discovery-research, o site que o publica para leitura em https://inf2790-knowledge-discovery-research.vercel.app/ (usuário: knowledge, senha: discovery) e os materiais de trabalho do grupo na pasta https://drive.google.com/drive/folders/1PtH9snPGiqTSdI3VmWlZ0TZ5tFbYjOkM.

Fonte: [artigo](latex/artigo-outlook/main.tex), seção por seção `[D]`.

### Infraestrutura técnica (revisar)

| Campo | Valor |
|---|---|
| O experimento dependeu de recursos locais? | sim |
| Sistema operacional | macOS 27.0.1; o agrupamento de 06/12 rodou em Windows |
| Hardware | computador com chip Apple M4; o agrupamento de 06/12 usou outra máquina, só em CPU |
| CPU | Apple M4, 10 núcleos |
| GPU | integrada ao chip |
| RAM | 24 GB |
| Software | Marker, graphify 0.9.15, RTK 0.51.0, Ollama 0.40.19 (os experimentos de 28 e 29/11 rodaram na 0.40.18), PlantUML 1.2026.9, VOSviewer 1.6.21, Voyant Tools 2.6.19 (instância da PUC-Rio), Google Drive para computador |
| Linguagens | Python 3.13.9, TypeScript (Node.js 24.12.0), LaTeX, PlantUML, shell |
| Bibliotecas | rotinas só com a biblioteca padrão do Python; no agrupamento de 06/12, fastembed 0.9.1, onnxruntime 1.32.0, umap-learn 0.6.0, hdbscan 0.8.44 e scikit-learn 1.9.1; lista de palavras vazias do NLTK em inglês somada a português e espanhol |
| Modelos | locais: qwen2.5-coder, gemma3, qwen3, tev1, d3, qwen3-embedding, bge-m3, BAAI/bge-small-en-v1.5; comerciais: ver a declaração de uso de IA |
| Versões de API | Scopus, OpenAlex, arXiv, Semantic Scholar, Crossref e DataCite; versões não registradas |
| Serviços em nuvem | agente de código, assistentes de pesquisa, Voyant Tools hospedado e Google Drive, consultado pelo conector no agente de código |
| Ambiente de processamento | rotinas no computador; consultas às bases pela rede; corpus carregado no Voyant Tools da PUC-Rio; cópias dos PDFs no Google Drive |
| Parâmetros | junção por título com ao menos 20 caracteres, mesmo sobrenome do primeiro autor e até um ano de diferença; 1,2 s entre pedidos ao Semantic Scholar e 3 s ao arXiv; 549 palavras vazias no Voyant; termos em ao menos 25 obras no VOSviewer |

Fonte: [ambiente](../../AMBIENTE.md) e artigo `[D]`; sistema, chip, memória e versões lidos no computador em 03/12/2026 com `sw_vers`, `sysctl` e as opções de versão de cada programa `[V]`. Confirme que os experimentos rodaram nesta máquina.

## Apêndice: strings de busca

Texto das fórmulas, versão 1, em [fórmulas](../buscas/formulas.toml): o corpo seguido, nas fórmulas 1 a 3, dos filtros do Scopus; os blocos de revisões e de estudos primários ficaram de fora do envio `[D]`.

**Fórmula 1: curadoria, qualidade, ontologias e governança**

```text
( "data curat*" OR "digital curat*" OR "data stewardship" OR "knowledge curat*" OR "knowledge lifecycle" OR "data-centric AI" OR "dataset curation" OR "data quality" OR "data profiling" OR "data cleaning" OR "semantic deduplication" OR "data observability" OR "RAGOps" OR "ontology engineering" OR "ontology evolution" OR "ontology learning" OR "knowledge graph construction" OR "knowledge graph refinement" OR "knowledge graph completion" )
AND ( "knowledge base*" OR "knowledge graph*" OR ontolog* OR "data catalog*" OR "data hub" OR "semantic layer" OR "personal knowledge base" OR "second brain*" OR "property graph" OR "enterprise knowledge graph" )
AND ( provenance OR "data lineage" OR governance OR "data contract*" OR "ODCS" OR "SHACL" OR "PROV-O" OR "KGCL" OR "FAIR principles" OR "datasheets" OR "model cards" OR "AIBOM" OR "co-versioning" OR "data versioning" OR "audit-as-code" OR "responsible AI" OR "AI Act" OR auditab* OR traceab* OR "human-in-the-loop" OR "expert-in-the-loop" )
AND SUBJAREA ( COMP )
AND LANGUAGE ( english OR portuguese )
AND PUBYEAR > 2011
```

**Fórmula 2: arquiteturas híbridas, memória e decisão**

```text
( "knowledge discovery" OR "scientific discovery" OR "decision support" OR "organizational memory" OR "tacit knowledge" OR "evidence synthesis" OR "research synthesis" OR "literature-based discovery" OR "hypothesis generation" OR "competency question*" OR "sensemaking" )
AND ( "large language model*" OR "LLM*" OR "foundation model*" OR "retrieval-augmented generation" OR "GraphRAG" OR "TableRAG" OR "Table-Augmented Generation" OR "Knowledge-Augmented Generation" OR "agentic RAG" OR "hybrid search" OR "hybrid retrieval" OR "neuro-symbolic" OR "context engineering" OR "memory engineering" OR "governed memory" OR "agentic memory" OR "multi-agent" )
AND ( "knowledge base*" OR "knowledge graph*" OR ontolog* OR "vector database*" OR "vector store*" OR "personal knowledge base" OR "second brain*" OR "data curat*" OR provenance OR "citation faithfulness" OR grounding OR verifiability OR "fact verification" OR "human-AI collaboration" )
AND ( LIMIT-TO ( SUBJAREA , "COMP" ) ) AND ( LIMIT-TO ( LANGUAGE , "English" ) OR LIMIT-TO ( LANGUAGE , "Portuguese" ) )
AND PUBYEAR > 2011
```

**Fórmula 3: integração semântica e riscos epistêmicos**

```text
( ( "entity resolution" OR "entity matching" OR "entity linking" OR "record linkage" OR "duplicate detection" OR "schema matching" OR "schema alignment" OR "ontology alignment" OR "semantic data integration" OR "ontology-based data access" OR "OBDA" OR "semantic ETL" OR "data harmonization" OR "data fusion" )
  AND ( "knowledge graph*" OR "knowledge base*" OR ontolog* OR "data curat*" OR "large language model*" OR "LLM*" )
  AND ( governance OR provenance OR "human-in-the-loop" OR "expert-in-the-loop" OR "active learning" OR benchmark OR audit* OR "data quality" ) )
OR
( ( "epistemic risk*" OR "illusions of understanding" OR "scientific monoculture*" OR "automation bias" OR "overreliance" OR "rubber-stamping" OR "anchoring bias" OR "cognitive bias" OR "model collapse" OR "synthetic data" OR "data contamination" OR "epistemic trust" OR "scientific pluralism" OR "boundary object*" OR "deskilling" )
  AND ( "large language model*" OR "generative AI" OR "foundation model*" )
  AND ( "scientific discovery" OR "knowledge discovery" OR "literature review" OR "evidence synthesis" OR "data curat*" OR "decision support" OR "knowledge base*" ) )
AND ( LIMIT-TO ( SUBJAREA , "COMP" ) ) AND ( LIMIT-TO ( LANGUAGE , "English" ) OR LIMIT-TO ( LANGUAGE , "Portuguese" ) )
AND PUBYEAR > 2011
```

**Fórmula 4: série aberta (OpenAlex, 2012–2026)**

```text
("data curation" OR "data stewardship" OR "knowledge curation" OR "knowledge graph construction" OR "ontology evolution" OR "ontology learning" OR "data-centric AI" OR "knowledge discovery" OR "RAGOps")
AND ("knowledge base" OR "knowledge graph" OR ontology OR "retrieval-augmented generation" OR GraphRAG OR "personal knowledge base")
AND (provenance OR governance OR "data quality" OR "entity resolution" OR "schema matching" OR "human-in-the-loop" OR "decision support" OR "large language model")
```

## Como conferir as contagens do assistente

Os números de fichas, estudos e referências saem do índice e da bibliografia. A partir da raiz do repositório:

```bash
python3 -I -c "import json,collections;e=json.load(open('05-pesquisa/referencias-md/indice.json'))['estudos'];e=e if isinstance(e,list) else list(e.values());print(len(e),collections.Counter((x.get('papel') or '')[:60] for x in e),sum(1 for x in e if x.get('ficha')))"
```

```bash
python3 -I -c "import re;t=open('05-pesquisa/publicacoes/latex/artigo-outlook/refs.bib').read();e=[x for x in re.split(r'\n(?=@)',t) if x.startswith('@')];print(len(e),sum(1 for x in e if re.search(r'doi\.org/|\\\\href\{|\\\\url\{|arXiv|isbn',x,re.I)))"
```

```bash
python3 -I -c "import json,glob,collections as c;b='05-pesquisa/referencias-md';t=[open(f).read()[:3000] for f in glob.glob(b+'/*.md') if not f.endswith('README.md')];i=json.load(open(b+'/imagens/avaliacao.json'))['imagens'];i=i.values() if isinstance(i,dict) else i;f=[open(x).read() for x in glob.glob('05-pesquisa/fichas-de-leitura/*.md') if not x.endswith('README.md')];print(len(t),sum('\nsha256-pdf:' in x for x in t),sum('\nurl-inferida: sim' in x for x in t),len(f),sum('Figuras e tabelas em imagem' in x for x in f),len(glob.glob(b+'/imagens/*.png')+glob.glob(b+'/imagens/*.jpg')),c.Counter(x['valor'] for x in i))"
```

Essas contagens ainda não estão no [registro de verificações](../../_progresso/verificacoes.md).

## Veja também

- [Pesquisa](../README.md)
- [Buscas](../buscas/README.md)
- [Publicações](README.md)
- [Fluxo dos estudos](../fluxo-de-estudos.md)
- [Endereços do grupo](../enderecos-do-grupo.md)
- [Fichas de leitura](../fichas-de-leitura/README.md)
