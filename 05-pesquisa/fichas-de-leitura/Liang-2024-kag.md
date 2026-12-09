---
titulo: "Ficha de leitura: Liang et al. (2024), KAG: geração aumentada por conhecimento em domínios profissionais"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-08
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Liang et al. (2024), KAG: geração aumentada por conhecimento em domínios profissionais"
description: "O KAG (Knowledge Augmented Generation, Ant Group com a Universidade de Zhejiang) constrói, a partir de documentos, um grafo de conhecimento com tipos e conceitos, liga cada nó aos trechos de origem…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2409.13731"
  - resource: "https://doi.org/10.1145/3701716.3715240"
  - resource: ../referencias-md/Liang-2024-kag.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Liang et al. (2024), KAG: geração aumentada por conhecimento em domínios profissionais

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2409.13731](https://arxiv.org/pdf/2409.13731) · **DOI:** [https://doi.org/10.1145/3701716.3715240](https://doi.org/10.1145/3701716.3715240) · **Página do artigo:** [https://arxiv.org/abs/2409.13731](https://arxiv.org/abs/2409.13731)
>
> **Texto extraído:** [`referencias-md/Liang-2024-kag.md`](../referencias-md/Liang-2024-kag.md) (marker-fast; 33 páginas, 14 tabelas, 10 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Liang-2024-kag.pdf`, SHA-256 `b18ac8a05ba4…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.CL · inferidas da leitura: KAG; knowledge graph; vector retrieval; Logical Form Solver; HotpotQA; multihop question answering; Semantic Chunking; Mutual Indexing
<!-- estudo:fim -->

O KAG (*Knowledge Augmented Generation*, Ant Group com a Universidade de Zhejiang) constrói, a partir de documentos, um grafo de conhecimento com tipos e conceitos, liga cada nó aos trechos de origem (indexação mútua) e responde decompondo a pergunta em **formas lógicas** (funções `Retrieval`, `Sort`, `Math`, `Deduce`, `Output`) executadas sobre o grafo e os trechos. Está na proposta como uma das possibilidades de geração aumentada (ao lado do RAG e do CAG), não nomeada no título: o vizinho de "grafo e ontologia guiando o raciocínio com formas lógicas", tratado como alternativa e possível extensão, **sem condição própria e sem resultado** (proposta, título e seção 2). Os dados que ele recupera são **texto** (Wikipédia e documentos de serviços), não tabelas.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *KAG: Boosting LLMs in Professional Domains via Knowledge Augmented Generation*. 19 autores; Lei Liang, Mengshu Sun e Zhengke Gui com contribuição igual; Ant Group (equipe de grafos de conhecimento) e Universidade de Zhejiang (Wen Zhang e Huajun Chen); autor correspondente Jun Zhou. Preprint arXiv 2409.13731 (cs.CL; v1 de 10/09/2024; o PDF é a **v3, de 26/09/2024**, 33 páginas). A página do arXiv **não declara veículo**. O Crossref e o OpenAlex registram um artigo de **mesmo título** nos *Companion Proceedings of the ACM Web Conference 2025* (WWW '25 Companion), 08/05/2025, pp. 334-343, 12 autores, DOI 10.1145/3701716.3715240 | `[V]` PDF p. 1; API do arXiv; Crossref; OpenAlex |
| Link (DOI, arXiv ou página oficial) | [arXiv 2409.13731](https://arxiv.org/abs/2409.13731); [DOI da versão do WWW '25 Companion](https://doi.org/10.1145/3701716.3715240). Código citado na p. 1: [github.com/OpenSPG/KAG](https://github.com/OpenSPG/KAG) (responde HTTP 200; **não** abri nem executei o código) | `[V]` identificadores; `[NV]` conteúdo do código |
| PDF local | `../referencias-pdf/Liang-2024-kag.pdf` (33 páginas; sha256 no [INDEX](../referencias-pdf/INDEX.md)). Texto lido integralmente com `pdftotext`; a página do PDF coincide com a impressa. As figuras (arquitetura, regra DSL de pressão arterial) não foram lidas como imagem, só as legendas | `[V]` |
| Estado da evidência | **Preprint v3**, resultados dos próprios autores, em parte de uma empresa que opera o sistema avaliado. A versão do WWW '25 Companion (10 páginas, 41 referências no Crossref) **não foi lida**: que traga os mesmos números do PDF v3 é `[NV]` | `[V]` / `[NV]` |
| Trabalho posterior do mesmo grupo (só referência cruzada, **não lido**) | *KAG-Thinker: Interactive Thinking and Deep Reasoning in LLMs via Knowledge-Augmented Generation*, [arXiv 2506.17728](https://arxiv.org/abs/2506.17728) (v3 de 30/06/2025). A lista de autores do arXiv inclui nomes do KAG (Lei Liang, Mengshu Sun, Jun Xu, Jun Zhou, Zhengke Gui, entre outros) | `[V]` API do arXiv e OpenAlex; `[NV]` conteúdo |

## 2. O que foi avaliado

O artigo tem quatro frentes de avaliação, de pesos muito diferentes: (a) resposta a perguntas de vários saltos em três conjuntos públicos, que é a evidência principal; (b) ablações do alinhamento semântico e do solver, nos mesmos conjuntos; (c) tarefas à parte para o modelo próprio (KAG-Model); (d) dois casos internos da Ant Group (e-governo e e-saúde).

### 2.1 Os cinco componentes

| # | Componente (nome do artigo) | O que faz | Onde | Como é medido |
|---|---|---|---|---|
| 1 | Representação amigável a LLM (LLMFriSPG) | Define tipos de entidade e de evento, **conceitos** em árvores, a relação instância-conceito e **regras executáveis**. Separa três camadas: conhecimento com restrição de esquema (KG_cs, feito por especialistas), informação extraída de forma aberta (KG_fr) e trechos brutos (RC). Propriedades pré-definidas por especialistas, ad hoc e embutidas (`supporting_chunks`, `description`, `summary`, `belongTo`) | p. 3-5 (Figuras 2 e 3) | Sem experimento próprio; é o pressuposto das ablações |
| 2 | Indexação mútua entre grafo e trechos | Cada instância guarda os trechos que a contêm e cada trecho é um nó; segmentação semântica; extração com descrição e resumo por instância; injeção de termos e conceitos de domínio; extração com restrição de esquema para documentos padronizados | p. 6-8 | O índice sem alinhamento (`M_Indexing`) é a base das ablações; **não há condição sem a indexação mútua** |
| 3 | Solver guiado por formas lógicas | Quebra a pergunta em passos escritos como funções (Tabela 1, p. 9), com variáveis que passam o resultado de um passo ao seguinte; tenta a recuperação no grafo e, se não houver resultado acima do limiar, a recuperação híbrida (grafo mais trechos); reflete em até *n* rodadas com memória global (Algoritmos 1 e 2) | p. 8-11 | Ablação: recuperador de trechos (`CR`), solver só com grafo (`LFS`) e solver com recuperação híbrida (`LFS_H`), com 1 ou 3 rodadas (Tabelas 10 e 11, Figura 8) |
| 4 | Alinhamento semântico | Seis relações (sinônimo, é-um, parte-de, contém, pertence-a, causa; Tabela 2, p. 12) usadas **offline** (desambiguar e fundir instâncias, ligar instância a conceito, completar hiperônimos) e **online** (casar tipos e menções da forma lógica com o índice) | p. 11-13 | `K_Alignment` contra `M_Indexing` (Tabelas 10 e 11, Figura 9) |
| 5 | Modelo próprio (KAG-Model) | Ajuste fino de modelos base para entendimento (mais de 20.000 instruções sintéticas), inferência semântica (8.000 conceitos), geração (K-LoRA e alinhamento com retorno do grafo) e geração com recuperação em uma passada (OneGen) | p. 13-17 | Tabelas 3 a 7, em tarefas **à parte**. **Não entra nos resultados de QA**, que usam o DeepSeek-V2 por API (Tabelas 8 e 10) |

### 2.2 O KAG usa esquema e conceitos semânticos?

Sim, e é a diferença para o grafo aberto do HippoRAG e do GraphRAG. Mas há uma distância entre o que o método admite e o que os experimentos medem.

| Elemento | O que o artigo diz | Onde |
|---|---|---|
| Esquema formal | `M = {T, ρ, C, L}`: tipos `T` (entidade e evento, com propriedades), conceitos `C` (árvores com um tipo-raiz), relação instância-conceito `ρ` e regras executáveis `L` sobre relações e conceitos lógicos | p. 3 `[V]` |
| Esquema obrigatório ou não | O KG_cs exige esquema pré-definido e dá alta precisão, mas depende de anotação manual; o KG_fr usa os mesmos tipos e o mesmo sistema de conceitos e complementa com informação aberta. Cada aplicação escolhe o equilíbrio entre a cobertura de um e do outro | p. 5 `[V]` |
| Extração com esquema | Para documentos padronizados (bulas, atos governamentais) cada tipo de documento vira um tipo de entidade e cada parágrafo, uma propriedade; a pergunta sobre os materiais exigidos pega o trecho da propriedade correspondente, o que evita as alucinações da reescrita pelo LLM | p. 7 `[V]` |
| Conceitos e termos de domínio | Termos e conceitos com descrição são guardados no grafo e injetados na extração; o grafo de conceitos é o núcleo do alinhamento | p. 7-8, 11-13 `[V]` |
| Nos conjuntos públicos | O texto descreve a construção do KG_fr por extração aberta mais alinhamento; **não diz** se algum esquema de especialista (KG_cs) foi usado na Wikipédia, nem de onde veio o grafo de conceitos | p. 6, 18-19 `[V]` (ausência); `[I]` quanto à leitura |
| Nos casos internos | E-saúde: esquema fortemente restrito, mais de 1,8 milhão de entidades, mais de 400 mil conjuntos de termos, mais de 5 milhões de relações e **mais de 700 regras DSL** de especialistas para interpretar indicadores. E-governo: tipo `GovernmentAffair` com propriedades como divisão administrativa, procedimento, materiais necessários, local e público-alvo | p. 22-23 `[V]` |
| O que é medido | O **alinhamento por conceitos** é medido (`K_Alignment`). O **esquema restrito** (KG_cs) e as **regras `L`** não têm ablação em nenhum lugar do artigo | p. 19-21 `[V]`; `[I]` |

### 2.3 Conjuntos, linhas de base, métricas, modelos e execuções

| Item | Conteúdo | Evidência |
|---|---|---|
| Tarefa e dados | Resposta a perguntas de vários saltos: HotpotQA, 2WikiMultiHopQA e MuSiQue. Seguindo o IRCoT e o HippoRAG, **1.000 perguntas de cada conjunto de validação**, com o corpus de recuperação ligado às perguntas escolhidas. O tamanho do corpus não é dito (a [ficha do HippoRAG](Gutierrez-2024-hipporag.md) registra 11.656, 6.119 e 9.221 passagens para o mesmo protocolo) | `[V]` p. 17; `[NV]` tamanho do corpus no KAG |
| Quem escreveu perguntas e gabarito | Os autores dos conjuntos originais (Wikipédia, inglês); o KAG não gera as próprias perguntas | `[I]` |
| Linhas de base (resposta) | NativeRAG (ColBERTv2 mais geração com os documentos recuperados), HippoRAG, IRCoT com NativeRAG e IRCoT com HippoRAG. As linhas com ChatGPT-3.5 têm os mesmos valores já publicados no artigo do HippoRAG (F1 59,2, 62,7 e 33,3 do IRCoT+HippoRAG, conferidos na ficha dele), o que indica que foram **copiadas**; as linhas com DeepSeek-V2 foram rodadas pelos autores | `[V]` p. 17-18 (Tabela 8); `[I]` quanto à cópia |
| Linhas de base (recuperação) | BM25, Contriever, GTR, RAPTOR, Proposition, NativeRAG, HippoRAG e IRCoT com cada um | `[V]` p. 18 (Tabela 9) |
| Modelo | **DeepSeek-V2 por API** no KAG e no IRCoT+HippoRAG da comparação principal, por causa do custo do ChatGPT-3.5; as demais linhas usam ChatGPT-3.5 | `[V]` p. 17 |
| Métricas | *Exact match* (EM) e F1 para a resposta; *Recall@2* e *Recall@5* (taxa de acerto nos 2 e 5 primeiros) para a recuperação. Definições formais não são dadas | `[V]` p. 17 |
| Execuções | **Não informadas**: nenhuma menção a sementes, repetições, desvio, intervalo de confiança ou temperatura | `[V]` (busca no texto integral, sem ocorrência) |
| Variantes do KAG | `LFS_ref3` (solver com recuperação em grafo, com apoio de trechos quando falta resultado) e `LFS_H_ref3` (recuperação híbrida em todos os passos), até 3 rodadas de reflexão | `[V]` p. 18-19 |
| Caso e-governo | 11.000 documentos de serviços do Alipay; comparação entre NaiveRAG e KAG em **492 amostras**, com precisão e revocação | `[V]` p. 22 (Tabela 12) |
| Caso e-saúde | Grafo construído por equipe de especialistas médicos; conjunto de avaliação amostrado de consultas online, de **tamanho não informado**; acurácia ponta a ponta por tipo de intenção | `[V]` p. 22-23 |

## 3. Os números e o que cada um mede

### 3.1 Os percentuais do resumo e do texto

O resumo fala em melhoria relativa de 19,6% no HotpotQA e de 33,5% no 2Wiki, em F1, e **não** diz contra qual linha de base. O recálculo com a Tabela 8 mostra que é o ganho relativo de F1 da melhor variante do KAG (`LFS_H_ref3`, 76,2 nos dois conjuntos) contra o **IRCoT+HippoRAG com DeepSeek-V2** (63,7 e 57,1) `[I]`. O texto da p. 18 usa o sinal "%" para o que são **diferenças em pontos**.

| Número | O que mede | Condição | Onde |
|---|---|---|---|
| +19,6% (HotpotQA) e +33,5% (2Wiki) de F1 | Ganho **relativo** de F1: 76,2 contra 63,7 e 76,2 contra 57,1. No MuSiQue, que o resumo não cita, o ganho relativo é de +33,4% (48,7 contra 36,5) | `LFS_H_ref3` contra IRCoT+HippoRAG, ambos com DeepSeek-V2; 1.000 perguntas de validação por conjunto; uma execução (não informada) | p. 1 (resumo); p. 18 (Tabela 8) `[V]` valores; `[I]` identificação da linha e do cálculo |
| F1 +12,5%, +19,1% e +12,2%; EM +11,5%, +19,8% e +10,5% (HotpotQA, 2Wiki, MuSiQue), como impresso | Diferenças em **pontos** entre as mesmas duas linhas (por exemplo 76,2 menos 63,7 é 12,5 pontos) | Idem | p. 18 (texto) `[V]`; `[I]` quanto a serem pontos |
| F1 aumentando 19,6%, 12,2% e 12,5%, respectivamente (introdução) | A introdução lista os conjuntos como 2Wiki, MuSiQue e HotpotQA, o que **não bate** com o resumo nem com a p. 18: 19,6 é o ganho relativo do HotpotQA, 12,5 são pontos do HotpotQA, 12,2 são pontos do MuSiQue, e o valor do 2Wiki não aparece. A introdução fala em "comparado ao HippoRAG", mas a linha de base é o IRCoT+HippoRAG | Idem | p. 3 `[V]` texto; `[I]` conferência |
| Recuperação (Tabela 9): R@5 do KAG 88,8 (HotpotQA), 91,9 (2Wiki), 65,7 (MuSiQue) | Fração de perguntas com o trecho de apoio entre os 5 primeiros. Contra IRCoT+HippoRAG (83,0, 93,9, 57,6): +5,8, **−2,0** e +8,1 pontos. R@2: 72,8, 65,4, 48,5 contra 67,0, 75,8, 45,3 (+5,8, **−10,4**, +3,2) | KAG com recuperação em vários passos | p. 18 (Tabela 9) `[V]`; diferenças `[I]` |
| Ganho do alinhamento semântico | Com `CR_ref3` (mesmo recuperador de trechos), de `M_Indexing` para `K_Alignment`: F1 +4,1, +16,5 e +4,5 pontos; R@5 +9,2, +28,4 e +9,5 pontos (o texto diz "9,2%, 28,4% e 9,5%", média de 15,7) | DeepSeek-V2; três conjuntos | p. 19-21 (Tabelas 10 e 11) `[V]`; pontos `[I]` |
| Ganho do solver | Do recuperador de trechos (`CR_ref3`) para o solver híbrido (`LFS_H_ref3`), **ambos com `K_Alignment`**: F1 +6,7, +3,7 e +7,6 pontos; R@5 +5,8, +3,8 e +3,3 pontos. O texto (p. 21) fala em mesmo índice de grafo e dá +15, +32,2 e +12,7, mas esses números comparam com o `CR` do índice **sem** alinhamento (73,8, 59,7, 52,8): misturam solver e alinhamento | DeepSeek-V2 | p. 20-21 (Tabela 11) `[V]`; correção `[I]` |
| Reflexão | `LFS_ref1` contra `LFS_ref3`: F1 menor em 0,6, 1,7 (conta nossa `[I]` sobre a Tabela 10, p. 19: 74,4 contra 76,1 no 2Wiki; o texto diz 1,6) e 4,8 pontos. Com `ref3`, 97,2%, 94,8% e 87,9% das perguntas fecham na 1ª iteração | Mesmos dados | p. 19, 21 `[V]` |
| Solver só com grafo (`LFS`) | Responde de um subgrafo em **33%, 34% e 18%** das perguntas; contra o híbrido perde 2,2, 0,1 e 0,5 ponto de F1 e ganha 12, 22 e 18% de tempo (a legenda da Figura 8, p. 20, diz 13%, 22%, 18% e perdas de 2,6%, 0,1% e 1,0%) | Mesmos dados | p. 20-21 `[V]`; divergência texto e legenda `[V]` |
| Tempo | O recuperador de trechos (`CR_ref3`) é o mais rápido e o `LFS_H_ref3` o mais lento: `CR` é 149%, 101% e 134% mais rápido | 1.000 perguntas por conjunto, 20 tarefas em paralelo, até 3 rodadas | p. 20 (Figura 8) `[V]` |
| E-governo: precisão 66,5 para 91,6; revocação 52,6 para 71,8 | NaiveRAG contra KAG em 492 amostras: +25,1 e +19,2 pontos (+37,7% e +36,5% relativos). As definições de precisão e revocação, o avaliador e o modelo não são dados. A legenda chama de "ablação" o que é a comparação de dois sistemas | Documentos de serviços do Alipay | p. 22 (Tabela 12) `[V]`; cálculos `[I]` |
| E-saúde: revocação 60,67%, precisão 81,32%; acurácia 77,2% (seguro médico em Pequim, Xangai e Hangzhou), mais de 94% (ciência popular) e mais de 93% (interpretação de indicadores) | Medidas do sistema num conjunto amostrado de consultas online. **Sem linha de base de RAG, sem tamanho de amostra e sem avaliador** | Alipay Health Manager | p. 23 `[V]` |
| KAG-Model | Média das seis provas de entendimento (Tabela 3): Qwen2 de 56,86 para 61,21; Llama2 de 48,47 para 53,59; Baichuan2 de 54,57 para 54,84; Llama3 de 49,74 para 54,38; Mistral de 42,24 para 44,48; Phi3 de 43,32 para 45,37 (GPT-4: 59,89). Há quedas isoladas (Mistral no C3, de 67,29 para 47,29; Phi3 no WSC, de 42,31 para 25,94). Inferência (Tabela 4, Llama3 contra KAG-Llama3): CMNLI 35,14 para 49,52; OCNLI 32,1 para 44,31; SIQA 44,27 para 65,81. Hiperônimos (Tabela 5, MRR): inglês 38,26 contra 23,47 (Llama3-8B) e 30,04 (ChatGPT-3.5); médico 55,14 contra 24,26 e 26,12. Geração (Tabela 6): ganhos de 0,7 a 1,4 ponto de ROUGE-L sobre o Llama2 nos dois conjuntos (diferença entre as linhas Llama2 e KAG-Llama2 da Tabela 6, p. 16: conta nossa `[I]`) | Tarefas à parte, outros modelos base, 1.000 itens de cada conjunto no caso da Tabela 6 | p. 15-16 `[V]` |
| OneGen (Tabela 7) | Geração e recuperação em uma passada contra Contriever no RAG de vários saltos: por exemplo F1 de 67,93 contra 65,64 (HotpotQA, Llama2-7B) | Fora do pipeline do KAG | p. 17 `[V]` |

### 3.2 Valores da Tabela 8 (resposta, EM e F1)

| Linha | Modelo | HotpotQA EM / F1 | 2Wiki EM / F1 | MuSiQue EM / F1 |
|---|---|---|---|---|
| NativeRAG | ChatGPT-3.5 | 43,4 / 57,7 | 33,4 / 43,3 | 15,5 / 26,4 |
| IRCoT+HippoRAG | ChatGPT-3.5 | 45,7 / 59,2 | 47,7 / 62,7 | 21,9 / 33,3 |
| IRCoT+HippoRAG | DeepSeek-V2 | 51,0 / 63,7 | 48,0 / 57,1 | 26,2 / 36,5 |
| KAG `LFS_ref3` | DeepSeek-V2 | 59,8 / 74,0 | 66,3 / 76,1 | 35,4 / 48,2 |
| KAG `LFS_H_ref3` | DeepSeek-V2 | 62,5 / 76,2 | 67,8 / 76,2 | 36,7 / 48,7 |

`[V]` p. 18. A linha de base de comparação trocou de modelo: no 2Wiki o IRCoT+HippoRAG cai de 62,7 para 57,1 de F1 ao passar do ChatGPT-3.5 para o DeepSeek-V2, o que aumenta o ganho do KAG nesse conjunto (seção 8).

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

A extração tinha ignorado a transparência das Figuras 2 a 6; os arquivos foram repostos com fundo branco, e as linhas, relidas. Todos os rótulos abaixo estão em inglês, como impressos. NLU, NLI e NLG são entendimento, inferência e geração de linguagem natural. Nenhuma das figuras traz resultado numérico.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Figura 1 (ff50e900)](../referencias-md/imagens/ff50e900097628dd.jpg)](../referencias-md/imagens/ff50e900097628dd.jpg) | 4 | Figura 1 (`ff50e900`) | visão geral do KAG: blocos à esquerda e à direita, ligados por "Knowledge Alignment", sobre uma faixa cinza | `[V]` título "LLM Friendly Representation". Esquerda, "Mutual Index Builder": Documents, seta, Indexing Pipeline, seta, Domain knowledge base. Centro: "Knowledge Alignment", com setas tracejadas de dois sentidos para os dois lados. Direita, "Logical form Solver": ciclo em torno de "Logical form" com Planning, Retrieval & Reasoning e Generation; rótulos laterais Symbolic Representation, LLM Reasoning, Knowledge Graph Reasoning e Alignment with KG Feedback. Faixa cinza inferior "KAG-Model" com NLU, NLI e NLG em sequência. Sem números | a legenda diz que o lado esquerdo é o KAG-Builder, o direito o KAG-Solver e a área cinza o KAG-Model; os nomes "Mutual Index Builder" e "Logical form Solver" impressos na imagem não aparecem na legenda (o texto extraído recupera só fragmentos desses rótulos) |
| [![Figura 2 (f7292ab5)](../referencias-md/imagens/f7292ab5d6ea2ea9.png)](../referencias-md/imagens/f7292ab5d6ea2ea9.png) | 4 | Figura 2 (`f7292ab5`) | esquema de representação LLMFriSPG (a legenda cita a linha pontilhada vermelha da fusão de informação em conhecimento) | `[V]` "Person" numa elipse dividida: em cima "Knowledge (static, pre-defined)", embaixo "Information (dynamic, ad-hoc)"; "r1" e "r2" ligam o conhecimento a dois nós; "summary" e "desciption" (grafia impressa) saem para caixas tracejadas; "belongTo" liga a "TaxoOfPerson", que tem a própria "desciption" e uma hierarquia "isA"; "supporting_chunks" liga a informação a "Chunk"; uma seta vermelha tracejada vai da informação ao conhecimento | a legenda completa e a descrição (conjunto `M`, camadas, propriedades) estão no texto extraído; o desenho do exemplo e das ligações só está na imagem |
| [![Figura 3 (27c38718)](../referencias-md/imagens/27c387180327e2c6.png)](../referencias-md/imagens/27c387180327e2c6.png) | 5 | Figura 3 (`27c38718`) | pirâmide de três camadas, com chaves à esquerda e uma barra de gradiente à direita | `[V]` topo, azul: "KGcs (Knowledge; Schema-Constraint)"; meio, verde: "KGfr (Information; Schema-Free or Semi-Schema)"; base, cinza: "RC (Rawtext chunks/summaries/descrptions)" (grafia impressa). Chaves à esquerda: "Rigorousness" e "Accuracy" em cima, "Completeness" embaixo. À direita: "Coverage Ratio of different layers in a KAG application", "R = 100%" e uma barra dividida em "R(KGcs)", "R(KGfr)" e "R(RC)"; mais peso à esquerda dá "higher professionalism", "higher accuracy" e "higher difficulty of construction", e mais peso à direita dá os três "lower". Sem números além do total | o texto define KGcs como camada de conhecimento, KGfr como camada de informação e RC como trechos brutos; as chaves, o título "Ratio" e os pares "higher" e "lower" só estão na imagem. `[I]` a figura associa o esquema restrito a mais rigor e acurácia e o texto aberto a mais completude |
| [![Figura 4 (a2d41f83)](../referencias-md/imagens/a2d41f8371f49384.png)](../referencias-md/imagens/a2d41f8371f49384.png) | 6 | Figura 4 (`a2d41f83`) | fluxo de construção do grafo, da esquerda para a direita, com um quadro acima | `[V]` "Input Documents (pdf, md, txt)" → "Semantic chunking" → "Information Extraction" → "Alignment within input-docs" → "Domain Knowledge Graph". Acima, ligado por seta dupla à quarta etapa, o quadro "Alignment with ConceptSemanticGraph", com "EntityClass", "bindTo", "isA", "synonym", "hasProperty", "description" e a frase de exemplo "School is an educational institution designed to provide learning sapces..." (grafia impressa). As etapas de extração e alinhamento levam a marca "KAG" | a legenda descreve as três etapas (extração de informação, alinhamento semântico, escrita no armazenamento); o texto extraído traz só parte dos rótulos |
| [![Figura 5 (c098bd20)](../referencias-md/imagens/c098bd20a8f4fadf.png)](../referencias-md/imagens/c098bd20a8f4fadf.png) | 7 | Figura 5 (`c098bd20`) | exemplo do pipeline do KAG-Builder sobre um trecho de texto, em quatro painéis | `[V]` painéis "Semantic Chunking", "OpenIE", "Standardization" e "Concept Completion and KG Construction". 1: "Corpus" dividido nos trechos "id:1#1#1", sobre o período após a Guerra Civil, e "id:1#1#2", sobre a retomada da câmara perdida em 2006, com "63 seats". 2: quatro blocos com "entityNname" (grafia impressa), "spgClass" e "semanticType", ligados por "bring back" e "in". 3: fichas com "standardName", "summary" e "description" de duas entidades, uma pessoa histórica e "Republican Party". 4: grafo com Location, The South, Civil War, Republicans, Chamber, Organization, Government Agency, Legislative Body, Political Faction, Political Event, 2010 election, United States House of Representatives e as relações "punish", "lost in", "gain control of", "belongTo", "isA", "standardName" e "supporting_chunks" | o texto extraído traz só um pedaço embaralhado do campo "mainText" e a legenda "An Example of KAG-Builder pipeline"; os três campos por instância e os nós do grafo só estão na imagem. `[I]` os três campos mostram que cada menção recebe nome, classe de esquema e tipo semântico | <!-- revisar: trecho escrito para a pesquisa sobre emendas -->
| [![Figura 6 (ce763986)](../referencias-md/imagens/ce763986a73ce524.png)](../referencias-md/imagens/ce763986a73ce524.png) | 9 | Figura 6 (`ce763986`) | execução de uma forma lógica sobre um grafo: subgrafo à esquerda, plano e ciclo de raciocínio à direita | `[V]` pergunta de exemplo: "In the United States after the Civil War, the political party that favored harsh punishment of the southern states gained control of which institution in 2010?". "Logic Form Planning": Step1 "What's the name of the political party that that favored harsh punishment of southern states after the Civil War?" com a forma lógica "Retrieval(s=s1:Organization, p=p1:punish, o=o1:Location[Confederate States of America])"; Step2 "Which institution did the political party take control of in 2010?" com "Retrieval(s=s1, p=p2: control, o=o2: Political Party )". Ciclo: question_i, "GraphRetrieval" ("s/o linker ---> SubGraph", "select spos on SubGraph") ou, em linha tracejada, "HybridRetrieval" ("subquery —> NER / EL", "SubGraph +PageRank + RAG"), answer_i, "history", e, abaixo, "Memory (Extractor & Judge)", "if not finish", "if finish", "Generate". Rótulo "Supplement Question". Círculos numerados 1 e 2 sobre as setas do subgrafo. Nós do grafo: Location, Confederate States of America, American Civil War, The South, Civil War (aresta "lost in"), Republicans, Republican Party, Organization, Government Agency, Chamber, Political Event, United States House of Representatives, 2010 election, United States elections, 2010. A caixa da esquerda, "chunks", traz o começo de três trechos do texto de exemplo; as etapas à direita são "Planning", "Reasoning & Retrieval" e "Generation" | a legenda dá a sequência (decompor em formas lógicas, recuperar e raciocinar, gerar ou propor nova pergunta); a pergunta, os dois passos e as formas lógicas escritas só estão na imagem. `[I]` o exemplo mostra a função `Retrieval` com tipos e nomes, não as outras funções da Tabela 1 |
| [![Figura 7 (c6d190fa)](../referencias-md/imagens/c6d190fa5b90b7c7.png)](../referencias-md/imagens/c6d190fa5b90b7c7.png) | 13 | Figura 7 (`c6d190fa`) | as três capacidades do KAG-Model em colunas, com o grafo de domínio no centro; linha de cima (consulta) e linha de baixo (indexação) | `[V]` cabeçalhos: "NLU (Information Extraction)", "NLI (Semantic Alignment)", "NLG (Knowledge Injection)". Linha de cima: "NL2Logic Form" (sub question1, 2 e 3), "Entity Linking & Concept Completion", "Generate with knowledge/logic constraint" (GenLLM). Linha de baixo: um ícone de documentos, "Information Extraction", "Entity Linking & Concept Completion", e o pseudocódigo "For e ∈ G { e.description = GenLLM(...) e.summary = GenLLM(...) }" com "Generate descriptions/summaries for each node and relation". Centro: "LLM Friendly Knowledge Representations" e "Domain Knowledge Graph", com TaxoOfPerson, Teacher, Professor, Director, Actor, Person (verde), TaxoOfInstitute, School, HighSchool, University, MiddleSchool, Institute (verde), relações isA, bindTo, synonym, hasProperty, description, trunkID e URI://para1, URI://para3, URI://para7 e URI://para9. Rótulos laterais: "Schema & Domain Concept & Term" e "Logic Rules & Domain Logic Concept". Sem números | o texto extraído diz que indexação e resposta têm passos parecidos e que classificar, detectar menções e relações são NLU, alinhamento e embedding são NLI, e resumos são NLG; as colunas, as duas linhas e o grafo de exemplo só estão na imagem |

## 4. O que é comparado

**O que muda entre as condições:** o sistema que monta o contexto e produz a resposta. Nas linhas de base, recuperação por similaridade (NativeRAG), por grafo aberto com PageRank (HippoRAG) e, em vários passos, por *chain-of-thought* intercalado (IRCoT). No KAG, índice com alinhamento por conceitos, decomposição em formas lógicas, recuperação híbrida e reflexão em até 3 rodadas `[V]` p. 17-19.

**O que não muda:** os conjuntos e as 1.000 perguntas de validação de cada um, as métricas (EM, F1, R@2, R@5) e, na comparação principal, o modelo gerador (DeepSeek-V2) `[V]` p. 17-18.

**O que não é controlado (e afeta a leitura):**

- A linha de base da comparação principal foi **trocada** de modelo e rodada pelos autores do KAG; as demais linhas são cópias do artigo do HippoRAG `[I]`. Quem ajustou cada sistema não é dito.
- O KAG é um pacote. As ablações separam o alinhamento por conceitos e o solver, mas **não** a indexação mútua, as regras `L`, o esquema restrito nem a injeção de termos de domínio `[V]` p. 18-21.
- O KAG faz **várias chamadas de LLM** por pergunta (planejamento, execução de cada passo, reflexão); os autores dizem que a geração de passos com funções lógicas consome cerca do dobro de *tokens* (p. 25). Os baselines fazem uma ou poucas. A comparação é por exatidão, **não por custo** `[V]` p. 25; `[I]` quanto ao efeito.
- Não há repetição, desvio ou teste estatístico em nenhuma tabela `[V]`.
- Os conjuntos são de Wikipédia em inglês, onde o método de grafo de entidades é favorecido (a [ficha do HippoRAG](Gutierrez-2024-hipporag.md) registra o mesmo para o 2Wiki) `[I]`.
- Nos casos internos, os sistemas, os documentos, as amostras e o avaliador são da empresa e não são públicos `[V]` p. 22-23; `[I]` quanto à reprodutibilidade.

## 5. Limites declarados pelos autores

Seção 6, p. 25-26 `[V]`:

- A construção e a resolução exigem **muitas chamadas de LLM**; o planejamento com funções lógicas gera cerca do dobro de *tokens* do planejamento só com sub-perguntas; todos os módulos (reconhecimento de entidade, extração de relações, recall de relações, padronização) usam modelos grandes, o que aumenta o tempo. Substituir por modelos menores é trabalho futuro.
- A **decomposição e o planejamento** de perguntas complexas dependem da capacidade do LLM e não foram otimizados; o exemplo da p. 25 mostra um plano que pede a idade (no momento da morte) para comparar quem é mais velho, e a resposta final se contradiz (diz que Carlmar é mais velha e, em seguida, que Curtiz nasceu antes).
- A extração aberta baixa o custo, mas **aumenta a dificuldade do alinhamento**; extrações incompletas ou erradas prejudicam respostas, por exemplo na contagem de membros de uma equipe, que exige extração completa. A extração com esquema é rigorosa, mas cara em trabalho de especialista; os dois devem ser combinados (p. 25-26).
- Na análise dos casos em que o solver só com grafo perde para o híbrido, os autores atribuem os erros a triplas erradas ou incompletas da construção (p. 21).
- Trabalho futuro: reduzir o custo da construção, melhorar a interpretabilidade, injeção de conhecimento de domínio, supressão de alucinações com restrições lógicas, usar o KAG como modelo de recompensa para melhorar o planejamento (p. 26).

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

- Tipo: método ou sistema. Abordagem: com LLM.

O estudo apresenta o KAG, um framework que combina grafos de conhecimento e busca vetorial para respostas geradas por LLMs em domínios profissionais. Avalia o framework em três conjuntos de perguntas multi-salto (HotpotQA, 2WikiMultiHopQA e MuSiQue) e em duas aplicações do Ant Group, de governo eletrônico e de saúde.

### Conclusões do estudo

- O KAG supera métodos de RAG do estado da arte nos conjuntos públicos de perguntas multi-salto testados. (p. 26: «Compared with the current most competitive SOTA method, KAG has achieved significant improvements on public data sets such as HotpotQA, 2wiki, musique»)
- Recomenda aplicar em conjunto os dois métodos de extração citados, para equilibrar rigor de decisão complexa e facilidade de busca. (p. 26: «These two methods should be applied collaboratively to better balance the requirements of vertical scenarios for the rigor of complex decision-making and the convenience of information retrieval»)

### Subpergunta 1: tarefas e automação

- A segmentação semântica dos documentos é feita por um processo baseado em prompts embutidos no sistema. (p. 6: «a semantic chunking process is implemented based on system-built-in prompts»)
- Entidades, eventos, conceitos e relações são extraídos com LLM sem ajuste fino, ou com um modelo ajustado pelos autores. (p. 6: «Given a dataset, we use fine-tuning-free LLM(such as GPT-3.5, DeepSeek, QWen, etc,.) or our fine-tuned model»)
- O enriquecimento do índice é feito com LLM, que prevê relações semânticas entre itens do índice. (p. 12: «specifically implemented as predicting semantic relations or related knowledge elements among index items using LLM»)

### Subpergunta 2: arquiteturas

- O solver em forma lógica resolve perguntas complexas em três etapas: planejamento, raciocínio e recuperação. (p. 8: «In the process of solving complex problems, three key steps are involved: planning, reasoning and retrieval»)
- Os autores dizem que módulos de RAG tradicional, baseados em vetores, geram imprecisões; por isso desenham uma linguagem executável inspirada em formas lógicas de KGQA. (p. 8: «different modules in traditional RAG are based on vector representations of natural language, inaccuracies often arise. Inspired by the logical forms commonly used in KGQA, we designed an executable language with»)
- Os autores apontam três defeitos da indexação por extração de informação com busca por similaridade vetorial. (p. 11: «Constructing KG index through information-extraction and retrieving based on vector-similarity has three significant defects in knowledge alignment»)

### Subpergunta 3: papel das pessoas

- Uma equipe de especialistas médicos organizou os documentos de referência usados no grafo de saúde. (p. 22: «We have sorted out authoritative medical document materials through a team of medical experts»)
- A forte dependência de anotação manual deixa a construção cara e a completude insuficiente. (p. 5: «due to its heavy reliance on manual annotation, the labor cost of construction is relatively high and the information completeness is insufficient»)

### Subpergunta 4: qualidade e proveniência

- O texto diz que o trecho original ligado a cada instância dá contexto rastreável e interpretável ao LLM. (p. 4: «The enhanced document chunk representation provides traceable and interpretable text context for LLMs»)
- O texto diz que o conhecimento SPG exige restrições de esquema pré-definidas e tem alta precisão e rigor lógico. (p. 5: «SPG requires that domain knowledge must have pre-defined schema constraints. It has high knowledge accuracy and logical rigor»)

### Subpergunta 5: avaliação

- Na comparação com IRCoT + HippoRAG, o KAG melhora de forma significativa o desempenho de ponta a ponta. (p. 18: «Our constructed framework KAG shows significant performance improvement compared to IRCoT + HippoRAG»)
- Segundo a análise, o recuperador de uma etapa traz conteúdos muito parecidos, e isso impede responder perguntas que exigem raciocínio. (p. 18: «Analysis reveals that the content retrieved by the single-step retriever exhibits very high similarity, resulting in an inability to use the single-step retrieval outcomes to derive answers for certain data that require …»)
- O texto diz que o tempo de computação maior é a troca pelo ganho de recall na recuperação em várias etapas. (p. 21: «indicating that increased computational time is a trade-off for improved recall rates»)

### Subpergunta 6: lacunas

- O texto diz que o planejamento de problemas complexos com LLMs continua um desafio em aberto. (p. 25: «Currently, this is implemented using LLMs, but planning for complex issues remains a significant challenge»)
- O texto reconhece que a extração com OpenIE facilita a construção do grafo, mas aumenta o desafio de alinhamento do conhecimento. (p. 25: «OpenIE significantly lowers the threshold for building KGs, but it also obviously increases the technical challenges of knowledge alignment»)
- O texto diz que ainda há desafios técnicos em aberto na extração de conhecimento de múltiplos tipos, como eventos e regras. (p. 25: «there are still more technical challenges waiting to be overcome, such as optimizing the accuracy of multiple-knowledge(such as events, rules, pipeline, etc.) extraction»)

### O que foi medido

- Recall e precisão no sistema de saúde (E-Health), em consultas online amostradas: recall de 60.67% e precisão de 81.32% (conjunto de avaliação com consultas online amostradas, aplicação de saúde do Ant Group) (p. 23: «With the support of KAG, we achieved a recall rate of 60.67% and a precision rate of 81.32% on the evaluation set which sampling online Q&A queries»)
- Precisão e recall no governo eletrônico, com KAG e com NaiveRAG: KAG: precisão 91.6 e recall 71.8; NaiveRAG: precisão 66.5 e recall 52.6 (492 amostras, aplicação de governo eletrônico do Ant Group) (p. 22: «NaiveRAG | 492 | 66.5 | 52.6 | KAG | 492 | 91.6 | 71.8»)
- Recall na recuperação multi-salto do KAG, nas métricas de recall de topo: HotpotQA: 72.8 e 88.8; Wiki multi-salto: 65.4 e 91.9; MuSiQue: 48.5 e 65.7 (três conjuntos multi-salto de validação, com recuperador multi-etapa) (p. 18: «KAG | 72.8 | 88.8 | 65.4 | 91.9 | 48.5 | 65.7»)

### Antes e depois dos LLMs

- Segundo o texto, LLMs podem, em tese, integrar em um só processo de inferência pipelines que antes eram separados por tarefa. (p. 13: «In contrast, large language models, as a capability complex, can potentially integrate these pipelines into a unified, simultaneous end-to-end reasoning process»)
- O texto diz que os modelos anteriores aprendiam estrutura de grafo e não usavam bem a informação textual; LLMs teriam conhecimento intrínseco mais rico. (p. 15: «on learning graph structures and do not fully utilize the essential textual semantic information for semantic graph reasoning. LLMs possess richer intrinsic knowledge»)

### Limites

- O próprio estudo declara que a implementação exige várias chamadas de LLM na construção e na solução, com custo e tempo elevados. (p. 25: «Implementing our framework requires multiple LLM calls during the construction and solving phases»)
- Exemplo de falha que o texto mostra: na comparação de idade de dois diretores, o sistema responde que Edith Carlmar é mais velha. (p. 25: «Q5: Compare the ages of the two directors to determine which one is older. A5: Edith Carlmar is older»)
- O texto aceita uma pequena queda de métricas em troca de menor tempo de computação, nos experimentos atuais. (p. 21: «the slight decrease in metrics has been traded off for reduced computation time, which we consider a feasible direction for industrial implementation»)
- Segundo a análise de erros, falhas ou SPOs incompletos na construção levam a respostas erradas nas sub-perguntas e na resposta final. (p. 21: «errors or incomplete SPOs during the construction phase lead to incorrect sub-query answers, resulting in wrong final answers»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
