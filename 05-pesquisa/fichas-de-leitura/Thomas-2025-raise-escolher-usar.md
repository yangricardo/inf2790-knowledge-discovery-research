---
titulo: "Ficha de leitura: Thomas et al. (2026), RAISE 3, escolher e usar ferramentas de IA"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Thomas et al. (2026), RAISE 3, escolher e usar ferramentas de IA"
description: "Terceira parte da série RAISE (Responsible use of AI in Evidence Synthesis, uso responsável de inteligência artificial, IA, na síntese de evidências): orientação \"viva\", em minuta, sobre escolher e…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://osf.io/download/kd9q5/"
  - resource: "https://doi.org/10.17605/OSF.IO/FWAUD"
  - resource: ../referencias-md/Thomas-2025-raise-escolher-usar.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Thomas et al. (2026), RAISE 3, escolher e usar ferramentas de IA

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://osf.io/download/kd9q5/](https://osf.io/download/kd9q5/) · **DOI:** [https://doi.org/10.17605/OSF.IO/FWAUD](https://doi.org/10.17605/OSF.IO/FWAUD)
>
> **Texto extraído:** [`referencias-md/Thomas-2025-raise-escolher-usar.md`](../referencias-md/Thomas-2025-raise-escolher-usar.md) (marker-fast; 44 páginas, 19 tabelas, 3 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Thomas-2025-raise-escolher-usar.pdf`, SHA-256 `04756de7909b…`
>
> **Palavras-chave** inferidas da leitura: síntese de evidências; seleção de ferramentas de IA; validação dentro da revisão; Study Within A Review; triagem priorizada; busca agêntica; Responsible Handover Framework; supervisão humana
>
> **Contribuição para a pesquisa:** Minuta de orientação (RAISE 3, versão 4.0, 2026) que classifica o uso de IA por tarefa de revisão em cinco níveis e dá um roteiro para avaliar ferramentas; a síntese entre estudos por LLM é dada como não aceitável. Serve ao desenho do processo; não traz experimento próprio, foca a síntese de evidências em saúde e os números citados são de terceiros. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Terceira parte da série RAISE (*Responsible use of AI in Evidence Synthesis*, uso responsável de inteligência artificial, IA, na síntese de evidências): orientação "viva", em minuta, sobre **escolher e usar** ferramentas de IA em revisões; está na pesquisa porque diz, tarefa por tarefa, que uso se aceita e sob que condição. O artigo v2 cita a série pela primeira parte (chave `thomas2026raise`), **não** este documento.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Responsible use of AI in Evidence Synthesis (RAISE 2026) 3: Living guidance for selecting and using AI evidence synthesis tools*. A autoria é remetida à da primeira parte (James Thomas e outros). Minuta, versão 4.0, de 23/09/2026; publicada no OSF (Open Science Framework) | `[V]` PDF p. 1; autoria por remissão |
| Link (DOI, arXiv ou página oficial) | [DOI 10.17605/OSF.IO/FWAUD](https://doi.org/10.17605/OSF.IO/FWAUD), o mesmo das três partes. O DOI vem do índice do repositório, não do texto do PDF | `[V]` `fontes.json` |
| PDF local | `../referencias-pdf/Thomas-2025-raise-escolher-usar.pdf` (sha256 no INDEX); 44 páginas. Lidas as páginas 1 a 37 e o apêndice (pp. 43-44); **não lidas** as referências (pp. 38-42). O ano no nome do arquivo (2025) difere do ano do documento (2026) | `[V]` PDF |
| Estado da evidência | minuta de orientação, sem revisão por pares indicada; licença não conferida `[NV]` | `[V]` PDF p. 1 |

## 2. O que foi avaliado

**Nenhum experimento próprio.** É orientação baseada em literatura de terceiros e no julgamento dos autores.

- **Série (p. 1):** a primeira parte traz recomendações para oito papéis; a segunda, como construir e avaliar ferramentas; esta, como escolher e usar. `[V]`
- **Como os autores julgam as ferramentas (pp. 3-4):** juntam a evidência de desempenho com a evidência "mecanística" (como a tecnologia funciona), porque as avaliações são poucas, pequenas e difíceis de sintetizar. `[D]` O texto não descreve busca sistemática da literatura. `[I]`
- **Cinco categorias de recomendação (p. 11, Tabela 1):** aceitável para uso; exige verificação humana; exige validação dentro da própria revisão, com limiar e referência de comparação definidos antes; uso exploratório e suplementar; não aceitável. `[V]`
- **Tabela por tarefa (pp. 12-19):** cruza a tarefa da revisão com a classe de tecnologia. `[V]` Exemplos:

| Tarefa e tecnologia | Recomendação | Onde |
|---|---|---|
| modelagem de tópicos para explorar e delimitar | aceitável | p. 12 `[V]` |
| formulação da pergunta com um modelo de linguagem grande (LLM, do inglês *large language model*) | verificação humana | p. 12 `[V]` |
| busca por agente | exploratório | pp. 13-14 `[V]` |
| estratégia de busca: por regras; por LLM ou agente | aceitável; exploratório | p. 13 `[V]` |
| tradução de consulta entre bases | verificação humana | p. 14 `[V]` |
| junção de registros repetidos por regras | aceitável, de preferência com os pares para conferência | p. 14 `[V]` |
| triagem priorizada: sem parada antecipada; com parada | aceitável; exige validação | p. 15 `[V]` |
| triagem e extração por LLM | exige validação | pp. 15-17 `[V]` |
| LLM sintetizando achados entre estudos | **não aceitável** | pp. 11 e 17 `[V]` |
| fluxo por agentes, autônomo, de ponta a ponta | não aceitável | p. 19 `[V]` |

- **Justificar e conduzir o uso (pp. 20-22):** a existência da IA não justifica o uso; o ganho de tempo pode não se confirmar; guardar o texto do *prompt* e a versão do modelo; algum tipo de validação é necessário para sistemas com LLM; um estudo dentro da revisão (SWAR, do inglês *Study Within A Review*) é uma opção; monitorar, auditar e registrar as lições. `[D]`
- **Avaliar a ferramenta (pp. 23-29):** cinco perguntas (finalidade, dados, validação, usabilidade, transparência), apoiadas no *Responsible Handover Framework* da Sense About Science; a decisão é prosseguir, prosseguir com mitigações ou não prosseguir; reavaliar quando mudarem ferramenta, modelo, *prompts* ou contexto. A responsabilidade final é de quem faz a síntese. `[V]`
- **Ética e lei (pp. 30-33):** proteção de dados, responsabilidade que não se transfere à ferramenta, direitos autorais no envio de textos e impacto ambiental. `[D]`

## 3. Os números e o que cada um mede

Todos os números de desempenho são **de estudos citados**, não medidos pelo documento.

| Número | O que mede (definição) | Condição | Onde (página) |
|---|---|---|---|
| menos de 40% e 94,5% | artigos relevantes achados pela Elicit e sensibilidade relatada para buscas tradicionais de revisão sistemática | uma comparação citada | p. 5 `[V]` |
| acima de 98 | sensibilidade relatada de ferramentas estabelecidas de junção de repetidos (o texto não escreve o sinal de porcentagem) | citação de terceiros | p. 5 `[V]` |
| 83% | avaliações do RobotReviewer que as pessoas aceitaram | uma avaliação citada | p. 8 `[V]` |
| 99% | revocação visada na calibração de um classificador de ensaios clínicos randomizados | decisão de uma comunidade da saúde | p. 21 `[V]` |
| 5 categorias | níveis de recomendação de uso | Tabela 1 | p. 11 `[V]` |
| 5 perguntas | domínios do roteiro de avaliação de ferramenta | Figura 1 | p. 24 `[V]` |

### Figuras e tabelas em imagem (lidas na imagem)

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![roteiro](../referencias-md/imagens/9d2843006b6846c5.png)](../referencias-md/imagens/9d2843006b6846c5.png) | 24 | `9d284300` | Figura 1: as cinco perguntas, com itens de conferência, e as três decisões, para quem faz ou organiza a síntese | itens 1.1-1.4, 2.1-2.4, 3.1-3.5, 4.1-4.4 e 5.1-5.4; *Proceed*, *Proceed with mitigations*, *Do not proceed*; pergunta se a versão do modelo e o *prompt* estão registrados | a decisão e os sinais de parada estão na p. 29; a lista dos itens está sobretudo na imagem |
| [![apêndice, parte 1](../referencias-md/imagens/0a3477e5dfce49b0.png)](../referencias-md/imagens/0a3477e5dfce49b0.png) | 43 | `0a3477e5` | Apêndice: duas raias (quem sintetiza e equipe que desenvolve), perguntas 1 a 3 e a avaliação de risco A | 1.1-1.3, A.1-A.3, 2.1-2.5, 3.1-3.4.3; autonomia da ferramenta; desempenho ao menos igual ao do processo atual | parte das perguntas aparece no texto da seção 3 |
| [![apêndice, parte 2](../referencias-md/imagens/cc1cf6659ff32a00.png)](../referencias-md/imagens/cc1cf6659ff32a00.png) | 44 | `cc1cf665` | Apêndice: usabilidade, avaliação de risco B e transparência | 4.1-4.5, B.1, B.2, B.4, 5.1-5.5 | idem |

## 4. O que é comparado

- **Tarefas e classes de tecnologia** entre si, pela recomendação de uso (pp. 12-19). `[V]`
- **Uso exploratório ou suplementar × substituição do processo estabelecido** (p. 11). `[V]`
- **Triagem priorizada com e sem parada antecipada** (p. 15). `[V]`
- **Decisão de uma equipe × adoção por uma organização** (duas formas do roteiro, p. 23). `[V]`
- **Não há comparação medida** entre processos com e sem IA. `[I]`

## 5. Limites

**Declarados pelos autores:**

- É minuta e orientação viva; o quadro de ferramentas tem data (pp. 1 e 3). `[V]`
- As avaliações disponíveis são poucas, pequenas e difíceis de sintetizar (pp. 3-4). `[D]`
- Os métodos de validação dentro da revisão ainda estão em desenvolvimento (p. 11). `[V]`

**Achados na leitura:**

- A data do quadro se contradiz: o texto diz setembro de 2026 (p. 3) e a legenda da Tabela 2 diz fevereiro de 2026 (p. 12). `[V]`
- O foco é saúde e síntese de evidências; computação e engenharia de software não são o alvo. `[I]`
- As categorias saem do julgamento dos autores; não há método de consenso descrito neste documento. `[I]`
- Os destaques anunciam o relato transparente do uso (p. 2), mas não achamos seção própria sobre isso nas páginas lidas. `[I]`

## 6. O que o projeto usa

- **No artigo v2: nada deste documento ainda.** A [fundamentação](../publicacoes/latex/artigo-outlook-v2/sections/fundamentacao.tex) (linha 17) cita "as recomendações RAISE" pela chave da primeira parte. `[V]`
- **O que este documento acrescenta à primeira parte:** a recomendação tarefa a tarefa (pp. 12-19) e o roteiro de avaliação de ferramenta (pp. 23-29). O artigo **poderia citá-lo**, com chave própria. `[I]`
- **Onde caberia** `[I]`:
  - na [metodologia](../publicacoes/latex/artigo-outlook-v2/sections/metodologia.tex), ao dizer que o ASReview só ordena a leitura e que nenhum registro é excluído por IA (triagem priorizada sem parada antecipada, p. 15);
  - na junção de repetidos por regras, que guarda os pares para revisão manual (p. 14);
  - no uso de busca por agentes como complemento, nunca no lugar das buscas por fórmula (pp. 5 e 13-14).
- **Pergunta de processo** (rastreabilidade e reprodutibilidade, em [perguntas](../publicacoes/latex/artigo-outlook-v2/sections/perguntas.tex)): guardar *prompt* e versão do modelo e reavaliar quando mudarem (pp. 22 e 29). `[D]`
- **Subperguntas sobre papel humano, controles de qualidade e avaliação:** as cinco categorias dão um vocabulário para dizer quanto de verificação humana cada etapa pede (p. 11). `[I]`

## 7. O que não podemos afirmar

- Que as recomendações são um padrão aprovado: é minuta (p. 1). `[V]`
- Que um LLM pode triar ou extrair sem validação: o documento diz o contrário (pp. 11 e 15-17). `[V]`
- Que os números de desempenho foram medidos por esta orientação: são de estudos citados, que não lemos. `[NV]`
- Que as categorias valem para revisões em computação ou para o ciclo de curadoria de dados: o escopo é síntese de evidências. `[I]`
- Que aplicar o roteiro torna o uso seguro: o documento não mede o efeito do roteiro. `[I]`
- Que o processo deste repositório segue o RAISE: não foi conferido item a item. `[I]`

## 8. Cálculos e leituras nossas (`[I]`)

Não há contas a refazer. Leitura nossa das etapas do projeto contra a tabela `[I]`:

| Etapa do projeto | Classe do documento mais próxima | Ressalva |
|---|---|---|
| junção por regras, com pares pendentes | aceitável (p. 14) | a regra do projeto não foi avaliada por sensibilidade |
| leitura priorizada, sem excluir | aceitável (p. 15) | vale enquanto não houver parada antecipada |
| agrupamento exploratório do corpus | aceitável para explorar (p. 12) | o experimento do projeto usa vetores e agrupamento, não conferimos se a classe é a mesma |
| fichas de leitura escritas por agente | entre exploratório e verificação humana (pp. 11 e 18) | o documento não tem uma linha para fichas |
| síntese entre estudos por LLM | não aceitável (pp. 11 e 17) | a síntese ainda não começou |

## 9. Referências cruzadas

- [RAISE 1, recomendações](Thomas-2025-raise-recomendacoes.md): a parte que o artigo cita. `[I]`
- [RAISE 2, construir e avaliar ferramentas](Thomas-2025-raise-construir-avaliar.md): onde está a validação dentro da revisão a que este documento remete (p. 11). `[V]`
- [Posição conjunta de Cochrane, Campbell, JBI e CEE](Flemyng-2025-posicao-ia-sintese.md): outra orientação sobre o mesmo uso. `[I]`
- [PRISMA 2020](Page-2021-prisma-2020.md): este documento lembra que ele pede relatar e justificar ferramentas de automação (p. 22). `[D]`
- [ASReview](Vandeschoot-2021-asreview.md): exemplo de ordenação da leitura por aprendizado ativo. `[I]`

## 10. Para o autor reler

1. Decidir se o artigo cita esta parte com chave própria (proposta de entrada no relatório de auditoria das citações). `[H]`
2. Corrigir o título deste estudo e o da segunda parte no índice de texto extraído: os dois aparecem com o título da primeira parte, porque compartilham o DOI. `[V]`
3. Ler a Tabela 2 inteira antes de citar uma recomendação, por causa das duas datas (pp. 3 e 12). `[I]`
4. Antes da triagem, decidir se alguma etapa com IA pede estudo dentro da revisão, com limiar fixado antes (pp. 11 e 22). `[H]`

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
