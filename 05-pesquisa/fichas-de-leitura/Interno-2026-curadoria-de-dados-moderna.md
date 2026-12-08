---
titulo: Ficha de leitura: Interno (2026), Curadoria de Dados Moderna: nota interna de estado da arte
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Interno (2026), Curadoria de Dados Moderna: nota interna de estado da arte"
description: "Relatório interno de 25 páginas, sem autoria no PDF, que resume o estado da arte da curadoria de dados."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: ../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf
  - resource: ../referencias-md/Interno-2026-curadoria-de-dados-moderna.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Interno (2026), Curadoria de Dados Moderna: nota interna de estado da arte

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte:** PDF sem endereço para baixar de novo, versionado em [`referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf`](../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf)
>
> **Texto extraído:** [`referencias-md/Interno-2026-curadoria-de-dados-moderna.md`](../referencias-md/Interno-2026-curadoria-de-dados-moderna.md) (marker-fast; 25 páginas, 10 tabelas, 2 imagens)
<!-- estudo:fim -->

Relatório interno de 25 páginas, sem autoria no PDF, que resume o estado da arte da curadoria de dados. Está na pesquisa como mapa de termos e ferramentas para a curadoria assistida por IA (P3) e a governança da base de conhecimento (P4), **não como fonte primária**: é nota do projeto, não literatura.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Tipo, autoria, data e peso probatório | PDF de 25 páginas, sem autoria nem data impressa, gerado pelo Google Docs. Título interno: *Estado da Arte na Curadoria de Dados: Métodos, Tecnologias e Arquiteturas para Sistemas Analíticos e Inteligência Artificial*. Cita fontes de 2026 (p. 8, nota 91). O índice local o classifica como `Interno` e registra proveniência e autoria como não declaradas. **Peso:** nota do projeto, sem experimento próprio; tudo o que afirma e cita é `[D]` (declarado pelo documento, sem conferência na fonte) | `[V]` PDF pp. 1, 8 e 25; `[NV]` (quem escreveu e como) |
| PDF local | `../referencias-pdf/Interno-2026-curadoria-de-dados-moderna.pdf` (versionado, por não ter endereço para baixar de novo; sha256 no INDEX) | `[V]` |
| Fontes do documento | 91 itens numerados (pp. 20-25): artigos no arXiv e na PubMed, mas também blogues, páginas de fornecedores, agregadores (Semantic Scholar, ResearchGate) e arquivos de repositório comunitário; os itens 1, 2, 3 e 6 são a mesma obra, e os itens 60 e 66 a 72, outra | `[V]` PDF pp. 20-25 |

Lido o texto inteiro e o infográfico da p. 13, com os números conferidos no PDF; as fontes citadas não foram abertas (sem rede) `[NV]`.

## 2. O que foi avaliado

Não há avaliação nem experimento do próprio documento `[V]`. Ele contém, em ordem: IA centrada em dados (pp. 1-2); curadoria em escala web, FineWeb, Dolma e deduplicação exata, difusa e semântica (pp. 2-6); curadoria multimodal (pp. 6-7); ruído de rótulos e *Confident Learning* (pp. 7-9); curadoria online e agêntica (pp. 9-10); dados sintéticos e colapso de modelo (pp. 10-14); privacidade e desaprendizagem (p. 14); governança com *Data Mesh*, *Data Fabric* e *Data Lakehouse*, e contratos de dados no padrão ODCS (*Open Data Contract Standard*) com validação, linhagem e quarentena (pp. 14-19). As diretrizes finais (pp. 19-20) são `[D]`: auditar rótulos antes de mudar a arquitetura; manter uma fração verificada de dado humano (limiar de 10% citado) e verificadores sobre amostra sintética; adotar contrato de dados executável no portão de integração contínua.

## 3. Os números e o que cada um mede

| Número | O que mede | Quem originou (nota do documento) | Onde |
|---|---|---|---|
| 120 h para 7,5 h; US$ 4.320,00 para US$ 491,55; 16x | Deduplicação difusa de 8 TB do RedPajama v2: 256 núcleos de CPU contra 8 GPUs A100; custo e fator de velocidade | nota 21, arquivo `SKILL.md` de repositório comunitário, e não a documentação do fabricante | p. 4; lista p. 21 `[D]` |
| 50% | Fração das imagens do LAION com ao menos um duplicado semântico | artigo SemDeDup (nota 39) | p. 5 `[D]` |
| 0,70 para 0,83; 0,54 para 0,66 | F1 de uma tarefa de fala clínica, antes e depois da recalibração de rótulos | nota 49 | p. 8 `[D]` |
| 0,85 para 0,97; 0,80 para 0,94 | Precisão antes (rótulos ruidosos) e depois do método EBLA, com ruído de 15%/15% e de 30%/20% | nota 56 (PMC13653038) | p. 8; infográfico p. 13 `[D]` |
| 20 para 28 | Perplexidade no WikiText-2 após cinco épocas de treino recursivo sem dado humano | artigo de colapso de modelo (nota 66) | pp. 11-12 `[D]` |
| 99,9% | Exemplo de limiar de completude em contrato de dados de relato financeiro | nota 86 (blogue) | p. 17 `[D]` |

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Imagens abertas em tamanho cheio. `[V]` é o que está impresso na imagem; `[I]` é leitura nossa. Todos os números abaixo são os do infográfico, que o documento cita de fontes secundárias `[D]`.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Infográfico "Curadoria Rigorosa Eleva a Precisão Clínica Enq](../referencias-md/imagens/4a8699dc6f113aee.png)](../referencias-md/imagens/4a8699dc6f113aee.png) | p. 13 | Infográfico "Curadoria Rigorosa Eleva a Precisão Clínica Enquanto o Treino Sintético Recursivo Degrada a Perplexidade" (`4a8699dc`) | Página inteira com três gráficos de barras, uma caixa de destaque e um parágrafo de síntese | `[V]` Gráfico 1, "Escala de Grandes Corpora Abertos de Pré-Treino", em trilhões de tokens medidos com tokenizer GPT-2: FineWeb (v1.4 Total) 18.5 T; FineWeb (v1.0 Inicial) 15 T; Dolma 3 (OLMo 3) 9.3 T; FineWeb-Edu (Alto) 5.4 T; Dolma v1 3 T; FineWeb-Edu (Muito Alto) 1.3 T. Gráfico 2, "Recuperação de Desempenho com Curadoria e Adjudicação de Rótulos", pontuação de 0.0 a 1.0, antes (ruidoso) e depois (curado): Fala Clínica (F1 Binário) 0.70 e 0.83 (+19%); Fala Clínica (F1 Multiclasse) 0.54 e 0.66 (+22%); EBLA (ruído 15%/15%) 0.85 e 0.97 (+14%); EBLA (ruído 30%/20%) 0.80 e 0.94 (+17%). Caixa de destaque: com ruído de 30%/20%, o protocolo EBLA preserva precisão de 0,94, acima do Cleanlab em +0,04 (+4 p.p.). Gráfico 3, "Colapso de Modelo em Treino Sintético Recursivo (WikiText-2)", pontos de perplexidade (menor é melhor), eixo de 0 a 35: Modelo Base (dados humanos originais) 20 pts (Baseline); Treino Recursivo (5 épocas sintéticas, 0% humano) 28 pts (+40% degradação). O rótulo da segunda barra aparece cortado na imagem ("eino Recursivo"). `[I]` A mesma imagem imprime +19% e +22% sobre as barras e +13% e +12% no parágrafo de síntese; 0,13 e 0,12 são diferenças em pontos, e +19% e +22% são variações relativas | O texto extraído traz todos os números, mas fora do lugar: no Gráfico 1 lê "37" e "1.37" onde a imagem diz "3 T" e "1.3 T", e no Gráfico 2 mistura as barras de grupos diferentes (por exemplo "0.85 0.80" na mesma célula). A ficha (seções 3 e 8) já traz 0,70 a 0,83, 0,54 a 0,66, 0,85 a 0,97, 0,80 a 0,94, 20 a 28 e a diferença entre pontos e relativos; os seis volumes de corpora do Gráfico 1 só aparecem completos na imagem |
| [![Diagrama de arquitetura de dados (3749cd40)](../referencias-md/imagens/3749cd40c79a95cb.png)](../referencias-md/imagens/3749cd40c79a95cb.png) | p. 16 | Diagrama de arquitetura de dados (`3749cd40`) | Fluxograma em camadas, de cima para baixo, com setas e linhas tracejadas | `[V]` Camada Sociotécnica: Data Mesh, com Domínio de Negócio A, B e C. Portão de Contratos de Dados (ODCS v3.1.0), com três caixas em sequência: Esquema e Semântica, Regras de Qualidade e SLAs, Validação CI/CD e Quarentena; desta última sai uma seta vermelha para "Quarentena e Bloqueio de Erros". Camada de Inteligência: Data Fabric, com Metadados Ativos (DataHub / OpenMetadata) e Linhagem de Dados (OpenLineage / Marquez). Plataforma Física: Data Lakehouse (Apache Iceberg). Saídas: Consumo Analítico e Treino de IA. `[I]` Os três domínios alimentam o portão; só o que passa pelo portão segue para a camada de inteligência e para a plataforma; linhas tracejadas azuis sem legenda contornam as bordas esquerda e direita e ligam a plataforma e a camada de inteligência de volta aos domínios e ao portão | O texto extraído traz os nomes das camadas e das caixas, mas truncados em tabelas ("Q", "e oqueio") e sem as setas; a sequência no portão, a quarentena e as linhas tracejadas só aparecem na imagem. O texto corrido da p. 15 descreve o Data Mesh e o Data Fabric |

## 4. O que é comparado

**Tipos de método**, sem experimento próprio: deduplicação exata, difusa e semântica (p. 6); *Confident Learning* e EBLA (p. 8); *Data Mesh*, *Data Fabric* e *Data Lakehouse* (pp. 15-16). Cada comparação repete a de uma fonte citada `[V]`.

## 5. Limites declarados pelos autores

O documento não traz seção de limites nem descreve como as fontes foram buscadas e escolhidas `[V]` (ausência no texto). As reservas vêm das fontes: o *Data Mesh* deve ser evitado em organização pequena, com latência muito baixa ou com sistema monolítico integrado (p. 15); o EBLA supera o Cleanlab no ruído severo (p. 8) `[D]`.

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
