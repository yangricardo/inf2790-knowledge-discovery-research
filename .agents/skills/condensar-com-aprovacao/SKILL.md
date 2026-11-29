---
name: condensar-com-aprovacao
description: "Use quando for resumir ata, estudo, documento ou pesquisa para entrar num texto do projeto: separar o que é cópia da fonte do que é reformulação ou fusão, e só levar adiante o que o autor aprovar, trecho a trecho."
---

# Condensar com aprovação

Resumir muda o que a fonte diz com facilidade. Aqui, só cópia exata passa sem decisão; a rotina não julga se uma reformulação é fiel. Tudo de dentro de `inf2790-knowledge-discovery-research/`. Nunca faça commit.

## Passos

1. **Fonte em texto.** Estudo: o texto extraído; ata ou documento: o Markdown. Anote o caminho e as páginas.
2. **Proposta de resumo**, um trecho por linha, num arquivo fora do repositório.
3. `python3 -I _rotinas/condensacao.py FONTE RESUMO --json SAIDA.json`. Cada trecho sai como `cópia` ou `para aprovação`, com as frases da fonte mais parecidas.
4. **Mostrar e esperar.** Uma tabela: trecho, frases da fonte, o que mudou (palavra retirada, número, fusão, acréscimo), proposta. O autor decide trecho a trecho; sem resposta, fica fora.
5. **Aplicar** só o aprovado, com etiqueta de evidência; cópia entre aspas, curta, com a página. Anote quem aprovou e quando.
6. Se o resumo vira afirmação sobre um estudo, confira com `contrastar-estudo-e-relatorio`.

## O que NÃO fazer

- Nunca trate silêncio como aprovação.
- Nunca edite um trecho aprovado sem rodar a rotina de novo.
- Nunca tome "cópia" como "correto": a fonte pode estar errada ou fora de contexto.
- Nunca copie trecho longo de terceiros nem dado pessoal.

## Origem e referências

Texto próprio; nada foi copiado. A ideia de separar compressão de reformulação, com aprovação explícita, vem do que um relatório consultado descreve sobre o protocolo PEEL.

| Fonte | O que veio dela |
|---|---|
| PEEL, [arXiv 2606.04152](https://arxiv.org/abs/2606.04152) `[NV]` (conferido só que o artigo existe; o código relacionado é GPL-3.0) | a ideia de aprovar o que não é cópia |
