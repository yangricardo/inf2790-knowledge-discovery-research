---
titulo: Ficha de leitura: Gebru et al. (2021), Datasheets for Datasets: perguntas por fase do ciclo de vida para documentar um conjunto de dados
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-08
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Gebru et al. (2021), Datasheets for Datasets: perguntas por fase do ciclo de vida para documentar um conjunto de dados"
description: "Artigo que propõe uma ficha padronizada (datasheet) para todo conjunto de dados de aprendizado de máquina, com perguntas agrupadas pelas fases do ciclo de vida do dado;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/1803.09010"
  - resource: "https://doi.org/10.1145/3458723"
  - resource: ../referencias-md/Gebru-2021-datasheets.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Gebru et al. (2021), Datasheets for Datasets: perguntas por fase do ciclo de vida para documentar um conjunto de dados

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/1803.09010](https://arxiv.org/pdf/1803.09010) · **DOI:** [https://doi.org/10.1145/3458723](https://doi.org/10.1145/3458723) · **Página do artigo:** [https://arxiv.org/abs/1803.09010](https://arxiv.org/abs/1803.09010)
>
> **Texto extraído:** [`referencias-md/Gebru-2021-datasheets.md`](../referencias-md/Gebru-2021-datasheets.md) (marker-fast; 18 páginas, 2 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Gebru-2021-datasheets.pdf`, SHA-256 `c7f595988ee2…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.DB · inferidas da leitura: dataset creators; dataset consumers; data provenance; collection process; preprocessing/cleaning/labeling; societal biases; Movie Review Polarity
<!-- estudo:fim -->

Artigo que propõe uma ficha padronizada (*datasheet*) para todo conjunto de dados de aprendizado de máquina, com perguntas agrupadas pelas fases do ciclo de vida do dado; está na pesquisa como referência, anterior aos grandes modelos de linguagem (LLMs, do inglês *large language models*), sobre a documentação de conjuntos de dados, e esta ficha diz o que o texto pede, o que não se pode tirar dele e o que ele não mede.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Datasheets for Datasets*. Timnit Gebru (Black in AI) e mais seis autores (University of Washington, Cornell University, Microsoft Research e University of Maryland). O PDF lido é a **versão 8 do arXiv** ([cs.DB], carimbo de 1/12/2021), 18 páginas. O INDEX do projeto registra a publicação em *Communications of the ACM* 64(12):86-92, 2021; o PDF lido **não traz o veículo** | `[V]` PDF p. 1; veículo `[NV]` no PDF (vem do INDEX) |
| Link (DOI, arXiv ou página oficial) | [arXiv 1803.09010](https://arxiv.org/abs/1803.09010); DOI [10.1145/3458723](https://doi.org/10.1145/3458723), o mesmo que as fichas de Lu et al. (2024) e Lee et al. (2025) usam para citá-lo; o DOI não foi reconsultado (sem rede nesta rodada) | `[V]` arXiv; DOI `[NV]` |
| PDF local | `../referencias-pdf/Gebru-2021-datasheets.pdf` (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | **Proposta metodológica, sem experimento.** Não há base de teste, modelo, métrica nem execução. O que sustenta a proposta é o processo de desenvolvimento (cerca de dois anos, p. 3) e a adoção relatada pelos autores (pp. 10-11). O tipo de revisão por pares da versão de periódico não foi conferido | `[V]` pp. 3, 10-11; `[NV]` revisão |

## 2. O que foi avaliado

Nada foi avaliado de forma quantitativa; o artigo **define um instrumento**. Resumo do que ele faz:

- **Objetivo.** Atender dois grupos: criadores do conjunto de dados (refletir sobre criar, distribuir e manter, com premissas, riscos e implicações de uso) e consumidores (ter a informação para decidir se usam). Um objetivo secundário é a reprodutibilidade, porque a ficha permitiria recriar um conjunto parecido (pp. 2-3). `[V]`
- **Analogia.** Todo componente eletrônico traz uma folha de dados com características de operação, resultados de teste e uso recomendado; o artigo propõe o mesmo para conjuntos de dados (pp. 1-2). `[V]`
- **Processo de desenvolvimento** (p. 3): perguntas iniciais a partir da experiência dos autores; teste escrevendo fichas de exemplo para dois conjuntos muito usados (*Labeled Faces in the Wild* e o de polaridade de resenhas de Pang e Lee), escolhidos porque a documentação original era exemplar; refinamento com equipes de produto de duas empresas de tecnologia dos EUA; circulação de um rascunho a colegas (arXiv, 23/3/2018) e revisão por uma equipe de advogados. `[V]`
- **Estrutura** (p. 4): sete seções que acompanham as fases do ciclo de vida: motivação, composição, processo de coleta, pré-processamento/limpeza/rotulagem, usos, distribuição e manutenção. `[V]`
- **Fluxo de trabalho.** Nas seções de composição, coleta e pré-processamento, os criadores devem **ler as perguntas antes** da etapa e **responder depois** que ela termina (pp. 5, 6, 8); nas de distribuição e manutenção, responder antes de distribuir (pp. 9-10). Perguntas que não se aplicam são puladas, e responder que a informação é desconhecida dos autores da ficha é aceito (p. 4). `[V]`
- **Não prescritivo e não automático.** Os autores dizem que as perguntas não são prescritivas e que as fichas variam por domínio (p. 2). Dizem também que o processo de criar a ficha não se destina a ser automatizado, porque a automação contraria o objetivo de levar o criador a refletir (p. 3). `[V]`
- **Exemplo completo** no apêndice: a ficha do conjunto de polaridade de resenhas de Pang e Lee, feita por quem não criou o conjunto (pp. 15-18). `[V]`

## 3. Os números e o que cada um mede

O artigo quase não traz números. Os que existem contam o processo, a estrutura e a adoção; **nenhum mede qualidade de dado nem efeito da ficha**.

| Número | O que mede | Condição | Onde (página, tabela) |
|---|---|---|---|
| cerca de 2 anos | Duração do refinamento das perguntas e do fluxo, com várias rodadas de comentário | desenvolvimento da proposta | p. 3 `[V]` |
| 2 conjuntos | Conjuntos de dados para os quais os autores escreveram fichas de teste (*Labeled Faces in the Wild* e polaridade de resenhas de Pang e Lee) | fase de teste das perguntas | p. 3 `[V]` |
| 2 empresas | Equipes de produto de duas empresas de tecnologia dos EUA que receberam as perguntas; em alguns casos os autores ajudaram a preencher e observaram onde as perguntas falhavam | fase de refinamento | p. 3 `[V]` |
| 23/3/2018 | Data do rascunho inicial posto no arXiv; dezenas de pesquisadores, profissionais e formuladores de política comentaram, segundo os autores | circulação do rascunho | p. 3 `[D]` (a contagem de comentaristas é dos autores) |
| 7 seções | Fases do ciclo de vida cobertas: motivação, composição, coleta, pré-processamento/limpeza/rotulagem, usos, distribuição, manutenção | estrutura final | p. 4 `[V]` |
| 57 itens = 50 perguntas + 7 "Algum outro comentário?" | **Contagem nossa** dos marcadores: motivação 4, composição 16, coleta 12, pré-processamento 4, usos 6, distribuição 7, manutenção 8 | texto das pp. 4-10 | pp. 4-10 `[V]` (contagem conferida com `pdftotext`) |
| 9 de 50 | Perguntas que valem **só para dado que se relaciona a pessoas** (composição 3, coleta 5, manutenção 1); as demais valem para qualquer conjunto | contagem nossa | pp. 6-8, 10 `[V]` |
| 6 respostas "desconhecido" | Quantas vezes a ficha de exemplo responde "Unknown to the authors of the datasheet" (5 na p. 16 e 1 na p. 18): é o que acontece quando quem preenche não é quem criou o conjunto | ficha do conjunto de polaridade de resenhas | pp. 16 e 18 `[V]` (contagem nossa) |
| 3 empresas | Microsoft, Google e IBM "começaram a pilotar" fichas dentro de equipes de produto; o artigo não diz quantas equipes nem quantas fichas | adoção relatada | p. 10 `[D]` |
| sem número | Custo de preencher e manter a ficha: o artigo diz apenas que criar a ficha sempre leva tempo e que fluxos e incentivos terão de mudar | desafios de implantação | p. 11 `[V]` (ausência de medida) |

## 4. O que é comparado

- **Nada é comparado de forma experimental.** Não há condições, grupos de controle nem medida de efeito. `[V]` (ausência no texto)
- **Entre versões do próprio artigo** (pp. 3-4): foram adicionadas e removidas perguntas; a seção "Usos" foi acrescentada; a seção de considerações legais e éticas foi **removida e diluída** nas fases a que pertencem, porque equipes de produto respondiam mais quando a pergunta vinha na fase certa; as perguntas foram reescritas para evitar respostas sim/não; as que pediam conformidade com regulamentos foram trocadas por perguntas factuais, depois da revisão dos advogados. `[V]`
- **Contra outros instrumentos de documentação**, só por citação: a proposta de Bender e Friedman para dados de linguagem (p. 3, "pode ser integrada" à ficha), os *model cards*, os *data cards* do Open Images, as *factsheets* da IBM, o *Dataset Nutrition Label* e o trabalho em andamento da Partnership on AI (pp. 10-11). O artigo não os compara em desempenho. `[V]`

## 5. Limites declarados pelos autores

- As perguntas não são prescritivas; as fichas vão variar por domínio e por infraestrutura organizacional; algumas perguntas servem a pesquisadores que publicam e valem menos a equipes que criam conjuntos internos (pp. 2-3). `[V]`
- Nem todas as perguntas se aplicam a todos os conjuntos, e mesmo os criadores podem não conseguir responder a todas; recomenda-se responder o que der em vez de desistir da ficha (p. 4). `[V]`
- Principal desafio de adoção: o criador precisa **adaptar** as perguntas ao fluxo existente. Para **conjuntos dinâmicos** as perguntas e o fluxo "podem trazer problemas"; se o conjunto muda só raramente, recomenda-se acompanhar cada versão nova de uma ficha atualizada (p. 11). `[V]`
- A ficha **não resolve** vieses sociais nem riscos: os criadores não preveem todo uso, e identificar vieses costuma exigir rótulos demográficos que podem faltar por proteção de dados (p. 11). `[V]`
- Para conjuntos sobre pessoas, pode ser preciso trabalhar com especialistas de outras áreas (antropologia, sociologia, estudos de ciência e tecnologia) (p. 11). `[V]`
- Criar a ficha impõe sobrecarga de tempo ao criador, e fluxos e incentivos organizacionais terão de mudar (p. 11). `[V]`
- Escopo do teste: dois conjuntos com boa documentação prévia e algumas equipes de produto (p. 3). Os autores não relatam quantas equipes nem se as fichas foram usadas por consumidores. `[V]` (ausência no texto)

## 6. O que o projeto usa

- **No artigo.** A [fundamentação do artigo v2](../publicacoes/latex/artigo-outlook-v2/sections/fundamentacao.tex) usa a obra para uma só ideia: fichas para documentar conjuntos de dados. A tabela de afirmações do mesmo artigo aponta a p. 4 e marca a frase como pendente de revisão humana. `[V]`
- **Nas buscas.** O termo *datasheets* está no bloco de proveniência, governança e supervisão da fórmula 1 ([texto das fórmulas](../publicacoes/latex/artigo-outlook-v2/sections/anexos-literatura.tex)). `[V]`
- **Na comparação entre períodos.** A proposta circulou em 2018 e a versão lida é de 2021, antes do período que o grupo chama de pós-LLM (de 2023 em diante). Serve de ponto de partida para a [subpergunta](../publicacoes/latex/artigo-outlook-v2/sections/perguntas.tex) sobre os controles de qualidade e de proveniência: o que se propunha pedir de quem criava um conjunto de dados. `[I]`
- **No papel das pessoas.** Os autores dizem que o processo de criar a ficha não se destina a ser automatizado, porque o objetivo é levar quem cria a refletir (p. 3). `[D]` É uma posição declarada contra a qual ler propostas posteriores em que um LLM redige a documentação. `[I]` Se há tais propostas no corpus recuperado, não se sabe: a triagem não começou. `[H]`
- **No processo desta pesquisa.** As perguntas de composição e de coleta poderiam documentar o corpus das buscas. Isso não foi feito, e quem decide é o autor. `[H]`

## 7. O que não podemos afirmar

- Que a ficha melhora a transparência ou a reprodutibilidade, ou reduz viés. O texto diz que ela tem potencial para isso (p. 2), não mede efeito nenhum e declara que não é solução completa para vieses e riscos (p. 11). `[V]`
- Que é um padrão adotado ou exigido. A adoção é relatada pelos próprios autores, sem número de equipes nem de fichas (p. 10). `[D]`
- Que o artigo trata de LLMs ou de agentes de inteligência artificial (IA). O texto extraído não menciona modelo de linguagem, e o alvo declarado são conjuntos de dados de aprendizado de máquina (p. 1). `[V]`
- Que oferece um esquema ou um formato legível por máquina. São perguntas que pedem descrição em texto (pp. 4-10), e o texto extraído não traz *schema* nem *machine-readable*. `[V]`
- Que um LLM não consegue preencher uma ficha com qualidade. A recusa da automação é decisão de projeto dos autores, sem experimento que a teste. `[I]`
- Que cobre o ciclo de curadoria e descoberta. A ficha documenta um conjunto de dados; não diz como extrair, integrar, inferir ou corrigir. `[I]`
- Que as páginas desta ficha valem para o artigo publicado. O artigo v2 cita a *Communications of the ACM*, e o arquivo lido é a versão 8 do arXiv; a versão publicada não foi lida. `[NV]`

## 8. Cálculos e leituras nossas (`[I]`)

Contas sobre as contagens da seção 3 (sem os sete campos de "outros comentários") `[I]`:

- Das 50 perguntas, 41 valem para qualquer conjunto e 9 (18%) só para dado sobre pessoas.
- Composição (15 perguntas) e coleta (11) somam 26 das 50 (52%).
- Na ficha de exemplo, 6 das 50 perguntas (12%) ficam como "desconhecido", mesmo num conjunto escolhido pela boa documentação (p. 3).

Leitura nossa das seções da ficha contra as oito etapas, de 0 a 7, em que o grupo divide o ciclo ([metodologia](../publicacoes/latex/artigo-outlook-v2/sections/metodologia.tex)) `[I]`:

| Seção em Gebru et al. | Etapa mais próxima do ciclo do grupo |
|---|---|
| Motivação | 0, requisitos e governança |
| Coleta | 1, ingestão incremental |
| Pré-processamento, limpeza e rotulagem | 2, extração e enriquecimento; 3, deduplicação e qualidade |
| Composição | 3, deduplicação e qualidade; 6, validação e proveniência |
| Usos e distribuição | 7, consumo e retorno dos usuários |
| Manutenção | 7, retorno dos usuários; 1, atualização do que entra |
| Sem par claro | 4, harmonização semântica; 5, organização do conhecimento |

- A ficha é respondida em momentos fixos do processo, e os autores avisam que o fluxo pode trazer problema para conjuntos que mudam (p. 11). O problema do grupo fala em mecanismos contínuos de curadoria; a distância entre os dois é algo a verificar em trabalhos posteriores. `[I]`

## 9. Referências cruzadas

- [Wilkinson et al. (2016), princípios FAIR](Wilkinson-2016-fair.md): pedem licença e proveniência como propriedades dos dados e metadados; Gebru et al. perguntam a quem cria o conjunto pela licença e pelo modo de obtenção do dado. `[I]`
- [Raji et al. (2020), auditoria algorítmica interna](Raji-2020-internal-audit.md): a figura do quadro de auditoria põe *datasheets* entre os documentos recolhidos, segundo a ficha daquele estudo. `[D]`
- [Rauber et al. (2016), recortes reproduzíveis de dados que mudam](Rauber-2016-citacao-dados-dinamicos.md): tratam do caso que Gebru et al. deixam aberto, o de bases que mudam. `[I]`
- [Hogan et al. (2021), grafos de conhecimento](Hogan-2021-knowledge-graphs.md): descrevem dimensões de qualidade e modelo de proveniência para dados em grafo, que complementam a documentação por perguntas. `[I]`

## 10. Para o autor reler

1. Ler a versão da *Communications of the ACM*, que é a citada no artigo, e decidir se a página citada vem dela ou do arXiv, dito por extenso ("arXiv v8, p. N"). `[NV]`
2. Acrescentar volume, número e páginas do veículo ao `refs.bib`: o [índice dos PDFs](../referencias-pdf/INDEX.md) registra 64(12):86-92, a conferir no registro do DOI. `[NV]`
3. Avaliar se a frase da fundamentação deve dizer que o alvo são conjuntos de dados de aprendizado de máquina (p. 1). `[I]`
4. Avaliar se a posição contra automatizar o preenchimento (p. 3) merece entrar no artigo, ao tratar do papel das pessoas. `[I]`
5. As contagens de perguntas das seções 3 e 8 são do assistente; confira antes de citar um número. `[I]`

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: guia ou norma. Abordagem: não se aplica.
- Não trata de: arquiteturas.

O texto propõe datasheets for datasets: um conjunto de perguntas e um fluxo de trabalho para documentar motivação, composição, coleta, pré-processamento, usos, distribuição e manutenção de conjuntos de dados de aprendizado de máquina. O material são o desenvolvimento dessas perguntas com testes e revisões de equipes e um datasheet de exemplo para um conjunto de resenhas de filmes.

### Conclusões do estudo

- Os autores concluem que os benefícios para a comunidade de aprendizado de máquina superam os custos. (p. 11: «Ultimately, we believe that the benefits to the machine learning community outweigh the costs»)
- Recomendam que, se o conjunto muda pouco, as versões atualizadas venham com datasheets atualizados. (p. 11: «If a dataset changes only infrequently, we recommend accompanying updated versions with updated datasheets»)
- Recomendam não automatizar a criação do datasheet. (p. 3: «We emphasize that the process of creating a datasheet is not intended to be automated»)

### Subpergunta 1: tarefas e automação

- A documentação automática é conveniente, mas contraria o objetivo de levar o criador a refletir sobre o conjunto. (p. 3: «Although automated documentation processes are convenient, they run counter to our objective of encouraging dataset creators to»)
- As perguntas seguem as etapas do ciclo de vida do conjunto, incluindo pré-processamento, limpeza e rotulagem. (p. 4: «The questions are grouped into sections that roughly match the key stages of the dataset lifecycle: motivation, composition, collection process, preprocessing/cleaning/labeling, uses, distribution, and maintenance»)
- Nem todas as perguntas se aplicam a todo conjunto; as que não se aplicam devem ser puladas. (p. 4: «We note that not all questions will be applicable to all datasets; those that do not apply should be skipped»)

### Subpergunta 3: papel das pessoas

- Os criadores leem as perguntas antes da coleta e respondem depois que ela termina. (p. 5: «Dataset creators should read through these questions prior to any data collection and then provide answers once data collection is complete»)
- Em alguns casos, quem escreve o datasheet não é quem criou o conjunto de dados. (p. 2: «We note that in some cases, the people creating a datasheet for a dataset may not be the dataset creators»)
- O objetivo principal para quem cria é a reflexão cuidadosa sobre o processo de criar, distribuir e manter o conjunto. (p. 2: «For dataset creators, the primary objective is to encourage careful reflection on the process of creating, distributing, and maintaining a dataset»)

### Subpergunta 4: qualidade e proveniência

- Segundo o texto, outro trabalho, do World Economic Forum, sugere que todas as entidades documentem a proveniência, a criação e o uso de conjuntos de dados de aprendizado de máquina. (p. 1: «the World Economic Forum suggests that all entities should document the provenance, creation, and use of machine learning datasets»)
- Os autores dizem que datasheets têm potencial para aumentar a transparência e a responsabilização e para mitigar vieses sociais. (p. 2: «Datasheets for datasets have the potential to increase transparency and accountability within the machine learning community, mitigate unwanted societal biases in machine learning models»)
- No exemplo de datasheet do apêndice, as postagens foram coletadas de fontes públicas sem que os autores fossem informados explicitamente. (p. 16: «The data was crawled from public web sources, and the authors of the posts presumably knew that their posts would be public, but the authors were not explicitly informed that»)

### Subpergunta 5: avaliação

- Os autores testaram as perguntas com datasheets de exemplo para dois conjuntos de dados muito usados. (p. 3: «We then “tested” these questions by creating example datasheets for two widely used datasets»)
- Em alguns casos, os autores ajudaram equipes a criar datasheets e observaram onde as perguntas não atingiam o objetivo. (p. 3: «We therefore refined the questions and distributed them to product teams in two major US-based technology companies, in some cases helping teams to create datasheets for their datasets and observing where the questions …»)
- Segundo o texto, outros trabalhos acadêmicos adotaram a proposta e publicaram conjuntos com datasheets. (p. 10: «Academic researchers have adopted our proposal and released datasets with accompanying datasheets»)

### Subpergunta 6: lacunas

- Os datasheets não resolvem por completo os vieses sociais indesejados nem os riscos e danos. (p. 11: «Datasheets for datasets do not provide a complete solution to mitigating unwanted societal biases or potential risks or harms»)
- As perguntas e o fluxo podem trazer problemas para conjuntos que mudam com frequência. (p. 11: «We also note that the questions and workflow may pose problems for dynamic datasets»)
- Identificar vieses sociais costuma exigir rótulos demográficos sobre os indivíduos. (p. 11: «Dataset creators cannot anticipate every possible use of a dataset, and identifying unwanted societal biases often requires additional labels indicating demographic information about individuals»)

### Limites

- Criar datasheets gera carga de trabalho para quem cria o conjunto. (p. 11: «Finally, creating datasheets for datasets will necessarily impose overhead on dataset creators»)
- As perguntas e o fluxo podem causar problemas em conjuntos dinâmicos. (p. 11: «We also note that the questions and workflow may pose problems for dynamic datasets»)
- Identificar vieses sociais costuma exigir rótulos demográficos sobre os indivíduos. (p. 11: «Dataset creators cannot anticipate every possible use of a dataset, and identifying unwanted societal biases often requires additional labels indicating demographic information about individuals»)
- O principal desafio é adaptar as perguntas à infraestrutura de cada organização. (p. 11: «Chief among them is the need for dataset creators to modify the questions and workflow provided in the previous section based on their existing organizational infrastructure and workflows»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
