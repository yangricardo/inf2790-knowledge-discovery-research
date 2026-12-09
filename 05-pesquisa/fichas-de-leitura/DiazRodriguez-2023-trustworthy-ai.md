---
titulo: Ficha de leitura: Díaz-Rodríguez et al. (2023), IA confiável e sistemas de IA responsáveis
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Díaz-Rodríguez et al. (2023), IA confiável e sistemas de IA responsáveis"
description: "Visão geral de IA confiável (três pilares, sete requisitos) que propõe a noção de \"sistema de IA responsável\": aquele em que auditabilidade e accountability estão asseguradas."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2305.02231"
  - resource: "https://doi.org/10.1016/j.inffus.2023.101896"
  - resource: ../referencias-md/DiazRodriguez-2023-trustworthy-ai.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Díaz-Rodríguez et al. (2023), IA confiável e sistemas de IA responsáveis

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2305.02231](https://arxiv.org/pdf/2305.02231) · **DOI:** [https://doi.org/10.1016/j.inffus.2023.101896](https://doi.org/10.1016/j.inffus.2023.101896) · **Página do artigo:** [https://arxiv.org/abs/2305.02231](https://arxiv.org/abs/2305.02231)
>
> **Texto extraído:** [`referencias-md/DiazRodriguez-2023-trustworthy-ai.md`](../referencias-md/DiazRodriguez-2023-trustworthy-ai.md) (marker-fast; 30 páginas, 8 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/DiazRodriguez-2023-trustworthy-ai.pdf`, SHA-256 `4d1c8e2f845a…`
>
> **Palavras-chave** declaradas pelo artigo: Trustworthy AI; AI Ethics; Responsible AI systems; AI Regulation; Regulatory Sandbox; arXiv cs.CY · inferidas da leitura: federated learning; differential privacy; human-in-the-loop; human-in-command; risk-based approach; data governance; auditing process; reproducibility
<!-- estudo:fim -->

Visão geral de IA confiável (três pilares, sete requisitos) que propõe a noção de "sistema de IA responsável": aquele em que auditabilidade e *accountability* estão asseguradas. A proposta usa essa distinção entre confiável e responsável.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Connecting the dots in trustworthy Artificial Intelligence: From AI principles, ethics, and key requirements to responsible AI systems and regulation*. Natalia Díaz-Rodríguez, Javier Del Ser, Mark Coeckelbergh, Marcos López de Prado, Enrique Herrera-Viedma, Francisco Herrera. *Information Fusion* 99:101896, nov. 2023 | `[V]` PDF p. 1; Crossref |
| Link (DOI, arXiv ou página oficial) | [DOI 10.1016/j.inffus.2023.101896](https://doi.org/10.1016/j.inffus.2023.101896); [arXiv 2305.02231](https://arxiv.org/abs/2305.02231) | `[V]` Crossref e API do arXiv, 2026-11-13 |
| PDF local | `../referencias-pdf/DiazRodriguez-2023-trustworthy-ai.pdf` (sha256 no INDEX): arXiv v2 de 12/06/2023, "Preprint submitted to Elsevier", 30 páginas, numeradas "Page n of 30" | `[V]` |
| Estado da evidência | Artigo de periódico revisado por pares; cópia local é preprint. Proposta conceitual dos autores, sem validação empírica | `[V]` |

## 2. O que foi avaliado

- **Tipo:** panorama e posição. Quatro eixos: princípios éticos, uma visão filosófica, regulação baseada em risco (Lei de IA da UE) e os requisitos de IA confiável (p. 2, Fig. 1). `[V]`
- **Requisitos:** sete (agência e supervisão humanas; robustez e segurança; privacidade e governança de dados; transparência; diversidade, não discriminação e justiça; bem-estar social e ambiental; *accountability*), cada um analisado como "o que é, por que importa, como implementar" (resumo, p. 1). `[V]`
- **Parte que interessa à proposta:** Seção 6.1, "sistemas de IA responsáveis" (pp. 18-19), apoiada na 5.8 (*accountability*, auditabilidade, reparação; pp. 17-18), nas obrigações da Lei de IA para alto risco (p. 19) e em pontos de 5.3.3, 5.4.2 e 5.5.1 (reprodutibilidade, governança de dados, rastreabilidade; pp. 11-13). `[V]`
- **Sem experimento:** o texto é uma revisão com proposta; escrito em abril de 2023, com a Lei de IA ainda em projeto (p. 21).

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 3 pilares, 7 requisitos, 4 eixos | Estrutura conceitual do artigo (legal, ético, robusto; sete requisitos; quatro eixos de análise) | Proposta dos autores, com base nas diretrizes da Comissão Europeia | resumo, p. 1; Fig. 1, p. 2 |
| 7 | Obrigações da Lei de IA para sistemas de alto risco (gestão de risco, qualidade dos dados, registros, documentação, informação ao usuário, supervisão humana, robustez) | Texto da proposta da Lei em 2023 | p. 19 |
| 5 | Princípios de "IA responsável por projeto" da Telefónica, citados de Benjamins *et al.* | Exemplo da indústria | p. 4 (§2.2) |

O artigo não traz métrica de desempenho nem comparação empírica.

## 4. O que é comparado

Compara-se conceitualmente **IA confiável** e **IA responsável**: a segunda enfatiza uso ético, auditabilidade, *accountability* e responsabilização; a primeira é um guarda-chuva mais amplo que inclui outros requisitos, como robustez e sustentabilidade (p. 18). `[V]` Definição dos autores: um sistema de IA responsável exige garantir auditabilidade e *accountability* no projeto, desenvolvimento e uso, segundo as especificações e a regulação aplicável ao domínio (pp. 18-19); a auditabilidade verifica conformidade, e a *accountability* estabelece a responsabilização pelas decisões após a auditoria (p. 19). `[V]`

## 5. Limites declarados pelos autores

- O texto se descreve como cobertura não exaustiva, de caráter técnico (p. 2). `[V]`
- Aponta que converter confiança em aceitabilidade de risco turva a distinção entre julgamento de especialistas e confiabilidade (pp. 25-26) e que a Lei de IA ainda mudava (p. 21). `[V]`
- Não há seção de limitações e nenhuma operacionalização da definição de IA responsável `[V]` (ausência).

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

- Tipo: posição ou ensaio. Abordagem: não se aplica.
- Não trata de: tarefas e automação.

O estudo apresenta uma visão holística de IA confiável em quatro eixos: princípios éticos, ética filosófica, regulação baseada em risco (AI Act) e os sete requisitos técnicos. Propõe o conceito de sistema de IA responsável, operacionalizado por auditoria em sandboxes regulatórios, e discute o debate recente sobre o futuro da IA; o material são documentos de princípios, a proposta de regulação europeia e a literatura citada, sem experimento próprio.

### Conclusões do estudo

- A regulação é a chave para o consenso entre visões divergentes sobre IA, e sistemas de IA confiável e responsável serão cruciais para a sociedade. (p. 1: «regulation is a key for reaching a consensus among these views, and that trustworthy and responsible AI systems will be crucial»)
- IA confiável é um guarda-chuva mais amplo, que contém a IA responsável e a estende a outros requisitos. (p. 18: «Therefore, trustworthy AI provides a broader umbrella that contains responsible AI»)
- O desenvolvimento de sistemas de IA responsável deve ser o objetivo central dos projetos atuais de IA. (p. 26: «Above all, the development of responsible AI systems as the final output of the chain is essential and must be the goal»)

### Subpergunta 2: arquiteturas

- No aprendizado federado (FL), o modelo é treinado em vários dispositivos descentralizados, sem levar os dados para um local central. (p. 12: «In FL, a model is trained across multiple decentralized devices without moving the data to a central location»)
- Na privacidade diferencial (DP), o aprendizado de dados procura minimizar o risco de identificar indivíduos do conjunto de dados. (p. 12: «Finally, DP enables processing and learning from data while minimizing the risk of identifying individuals in the dataset at hand»)
- Técnicas XAI pós-hoc acrescentam artefatos ao modelo original ou constroem um substituto dele para explicá-lo. (p. 14: «On the other hand, post-hoc XAI techniques usually add artifacts around the original AI model or build a surrogate of it»)

### Subpergunta 3: papel das pessoas

- Human-in-the-loop (HITL): o supervisor pode intervir em todo ciclo de decisão do sistema monitorado. (p. 9: «Human-in-the-loop (HITL), which refers to the ability of the supervisor to intervene in every decision cycle of the system being monitored»)
- Human-in-command (HIC): o supervisor acompanha a atividade geral do sistema, incluindo impactos econômicos, sociais, jurídicos e éticos. (p. 9: «Human-in-command (HIC), namely, the capability of the supervisor to oversee the overall activity of the AI system including its broader economic, societal, legal and ethical impacts, and ensuring that decisions»)
- Os mecanismos de responsabilização atribuem a responsabilidade pelas decisões nas fases de projeto, desenvolvimento e implantação. (p. 17: «Mechanisms of accountability are especially relevant in high-risk scenarios, as they assign responsibility for decisions in the design, development and deployment phases of the AI system»)

### Subpergunta 4: qualidade e proveniência

- Só pessoal qualificado e com necessidade explícita deve ter acesso aos dados, segundo as exigências de governança de dados. (p. 12: «Only duly qualified staff, with explicit need and competence, should be allowed to access»)
- Ferramentas de proveniência facilitam a rastreabilidade e a linhagem dos dados e das decisões do modelo. (p. 13: «In this regard, special attention must be paid to provenance tools \[56\], which ease the traceability or lineage of data and model decisions»)
- Segundo o texto, outro trabalho estabeleceu a obrigação de qualidade dos dados como um dos princípios das diretrizes de IA. (p. 12: «In these guidelines, Data Quality Obligation was established as one of the principles that should be incorporated into ethical standards»)
- Segundo o texto, outro trabalho diz que é amplamente reconhecido que a equidade pode ser obtida sacrificando parte da acurácia. (p. 15: «In general, it is widely acknowledged that fairness can be achieved by sacrificing accuracy to a certain extent»)

### Subpergunta 5: avaliação

- Segundo o texto, outro trabalho alerta que benchmarks mal construídos podem superestimar, de forma pouco realista, a capacidade do modelo. (p. 24: «Improperly constructed benchmarks may, for instance, reflect unrealistic overestimation of the capabilities of a model when predicting over minority classes»)
- Segundo o texto, outro trabalho recomenda relatar o desempenho separado por características que afetam o desempenho. (p. 24: «Granular performance reporting protocols with breakdowns across the features that have demonstrated affecting performance»)
- Segundo o texto, outro trabalho recomenda registrar todos os resultados, bem-sucedidos ou não, em material suplementar ou repositórios públicos. (p. 24: «Record all results, successful or failing, partial or fully traced, in supplementary material or public repositories for each run and validation split separately»)

### Subpergunta 6: lacunas

- Os sandboxes regulatórios ainda estão longe da maturidade, na avaliação dos autores. (p. 20: «Derived from the above challenge, we note that sandboxes are still far from maturity»)
- Há uma lacuna entre os princípios éticos e a sua implementação na tecnologia, nas normas e na regulação legal. (p. 5: «A more general problem is that principles and lists of ethical considerations are not sufficient; there is still a gap between those principles and implementation in the technology, in standards, and in legal»)
- A gestão de direitos autorais sobre obras geradas por modelos de fundação é uma área em que regulação e tecnologia ainda precisam avançar. (p. 23: «Another area in which regulation and technology yet have to advance is in copyright management of generated artwork produced by fundation models»)

### O que foi medido

- consumo de energia e emissões estimadas do modelo ChatGPT (estimativa citada no texto): 1,287 MWh, que se traduz em 522 tCO2e, segundo o texto (um modelo (ChatGPT); estimativa de outro trabalho citada pelo texto) (p. 16: «Although emissions are amortized over the model lifetime, the recent ChatGPT model was estimated to consume 1,287 MWh that translates into a cost of 522 tCO2e»)
- emissões de CO2 do treinamento de um único modelo de IA, em comparação com carros: como cinco carros em toda a vida útil, segundo o texto (um modelo de IA; comparação citada pelo texto de outro trabalho) (p. 16: «For instance, training only one single AI model can emit as many CO2 emissions as five cars in their entire lifetime»)

### Antes e depois dos LLMs

- Com a IA generativa, a auditoria verificável ganhou relevância, porque ficou difícil distinguir entre os dois tipos de conteúdo. (p. 18: «The urgent need for developing stable and verifiable mechanisms for auditing AI-based systems becomes more relevant in the case of generative AI, which has grown so maturely that it is difficult to distinguish between»)
- O uso democratizado de modelos de linguagem grandes e a desinformação por deepfakes passaram a exemplificar a relevância da ética. (p. 8: «The democratized usage of large language models and misinformation using deepfakes are two avant-garde exponents of the relevance of Ethics as»)
- Modelos de linguagem grandes podem dar a impressão de inteligência semelhante à humana, mas funcionam de modo muito diferente. (p. 5: «Large language models, for instance, may give the impression that they have a human-like level of intelligence, but work very differently than the»)

### Limites

- O próprio texto declara que sua análise é não exaustiva, embora técnica. (p. 2: «According to this vision, our analysis tackles the main aspects of trustworthy AI in a non-exhaustive but technical fashion»)
- Os métodos de supervisão humana propostos até agora são, em grande parte, específicos de domínio. (p. 9: «Methods proposed so far are largely domain-specific, since user-algorithm interfaces»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
