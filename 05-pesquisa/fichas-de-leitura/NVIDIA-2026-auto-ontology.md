---
titulo: "Ficha de ferramenta: NVIDIA (2026), auto-ontology, camada de contexto gerada a partir de metadados"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de ferramenta: NVIDIA (2026), auto-ontology, camada de contexto gerada a partir de metadados"
description: "Biblioteca de código aberto da NVIDIA que lê esquemas, perfis e amostras de um banco relacional, propõe termos, relações e atributos SQL (uma \"ontologia\" de negócio guardada em Postgres, não…"
tags: ["Pesquisa", "Ficha de leitura"]
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de ferramenta: NVIDIA (2026), auto-ontology, camada de contexto gerada a partir de metadados

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Palavras-chave** inferidas da leitura: auto-ontology; texto-para-SQL; Ossie; pgvector; perfis de coluna; tabelas-ponte; histórico de consultas; chaves estrangeiras
<!-- estudo:fim -->

Biblioteca de código aberto da NVIDIA que lê esquemas, perfis e amostras de um banco relacional, propõe **termos, relações e atributos SQL** (uma "ontologia" de negócio guardada em Postgres, não necessariamente OWL), deixa pessoas testarem e certificarem esses itens e usa o resultado para responder perguntas em SQL por um agente (MCP, CLI e API). Não é um artigo: não há texto científico nem avaliação publicada. Está na proposta como **uma possibilidade de uso** para a condição G1 do experimento 1, ao lado de ferramentas similares; segundo o README, ela complementa os modelos semânticos que o cliente já tem. Esta ficha segue o modelo das demais, adaptado a uma ferramenta.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *NVIDIA Auto Ontology* (`NVIDIA/auto-ontology`). Descrição na API do GitHub: framework Python para construir camadas de raciocínio semânticas e baseadas em grafo sobre dados. Anunciada em 21/10/2026 no blog da NVIDIA sobre o Agent Knowledge Foundation (autoria: Erik Pounds). Sem artigo científico | `[V]` blog e API do GitHub |
| Link e **data da consulta** | [github.com/NVIDIA/auto-ontology](https://github.com/NVIDIA/auto-ontology), consultado em **2026-11-13**, o README e arquivos de código do ramo `main` (último commit visto: `22e22c8`, de 2026-11-13, "Semantic layer enhancements (#505)"). Blog: [blogs.nvidia.com/blog/enterprise-platforms-agent-toolkit](https://blogs.nvidia.com/blog/enterprise-platforms-agent-toolkit/). Página de desenvolvedor: [developer.nvidia.com/topics/ai/agent-knowledge-foundation](https://developer.nvidia.com/topics/ai/agent-knowledge-foundation) | `[V]` |
| Licença | **Apache-2.0** (README, API do GitHub); avisos de terceiros em `THIRD_PARTY_NOTICES.md`; o projeto não aceita contribuições externas | `[V]` |
| Estado e datas | Repositório criado em **2026-04-27**, último envio em 2026-11-13; 1.369 commits na página; **sem releases nem tags** (API); 12.532 estrelas, 1.025 forks, 122 issues e PRs abertos (API). Pasta `docs/` com `mcp.md`, `connections.md`, `authentication.md`, `conversation-api.md` e `openapi/` | `[V]` |
| Repositório de avaliação | [NVIDIA/auto-ontology-eval](https://github.com/NVIDIA/auto-ontology-eval) (Apache-2.0, 372 commits, 162 estrelas): mede quanto a ontologia melhora a precisão de texto-para-SQL; **sem números publicados** no README | `[V]` |
| Estado da evidência | **Literatura cinzenta de fabricante**: repositório e páginas da NVIDIA, mais resenhas de terceiros. Projeto muito novo, com mudança diária de código; nenhum artigo, avaliação independente ou relato de uso em produção verificável. O README e os arquivos foram lidos por **WebFetch** (extração por um modelo pequeno, não por clone nem por leitura bruta); o autor deve reabrir as passagens da seção 10 | `[V]` / `[D]` |

**Sobre a data de lançamento.** Ao contrário do que alguns relatos sugerem (uma resenha com data de 2026-11-01), o blog oficial da NVIDIA é de **2026-10-21** e já aponta para o repositório, que existe desde **2026-04-27** (data de criação) com mais de mil commits; portanto, o desenvolvimento antecede o anúncio, e **não sei quando o repositório se tornou público** `[NV]`. As resenhas de terceiros que li ou localizei (MarkTechPost de 2026-11-01 e The New Stack não abriram, erro 403, e só conheço o conteúdo por resumo de busca `[NV]`; explainx.ai de 2026-11-03, atualizada em 2026-11-09, e uma leitura do código em icorer.com `[D]`) repetem o README e não trazem números de acurácia.

## 2. O que foi avaliado (aqui: o que a ferramenta faz, e o que existe de avaliação)

**Ficha técnica.**

| Aspecto | Conteúdo | Evidência |
|---|---|---|
| Entradas | Bancos PostgreSQL, MySQL, Databricks, Snowflake, ClickHouse, Trino, Apache Kyuubi e HeavyDB (pela interface ou API) e DuckDB e SQLite (só por *connection string*); esquemas e metadados; **perfis de coluna e amostras de valores** (a ingestão perfila colunas e amostra valores para o catálogo, segundo o README); **histórico de consultas** para sugerir atributos SQL; definições certificadas por pessoas; modelos semânticos em **YAML do Apache Ossie** (importar e exportar); perguntas em linguagem natural | `[V]` README; `docs/connections.md` |
| Saídas | Termos, relações e atributos SQL em Postgres 17 com pgvector; respostas com o SQL, as linhas e os passos de raciocínio; serviço por MCP (somente leitura), CLI e API REST com fluxo SSE; exportação em Ossie YAML. O README **não** diz que a saída seja OWL ou RDF `[I]` | `[V]` README |
| Etapas | (1) **Gerar**: a ingestão lê esquemas, perfila colunas e amostra valores, extrai termos, infere relações e tabelas-ponte, sugere atributos SQL a partir do histórico e grava no Postgres. (2) **Certificar**: pessoas testam com perguntas reais, refinam termos e atributos SQL na interface ou na API e os certificam. (3) **Responder**: o agente classifica a intenção, extrai entidades, recupera candidatos por embeddings, escreve o SQL, confere valores de filtro no banco (e repara falhas), executa e devolve resposta com SQL e passos; se os candidatos não sustentam a pergunta, diz que não dá. Perguntas preditivas vão ao serviço hospedado KumoRFM, se configurado | `[V]` README |
| Pipeline de compilação (código) | Tabelas processadas em paralelo (3 trabalhadores); chamadas a LLM para detecção de chaves estrangeiras e extração de termos; os termos são gravados **automaticamente**; no arquivo `semantic/pipeline.py` não há etapa de revisão ou aprovação | `[V]` código |

**Os quatro papéis de modelo** (README e `.env.example`; cada um se configura por um trio `<PAPEL>_ENDPOINT`, `<PAPEL>_API_KEY` e `<PAPEL>_MODEL`, com *fallback* para `DEFAULT_MODELS_*`) `[V]`:

| Papel | Modelo padrão | Uso |
|---|---|---|
| REASONING | `nvidia/nemotron-3.5-lightning-30b-a3b` | Construção de ontologia, SQL da resposta e explicações, avaliação de respondibilidade |
| NON_REASONING | o mesmo | Intenção, extração de entidades, seleção de candidatos, checagem e reparo de SQL |
| EMBED | `nvidia/nemotron-3.5-embed-1b` | Indexação e casamento de perguntas no pgvector (o mesmo modelo na ingestão e na consulta) |
| RERANK | `nvidia/nemotron-3.5-rerank-8b` | Ordenação de tabelas candidatas para atributos SQL de tabelas-ponte |

O README lista, em outra passagem, `nemotron-3-embed-1b` e `llama-nemotron-rerank-vl-1b-v2` como padrão, e uma resenha cita outro modelo de raciocínio (Nemotron 3 Nano 30B A3B): os nomes mudaram entre versões e **convém conferir o `.env.example` no commit usado** `[V]` / `[D]`.

**Onde roda o LLM.** O padrão são os **endpoints hospedados do catálogo de APIs da NVIDIA** (`integrate.api.nvidia.com`, chave `nvapi-`; o *rerank* em `ai.api.nvidia.com`) `[V]`. O README admite **NIM auto-hospedado ou qualquer endpoint compatível com OpenAI**, por papel `[V]`; portanto um servidor local compatível com OpenAI (vLLM, llama.cpp, Ollama) é possível em princípio `[H]` (não testado), com a exigência de que os modelos suportem saída estruturada e de que o embedding seja o mesmo na ingestão e na consulta `[V]`. O README não descreve um modo local à parte `[V]`.

**O que sai da máquina** (arquivos lidos no ramo `main`, `[V]` salvo nota; com o endpoint padrão, todos estes itens vão à NVIDIA):

| Etapa (arquivo) | Vai ao LLM ou ao serviço de embedding |
|---|---|
| Extração de termos (`semantic/term_extractor.py`) | Nome e descrição da tabela; para cada coluna, nome, tipo e descrição; até **40 colunas** por tabela; contexto de domínio (até 8 domínios e 12 entidades centrais). **Sem** valores de amostra nem estatísticas nesse prompt |
| Descrição das colunas (`semantic/attribute_descriptions.py`) | Termo, tabela, família, nome, tipo e descrição das colunas, colunas ligadas por chaves semânticas **e até 5 valores de amostra por coluna, de até 30 caracteres cada, para toda coluna que não seja de data**; lotes de 15 colunas por chamada. O arquivo **não menciona PII**: não confere se a coluna está marcada como pessoal antes de incluir as amostras |
| Atributos SQL (`semantic/sql_attribute_suggester.py`) | Até 10 expressões SQL por termo, extraídas do **histórico de consultas**, **com os literais** digitados pelos usuários (por exemplo, `status = 'ativo'`); a pontuação de uso está inativa (o código devolve sempre 0,0) |
| Classificação de PII (`pii_detection/service.py`) | Só **metadados** (nome da coluna, da tabela, descrição); o comentário do código diz que valores de amostra não fazem parte da entrada. Marca a coluna com a etiqueta `PII` (limiar de 0,9) e propaga para os atributos. **Não vi** código que use a etiqueta para impedir o envio de amostras |
| Embeddings (`ingestion_service/ingest.py`) | Linhas de embedding construídas de tabelas e colunas, enviadas ao endpoint de EMBED; se as amostras entram no texto embutido, **não verifiquei** `[NV]` |
| Resposta | A pergunta e os candidatos recuperados vão ao LLM; o README diz que o REASONING escreve o SQL e a explicação da resposta; se as **linhas devolvidas** vão ao LLM, **não está claro** `[NV]` |
| KumoRFM (opcional, desligado por padrão) | Se `KUMO_RFM_API_KEY` estiver definida, **sobe as tabelas conectadas** (até `KUMO_MAX_TABLES`, padrão 20) a um serviço hospedado; o README manda revisar o que isso envia antes de ligar |

As amostras ficam gravadas no catálogo (Postgres local) `[V]`, e o `.env.example` **não tem** opção de desligar amostras, redigir valores ou limitar o envio (só limites de tamanho do KumoRFM) `[V]`. A ingestão `[V]` também lê o histórico de consultas, mas **a origem do histórico por motor (por exemplo, `pg_stat_statements` no Postgres) não foi confirmada** `[NV]`.

**Segurança lida na documentação** `[V]`: portas 3001 e 3002 devem ficar em rede privada (os endpoints de ingestão não têm autenticação); sem Vault, a conexão, **inclusive a senha, fica em texto claro** no Postgres do catálogo; o servidor MCP roda com as permissões de cada usuário.

**Quem avaliou.** Ninguém publicamente: não há avaliação independente, nem da NVIDIA com método publicado (a cifra de 90% é só uma alegação) `[V]` (README e resenhas). O repositório `auto-ontology-eval` descreve um desenho de teste (ver seção 4), mas sem resultados.

## 3. Os números e o que cada um mede

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| 12.532 estrelas, 1.025 forks | Popularidade do repositório, **não** qualidade | API do GitHub, 2026-11-13 | `[V]` |
| 1.369 commits, 122 issues e PRs abertos | Atividade de desenvolvimento | página e API | `[V]` |
| 31 termos | Uma compilação do exemplo Wide World Importers produziu 31 termos; é demonstração, não avaliação | README | `[V]` |
| **90%** a menos de tempo para criar uma ontologia | Afirmação da NVIDIA na página de desenvolvedor, atribuída a testes da própria NVIDIA, **sem método, base de dados nem linha de base**; não aparece no README nem no blog que li; uma resenha diz que a cifra não está em nenhum dos repositórios | página de desenvolvedor | `[D]` |
| Limites de prompt: 40 colunas por tabela (termos), 5 amostras de 30 caracteres e lote de 15 colunas (descrições), 10 expressões por termo (atributos SQL) | Quanto metadado e dado vai a cada chamada | código | `[V]` |
| Bancos de teste do `auto-ontology-eval`: BIRD (1.534 de desenvolvimento e 500 do Mini-Dev), BEAVER (100), FDABench-Lite (169), Wide World Importers (41), BIRD-Interact (cerca de 300 Lite e 600 Full) | Tamanho dos conjuntos de teste previstos; **nenhum resultado publicado** | README do repositório de avaliação | `[V]` |

## 4. O que é comparado

- **Nada publicado.** O desenho do `auto-ontology-eval` é um **controle** (o modelo recebe só o esquema) contra um **tratamento** (o agente recupera contexto da ontologia), com um verificador determinístico que executa o SQL de cada braço contra o SQL de referência e relata a diferença de exatidão e as perguntas que a ontologia consertou ou quebrou; o fluxo é ingerir, compilar e rodar o benchmark, sobre o NeMo Gym. Não relata números e retém o resultado quando mais de 5% das perguntas ficam sem resposta do modelo `[V]`.
- É um desenho **próximo do nosso** (C0 contra C, G1 e G2): exige o mesmo conjunto de perguntas nos dois braços e um verificador por execução `[I]`.

## 5. Limites declarados (e outros apontados por terceiros)

- Declarados no README: o projeto não aceita contribuições externas (só *issues*); portas de ingestão sem autenticação; os modelos precisam suportar saída estruturada; embedding igual na ingestão e na consulta; KumoRFM envia tabelas (revisar antes de ligar); o software é fornecido como está, sem garantia `[V]`.
- Declarado pela NVIDIA: o rascunho gerado deve ser testado, refinado e **certificado por pessoas** antes do uso (página de desenvolvedor) `[V]`.
- Apontado por uma leitura de código de terceiros `[D]`: a flag de certificação **não parece ser lida** no caminho de texto-para-SQL (as respostas podem usar definições não revisadas); a pontuação de uso é inerte; a validação do SQL é feita pelo mesmo tipo de modelo que o gerou; não há política clara de recompilação (desvio); consultas frequentes erradas poderiam ganhar peso. Confirmei a pontuação de uso inerte no código do atributo SQL `[V]`; o resto fica como `[D]`.
- Inconsistências na documentação: nomes de modelos (acima); alguns comentários do `.env.example` dizem que a opção vem desligada por padrão ao lado de linhas com valor ligado `[V]`.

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
