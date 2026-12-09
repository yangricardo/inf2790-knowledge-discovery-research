---
titulo: Ficha de leitura: Nikiforova et al. (2026), adoção responsável de IA no setor público e governança de dados
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Nikiforova et al. (2026), adoção responsável de IA no setor público e governança de dados"
description: "Taxonomia de desafios de dados para a adoção responsável de IA em governos, construída com revisão sistemática de 43 estudos e avaliação por 21 especialistas."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2510.09634"
  - resource: "https://doi.org/10.24251/hicss.2026.289"
  - resource: ../referencias-md/Nikiforova-2026-responsible-ai-public-sector.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Nikiforova et al. (2026), adoção responsável de IA no setor público e governança de dados

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2510.09634](https://arxiv.org/pdf/2510.09634) · **DOI:** [https://doi.org/10.24251/hicss.2026.289](https://doi.org/10.24251/hicss.2026.289) · **Página do artigo:** [https://arxiv.org/abs/2510.09634](https://arxiv.org/abs/2510.09634)
>
> **Texto extraído:** [`referencias-md/Nikiforova-2026-responsible-ai-public-sector.md`](../referencias-md/Nikiforova-2026-responsible-ai-public-sector.md) (marker-fast; 12 páginas, 4 tabelas, 1 imagem) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Nikiforova-2026-responsible-ai-public-sector.pdf`, SHA-256 `6edcdff6eabb…`
>
> **Palavras-chave** declaradas pelo artigo: Artificial Intelligence; Data governance; Public Sector; Responsible AI; Technology Adoption · inferidas da leitura: data-AI challenges; Public Data Ecosystems; systematic review; Data-Centric Taxonomy; AI-ready infrastructure; institutional pressures; expert validation; poor data quality
<!-- estudo:fim -->

Taxonomia de desafios de dados para a adoção responsável de IA em governos, construída com revisão sistemática de 43 estudos e avaliação por 21 especialistas. A proposta a usa para dizer que, no setor público, dados prontos para IA e governança de dados são pré-condições da adoção responsável.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Responsible AI Adoption in the Public Sector: A Data-Centric Taxonomy of AI Adoption Challenges*. Anastasija Nikiforova, Martin Lnenicka, Ulf Melin, David Valle-Cruz, Asif Gill, Cesar Casiano Flores, Emyana Sirait, Mariusz Luterek, Richard Michael Dreyling, Barbora Tesarova. *Proceedings of the 59th Hawaii International Conference on System Sciences* (HICSS 2026) | `[V]` PDF p. 1; Crossref |
| Link (DOI, arXiv ou página oficial) | [DOI 10.24251/hicss.2026.289](https://doi.org/10.24251/hicss.2026.289); [arXiv 2510.09634](https://arxiv.org/abs/2510.09634) | `[V]` Crossref e API do arXiv, 2026-11-13 |
| PDF local | `../referencias-pdf/Nikiforova-2026-responsible-ai-public-sector.pdf` (sha256 no INDEX): 12 páginas, versão de autor ("pre-print ... accepted for publication", p. 1); arXiv v1 de 29/09/2025 | `[V]` |
| Estado da evidência | Artigo de conferência aceito (HICSS 2026); a cópia local é preprint de autor. Revisão sistemática de 43 estudos e avaliação **qualitativa** por 21 especialistas; não há teste do papel das pré-condições | `[V]` |

## 2. O que foi avaliado

- **Tarefa:** construir uma taxonomia de desafios de dados à adoção responsável de IA no setor público, pelo método de Nickerson *et al.* (2013) (empírico-para-conceitual), estruturada com o quadro Tecnologia-Organização-Ambiente (TOE) e com a teoria institucional (pressões coercitivas, normativas e miméticas) (pp. 3-5, 8-9). `[V]`
- **Revisão sistemática:** consulta ao Scopus e à Web of Science, mais *snowballing* no Google Acadêmico, para trabalhos de 2010 a 2024 em inglês, com a busca de setembro de 2024 (p. 4). Fluxo PRISMA (Fig. 1, p. 5): 272 (Scopus) + 46 (Web of Science) + 2 (snowballing) identificados; 107 duplicatas removidas; 213 triados; 164 excluídos; 49 textos buscados e avaliados; 6 excluídos por estarem fora do escopo; **43 incluídos**. `[V]`
- **Especialistas:** 21 aceitaram, de mais de 30 abordados, com pelo menos mestrado e cinco anos de experiência, da Europa e das Américas (inclusive Brasil), todos pedidos a avaliar a lista **qualitativamente**, com comentários sobre reformulação, fusão, omissões e itens menos relevantes (pp. 5-6). Não há escala nem contagem de votos. `[V]`
- **Resultado:** 18 desafios extraídos (texto, p. 6), reduzidos a 13 após a revisão por especialistas (Tab. 2, p. 8), cada um anotado com a pressão institucional dominante. `[V]`

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 43 | Estudos incluídos na revisão sistemática | Busca de set./2024, 2010-2024, inglês | Fig. 1, p. 5; p. 4 |
| 320 → 213 → 49 → 43 | Registros identificados (272 + 46 + 2), triados após 107 duplicatas, textos avaliados e incluídos | Fluxo PRISMA | Fig. 1, p. 5 |
| 21 | Especialistas que avaliaram qualitativamente a lista de desafios | De mais de 30 abordados; amostra proposital | p. 5-6 |
| 18 (texto) × 16 (Tab. 1) | Desafios iniciais: o texto diz 18, a tabela lista 16 | Inconsistência interna | p. 6; Tab. 1, p. 7 |
| 13 | Desafios da taxonomia final (Tab. 2), com dimensão TOE e pressão institucional | Depois da avaliação | p. 7; Tab. 2, p. 8; anotação institucional, p. 9 |

## 4. O que é comparado

Nada é comparado empiricamente. A taxonomia agrupa desafios por dimensão (tecnologia, organização, ambiente) e os anota com a pressão institucional que mais os explica. Ela é, nas palavras dos autores, agnóstica quanto à intenção de adotar (p. 9): não mede se um órgão está pronto, nem testa que a presença das condições leve à adoção responsável. `[V]`

## 5. Limites declarados pelos autores

- A revisão depende da qualidade e do escopo da literatura acadêmica, pode superrepresentar contribuições conceituais, perde literatura cinzenta e estudos fora do inglês (p. 10). `[V]`
- A taxonomia pode não captar nuances de domínios e países; precisa de teste empírico para generalizar (p. 10). `[V]`
- Por tratar a adoção responsável como abordagem de governança e não como atributo do modelo, tem pouca ligação com os compromissos de responsabilidade usuais (privacidade, justiça etc.), o que limita o uso imediato como diagnóstico (p. 10); a ligação fica para uma camada de responsabilidade (*responsibility overlay*) futura (p. 10). `[V]`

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

- Tipo: levantamento. Abordagem: sem LLM.
- Não trata de: tarefas e automação.

O estudo constrói uma taxonomia de desafios de dados para a adoção responsável de IA no setor público, a partir de uma revisão sistemática da literatura e da validação por um painel de especialistas. Usa o framework TOE e a teoria institucional como lentes para organizar e interpretar os desafios.

### Conclusões do estudo

- A taxonomia tem 13 desafios de dados para a adoção responsável de IA no setor público, em três dimensões. (p. 1: «the taxonomy identifies 13 key challenges across technological, organizational, and environmental dimensions»)
- A taxonomia é uma ferramenta diagnóstica que destaca as condições cuja ausência pode tornar a adoção de IA ilegal, opaca, injusta, insustentável ou excludente. (p. 2: «highlights the conditions whose absence can render AI adoption unlawful, opaque, unfair, unsustainable, or exclusionary»)
- Os autores dizem que os valores de alto nível da IA responsável podem ficar aspiracionais sem ligação com dados e instituições. (p. 10: «articulate high-level values, they risk remaining aspirational unless connected to the realities of data ecosystems and public institutions»)

### Subpergunta 2: arquiteturas

- Os autores sugerem usar frameworks de arquitetura empresarial de governo para tratar os desafios de dados da adoção de IA. (p. 9: «government enterprise architecture frameworks can be leveraged to responsibly address and integrate the data challenges inherent»)
- Segundo o texto, o framework TOE, de outro trabalho (Tornatzky e Fleischer, 1990), analisa a adoção de tecnologia em três dimensões: tecnologia, organização e ambiente. (p. 3: «The TOE framework (Tornatzky & Fleischer, 1990) provides a foundation for analyzing technological innovation adoption across three dimensions: technology, organization, and environment»)
- A infraestrutura de computação desatualizada e sistemas de IA rígidos e não interoperáveis aparecem como desafios. (p. 7: «outdated computing infrastructure, and rigid, non-interoperable AI systems»)

### Subpergunta 3: papel das pessoas

- Falta de habilidades, lógica organizacional avessa a risco e compras fragmentadas limitam a adoção responsável. (p. 3: «skills gaps, risk-averse organizational logics, and fragmented procurement constrain responsible adoption»)
- Falta de alinhamento entre decisão humana e de IA, lacunas de responsabilização e baixa literacia em dados e IA atrapalham a adoção responsável. (p. 7: «Misalignment between human-AI decision-making, accountability gaps, and low data-AI literacy among stakeholders further hinder responsible adoption in public institutions»)
- Segundo o texto, outros trabalhos apontam pouca literacia em dados e IA entre servidores e cidadãos. (p. 6: «limited data and AI literacy among staff and citizens»)

### Subpergunta 4: qualidade e proveniência

- Segundo o texto, outros trabalhos apontam que dados enviesados ou incompletos arriscam discriminação em áreas sensíveis. (p. 3: «biased or incomplete datasets risk discrimination in sensitive domains»)
- Os autores dizem que falhas antigas de governança de dados se agravam com as exigências de IA por explicabilidade, integração e supervisão. (p. 3: «Together, they reflect long-standing data governance shortcomings amplified by AI’s demands for explainability, integration, and oversight»)
- Segurança, privacidade e ética, incluindo viés e transparência, exigem salvaguardas internas e conformidade externa. (p. 7: «security, privacy, and ethics, such as bias, transparency, and public trust, that require both internal safeguards and compliance with external legal, cultural, and societal norms»)

### Subpergunta 5: avaliação

- A taxonomia se baseia em revisão de 43 estudos e avaliação de 21 especialistas, e identifica 13 desafios. (p. 1: «review of 43 studies and 21 expert evaluations, the taxonomy identifies 13 key challenges»)
- Os 21 especialistas revisaram a lista inicial, e os autores a refinaram com base nos comentários. (p. 7: «To refine the initial list, 21 domain experts reviewed these challenges»)
- A associação dos desafios com as instituições foi validada em sessões de revisão com especialistas. (p. 9: «The mapping was validated during expert review sessions»)

### Subpergunta 6: lacunas

- Os autores planejam priorizar desafios por etapa do ciclo de vida dos dados. (p. 10: «Future research will build on this foundation by prioritizing challenges across data lifecycle stages»)
- A taxonomia tem poucas ligações com compromissos comuns de IA responsável, o que limita seu uso imediato como ferramenta diagnóstica. (p. 10: «Consequently, it has limited connections to common responsibility commitments, which limits its immediate use as a»)

### O que foi medido

- estudos incluídos na revisão sistemática, após triagem e leitura completa: 43 (literatura sobre desafios de IA e dados no setor público) (p. 4: «resulting in a final sample of 43 papers for further in-depth analysis»)
- especialistas que aceitaram participar do painel de validação: 21 (especialistas de vários países, a partir de mais de 30 candidatos convidados) (p. 5: «After approaching over 30 identified candidates, 21 agreed to participate»)

### Limites

- A revisão pode dar peso excessivo a contribuições conceituais e pouco peso às implementações práticas. (p. 10: «potentially overrepresenting conceptual contributions while underrepresenting practical implementations»)
- A taxonomia pode não cobrir todas as nuances de contextos do setor público e nacionais. (p. 10: «the taxonomy may not encompass all contextual nuances across public sector domains and national contexts»)
- Os autores dizem que a taxonomia precisa de mais testes empíricos para ser generalizada. (p. 10: «further empirical testing is needed to generalize its applicability»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
