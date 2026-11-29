---
titulo: "Hipótese 3: vocabulário bilíngue cruza mais palavras-chave"
trilha: PESQ
onda: 3
status: rascunho
atualizado: 2026-11-29
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Hipótese 3: vocabulário bilíngue cruza mais palavras-chave"
description: "Um vocabulário com rótulos e sinônimos em português e inglês, ligado ao glossário, alcança mais palavras-chave dos estudos do que as listas que já existem? [H]"
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-11-28
x-kdr-primeiro-commit: 11d8b08
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Hipótese 3: vocabulário bilíngue cruza mais palavras-chave

## Pergunta

Um vocabulário com rótulos e sinônimos em português e inglês, ligado ao glossário, alcança mais palavras-chave dos estudos do que as listas que já existem? `[H]`

## O que se sabe antes do teste

Cruzamento de 28/11/2026 por correspondência de texto (acentos ignorados, plural simples, expressão inteira), com um script descartável `[V]`:

| Lista | Termos | Palavras distintas alcançadas (de 858) |
|---|---|---|
| Glossário do projeto | 133 | 92 |
| Seis grupos de termos de busca (transcritos de slides de uma disciplina) | 177 | 81 |
| As duas juntas | | 157 |

O script do teste vai recalcular essa base, porque a transcrição e a normalização precisam ficar registradas.

## Critério (escrito em 28/11/2026)

1. Alcance acima do da união atual, medido pelo mesmo script.
2. Pelo menos 90% de acerto em 30 casamentos sorteados e julgados pelo autor.

## Como testar

`_rotinas/experimentos/`: normalização fixada, casamento por sinônimo, amostra sorteada com semente registrada.

Detalhes registrados em 28/11/2026, antes de executar:

- **Entradas congeladas** no commit `db5e94e`: o [índice dos estudos](../referencias-md/indice.json) e o [glossário](../../01-visao-geral/glossario.md).
- **Palavras dos estudos:** as declaradas e as inferidas, distintas depois de normalizadas.
- **Normalização e casamento**, iguais aos do cruzamento anterior: sem acentos, minúsculas, pontuação vira espaço, plural simples cortado em palavras com mais de três letras; um termo casa quando uma variante com mais de duas letras é igual à palavra do estudo ou aparece nela como expressão inteira.
- **Base de comparação:** os termos do glossário e os dos [seis grupos de busca](../vocabulario/grupos-de-busca.toml), recalculada pelo mesmo script (o valor anterior é 157 de 858).
- **Vocabulário em teste:** a base mais os rótulos em português e inglês e até quatro sinônimos de cada termo, propostos pelo `gemma3:12b` local, temperatura 0 e semente 7. O modelo recebe só o termo, a definição do glossário ou o nome do grupo; **não recebe as palavras dos estudos**. Nada é editado à mão antes da medida; todos os termos entram como candidatos.
- **Amostra do critério 2:** 30 casamentos **novos** (palavra que o vocabulário alcança e a base não), sorteados com a semente 20261128. É mais exigente que sortear entre todos os casamentos. Certo: a palavra do estudo trata do conceito do termo.
- **Ressalva:** o assistente já tinha visto a lista de palavras dos estudos; por isso os sinônimos vêm do modelo local, e não dele.

## Resultado (executado em 28 e 29/11/2026)

O `gemma3:12b` respondeu os 306 termos, todos em JSON válido `[V]` ([propostas](resultados/03-propostas.jsonl)). A geração foi interrompida no 65º termo para liberar disco e retomada com os mesmos parâmetros; cada termo é uma chamada independente. O [vocabulário](../vocabulario/vocabulario.toml), com 306 candidatos, passou pelo leitor e pelo `zod` `[V]`.

| Medida (de 858 palavras distintas) | Alcance |
|---|---|
| Base: glossário | 92 |
| Base: grupos de busca | 81 |
| Base: as duas | 157 |
| Vocabulário em teste (união com a base) | 307 |

São 150 palavras a mais, em 225 casamentos novos `[V]` ([dados](resultados/03-alcance.json)).

| Critério | Resultado | Atendido |
|---|---|---|
| 1. Alcance acima da base | 307 contra 157 | **sim** |
| 2. 90% de acerto em 30 casamentos | 26 de 30 certos (87%), julgados pelo autor em 29/11/2026 ([amostra](julgamentos/h3-amostra.toml)) | **não** |

**Onde errou.** Os quatro casos errados vêm de dois sinônimos genéricos propostos pelo modelo `[V]`: "taxonomia" (três casos, nos termos "ontologia" e "ontology") e "dependências" (um caso, no termo "Linhagem") `[I]`.

**Limite.** Alcançar mais não quer dizer acertar mais: o critério 2 é o que decide se os sinônimos servem. Faltou um acerto para os 90%. Tirar esses sinônimos e recontar a mesma amostra não vale como teste: uma versão ajustada precisa de amostra nova.

Para repetir a medida e o cálculo do acerto da primeira rodada, com o vocabulário do commit `ebc896b`:

```bash
python3 -I _rotinas/experimentos/vocabulario_alcance.py
```

```bash
python3 -I _rotinas/experimentos/vocabulario_alcance.py --julgado
```

## Decisão

**Encerrada como não validada** pelo autor em 29/11/2026, depois das duas rodadas. O critério 1 (alcance) foi atendido; o critério 2 (acerto), em nenhuma delas.

- O vocabulário continua no site como **candidato**, e cada casamento passa a ser descrito como **assunto relacionado**, não como o mesmo conceito.
- Nada é portado ao repositório template.
- Não haverá terceira rodada de ajuste: a causa está no modo de casar texto.
- Caminho sugerido pelo autor, ainda sem teste: registrar, termo a termo, como cada estudo coletado o define ou contribui para ele, a partir da leitura dos artigos, com o grafo como índice `[H]`.

Antes disso, na primeira rodada, o autor tinha decidido ajustar e testar de novo.

## Segunda rodada (29/11/2026)

O ajuste e o critério foram aprovados pelo autor, na conversa, antes do sorteio; este registro foi gravado logo depois dele, sem mudança. O sorteio é determinístico (semente e vocabulário fixos).

**Ajuste,** decidido depois de conferir os estudos coletados sobre taxonomia e ontologia:

- "taxonomia", "vocabulário controlado", "modelo conceitual" e "representação do conhecimento" deixam de ser sinônimos de "Ontologia" e viram termos próprios, ligados por relações (`mais_amplo` e `relacionado`);
- o termo repetido "ontology" é juntado a "Ontologia";
- "indução taxonômica" passa a ter "aprendizado de ontologias" como mais amplo;
- "dependências" deixa de ser sinônimo de "Linhagem".

**Critério:** 30 casamentos novos que não foram julgados na primeira rodada, sorteados com a semente 20261129, sobre as mesmas palavras dos estudos. O autor marca cada um como **mesmo** conceito, **relacionado** (parte, mais amplo, mais específico ou associado) ou **outro** assunto. A meta é de pelo menos 90% de **mesmo** conceito (27 de 30); "relacionado" é relatado à parte e não conta. O critério 1 é medido de novo.

**Diferença para a primeira rodada:** lá o critério não dizia se uma relação de parte contava. As duas taxas não são comparáveis diretamente.

**Risco assumido:** outras palavras soltas continuam como sinônimos (a regra que as restringiria não foi adotada).

**Resultado** (julgado pelo autor em 29/11/2026) `[V]` ([amostra](julgamentos/h3b-amostra.toml), [dados](resultados/03b-rodada2.json)): o vocabulário revisto alcança 304 palavras contra 157 da base, com 216 casamentos novos, 190 deles não julgados antes.

| Critério | Resultado | Atendido |
|---|---|---|
| 1. Alcance acima da base | 304 contra 157 | **sim** |
| 2. 90% de **mesmo** conceito em 30 casamentos | 4 de 30 (13%); 25 relacionados; 1 de outro assunto | **não** |

**Leitura exploratória,** feita depois do resultado e sem valor de teste `[I]`:

- 25 dos 30 casamentos são o termo **dentro** de uma palavra-chave maior ("taxonomia de erros"), o que em geral nomeia algo mais específico;
- mesmo quando a palavra-chave inteira casa por um sinônimo proposto pelo modelo, só 1 de 4 foi o mesmo conceito ("rastreabilidade" ligada a "Proveniência", por exemplo, foi julgada relacionada);
- 29 dos 30 foram o mesmo conceito ou relacionado. Isso sugere que o casamento indica **assunto relacionado**, mas é uma hipótese nova, que precisaria de critério registrado antes e de amostra não julgada.

Para repetir o cálculo:

```bash
python3 -I _rotinas/experimentos/h3_rodada2.py --julgado
```

## Veja também

- [Caderno de experimentos](README.md)
- [Glossário](../../01-visao-geral/glossario.md)
