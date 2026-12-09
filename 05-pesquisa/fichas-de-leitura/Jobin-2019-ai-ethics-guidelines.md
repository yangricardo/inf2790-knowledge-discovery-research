---
titulo: Ficha de leitura: Jobin, Ienca e Vayena (2019), panorama global das diretrizes de ética em IA
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Jobin, Ienca e Vayena (2019), panorama global das diretrizes de ética em IA"
description: "Revisão de escopo (scoping review) de 84 documentos de princípios e diretrizes de ética em IA, publicada em 2019."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/1906.11668"
  - resource: "https://doi.org/10.1038/s42256-019-0088-2"
  - resource: ../referencias-md/Jobin-2019-ai-ethics-guidelines.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Jobin, Ienca e Vayena (2019), panorama global das diretrizes de ética em IA

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/1906.11668](https://arxiv.org/pdf/1906.11668) · **DOI:** [https://doi.org/10.1038/s42256-019-0088-2](https://doi.org/10.1038/s42256-019-0088-2) · **Página do artigo:** [https://arxiv.org/abs/1906.11668](https://arxiv.org/abs/1906.11668)
>
> **Texto extraído:** [`referencias-md/Jobin-2019-ai-ethics-guidelines.md`](../referencias-md/Jobin-2019-ai-ethics-guidelines.md) (marker-fast; 42 páginas, 12 tabelas, 2 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Jobin-2019-ai-ethics-guidelines.pdf`, SHA-256 `55b194a22408…`
<!-- estudo:fim -->

Revisão de escopo (*scoping review*) de 84 documentos de princípios e diretrizes de ética em IA, publicada em 2019. A proposta a usa como evidência de que os princípios convergem só em parte e de que a distância até a implementação é reconhecida.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *The global landscape of AI ethics guidelines* (título do preprint: *Artificial Intelligence: the global landscape of ethics guidelines*). Anna Jobin, Marcello Ienca, Effy Vayena (ETH Zurique). *Nature Machine Intelligence* 1(9):389-399, 2019 (online em 02/09/2019) | `[V]` PDF p. 1; Crossref |
| Link (DOI, arXiv ou página oficial) | [DOI 10.1038/s42256-019-0088-2](https://doi.org/10.1038/s42256-019-0088-2); [arXiv 1906.11668](https://arxiv.org/abs/1906.11668) | `[V]` Crossref e API do arXiv, 2026-11-13 |
| PDF local | `../referencias-pdf/Jobin-2019-ai-ethics-guidelines.pdf` (sha256 no INDEX). É a versão de autor ("Preprint version", p. 1), 42 páginas; a paginação **não** coincide com a do periódico | `[V]` |
| Estado da evidência | Artigo revisado por pares; a cópia local é preprint. O objeto analisado é literatura cinzenta (p. 17) | `[V]` |

## 2. O que foi avaliado

- **Tarefa:** mapear e analisar o corpus de princípios e diretrizes éticas para IA e verificar se há convergência global. Método: *scoping review* de literatura cinzenta, com protocolo adaptado do PRISMA (pp. 18-19). `[V]`
- **Corpus:** 84 documentos. Busca em três estratégias: (i) quatro páginas-índice (*link hubs*), com 68 fontes, das quais 30 elegíveis (27 sem duplicatas); (ii) busca no Google em navegação privada com seis expressões, seguindo os 30 primeiros resultados e, só para princípios, até o 200º (1.020 links), o que rendeu 10 + 3 + 15 fontes novas; (iii) encadeamento de citações (17 fontes); mais 12 documentos novos até 23/04/2019 (pp. 18-19). `[V]`
- **Critérios:** idiomas inglês, alemão, francês, italiano e grego; emissor institucional; menção explícita a IA; postura ética normativa (pp. 19-20). `[V]`
- **Codificação:** NVivo. No primeiro ciclo **um** pesquisador codificou todo o texto relevante, com 3.457 códigos, dos quais 1.180 sobre princípios; o mapeamento de códigos em duas rodadas de temas foi feito por dois pesquisadores (p. 20). O texto não relata medida de concordância entre codificadores. `[V]`
- **Resultado do método:** 13 categorias, duas fundidas, resultando em 11 princípios (p. 20). Sem modelo de linguagem, sem execuções repetidas: é análise de conteúdo.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 84 | Documentos elegíveis, sem duplicata, que trazem princípios ou diretrizes éticas para IA. É contagem de **documentos**, não de organizações | Literatura cinzenta, busca encerrada em 23/04/2019 | p. 3; Fig. 2, p. 19 |
| 73/84 transparência | Documentos em que aparece ao menos um código da família "transparência" (explicabilidade, interpretabilidade, comunicação, divulgação, *showing*) | Tabela de 11 princípios | Tab. 2, p. 7 |
| 68/84 justiça e equidade | Idem, para a família que inclui viés, não discriminação, inclusão, reversibilidade, reparação (*remedy*, *redress*) e contestação (*challenge*) | Idem | Tab. 2, p. 7 |
| 60/84 não maleficência; 60/84 responsabilidade | Idem. Responsabilidade agrupa *responsibility*, *accountability*, *liability* e agir com integridade | Idem | Tab. 2, p. 7 |
| 47/84 privacidade | Idem | Idem | Tab. 2, p. 7 |
| 41/84 beneficência; 34 liberdade e autonomia; 28 confiança; 14 sustentabilidade; 13 dignidade; 6 solidariedade | Idem. Nenhum princípio aparece em todos os documentos | Idem | Tab. 2, p. 7 |
| 88% | Parcela dos 84 documentos publicada depois de 2016 | Dados do material suplementar (não incluído no PDF) | p. 3 |
| 19 (22,6%) empresas; 18 (21,4%) agências governamentais; 9 (10,7%) instituições acadêmicas | Distribuição dos 84 por tipo de emissor | Há 4 documentos de emissores mistos e 4 não classificados | p. 3 |
| EUA 20 (23,8%); Reino Unido 14 (16,7%); UE 19 | Distribuição por país do emissor | África e América do Sul não aparecem a não ser por organizações internacionais | p. 5; Fig. 1, p. 6 |
| 3.457 códigos; 1.180 sobre princípios | Volume de codificação do primeiro ciclo | Um codificador | p. 20 |

## 4. O que é comparado

Não há condições experimentais. Compara-se a **frequência** com que famílias de termos aparecem nos 84 documentos e, em análise temática, **como** cada princípio é interpretado, justificado, aplicado e implementado (pp. 7-13). O que **não** muda: todos os documentos pesam igual, independentemente de extensão, autoridade ou ênfase, e um documento pode contar para vários princípios. `[V]`

## 5. Limites declarados pelos autores

- Literatura cinzenta é menos replicável que busca em bases acadêmicas; mitigado com protocolo de descoberta e elegibilidade testado em piloto (p. 17). `[V]`
- Possível viés para o inglês (p. 17) e sub-representação de África, América do Sul e Central e Ásia Central (pp. 5, 13). `[V]`
- Limites típicos de análise qualitativa de conteúdo; novos documentos podem ter saído depois da busca (pp. 17-18). `[V]`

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
