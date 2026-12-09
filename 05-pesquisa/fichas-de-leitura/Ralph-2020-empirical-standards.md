---
titulo: Ficha de leitura: Ralph (2020), Empirical Standards: padrões de método para revisar pesquisa em engenharia de software
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Ralph (2020), Empirical Standards: padrões de método para revisar pesquisa em engenharia de software"
description: "Relatório de apresentação das Empirical Standards (padrões empíricos, versão 0.2.0): listas curtas de atributos que dizem o que se espera de cada tipo de estudo, para que autores e revisores…"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2010.03525"
  - resource: ../referencias-md/Ralph-2020-empirical-standards.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Ralph (2020), Empirical Standards: padrões de método para revisar pesquisa em engenharia de software

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2010.03525](https://arxiv.org/pdf/2010.03525) (endereço deduzido do número arXiv; o PDF de lá pode ser outra versão) · **Página do artigo:** [https://arxiv.org/abs/2010.03525](https://arxiv.org/abs/2010.03525)
>
> **Texto extraído:** [`referencias-md/Ralph-2020-empirical-standards.md`](../referencias-md/Ralph-2020-empirical-standards.md) (marker-fast; 20 páginas, 3 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Ralph-2020-empirical-standards.pdf`, SHA-256 `ba3bb87a00ac…`
>
> **Palavras-chave** inferidas da leitura: peer review; Structured Review; acceptable deviations; effect sizes; confidence intervals; Bayesian approach; random assignment; chain of evidence
<!-- estudo:fim -->

Relatório de apresentação das *Empirical Standards* (padrões empíricos, versão 0.2.0): listas curtas de atributos que dizem o que se espera de cada tipo de estudo, para que autores e revisores trabalhem com os mesmos critérios; a proposta o cita como base de rigor, e esta ficha mostra que o **PDF local não contém os padrões**, só o relatório que os apresenta.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Tipo de documento, autoria e data | Relatório programático e de governança, não estudo empírico. Força-tarefa de qualidade de artigos e revisão por pares da ACM SIGSOFT (sociedade de engenharia de software), editor Paul Ralph (Universidade Dalhousie, Canadá). Versão 0.2.0, 20 páginas. A capa traz "MARCH 4" **sem o ano**; os metadados do PDF registram criação em 2021-03-04 e título "Empirical Standards v0.20"; a chave do estudo, o INDEX e a bibliografia dizem 2020 | `[V]` PDF p. 1 e metadados; ano `[NV]` |
| Link (DOI, arXiv ou página oficial) | [arXiv 2010.03525](https://arxiv.org/abs/2010.03525); padrões em `github.com/acmsigsoft/EmpiricalStandards` (capa e p. 3), **repositório não aberto** | `[V]` citação; conteúdo `[NV]` |
| PDF local | `../referencias-pdf/Ralph-2020-empirical-standards.pdf` (sha256 no [INDEX](../referencias-pdf/INDEX.md)); o INDEX registra licença CC BY-NC-SA 4.0 | `[V]` |
| Peso probatório | Documento de proposta de uma comunidade: os benefícios são projeções ("deve produzir", "vai reduzir"), sem medida no PDF; o próprio texto diz que o efeito dos padrões precisa ser estudado (p. 14). Redação por mais de 40 especialistas, na descrição dos autores | `[D]` pp. 11 a 14 |
| O que o PDF **não** traz | Os padrões em si: o Padrão Geral, o de Experimento, o de Questionário, o de Estudo de Caso e o de Revisão Sistemática são só **nomeados** (pp. 4 e 5). Não há padrão para *design science*, artefato nem *benchmark*: as buscas por "design science" e "benchmark" no texto dão 0 resultados, e "artifact" aparece só no glossário e numa menção a selo | `[V]` busca no texto extraído e leitura |

## 2. O que o documento afirma, pede ou propõe

- **Problema.** A revisão por pares é imprevisível porque os revisores inventam critérios; "solidez" não diz o que vale para um experimento, um estudo de caso ou uma pesquisa por questionário (p. 3) `[D]`.
- **Proposta.** Um *empirical standard* é um documento público e curto que comunica o que se espera de um tipo de estudo; na prática, uma lista de verificação de uma página usada por autores e por revisores (pp. 3 e 4) `[V]`.
- **Três tipos.** O Padrão Geral (vale para toda pesquisa empírica), os padrões por método (Experimento com Participantes Humanos, Questionário, Estudo de Caso) e os suplementos para temas transversais (visualização, amostragem, concordância entre avaliadores, multimétodo) (pp. 4 e 5, 15 e 19) `[V]`.
- **Itens de cada padrão por método.** Nome, definição, aplicação, atributos específicos em três níveis, critérios gerais de qualidade, exemplos de desvios aceitáveis, antipadrões, críticas inválidas, leituras sugeridas, exemplares e notas. Os níveis: **essenciais** (sem justificativa convincente, o estudo não deve ser publicado em lugar nenhum), **desejáveis** e **extraordinários** (p. 4) `[V]`.
- **Duas regras para revisores.** "Seja flexível" (perguntar se o desvio faz sentido no contexto e se é fácil de corrigir) e "nenhum critério novo" (o que o padrão não lista não se cobra) (pp. 5 e 6) `[V]`.
- **Processo e governança.** Convocação de voluntários pela ACM SIGSOFT em 2018, líderes anunciados no encontro aberto do ICSE de maio de 2019, repositório aberto, mantenedores com doutorado e publicação recente na área, e um comitê gestor (pp. 6 e 7) `[V]`.
- **Modelos de adoção.** Acidental, parcial e total (revisão estruturada, com formulário dinâmico gerado dos padrões, dois revisores e decisão derivada das respostas) (pp. 7 a 10) `[V]`.
- **Base científica.** Uma medida por julgamento de especialista exige mais de um avaliador e uma estatística de concordância; a revisão tradicional não tem estrutura, e lista de verificação melhora consistência em outros campos (pp. 14 e 15) `[D]`.

## 3. Os números e o que cada um mede

Não há resultado experimental. A tabela lista as cifras e os termos do documento que a pesquisa pode precisar, com quem os originou.

| Número ou termo | O que é | Quem originou | Onde (página) |
|---|---|---|---|
| 3 tipos de padrão | Geral, por método e suplementos | Os autores | p. 4 `[V]` |
| 3 níveis de atributo | Essencial, desejável, extraordinário; só o essencial é condição necessária de publicação | Os autores | p. 4 `[V]` |
| 1 página | Tamanho de um padrão, como lista de verificação | Os autores (intenção) | p. 4 `[V]` |
| 2 regras para revisores | Ser flexível; não criar critérios novos | Os autores | pp. 5 e 6 `[V]` |
| Mais de 50 pessoas; primeiros 8 padrões | Voluntários da iniciativa; padrões postados na primeira rodada de comentários | Os autores | p. 6 `[V]` |
| Mais de 40 especialistas | Quem redigiu os padrões, segundo a seção de justiça e inclusão | Os autores | p. 14 `[V]` |
| 6 anos | Janela de publicação exigida de um mantenedor, além do doutorado | Os autores | p. 7 `[V]` |
| 3 modelos de adoção | Acidental, parcial e total | Os autores | pp. 7 a 10 `[V]` |
| 13 passos | Processo da adoção total (do conjunto de regras da revista à emissão do resumo, da lista de revisão ou do motivo da rejeição) | Os autores | pp. 9 e 10 `[V]` |
| 3 categorias de decisão | Revistas: rejeitar, convidar revisão, aceitar. Conferências: rejeitar, aceitar, aceitar e indicar a destaque | Os autores | Tabelas 1 e 2, pp. 8 e 9 `[V]` |
| 2 revisores, 3º condicional | Terceiro revisor só se os dois não chegarem a um limiar de concordância (que não precisa ser 100%) | Os autores | p. 9 `[V]` |
| 25 perguntas verdadeiro ou falso | Exemplo de formulário que "é estrutura", contra "escreva um ensaio" | Os autores (ilustração) | p. 15 `[V]` |
| Kappa de Cohen, alfa de Krippendorff | Estatísticas de concordância entre avaliadores, citadas como exemplo | Os autores | p. 15 `[V]` |
| Reprodutível; replicável | Reprodutível: terceiro refaz o resultado com os dados e o código originais. Replicável: coleta e análise repetidas por outro pesquisador com novos dados | Glossário dos autores | pp. 17 e 18 `[V]` |
| "Recuperável" | Estudo em que o leitor entende como e por que o trabalho foi feito | Glossário dos autores | p. 17 `[V]` |

## 4. O que é comparado

- **Revisão por ensaio livre e revisão estruturada por padrão.** É comparação argumentada, sem dados: o documento descreve a segunda como melhor em previsibilidade e carga de trabalho (pp. 9 a 13) `[D]`.
- **Os três modelos de adoção.** Acidental (cada revisor usa por conta própria), parcial (a revista recomenda e muda os campos de decisão) e total (formulário dinâmico e decisão derivada) (pp. 7 a 10) `[V]`.
- **Lista estática e formulário dinâmico.** A lista estática pode levar a rejeitar "sem pensar" um bom trabalho diferente; o formulário só abre perguntas de acompanhamento quando o revisor marca que falta um atributo essencial (p. 10) `[V]`.
- **O que não é comparado.** Nenhum estudo piloto, taxa de aceitação, concordância entre revisores ou tempo de revisão com e sem padrão aparece no PDF `[V]` (ausência no texto).

## 5. Limites que o próprio documento admite

- Os padrões "não são finais"; são documentos vivos, revisados por quem os usa (pp. 6 e 7) `[V]`.
- Podem levar a uma revisão superficial, rígida e de marcar caixas se mal implantados (p. 13); os autores respondem com perguntas de acompanhamento e exemplos de desvios aceitáveis `[V]`.
- Podem criar problemas não previstos; é preciso fazer pilotos em conferências e revistas e "estudar empiricamente" o efeito dos padrões (p. 14) `[V]`.
- Os passos de inclusão "provavelmente não bastam" para eliminar o viés (p. 14) `[V]`.
- Os padrões orientam o julgamento, não o substituem; palavras como "razoável" e "convincente" ainda exigem decisão humana, e a revisão não é automatizada (p. 13) `[V]`.
- **Não se destinam** a revisar estudos-piloto nem produção que não seja empírica; para pôsteres, artigos curtos e de *workshop* sugere-se reduzir a revisão (p. 5) `[V]`.
- Sem padrão específico para o método, o revisor lista os atributos essenciais por conta própria e usa o Padrão Geral; "não é o ideal" (p. 5) `[V]`.
- O sistema de revisão estruturada é um protótipo em construção (p. 13) `[V]`.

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

Versão 0.2.0 da proposta de padrões empíricos da ACM SIGSOFT, com um padrão por tipo de estudo para orientar autores e revisores e substituir o ensaio livre por revisão estruturada. O material é a própria proposta e a literatura sobre revisão por pares que ela cita, sem dados empíricos novos.

### Conclusões do estudo

- Os padrões facilitam uma transformação radical da revisão, de ensaio livre para avaliação estruturada. (p. 15: «They facilitate a radical transformation of peer review from a free-form essay to a structured»)
- Adotar padrões e revisão estruturada exige mudança radical, não incremental. (p. 16: «implementing empirical standards and structured review involves radical, not incremental, change.»)
- A revisão por pares é pouco confiável porque lhe falta estrutura. (p. 15: «Peer review is unreliable because it lacks structure.»)
- Os padrões não substituem o julgamento de especialistas por listas rígidas. (p. 4: «Empirical standards do not replace expert judgment with inflexible rubrics.»)

### Subpergunta 1: tarefas e automação

- O sistema monta automaticamente um formulário de revisão com os padrões relevantes, em vez de cada revisor escolhê-los. (p. 5: «A system will automatically assemble the relevant standards into a review form rather than each reviewer»)
- O sistema compila as respostas dos revisores e informa ao editor se o artigo atende às regras de aceite. (p. 9: «Rather, the system compiles the reviewers’ answers and tells the editor whether the paper meets the venue’s rules for acceptance,»)
- O sistema gera para o autor uma lista de verificação com os mesmos atributos que os revisores usarão. (p. 9: «The empirical standards system generates an author’s pre-submission checklist. The checklist contains the same attributes the reviewers will use to evaluate the paper.»)

### Subpergunta 2: arquiteturas

- O texto propõe árvores de decisão para tratar problemas importantes, mas fáceis de corrigir, nas revisões. (p. 10: «Decision trees can also help manage problems that are important but easily fixed in revisions.»)
- O texto propõe um formulário dinâmico que parece uma lista de verificação até o revisor apontar um atributo essencial ausente. (p. 10: «we propose a dynamic review form that looks like a checklist until the reviewer indicates that an essential attribute is missing, and then reveals diagnostic follow-ups.»)
- Segundo o texto, listas estáticas podem levar à rejeição irrefletida de pesquisas boas, mas um pouco diferentes. (p. 10: «The problem with static checklists is that they might encourage unthinking rejection of good research that is just a little bit different.»)

### Subpergunta 3: papel das pessoas

- O texto diz que os padrões não transformam revisores em robôs nem permitem automatizar a revisão. (p. 13: «Using Empirical Standards neither makes reviewers into robots nor enables automating the review process.»)
- Os mantenedores de cada padrão devem ser especialistas no tipo de pesquisa, para não aplicar normas de um estudo a outro. (p. 7: «Crucially, maintainers must be experts in that kind of research to avoid misapplying norms from one kind of study to a fundamentally different kind.»)
- Os revisores não discutem se o artigo deve ser aceito ou rejeitado. (p. 9: «Reviewers do not discuss whether to accept or reject the paper because they are not»)

### Subpergunta 4: qualidade e proveniência

- Segundo o texto, o sistema atual de revisão por pares é comprovadamente enviesado de muitas formas. (p. 14: «The current system of peer review is demonstrably biased in many ways.»)
- Os autores usam o GitHub para tornar transparentes todo feedback e todas as mudanças dos padrões. (p. 14: «we are using GitHub to make all feedback and changes transparent»)
- O glossário define estudo recuperável como aquele em que o leitor entende como e por que o trabalho foi feito. (p. 17: «Recoverability: A study is recoverable when readers can understand how the work was done and why it was done that way.»)

### Subpergunta 5: avaliação

- O texto diz que o impacto dos padrões ainda deve ser avaliado com projetos-piloto em conferências e periódicos. (p. 14: «To mitigate unknowns, we should conduct pilot studies at conferences and journals, and continually evaluate the ongoing impact of standards»)
- O texto afirma que os padrões podem e devem ser estudados empiricamente quanto ao efeito no processo de revisão. (p. 14: «We can and should empirically study how the standards affect the review process.»)
- Segundo o texto, a pesquisa empírica mostra de forma consistente que a revisão por pares é pouco confiável e ineficaz. (p. 3: «Empirical research consistently shows that peer review is unreliable and ineffective.»)

### Subpergunta 6: lacunas

- O texto admite que as medidas contra o viés provavelmente não bastam para eliminar o viés nos padrões. (p. 14: «These steps are likely insufficient to eliminate bias in the standards but are the best we could come up with.»)
- Segundo o texto, na adoção parcial, alguns revisores continuarão agindo por conta própria. (p. 9: «The main problem with this approach is that some reviewers will continue»)
- O texto aponta um problema mais difícil: revisores que querem rejeitar um artigo que cumpre os padrões. (p. 13: «The opposite problem is trickier. What if reviewers believe the paper should be rejected despite complying with the standards?»)

### Limites

- Os padrões, se mal aplicados, podem levar a uma revisão superficial e engessada. (p. 13: «Empirical standards, if implemented poorly, could lead to a superficial, inflexible, box-ticking approach to review.»)
- O custo principal é construir e manter os padrões e o sistema que gera os formulários de revisão. (p. 13: «The main cost of this project is building and maintaining the standards and the system that generates the review forms.»)
- Os padrões não são definitivos e precisam de revisão contínua. (p. 6: «The empirical standards are not final.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
