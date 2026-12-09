---
titulo: "Ficha de leitura: Liu et al. (2026), uso de skills por agentes em condições realistas"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: fichas de leitura
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Liu et al. (2026), uso de skills por agentes em condições realistas"
description: "Pré-publicação que mede quanto o ganho dado por skills (pacotes de instruções que um agente carrega quando precisa) cai quando o agente tem de escolher e procurar a skill num acervo grande;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2604.04323"
  - resource: ../referencias-md/Liu-2026-skills-na-pratica.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Liu et al. (2026), uso de skills por agentes em condições realistas

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2604.04323](https://arxiv.org/pdf/2604.04323) · **Página do artigo:** [https://arxiv.org/abs/2604.04323](https://arxiv.org/abs/2604.04323)
>
> **Texto extraído:** [`referencias-md/Liu-2026-skills-na-pratica.md`](../referencias-md/Liu-2026-skills-na-pratica.md) (marker-fast; 19 páginas, 8 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Liu-2026-skills-na-pratica.pdf`, SHA-256 `dd3c1ec25f25…`
>
> **Palavras-chave** declaradas pelo artigo: arXiv cs.CL · inferidas da leitura: recuperação de skills; busca agêntica; seleção de skills; refinamento de skills; acervo de skills; harness de agente; avaliação de agentes; Terminal-Bench
>
> **Contribuição para a pesquisa:** Mede, em tarefas de programação e terminal (84 do SkillsBench e 89 do Terminal-Bench 2.0, três modelos), como o ganho das skills cai quando o agente escolhe e busca num acervo de 34.198, e quando o refinamento recupera parte da perda. Não mede pesquisa bibliográfica nem custo, não relata incerteza e mistura o efeito do modelo com o do harness. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Pré-publicação que mede quanto o ganho dado por *skills* (pacotes de instruções que um agente carrega quando precisa) cai quando o agente tem de escolher e procurar a *skill* num acervo grande; está na pesquisa porque o artigo da disciplina a cita para dizer que o ganho das *skills* depende de curadoria e diminui em condições realistas.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autoria, veículo e ano | *How Well Do Agentic Skills Work in the Wild: Benchmarking LLM Skill Usage in Realistic Settings*. Yujian Liu, Jiabao Ji, Li An, Tommi Jaakkola, Yang Zhang e Shiyu Chang. Pré-publicação no arXiv, 2026; o PDF traz "Preprint. Under review." | `[V]` PDF p. 1 |
| Link | [arXiv 2604.04323](https://arxiv.org/abs/2604.04323); versão lida: v1, de 6 de abril de 2026 | `[V]` PDF p. 1 (identificador e versão) |
| Vínculos | UC Santa Barbara, MIT CSAIL e MIT-IBM Watson AI Lab | `[V]` PDF p. 1 |
| PDF local | `05-pesquisa/referencias-pdf/Liu-2026-skills-na-pratica.pdf`, 19 páginas (fora do git) | `[V]` |
| Código | os autores indicam um repositório público (`github.com/UCSB-NLP-Chang/Skill-Usage`); não foi aberto | `[D]` PDF p. 1 |
| Licença do artigo | não verificada | `[NV]` |
| Estado da evidência | pré-publicação; não declara revisão por pares concluída | `[V]` PDF p. 1 |
| Leitura | texto extraído lido por inteiro, com apêndices; números principais conferidos no PDF | `[V]` |

## 2. O que foi avaliado

**Pergunta.** O ganho das *skills* medido no SkillsBench se mantém quando o agente precisa escolher, buscar e adaptar *skills*? O SkillsBench é um conjunto de tarefas em que *skills* feitas sob medida para cada tarefa são postas direto no ambiente do agente. `[V]` pp. 1-2.

**Os três desafios que separam o ideal do realista** (p. 4) `[V]`:

- escolher qual *skill* carregar;
- achar a *skill* num acervo;
- adaptar uma *skill* genérica à tarefa.

**Material.**

- Acervo de *skills* coletadas de dois agregadores (skillhub.club e skills.sh), só com licença MIT ou Apache 2.0, sem as entradas com nome ou descrição vazios e sem repetidas por conteúdo. `[V]` p. 4.
- Tarefas do SkillsBench e do Terminal-Bench 2.0; este último não foi desenhado para *skills* e não tem *skills* curadas. `[V]` pp. 6 e 8.
- Três pares de modelo e *harness*: Claude Opus 4.6 com Claude Code, Kimi K2.5 com Terminus-2 e Qwen3.5-397B-A17B com Qwen-Code. Cada par faz a busca, a tarefa e o refinamento. `[V]` pp. 5-6.
- Cada tarefa roda em contêiner Docker e é julgada pelo verificador automático do conjunto. `[V]` p. 17.

**Busca de *skills*.** Compara busca direta (uma consulta) com busca agêntica (o agente reformula e inspeciona), por palavra, por sentido e híbrida, com e sem o conteúdo da *skill*. A métrica é a revocação entre os primeiros resultados (*Recall@k*), tendo as *skills* curadas como resposta certa. A busca foi medida só com o Claude. `[V]` pp. 4-5.

**Seis condições no SkillsBench** (p. 5) `[V]`:

1. *skills* curadas, com ordem de carregar todas;
2. *skills* curadas, o agente decide;
3. curadas mais distratoras;
4. recuperadas pelo agente de um acervo que inclui as curadas;
5. recuperadas de um acervo sem as curadas;
6. sem *skill* (linha de base).

**Refinamento** (pp. 7-8) `[V]`:

- *independente da consulta*: melhora cada *skill* antes, sem ver a tarefa;
- *específico para a consulta*: o agente tenta a tarefa, avalia a própria tentativa sem o verificador e compõe *skills* novas.

## 3. Os números e o que cada um mede

Onde há três valores, a ordem é Claude, Kimi, Qwen. A taxa de aprovação é a fração das execuções que passa no verificador.

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 34.198 | *skills* no acervo de busca | depois de filtrar e deduplicar | p. 4 `[V]` |
| 84 tarefas, 3 execuções | amostra e repetições por tarefa e condição | SkillsBench | p. 6 `[V]` |
| 89 tarefas | amostra | Terminal-Bench 2.0, todas | p. 8 `[V]` |
| 38,1 e 56,8 | *Recall@3*, em % | busca direta e agêntica com a mesma ferramenta semântica | p. 5, Tabela 1 `[V]` |
| 65,5 | *Recall@5*, em % | busca híbrida com o conteúdo, a adotada | p. 5, Tabela 1 `[V]` |
| 55,4; 38,5; 41,2 | taxa de aprovação, em % | curadas, carga forçada | p. 6, Figura 2 `[V]` |
| 51,2; 38,9; 31,6 | taxa de aprovação, em % | curadas, o agente decide | p. 8, Tabela 2 `[V]` |
| 43,5; 37,1; 33,7 | taxa de aprovação, em % | curadas mais distratoras | p. 6, Figura 2 `[V]` |
| 40,1; 33,5; 26,7 | taxa de aprovação, em % | recuperadas, acervo com as curadas | p. 8, Tabela 2 `[V]` |
| 38,4; 19,8; 19,7 | taxa de aprovação, em % | recuperadas, acervo sem as curadas | p. 8, Tabela 2 `[V]` |
| 35,4; 21,8; 20,5 | taxa de aprovação, em % | sem *skill* | p. 8, Tabela 2 `[V]` |
| 49% e 31% | trajetórias do Claude que carregam todas as curadas | sem e com distratoras | p. 6 `[V]` |
| 86% e 62% | trajetórias que carregam alguma *skill*, Kimi e Claude | curadas | p. 6 `[V]` |
| 16% | trajetórias do Claude que carregam alguma *skill* | recuperadas sem as curadas | p. 7 `[V]` |
| 48,2; 26,7; 30,8 | taxa de aprovação, em % | refinamento para a consulta, acervo com as curadas | p. 8, Tabela 2 `[V]` |
| 37,9; 23,1; 21,5 | taxa de aprovação, em % | refinamento para a consulta, acervo sem as curadas | p. 8, Tabela 2 `[V]` |
| 57,7; 46,6; 44,7 | taxa de aprovação, em % | Terminal-Bench 2.0, sem *skill* | p. 8, Tabela 2 `[V]` |
| 61,4; 50,6; 44,2 | taxa de aprovação, em % | Terminal-Bench 2.0, com *skills* recuperadas | p. 8, Tabela 2 `[V]` |
| 65,5; 56,2; 49,1 | taxa de aprovação, em % | Terminal-Bench 2.0, com refinamento para a consulta | p. 8, Tabela 2 `[V]` |
| 4,01; 3,83; 3,85 | cobertura média das *skills* recuperadas, de 1 a 5, julgada pelo GPT-5.4 | SkillsBench, acervo com as curadas | p. 9, Tabela 3 `[V]` |
| 3,49; 3,31; 3,39 | idem | SkillsBench, acervo sem as curadas | p. 9, Tabela 3 `[V]` |
| 4,02; 3,96; 4,08 | idem | Terminal-Bench 2.0 | p. 9, Tabela 3 `[V]` |

A extração não separou imagens deste estudo, e alguns valores da Figura 2 não saíram no texto extraído; foram conferidos na camada de texto do PDF. `[V]` p. 6.

## 4. O que é comparado

- Busca direta contra busca agêntica, em quatro variantes (p. 5) `[V]`.
- As seis condições de acesso às *skills*, contra a linha sem *skill* (pp. 5-6) `[V]`.
- Dois refinamentos contra as *skills* recuperadas sem refinar (p. 8) `[V]`.
- Três pares de modelo e *harness* (pp. 5-6) `[V]`.

**O que os autores concluem.**

- O ganho diminui à medida que as condições ficam mais realistas (pp. 1 e 6). `[V]`
- Sem as curadas no acervo, o Claude fica pouco acima da linha sem *skill*, e Kimi e Qwen ficam abaixo dela (p. 7). `[V]`
- O refinamento para a consulta recupera boa parte da perda quando as *skills* recuperadas têm relevância razoável, e não compensa a falta de *skills* relevantes (p. 10). `[V]`
- O refinamento para a consulta melhora 7 dos 9 casos da Tabela 2 (p. 8). `[V]`

## 5. Limites declarados pelos autores

O artigo não tem seção de limitações `[V]` (ausência no texto). No corpo, os autores registram:

- refinar todo o acervo antes custaria demais; o refinamento independente da consulta foi aplicado só às *skills* recuperadas (p. 7) `[V]`;
- o refinamento para a consulta é mais caro, porque exige uma tentativa completa por tarefa na hora do uso (p. 8) `[V]`;
- o Kimi não tem o refinamento independente da consulta, porque o Terminus-2 não suporta os subagentes necessários (p. 8) `[V]`;
- três tarefas do SkillsBench foram excluídas por problema de ambiente ou de verificador (p. 16) `[V]`;
- no Kimi, o refinamento para a consulta piora o resultado no SkillsBench com as curadas no acervo (p. 8) `[V]`.

## 6. O que o projeto usa

O projeto não registrou lacunas nem oportunidades; a ligação é com as perguntas do artigo da disciplina.

| Pergunta do artigo | O que o estudo oferece |
|---|---|
| Como construir e operar um processo de pesquisa apoiado por agentes de IA que permaneça rastreável e reprodutível? | aviso de que ter *skills* disponíveis não garante que o agente as carregue nem que o resultado melhore; vale para o *harness* do projeto como hipótese a medir `[I]` |
| Que arquiteturas passaram a sustentar o ciclo e o que orienta a escolha entre elas? | busca agêntica sobre um acervo de *skills* como peça de arquitetura `[I]` |
| Como se avaliam as soluções em cada período e com que evidências? | desenho com condições graduadas e linha sem *skill*, que o projeto poderia imitar para medir as próprias *skills* `[H]` |

**Onde o artigo da disciplina cita.** A frase em `anexos-processo.tex` (linha 13) confere. A frase em `fundamentacao.tex` (linha 54) exagera: a aproximação da linha sem *skill* ocorre quando as *skills* feitas para as tarefas saem do acervo, e é nessa condição que o refinamento quase não recupera. `[V]` pp. 7-8 e 10.

## 7. O que não podemos afirmar

- **Pesquisa bibliográfica.** As tarefas são de programação e terminal. Nada foi medido sobre busca, triagem, extração ou redação de pesquisa. `[V]` p. 10 (os autores falam em conjuntos de programação).
- **As *skills* deste repositório.** São poucas e escritas para ele; o estudo mede *skills* coletadas de agregadores e *skills* do SkillsBench. `[I]`
- **Modelo isolado do *harness*.** Cada modelo roda no seu *harness*; a diferença entre eles mistura os dois. `[I]`
- **Incerteza.** São três execuções por tarefa, sem intervalo de confiança, desvio ou teste estatístico no texto. Diferenças pequenas podem ser ruído. `[V]` p. 6 (três execuções); `[I]`.
- **Busca.** A revocação foi medida com um só modelo e toma as curadas como única resposta certa. `[V]` pp. 4-5; `[I]`.
- **Cobertura.** É julgada por um modelo de linguagem; não há validação humana relatada. `[V]` p. 9; `[I]`.
- **Custo.** Não há número de custo nem de tempo. `[V]` (ausência no texto).

## 8. Cálculos e leituras nossas (`[I]`)

Tudo nesta seção é conta nossa sobre a Figura 2 e a Tabela 2. `[I]`

- Ganho sobre a linha sem *skill*, em pontos percentuais (Claude, Kimi, Qwen):
  - carga forçada: +20,0; +16,7; +20,7;
  - curadas: +15,8; +17,1; +11,1;
  - recuperadas com as curadas no acervo: +4,7; +11,7; +6,2;
  - recuperadas sem as curadas: +3,0; −2,0; −0,8.
- Efeito do refinamento para a consulta, em pontos:
  - com as curadas no acervo: +8,1; −6,8; +4,1;
  - sem as curadas: −0,5; +3,3; +1,8.
- São 252 execuções por modelo e condição no SkillsBench (84 × 3). Três pontos equivalem a cerca de 8 execuções.
- A queda não é estritamente monotônica, apesar de o texto a chamar de consistente: no Qwen, as distratoras ficam acima das curadas; no Kimi, as curadas ficam acima da carga forçada.
- Leitura nossa: o resultado separa duas coisas que a frase do artigo junta. Escolher num acervo grande reduz o ganho. Não haver *skill* adequada quase o elimina.

## 9. Referências cruzadas

- [Texto do SkillsBench](../referencias-md/Li-2026-skillsbench.md): o conjunto de tarefas e o ganho em condição ideal, citado junto na mesma frase do artigo.
- [Texto sobre segurança de skills](../referencias-md/Liu-2026-seguranca-skills.md): o outro risco de acervos abertos, citado no mesmo parágrafo.
- [Ficha de Barbaste et al.](Barbaste-2026-harness.md): a *skill* como parte do *harness*.

## 10. Para o autor reler

1. Reescrever a frase de `fundamentacao.tex` (linha 54), dizendo que a aproximação da linha sem *skill* é a do acervo sem as *skills* feitas para as tarefas.
2. A versão lida é a v1. Não conferimos se há versão posterior ou publicada. `[NV]`
3. A licença do artigo não foi conferida. `[NV]`

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
- [PDF original](https://arxiv.org/pdf/2604.04323) (cópia local, fora do git: `05-pesquisa/referencias-pdf/Liu-2026-skills-na-pratica.pdf`) e [texto extraído](../referencias-md/Liu-2026-skills-na-pratica.md)
