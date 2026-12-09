---
titulo: "Ficha de leitura: Baldassarre et al. (2024), POLARIS, base de conhecimento para IA confiável"
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Baldassarre et al. (2024), POLARIS, base de conhecimento para IA confiável"
description: "Relato de experiência que propõe o POLARIS, uma base de conhecimento por fase do ciclo de desenvolvimento para quatro princípios de IA confiável (explicabilidade, justiça, segurança e privacidade), e…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2402.05340"
  - resource: "https://doi.org/10.1145/3644815.3644947"
  - resource: ../referencias-md/Baldassarre-2024-polaris.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Baldassarre et al. (2024), POLARIS, base de conhecimento para IA confiável

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2402.05340](https://arxiv.org/pdf/2402.05340) · **DOI:** [https://doi.org/10.1145/3644815.3644947](https://doi.org/10.1145/3644815.3644947) · **Página do artigo:** [https://arxiv.org/abs/2402.05340](https://arxiv.org/abs/2402.05340)
>
> **Texto extraído:** [`referencias-md/Baldassarre-2024-polaris.md`](../referencias-md/Baldassarre-2024-polaris.md) (marker-fast; 11 páginas, 5 tabelas, 2 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Baldassarre-2024-polaris.pdf`, SHA-256 `7142745b5e14…`
>
> **Palavras-chave** declaradas pelo artigo: Artificial Intelligence; Software Engineering; Trustworthy AI; Knowledge Base; Framework
<!-- estudo:fim -->

Relato de experiência que propõe o POLARIS, uma base de conhecimento por fase do ciclo de desenvolvimento para quatro princípios de IA confiável (explicabilidade, justiça, segurança e privacidade), e a aplica em um projeto industrial de visão computacional; está na proposta como o trabalho que mais se aproxima de "práticas por fase do ciclo", e é o único dos lidos em que os próprios autores dizem faltar orientação para LLM. Tem o prof. Marcos Kalinowski como coautor.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *POLARIS: A Framework to Guide the Development of Trustworthy AI Systems*. Maria Teresa Baldassarre, Domenico Gigante, Marcos Kalinowski e Azzurra Ragone. *CAIN 2024* (IEEE/ACM 3rd International Conference on AI Engineering, Software Engineering for AI), pp. 200-210, 14/04/2024. Cópia: arXiv v1, 08/02/2024, 11 páginas, versão dos autores | `[V]` PDF p. 1; Crossref (10.1145/3644815.3644947); arXiv |
| Link (DOI, arXiv ou página oficial) | [DOI 10.1145/3644815.3644947](https://doi.org/10.1145/3644815.3644947); [arXiv 2402.05340](https://arxiv.org/abs/2402.05340); repositório aberto citado no PDF (GitHub, CC-BY 4.0; p. 10, ref. [39]), não acessado | `[V]` Crossref e arXiv (2026-11-13); GitHub `[NV]` |
| PDF local | [PDF original](https://arxiv.org/pdf/2402.05340) (cópia local, fora do git: `05-pesquisa/referencias-pdf/Baldassarre-2024-polaris.pdf`) (sha256 no [INDEX](../referencias-pdf/INDEX.md)) | `[V]` |
| Estado da evidência | Anais revisados por pares (relato de experiência); a cópia é a versão dos autores, antes da publicação | `[V]` |

## 2. O que foi avaliado

Duas coisas distintas `[V]`:

1. **A base empírica do desenho.** (a) Um mapeamento anterior de 138 frameworks de IA confiável (Barletta et al. 2023; p. 4); (b) um questionário e entrevistas com 34 praticantes de 45 contatados, usando conveniência (p. 4); e (c) a seleção de fontes de conhecimento: três fontes primárias (uma por tema) e 10 candidatas adicionais, das quais quatro foram incorporadas, chegando a 7 fontes no total (pp. 5-6, Tabela 2) `[V]`.
2. **A aplicação do POLARIS em um caso industrial** (seção 5, pp. 7-9): uma PME de TI desenvolveu, para um órgão público, uma aplicação de reconhecimento de imagem e detecção de objetos por aprendizado profundo, em infraestrutura própria, que só sugere decisões a um operador humano (sistema de apoio à decisão). Seis pessoas usaram o POLARIS em fases distintas do ciclo (analista de negócio, engenheiro sênior de software e dados, desenvolvedor júnior, especialista em cibersegurança e DevOps, engenheiro de garantia de qualidade e engenheiro de TI), com **pensamento em voz alta concorrente**, notas do pesquisador, análise qualitativa e verificação com os participantes (*member checking*) (pp. 7-8) `[V]`. A pergunta de pesquisa é se o POLARIS ajuda partes interessadas diferentes a lidar com desafios de IA confiável em todas as fases (p. 7) `[V]`.

Não há medida quantitativa de eficácia do framework, nem comparação com uma condição sem POLARIS `[V]`.

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 138 | Frameworks de IA confiável (literatura acadêmica e cinzenta) analisados em trabalho anterior | Base do diagnóstico de lacuna | p. 4 `[V]` |
| 55,2% e 5,7% | Parcela dos 138 que dá suporte **só** à fase de elicitação de requisitos e parcela que cobre **todas** as fases do SDLC | Mapeamento anterior | p. 4 `[V]` |
| mais de 80% | Frameworks sem nenhuma ferramenta; quando há, é dirigida a não técnicos | Mapeamento anterior | p. 4 `[V]` |
| 45,1% | Frameworks que tratam os quatro princípios (15,5% tratam um só e 15,5% tratam dois) | Mapeamento anterior | p. 4 `[V]` |
| 34 de 45 | Praticantes contatados que completaram o questionário | Conveniência | p. 4 `[V]` |
| 58,8%; 64,7%; 47,1%; 29,4%; 20,6% | Praticantes que tratam privacidade; que tratam ao menos um princípio em projeto, desenvolvimento, teste e implantação | Questionário | p. 4 `[V]` |
| 50%, 35%, 15% | Não tentaram corrigir o problema; trataram diretamente; passaram a terceiros | Após descobrir problema | p. 4 `[V]` |
| 58,3% e 50% | Razões para não corrigir: tempo demais; queda provável de desempenho | Mesma base do artigo EASE | p. 4 `[V]` |
| 82%, 92%, 91%, 70% | Respostas **positivas** à utilidade de: ferramenta que gera explicação do modelo (82%); boas práticas que guiem o time no SDLC (92%); monitoramento após a liberação (91%); "livro de conhecimento" de problemas e soluções (70%) | Ferramentas hipotéticas | pp. 4-5 `[V]` |
| 7 | Fontes de conhecimento que compõem o POLARIS | Resultado da seleção | pp. 5-6, Tabela 2 (p. 6) `[V]` |
| 4 | Princípios (privacidade, segurança, justiça, explicabilidade), cada um em planilha com 6, 6, 5 e 5 colunas | Estrutura do POLARIS | p. 6 `[V]` |
| 6 | Participantes do estudo de caso | Aplicação industrial | p. 7 `[V]` |
| 10 | Mudanças descritas no POLARIS depois do caso (filtros, revisão de fases, remoção de padrões e de diretrizes de governança, redundâncias, ferramentas etc.) | Lista da seção 5.2 | pp. 8-9 `[V]` (contagem nossa dos itens) |

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Cada imagem foi aberta em tamanho cheio. `[V]` é o que está impresso nela (os rótulos estão em inglês, como no original); `[I]` é leitura nossa. O código entre crases são os 8 primeiros caracteres do arquivo da imagem. As duas imagens são recortes de planilhas do POLARIS, sem título nem legenda dentro da imagem, e não trazem número de dado.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Recorte de planilha, 5cc539ee](../referencias-md/imagens/5cc539ee844c11b2.jpg)](../referencias-md/imagens/5cc539ee844c11b2.jpg) | 7 | Recorte de planilha, `5cc539ee` | Planilha com seis colunas e duas linhas de exemplo. Cada cabeçalho de coluna tem ícone de filtro e a coluna da fase tem lista suspensa em cada linha | `[V]` Colunas: "SDLC Phase", "Threat", "Sub-Threat", "Description", "Vulnerability (consequence)", "Action". Linha 1: Design; Poisoning; Label modification; "An attack in which the attacker corrupts the labels of training data. This sub-threat is specific to Supervised Learning."; "Use of unreliable sources to label data"; ação "(Technical) Ensure reliable sources are used", com texto sobre a confiança nas fontes de dado rotulado. Linha 2: Development; "Failure or malfunction of ML application"; "Denial of service due to inconsistent data or a sponge example"; vulnerabilidade "Use of uncontrolled data"; ação "(Techincal) Control all data used by the ML model", com cinco itens de verificação (confiança nas fontes, integridade na cadeia de dado, formato e consistência, anomalias por revisão automática ou manual, confiança em quem emite o rótulo; o último está no limite inferior da imagem). `[I]` Pelas colunas de ameaça e pelo conteúdo, é a planilha do princípio segurança | O texto extraído não traz nada desta imagem. O texto corrido lista os filtros (princípio, ameaça ou subameaça, vulnerabilidade, fase do SDLC, tipo de dado, explicação local ou global) e a ficha já diz que há uma planilha por princípio |
| [![Recorte de planilha, 1576de8a](../referencias-md/imagens/1576de8ab28f0e56.jpg)](../referencias-md/imagens/1576de8ab28f0e56.jpg) | 7 | Recorte de planilha, `1576de8a` | Planilha com cinco colunas e duas linhas de exemplo, com os mesmos ícones de filtro e a lista suspensa de fase | `[V]` Colunas: "SDLC Phase", "Data type", "Local/Global Explanation", "Explanation Goal", "Action". Linha 1: fase RE; tipo de dado General; explicação Both; objetivo "Start considering Explainability from Req. Elicitation"; ação "Elicit also explainability requirements; examples are:" seguida de sete exemplos (comportamento exigido quando a previsão é inesperada; quando é esperada; diferenciar instâncias parecidas; aprender com a IA; melhorar o resultado previsto; comunicar com partes interessadas; gerar relatórios). Linha 2: Design; General; Both; objetivo "Have a clear idea about the desired explanation form"; ação sobre o desenho da explicação (como a interface final deve ser composta e como apresentar a informação). `[I]` As colunas "Data type" e "Local/Global Explanation" só aparecem nesta planilha, a de explicabilidade; as cinco colunas conferem com a contagem da seção 3 (planilhas de 6, 6, 5 e 5 colunas) | O texto extraído não traz nada desta imagem; o corpo lista os filtros, entre eles "Data type" e "Local/Global Explanation", sem mostrar uma planilha |

## 4. O que é comparado

Não há comparação controlada. O que se compara é a **versão inicial** do POLARIS com a revisada após o caso (por exemplo, a versão inicial era uma única planilha sem filtros, difícil de usar, e passou a uma planilha por princípio com lista suspensa de fase do SDLC; p. 8) `[V]`. O que não muda é o caso (uma só aplicação, uma só equipe) `[V]`.

## 5. Limites declarados pelos autores

- O primeiro lançamento cobre só quatro princípios; os demais (como responsabilidade) exigem atenção e entram em versões futuras, **se** validações adicionais confirmarem o interesse (p. 10) `[V]`.
- É uma primeira validação em um caso industrial; o plano é validar em mais casos, com melhor interface (conclusão, p. 10) `[V]`.
- A planilha é uma experiência de uso ruim e pode levar novos usuários a abandonar (p. 9) `[V]`.
- A fase de monitoramento é a de diretrizes menos concretas (p. 9) `[V]`.
- **Faltam diretrizes e ferramentas específicas para LLM**: a maior parte das fontes é anterior ao avanço recente dos LLM, e a equipe testada pretende usar LLM na próxima versão da aplicação (p. 9) `[V]`.
- Diretrizes de nível de política organizacional foram removidas, por não serem implementáveis por fase do SDLC (p. 8) `[V]`.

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
