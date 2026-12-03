---
name: auditar-referencias
description: "Use quando for conferir se as referências bibliográficas existem e estão certas (.bib do artigo LNCS e do relatório, referencias.bib, índice de PDFs): formato e chaves sempre; existência, título x registro do DOI e retratação com as ferramentas do Scholar Sidekick quando estiverem disponíveis."
---

# Auditar referências

Fabricação típica de IA: DOI real com título inventado. DOI que resolve **não** prova que a citação é verdadeira; só a comparação do título com o registro prova.

## Passos

1. **Formato e chaves (sempre, sem rede)**: `python3 -I _rotinas/coerencia.py --so referencias --tudo` (de `inf2790-knowledge-discovery-research/`). Confere chaves duplicadas, campos mínimos, formato de DOI e arXiv, `\cite{}` sem entrada no `.bib`, `referencias.md` x `referencias.bib` e, em `05-pesquisa/referencias-pdf/INDEX.md`, tamanho e sha256 de cada PDF.
2. **Existência (se as ferramentas do Scholar Sidekick estiverem disponíveis)**: use-as (conector Scholar Sidekick) e:
   - Em Claude Code: se as ferramentas estiverem adiadas, carregue-as com `ToolSearch`.
   - `auditBibliography` com o texto BibTeX do `.bib` do artigo, em `05-pesquisa/publicacoes/latex/`; **no máximo 25 entradas por chamada**, então divida o arquivo em lotes;
   - `verifyCitation` (uma citação por chamada) para cada entrada com veredito `mismatch`, `ambiguous` ou `not_found`; `checkRetraction` para as que serão citadas como evidência.
   Se a ferramenta responder que não há assinatura ou estiver ausente, diga isso: a verificação de existência fica **não feita** (`[NV]`), e a conferência manual no Crossref e no arXiv segue o procedimento de `referencias.bib`.
3. Entregue ao usuário uma tabela "chave | veredito | o que corrigir". Para PDFs, "arquivo | sha256 confere? | linha no INDEX?".
4. Corrija o `.bib` ou o índice **só com o OK do usuário**. Cite no artigo apenas obras conferidas e use as alegações das atas só na formulação corrigida de `05-pesquisa/verificacao-de-alegacoes.md`.

## O que NÃO fazer

- Nunca invente nem "complete de memória" DOI, arXiv, páginas ou autores; o que faltou fica ausente ou `[NV]`.
- Nunca troque o título de uma entrada para fazê-la passar na verificação; uma divergência de título é achado, não ruído.
- Nunca edite `.bib`, `INDEX.md` ou documentos sem mostrar a diferença e receber o OK; nunca faça commit.
- Nunca baixe, copie ou redistribua PDFs por conta própria; o `INDEX.md` diz de onde veio cada um.
