---
titulo: "Ficha de leitura: Rauber et al. (2016), recortes reproduzíveis de dados que mudam"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Rauber et al. (2016), recortes reproduzíveis de dados que mudam"
description: "Texto que apresenta e discute 14 recomendações de um grupo de trabalho da Research Data Alliance (RDA) para identificar, citar e refazer um recorte de uma base que muda: dados versionados, carimbo de…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://bulletin.jcdl.org/Bulletin/v12n1/papers/IEEE-TCDL-DC-2016_paper_1.pdf"
  - resource: "https://doi.org/10.5281/zenodo.4048303"
  - resource: ../referencias-md/Rauber-2016-citacao-dados-dinamicos.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Rauber et al. (2016), recortes reproduzíveis de dados que mudam

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://bulletin.jcdl.org/Bulletin/v12n1/papers/IEEE-TCDL-DC-2016_paper_1.pdf](https://bulletin.jcdl.org/Bulletin/v12n1/papers/IEEE-TCDL-DC-2016_paper_1.pdf) · **DOI:** [https://doi.org/10.5281/zenodo.4048303](https://doi.org/10.5281/zenodo.4048303)
>
> **Texto extraído:** [`referencias-md/Rauber-2016-citacao-dados-dinamicos.md`](../referencias-md/Rauber-2016-citacao-dados-dinamicos.md) (marker-fast; 10 páginas, 2 tabelas, 2 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Rauber-2016-citacao-dados-dinamicos.pdf`, SHA-256 `47f8228a4119…`
>
> **Palavras-chave** inferidas da leitura: Dynamic Data Citation; versioned data; timestamping; Query Store; Query Uniqueness; Stable Sorting; Landing Pages; PIDs
<!-- estudo:fim -->

Texto que apresenta e discute 14 recomendações de um grupo de trabalho da Research Data Alliance (RDA) para identificar, citar e refazer um recorte de uma base que muda: dados versionados, carimbo de tempo e consultas guardadas que possam ser executadas de novo. Está na pesquisa como justificativa de a prova de conceito (PoC) CuradorIA Emendas mostrar números de uma cópia datada dos dados. Ele também mostra quanto essa cópia fica aquém do que o grupo recomenda.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título e autores | *Identification of Reproducible Subsets for Data Citation, Sharing and Re-Use*. Andreas Rauber (Universidade de Tecnologia de Viena), Ari Asmi (Universidade de Helsinque), Dieter van Uytvanck (CLARIN ERIC) e Stefan Pröll (SBA Research) | `[V]` PDF p. 1 |
| Veículo e ano | *Bulletin of the IEEE Technical Committee on Digital Libraries* 12(1), maio de 2016; 10 páginas | `[D]` [índice dos PDFs](../referencias-pdf/INDEX.md) e endereço do boletim; o texto do PDF não nomeia o veículo `[V]`; 10 páginas `[V]` |
| Link (DOI, arXiv ou página oficial) | [PDF no boletim](https://bulletin.jcdl.org/Bulletin/v12n1/papers/IEEE-TCDL-DC-2016_paper_1.pdf); o índice local registra que não há DOI | `[V]` (endereço); `[NV]` (existência de DOI, não pesquisada) |
| PDF local | `../referencias-pdf/Rauber-2016-citacao-dados-dinamicos.pdf` (fora do git; sha256 no INDEX, início conferido) | `[V]` |
| Estado da evidência | Recomendações do grupo de trabalho, fechadas na 6ª plenária da RDA (Paris, setembro de 2015); o texto diz que passaram por rodadas de comentários de especialistas e validação conceitual (p. 1) e que estavam sendo avaliadas e implantadas (p. 9). O PDF não descreve revisão por pares | `[V]` (o que o texto diz, p. 2); `[D]` (rodadas e adoção); `[NV]` (revisão) |
| Leitura | Texto extraído lido por inteiro (10 páginas); as duas imagens lidas em tamanho cheio. O rodapé impresso difere da página do PDF (a página 6 do PDF traz 11); aqui vale a do PDF | `[V]` |

O grupo aparece com dois nomes: *Working Group on Dynamic Data Citation* (p. 1) e *Working Group on Data Citation* (p. 2) `[V]`.

## 2. O que foi avaliado

- **Não é estudo empírico.** As recomendações vêm com justificativa, dificuldades e exemplos; não há base de teste, métrica, tempo, custo de armazenamento nem taxa de erro medidos `[V]` (ausência no texto).
- **Problema.** Dados de pesquisa mudam (registros novos, correções, exclusões), e os pesquisadores usam recortes deles; para refazer um experimento é preciso a versão exata do recorte usado numa execução (p. 1) `[V]`.
- **Solução proposta.** Dar um identificador persistente (PID, um endereço estável que identifica um objeto) a uma consulta com carimbo de tempo, que pode ser executada de novo sobre uma base versionada, no lugar de exportações estáticas ou de descrições em linguagem natural (p. 1) `[V]`.
- **Quatro áreas** (p. 2): preparar os dados e o repositório de consultas (R1 a R3); identificar recortes de forma persistente (R4 a R10); resolver o identificador e recuperar os dados (R11 e R12); mudar a infraestrutura (R13 e R14) `[V]`.
- **Exemplos e adoção.** Um protótipo para arquivos CSV (texto separado por vírgulas), primeiro com o controle de versões Git e depois em banco relacional (p. 8) `[D]`; o texto cita centros e projetos que avaliavam ou implantavam as recomendações, sem resultados (pp. 9-10) `[D]`.

## 3. Os números e o que cada um mede

### As recomendações

Todas entram nesta ficha, porque a seção 6 confronta o projeto com cada uma. O texto de cada linha é paráfrase.

| Rec. | O que pede | Pontos da discussão | Página |
|---|---|---|---|
| R1, versionar | Versionar os dados para que estados anteriores possam ser recuperados | Atualizar ou excluir não apaga o registro anterior: marca-se e insere-se de novo; históricos que só desfazem a base inteira costumam não bastar (p. 3) | p. 2 `[V]` |
| R2, carimbar o tempo | Marcar com carimbo de tempo toda inclusão, exclusão ou outra operação sobre os dados | O carimbo diz quando cada versão esteve visível | p. 3 `[V]` |
| R3, repositório de consultas | Ter onde guardar consultas e metadados para executá-las de novo | Guarda consulta original e reescrita, hash (soma de verificação) da consulta e do resultado, momento da execução e identificadores (pp. 3-4) | p. 3 `[V]` |
| R4, consulta única | Reescrever a consulta numa forma normalizada e calcular sua soma, para detectar consultas iguais | Duas formulações equivalentes podem escapar e receber dois identificadores | p. 4 `[V]` |
| R5, ordem estável | Garantir ordenação dos registros sem ambiguidade e reproduzível | Exemplo: ordenar por chave primária e depois pelo que o usuário pedir | p. 5 `[V]` |
| R6, verificar o resultado | Calcular soma de verificação do conjunto resultado para conferir uma nova execução | Pode ser calculada só sobre as propriedades significativas, como chave e cabeçalhos; em arquivos, sobre identificadores e carimbos | p. 5 `[V]` |
| R7, carimbar a consulta | Dar à consulta o carimbo da última atualização da base, ou do recorte afetado, ou o da execução | O texto recomenda a última atualização da base | p. 5 `[V]` |
| R8, identificador da consulta | Identificador novo se a consulta é nova ou o resultado mudou; senão, devolver o anterior | Sistemas de identificadores já usados pela comunidade são recomendados | p. 6 `[V]` |
| R9, guardar a consulta | Guardar consulta e metadados no repositório | Transação com bloqueio e isolamento enquanto o recorte é criado, em passos numerados | p. 6 `[V]` |
| R10, texto de citação | Gerar o texto de citação no formato da comunidade, com o identificador | Mínimo: autor, data de criação e identificador | p. 7 `[V]` |
| R11, página de destino | O identificador leva a uma página legível por pessoas, com dados (por nova execução) e metadados | Se os dados sumirem, a página permanece como lápide | p. 7 `[V]` |
| R12, acesso por máquina | Oferecer interface de programação ou página legível por máquina | A interface precisa ser especificada e documentada | p. 8 `[V]` |
| R13, migrar | Ao migrar os dados para outra representação ou tecnologia, migrar também consultas e somas | Mesmo uma versão nova do banco pede verificação | p. 8 `[V]` |
| R14, verificar a migração | Conferir que consultas e dados migrados ainda se reexecutam corretamente | Comparar somas; a representação que entra no cálculo precisa ser a mesma (p. 9) | p. 8 `[V]` |

### Números do texto

| Número | O que é | Condição | Onde (página) |
|---|---|---|---|
| 14 recomendações, quatro áreas | Tamanho do conjunto | definição, e não medida | pp. 1-2 `[V]` |
| FAT: 2 s; NTFS: 100 ns; EXT3: 1 s; EXT4: nanossegundos | Resolução de carimbo de tempo de sistemas de arquivos | exemplos com notas de rodapé, não medidos no texto | p. 3 `[V]` |
| MySQL 5.7 e PostgreSQL 9.4: microssegundos; Oracle 10g: nanossegundos; DB2 11.0: picossegundos | Resolução dos tipos de data de alguns bancos | exemplos | p. 3 `[V]` |
| SHA-1 com o comando `md5sum` | Soma de cada arquivo e recorte no protótipo CSV | o texto diz que calculou SHA-1 usando `md5sum` | p. 9 `[V]` |

A última linha é incoerente: `md5sum` calcula MD5, e não SHA-1 `[I]`.

### Figuras e tabelas em imagem (lidas na imagem)

Duas imagens lidas em tamanho cheio; nenhuma traz valor de medida. `[V]` é o que está impresso na imagem; `[I]` é leitura nossa. A Figura 2 do artigo (textos de citação, p. 7) saiu como tabela de texto e não está aqui.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Fig. 3, a4b8b2ba](../referencias-md/imagens/a4b8b2bafc5ed2ce.png)](../referencias-md/imagens/a4b8b2bafc5ed2ce.png) | 9 | Fig. 3, `a4b8b2ba` | As recomendações como componentes de um sistema, em blocos | `[V]` "R1 – Data Versioning" e "R2 – Event Timestamping" sobre "Data Store"; nove colunas, da esquerda para a direita: "R4 – Unique Queries", "R7 – Query Timestamping", "R8 – Query PID", "R9 – Store Query Metadata", "R5 – Stable Sorting", "R6 -Result Set Verification", "R10 – Citation Texts", "R11 – Human Readable", "R12 – Machine Actionable"; faixas "Query" (R4, R7, R8, R9), "Result Set" (R5, R6) e "Landing Pages" (R10 a R12), sobre "R3 - Query Store"; na base, em toda a largura, "R13 - Technology Migration" e "R14 - Migration Verification" | `[V]` A legenda diz que a figura resume as recomendações como componentes; o Markdown traz só uma tabela quebrada. `[I]` A figura põe R10 sob as páginas de destino, enquanto a lista do texto a põe na área de identificação (p. 2); os rótulos também diferem dos títulos das seções |
| [![Fig. 1, f21eee79](../referencias-md/imagens/f21eee79fc45be84.png)](../referencias-md/imagens/f21eee79fc45be84.png) | 6 | Fig. 1, `f21eee79` | Linha do tempo com os dois carimbos possíveis para uma consulta | `[V]` Seta "Time"; faixa horizontal com dois blocos amarelos sob "Subset A" e, depois, dois blocos roxos; o rótulo "Subset B" fica à direita dos blocos roxos; "Last local update" aponta o fim do último bloco amarelo, e "Last global update", o fim do último bloco roxo. Sem valores | `[V]` O texto (p. 6) diz que a figura mostra o carimbo global (última atualização da base) e o local (última atualização dos registros do recorte). `[I]` Para uma consulta sobre o recorte A, o carimbo local é o de A, e o global é o de uma mudança posterior, fora dele |

## 4. O que é comparado

Nada é comparado por medida `[V]`. O texto contrasta, com argumentos:

- Consultas guardadas sobre base versionada contra uma exportação para cada recorte: guardar todas as revisões de recortes como exportações separadas não escala com o volume (p. 1); a proposta guarda só os dados versionados e as consultas (p. 9) `[V]`.
- Opções de versionamento: tabelas de histórico, versões dentro das próprias tabelas ou solução híbrida; para arquivos de texto, controle de versões de código, como o Git (p. 3) `[V]`.
- Opções de carimbo da consulta: execução, última atualização global ou última atualização do recorte, esta mais trabalhosa de determinar (pp. 5-6) `[V]`.
- Hash do resultado inteiro contra hash das propriedades significativas, mais rápido (p. 5) `[V]`.

## 5. Limites declarados pelos autores

O texto não tem seção de limites `[V]`. Reservas ao longo das seções:

- Pode ser impossível garantir a detecção de consultas idênticas; no pior caso, o mesmo recorte recebe dois identificadores (p. 4) `[V]`.
- Quando o recorte é obtido por programa, é preciso preservar também a versão do interpretador e o ambiente (sistema operacional e bibliotecas) (p. 4) `[V]`.
- O repositório de consultas é sensível: não pode ser adulterado e precisa de proteção contra leitura não autorizada (p. 4) `[V]`.
- Calcular o hash de um recorte grande pode ser caro demais (p. 5) `[V]`.
- Exigência legal de apagar registros, ou perda dos dados pela instituição, pode impedir a reprodução (p. 7) `[V]`.
- Migrações complexas são trabalhosas e pedem verificação ampla (p. 8) `[V]`.
- O investimento inclui versionamento e hash, ferramentas de recorte, repositório de consultas, política de identificadores e migração (p. 9) `[V]`.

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

O estudo apresenta 14 recomendações do grupo de trabalho sobre citação de dados dinâmicos da RDA, para tornar identificáveis subconjuntos de dados que mudam ao longo do tempo. Cada recomendação vem com a justificativa e exemplos de implementação, com base em dados versionados, carimbos de tempo e uma loja de consultas.

### Conclusões do estudo

- O texto apresenta 14 recomendações para tornar identificáveis os dados dinâmicos. (p. 9: «In this work we presented 14 recommendations on how to make dynamic data identifiable.»)
- Segundo o estudo, a solução se mantém válida ao longo do tempo porque suporta a migração para novas tecnologias. (p. 9: «The solution is robust over time, as it supports the migration to new technologies.»)
- A solução tem vantagens sobre exportações individuais de cada conjunto e sobre descrições ambíguas em linguagem natural. (p. 9: «The proposed solution has several benefits compared to current approaches relying on individual data exports for each data set or ambiguous natural language descriptions of data set characteristics.»)

### Subpergunta 1: tarefas e automação

- Em vez de duplicar subconjuntos, a solução usa consultas para definir e identificar cada subconjunto. (p. 3: «Instead of storing duplicates of data subsets, we utilise query mechanisms in order to define and identify subsets of data.»)
- O estudo recomenda gerar textos de citação no formato da comunidade, para facilitar citar e compartilhar os dados. (p. 7: «Generate citation texts in the format prevalent in the designated community for lowering the barrier for citing and sharing the data.»)

### Subpergunta 2: arquiteturas

- A solução se apoia em dados versionados, carimbo de tempo e um mecanismo de subconjuntos baseado em consultas. (p. 1: «The proposed solution is based upon versioned data, timestamping and a query based subsetting mechanism.»)
- A loja de consultas é um repositório que guarda as consultas usadas para criar cada subconjunto. (p. 3: «The query store is itself a repository responsible for storing the queries which were used for creating a subset.»)

### Subpergunta 3: papel das pessoas

- Sistema ou usuários podem decidir quais consultas devem ser preservadas. (p. 4: «The system or users may want to decide which queries should be preserved.»)
- No exemplo, a equipe que mantém o conjunto inteiro é citada como editora, por analogia a um volume de anais. (p. 7: «the persons responsible for maintaining the entire dataset (analogous to the editor of a proceedings volume).»)

### Subpergunta 4: qualidade e proveniência

- A loja de consultas guarda a trilha de proveniência de cada subconjunto: parâmetros, usuário, datas e verificação. (p. 4: «The query store preserves details about the creation process of each subset, including the relevant parameters, their sequence of occurrence and settings, user details, timestamps and verification information.»)
- O texto propõe calcular um hash do resultado para verificar a correção de um resultado ao reexecutar a consulta. (p. 5: «Compute fixity information (also referred to as checksum or hash key) of the query result set to enable verification of the correctness of a result upon re-execution.»)
- Revelar como um pesquisador montou um subconjunto pode expor práticas e interesses de pesquisa. (p. 4: «Knowing how a researcher created a subset may disclose private information about the current research practices and interests of a researcher.»)

### Subpergunta 5: avaliação

- As recomendações foram melhoradas com rodadas de parecer de especialistas e validação conceitual em centros de dados. (p. 1: «They have been improved in several rounds of expert feedback and conceptual validation in the context of a range of domain-specific data centres.»)
- No protótipo com arquivos CSV, o texto relata o cálculo de um hash SHA-1 de cada arquivo e de cada subconjunto exportado. (p. 9: «For our simple CSV prototype, we computed an SHA-1 hash of each CSV file and of each exported CSV subset,»)

### Subpergunta 6: lacunas

- Exclusão de registros por obrigação legal pode impedir a reprodução de subconjuntos, que então não podem ser recuperados. (p. 7: «Deleting single records due to legal obligations may prevent subsets from being reproducible, hence they cannot be retrieved any more.»)
- Nem sempre é possível garantir a detecção de consultas idênticas, porque a mesma semântica pode ser escrita de muitas formas. (p. 4: «While it may be impossible to guarantee detection of identical queries as the same semantics may be expressed in a variety of forms»)

### Limites

- Atualizações frequentes que nunca foram lidas podem ficar sem versão, do ponto de vista da citação. (p. 3: «Thus, high-frequency updates that were not ever read might go - from a data citation perspective - unversioned.»)
- Alguns caminhos de migração podem impedir ou complicar a comparação direta de registros e hashes. (p. 9: «Some migration paths might not allow or, at least, make it unnecessarily complex to directly compare the records and their hash keys respectively, due to different formats»)
- Resultados idênticos não significam necessariamente que as consultas são semanticamente equivalentes. (p. 4: «Mind, however, that identical result sets do not necessarily mean that the underlying queries are semantically equivalent»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
