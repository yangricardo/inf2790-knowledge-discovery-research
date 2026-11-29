---
name: triar-em-dupla
description: "Use quando uma triagem de estudos ou de outros itens precisar de dois avaliadores: votos separados, piloto, concordância calculada por programa, desacordo decidido com motivo e limitação declarada quando houver um só avaliador."
---

# Triar em dupla

Dois avaliadores são duas pessoas. A sugestão de um modelo pode ordenar ou comentar, e fica registrada à parte. Tudo de dentro de `inf2790-knowledge-discovery-research/`. Nunca faça commit.

## Passos

1. **Critérios escritos antes**, no protocolo (skill `revisao-de-escopo`).
2. **Piloto** de 30 itens: cada avaliador vota sozinho, sem ver o voto do outro. Junte em CSV com as colunas `item`, `avaliador_a`, `avaliador_b`, guardando cada voto original.
3. `python3 -I _rotinas/concordancia.py VOTOS.csv --minimo 0.8`: sai o acordo, o kappa de Cohen (indefinido quando os dois usaram um só rótulo) e a lista de desacordos.
4. **Abaixo do mínimo:** reveja os critérios, registre a nova versão do protocolo e repita o piloto com itens novos.
5. **Desacordos:** os dois discutem; a decisão vai ao registro com motivo. Excluir exige motivo.
6. **Um só avaliador:** diga isso no relato, como limitação. Não há concordância a relatar.
7. **Relato:** itens, acordos, acordo, kappa e rodadas de piloto, inclusive as que não passaram.

## O que NÃO fazer

- Nunca mostre o voto de um avaliador ao outro antes dos dois terminarem.
- Nunca conte um modelo como segundo avaliador.
- Nunca altere um voto depois de ver a concordância; a decisão vai numa coluna nova.
- Nunca relate só o kappa, nem esconda um piloto que não passou.

## Origem e referências

Texto próprio; nada foi copiado.

| Fonte | O que veio dela |
|---|---|
| Diretrizes de uma disciplina, em slides `[D]` (registro fora do repositório) | piloto de 30 itens e acordo mínimo de 80% |
| Cohen, "A coefficient of agreement for nominal scales", 1960 `[NV]` (não passou por `novo-estudo`) | o kappa |
