---
titulo: "Ficha de leitura: Ni et al. (2026), RAG confiável: levantamento da literatura"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Ni et al. (2026), RAG confiável: levantamento da literatura"
description: "Levantamento (survey) que organiza a literatura de RAG em seis dimensões de confiabilidade: robustez e incerteza, privacidade, segurança, justiça, explicabilidade e responsabilização."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2502.06872"
  - resource: "https://doi.org/10.1145/3837074"
  - resource: ../referencias-md/Ni-2026-trustworthy-rag-survey.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Ni et al. (2026), RAG confiável: levantamento da literatura

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2502.06872](https://arxiv.org/pdf/2502.06872) · **DOI:** [https://doi.org/10.1145/3837074](https://doi.org/10.1145/3837074) · **Página do artigo:** [https://arxiv.org/abs/2502.06872](https://arxiv.org/abs/2502.06872)
>
> **Texto extraído:** [`referencias-md/Ni-2026-trustworthy-rag-survey.md`](../referencias-md/Ni-2026-trustworthy-rag-survey.md) (marker-fast; 49 páginas, 9 tabelas, 1 imagem) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Ni-2026-trustworthy-rag-survey.pdf`, SHA-256 `c41245ec8edc…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.CL · inferidas da leitura: Uncertainty Quantification; Robust Generalization; Irrelevant Context; Corrupted Context; Robustness Evaluation; adversarial attacks; accountability issues; downstream applications
<!-- estudo:fim -->

Levantamento (*survey*) que organiza a literatura de RAG em seis dimensões de confiabilidade: robustez e incerteza, privacidade, segurança, justiça, explicabilidade e responsabilização. Está na proposta como mapa de vocabulário e de lacunas para os requisitos de um chat sobre dados públicos. **Não produz resultados novos**, e as suas "aplicações" são saúde, direito e educação, não orçamento público.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Towards Trustworthy Retrieval Augmented Generation for Large Language Models: A Survey*. Bo Ni, Zheyuan Liu, Leyao Wang, Yongjia Lei, Yuying Zhao, Xueqi Cheng, Qingkai Zeng, Luna Dong, Yinglong Xia, Krishnaram Kenthapadi, Ryan Rossi, Franck Dernoncourt, Md Mehrab Tanjim, Nesreen Ahmed, Xiaorui Liu, Wenqi Fan, Erik Blasch, Yu Wang, Meng Jiang, Tyler Derr (Vanderbilt, Notre Dame, Oregon, Meta, Oracle, Adobe, Cisco e outras). Versão publicada: *ACM Computing Surveys* 58(15), 2026 (Crossref: 20 autores, publicado em 04/09/2026, pp. 1-36, CC BY 4.0). Preprint arXiv 2502.06872 v1 (08/02/2025, cs.CL) | `[V]` PDF p. 1; API do arXiv; Crossref; OpenAlex |
| Link (DOI, arXiv ou página oficial) | [DOI 10.1145/3837074](https://doi.org/10.1145/3837074); [arXiv 2502.06872](https://arxiv.org/abs/2502.06872); repositório de artigos indicado na p. 1: [Awesome-Trustworthy-Retrieval-Augmented-Generation](https://github.com/Arstanley/Awesome-Trustworthy-Retrieval-Augmented-Generation) | `[V]` identificadores |
| PDF local | `../referencias-pdf/Ni-2026-trustworthy-rag-survey.pdf` (49 páginas; sha256 no [INDEX](../referencias-pdf/INDEX.md)). É a **v1 do arXiv** ("Preprint. Under review."), **não** a versão da *ACM Computing Surveys* (36 páginas, 20 autores); a organização e o texto da versão publicada podem diferir `[NV]` | `[V]` |
| Estado da evidência | Levantamento revisado por pares na versão final; **esta ficha lê a v1**. O levantamento descreve literatura (até outubro de 2024) e não valida nada por conta própria | `[V]` |

## 2. O que foi avaliado

Não há experimento. É uma revisão narrativa com busca por palavras-chave no Google Scholar, na ACM Digital Library e no arXiv, e **corte em outubro de 2024**; o texto não informa quantos trabalhos foram identificados, filtrados ou incluídos, nem critérios de exclusão além de discutir aspectos de confiabilidade do RAG `[V]` p. 8.

**Estrutura** `[V]` p. 2, 8: seis perspectivas, cada uma com taxonomia, métodos, avaliação e direções futuras.

| Perspectiva | Seções e páginas | O que cobre (resumo) |
|---|---|---|
| Confiabilidade (*reliability*) | 3; p. 8-11 | Quantificação de incerteza (por exemplo, previsão conformal) e generalização robusta (contexto irrelevante, contexto corrompido, mudança de distribuição do banco) |
| Privacidade | 4; p. 12-14 | Extração de documentos do banco de recuperação, inferência de pertencimento, vazamento de dados de treino; defesas (resumir os documentos recuperados, limiar de distância, dados sintéticos) |
| Segurança | 5; p. 15-18 | Ataques adversariais, envenenamento do banco e *jailbreak*; defesas |
| Justiça | 6; p. 18-20 | Viés na recuperação e na geração |
| Explicabilidade | 7; p. 20-23 | Explicação da recuperação e da geração (por exemplo, o RAGE e o RoG) |
| Responsabilização | 8; p. 24-29 | Dedicada a **marca d'água** em texto e em dados para identificar propriedade e origem |
| Aplicações | 9; p. 29-32 | Saúde, direito e educação |

## 3. Os números e o que cada um mede

O levantamento não traz medidas próprias. O que há de quantitativo:

| Número | O que é | Onde |
|---|---|---|
| Seis perspectivas (cinco, segundo o resumo) | O resumo anuncia cinco perspectivas mas lista seis (confiabilidade, privacidade, segurança, justiça, explicabilidade, responsabilização); o corpo e a conclusão tratam de **seis**. Erro de redação do preprint | p. 1 (resumo); p. 8, 33 |
| Corte de outubro de 2024 | Data de corte da literatura | p. 8 |
| 58% dos adultos nos EUA já buscaram informação médica na internet | Estatística **citada** do CDC, contexto de saúde, sem relação com o nosso tema | p. 29 |
| Tabela 1 | Comparação com 5 levantamentos anteriores (2 de LLM confiável e 3 de RAG), por pilar | p. 7 |
| Tabelas 2 a 8 | Taxonomias de trabalhos por perspectiva (módulo, referência, técnica, tipo, ano) e, na Tabela 8, conjuntos de dados e métricas de marca d'água; são **classificações**, não resultados | p. 9, 12, 15, 19, 21, 24, 28 |

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Leitura da imagem em tamanho cheio. `[V]` é o que está impresso na imagem; `[I]` é leitura nossa. A imagem não traz número.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Fig. 1, visão geral das dimensões do RAG confiável](../referencias-md/imagens/ae0d4ecf4a66f0c4.png)](../referencias-md/imagens/ae0d4ecf4a66f0c4.png) | 4 (`ae0d4ecf`) | Fig. 1, visão geral das dimensões do RAG confiável | Uma caixa central com o fluxo do RAG, ligada por seis setas a seis caixas coloridas, três de cada lado, cada uma com dois subtemas e um ícone | `[V]` Centro "Trustworthy Retrieval Augmented LLM": "User Query" leva a "Retrieval", depois a "Augmentation" e a "Generation"; "Database" leva a "Indexing", que alimenta "Retrieval" (seta para cima) e "Generation". Caixas e subtemas: Reliability (Uncertainty Quantification, Generalization); Safety (Adversarial Attacks, Adversarial Defense); Privacy (Database Leakage, LLM Leakage); Fairness (Group/Individual, Verification); Explainability (Post-hoc Explanations, Self Explanations); Accountability (Post-hoc Watermarking, Traceability). `[I]` São seis caixas, como no corpo do texto e não como "cinco" do resumo (seção 3). Em Accountability, "Traceability" aparece ao lado de "Post-hoc Watermarking"; no texto, a rastreabilidade é tratada por marca d'água (seção 7), então o rótulo da figura, sozinho, não deve ser lido como linhagem de dado | Legenda "An overview of the key components and dimensions of Trustworthy Retrieval Augmented Generation (RAG) for Large Language Models (LLMs) that are covered in this survey"; o texto extraído da figura saiu como tabela com poucos rótulos (por exemplo "Verification") |

## 4. O que é comparado

Compara **levantamentos** (Tabela 1: este cobre as seis perspectivas; os anteriores, só parte) e classifica trabalhos por módulo (recuperação, geração, ambos) `[V]` p. 7. Não compara métodos entre si nem reanalisa resultados.

## 5. Limites declarados pelos autores

- A pesquisa de privacidade em RAG está na infância; **não há conjuntos de dados nem linhas de base estabelecidos** para avaliar privacidade em RAG (usam-se o Enron e o HealthcareMagic-101) `[V]` p. 13-14.
- Faltam protocolos de avaliação padronizados, sobretudo de robustez, generalização e comportamento sob ataque `[V]` p. 18.
- A pesquisa de ataque e defesa concentra-se em bancos de **texto vetorizado**; grafos de conhecimento e bancos de dados são citados como representações emergentes que exigem métodos próprios `[V]` p. 18.
- Os autores reconhecem que a avaliação padronizada de *chatbots* não existe `[V]` p. 6.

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

- Tipo: levantamento. Abordagem: com LLM.

O estudo é um levantamento da literatura sobre RAG confiável, ou seja, sistemas que combinam LLMs com recuperação de documentos externos. Organiza os trabalhos em seis aspectos (confiabilidade, privacidade, segurança, justiça, explicabilidade e responsabilização) e cobre artigos publicados até outubro de 2024.

### Conclusões do estudo

- O estudo conclui que faz uma revisão ampla de RAG sob o ângulo da confiabilidade, em seis aspectos. (p. 33: «In this survey, we provide a comprehensive review of RAG systems through the lens of trustworthiness, focusing on six critical aspects: reliability, privacy, safety, fairness, explainability, and accountability.»)
- O estudo indica direções futuras de pesquisa para cada aspecto e sinergias entre eles. (p. 33: «Finally, we provide an in-depth discussion of future research directions for each aspect of trustworthiness, including promising directions within individual aspects and potential synergies across multiple areas.»)
- O estudo recomenda criar frameworks de avaliação e benchmarks abrangentes para RAG confiável. (p. 18: «We advocate for the establishment of comprehensive evaluation frameworks and benchmarks that consider diverse metrics, such as robustness, generalization, and performance under adversarial»)

### Subpergunta 1: tarefas e automação

- O texto descreve a indexação do RAG: recebe documentos de vários formatos e os converte em blocos de dados. (p. 4: «The indexing stage takes inputs from a diverse range of formats (PDFs, HTML, words, Markdowns, etc.) and converts them into chunks of data.»)
- O texto descreve a etapa de recuperação: a consulta é convertida em representação vetorial. (p. 5: «The retrieval stage takes the incoming query, converts it into vector representation»)

### Subpergunta 2: arquiteturas

- O texto define o RAG típico em três etapas: recuperação de informação, aumento do conhecimento e geração de conteúdo. (p. 4: «a typical RAG framework consists of three stages: information retrieval, knowledge augmentation, and content generation»)
- Em algumas tarefas, o texto diz que a base externa muitas vezes usa estruturas simbólicas ou dados relacionais para guardar e recuperar informação. (p. 5: «Instead, they often use symbolic knowledge structures or relational data to store and retrieve information»)
- Segundo o texto, outro trabalho integra grafos de conhecimento e LLMs para tornar a recuperação mais fiel. (p. 23: «Our work pioneers the integration of knowledge graphs (KGs) and large language models (LLMs) to enhance retrieval faithfulness in Retrieval- Augmented Generation (RAG) systems»)

### Subpergunta 3: papel das pessoas

- O texto diz que é preciso identificar e responsabilizar as entidades certas quando os resultados se desviam dos padrões. (p. 24: «determining who should bear responsibility for its outputs. It is crucial to identify and hold the appropriate entities responsible when outputs deviate from procedural or substantive»)
- O texto aponta, como desafio técnico da responsabilização, a capacidade de identificar a titularidade (ownership) do resultado. (p. 24: «we identify one key technical challenge towards accountability: the ability to identify ownership»)

### Subpergunta 4: qualidade e proveniência

- Segundo o texto, o dado recuperado pode trazer vieses sociais herdados do conhecimento pré-treinado do modelo. (p. 18: «the external data retrieved by these models may contain societal biases due to biased pre-trained knowledge»)
- O texto afirma que técnicas como a marca d'água de conteúdo ajudam a identificar a procedência da informação recuperada e do processo de geração, com trilha de auditoria. (p. 3: «Techniques like content watermarking help identify the provenance of retrieved information and the generation process, providing a clear audit trail for future verification.»)
- Segundo o texto, outro trabalho (WARD) oferece garantias estatísticas para a detecção de marca d'água, reduzindo falsos positivos e negativos. (p. 27: «Furthermore, WARD provides statistical guarantees for watermark detection, significantly reducing false positives and negatives.»)
- O texto alerta que marcas d'água baseadas em formato são vulneráveis a ataques, como a remoção por canonicalização. (p. 25: «While these approaches signify the promise of format-based watermarking in preserving text copyright, we should also be wary of their potential vulnerability to adversary attacks such as removal using canonicalization»)

### Subpergunta 5: avaliação

- Segundo o texto, a incerteza costuma ser avaliada por cobertura e eficiência. (p. 10: «Traditionally, uncertainty quantification is evaluated from two key perspectives: coverage and efficiency»)
- O texto diz que ainda não há benchmark amplamente usado para robustez de RAG; os trabalhos criam bases próprias com ruído gerado. (p. 11: «Currently, there is no widely-used benchmark for RAG robustness. To simulate realworld conditions and evaluate robustness, existing works create customized datasets that incorporate generated noise.»)
- O texto diz que os ataques de jailbreak são avaliados por ASR, mas o critério de sucesso precisa ser bem definido, pois não há pergunta alvo. (p. 17: «Jailbreak attacks are also evaluated using ASR. However, lacking a targeted question, the criteria for successful jailbreaks need to be carefully defined.»)
- Segundo o texto, outro trabalho (Sudhi et al.) avalia as explicações do gerador por dois critérios: significância e plausibilidade. (p. 23: «To evaluate the explanations of the generator in a RAG framework, Sudhi et al. \[164\] use two key metrics: significance and plausibility.»)

### Subpergunta 6: lacunas

- O texto diz que as defesas atuais contra ataques adversariais em RAG são rudimentares. (p. 18: «Current defense mechanisms against adversarial attacks in retrievalaugmented generation (RAG) systems are rudimentary.»)
- O texto diz que a literatura de RAG ainda carece de bases padronizadas e de arcabouços de avaliação unificados. (p. 17: «Despite these efforts, the RAG literature lacks standardized datasets and unified evaluation frameworks»)
- O texto diz que, até onde os autores sabem, não há pesquisa dedicada a explicar a recuperação em RAG. (p. 21: «To the best of our knowledge, no dedicated research efforts have been made to explain retrieval within the context of RAG.»)
- O texto diz que as métricas existentes de explicabilidade (fidelidade e estabilidade) muitas vezes não captam a natureza subjetiva e dependente de contexto da explicabilidade. (p. 24: «Existing metrics like fidelity and stability are useful but often fail to capture the subjective, context-dependent nature of explainability.»)

### Antes e depois dos LLMs

- O texto diz que, com a ascensão dos LLMs, a responsabilização virou tema para formuladores de políticas sobre o uso de sistemas RAG. (p. 4: «Lastly, with the rise and potential use of LLMs, accountability is a subject for policymakers on the use of RAG systems.»)
- O texto diz que sistemas RAG baseados em LLMs diferem dos LLMs autônomos tradicionais, porque dependem de fontes externas na recuperação. (p. 7: «RAG-based LLMs are inherently different from traditional standalone LLMs as they rely on external data sources during the retrieval process»)

### Limites

- O estudo declara que não entra nos ataques específicos a LLMs, por causa do escopo do levantamento. (p. 15: «Due to the scope of this survey, we do not delve into existing LLM-specific attacks, which are covered extensively in works like»)
- O estudo declara que não faz avaliação empírica e centra-se numa revisão de literatura mais detalhada. (p. 7: «Rather than empirical studies, our survey centers on providing a more detailed and comprehensive literature review.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
