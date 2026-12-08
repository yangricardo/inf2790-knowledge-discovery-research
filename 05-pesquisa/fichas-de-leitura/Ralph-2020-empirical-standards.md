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

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
