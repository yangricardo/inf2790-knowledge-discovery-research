---
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Conventions
title: "Convenções da documentação"
description: "Estas regras valem para todos os documentos de inf2790-knowledge-discovery-research/. O idioma é português do Brasil, com termos técnicos e nomes de código mantidos como no original."
tags: ["Documentação", "Convenções"]
x-kdr-criado: 2026-11-12
x-kdr-primeiro-commit: 7c9d55c
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Convenções da documentação

Estas regras valem para **todos** os documentos de `inf2790-knowledge-discovery-research/`. O idioma é português do Brasil, com termos técnicos e nomes de código mantidos como no original.

## 1. Fixação das fontes

Quando um documento cita código de outro repositório, a versão citada é fixada em [`_rotinas/repositorios.json`](_rotinas/repositorios.json). Os valores que vêm ali são exemplos: neste repositório não há projeto de código fixado.

## 2. Etiquetas de evidência

Toda afirmação factual termina com uma etiqueta. Sem etiqueta, a afirmação não pode ser usada em requisito, ADR ou proposta.

| Etiqueta | Significado |
|---|---|
| `[V]` | Verificado: lido no código/SQL/DDL no commit fixado, ou medido por comando reproduzível registrado em `_progresso/verificacoes.md`. |
| `[D]` | Declarado pela wiki, por uma ata ou por documento oficial, e não conferido no código. |
| `[I]` | Inferido a partir de evidências indiretas. Diga qual. |
| `[H]` | Hipótese a testar. |
| `[NV]` | Não verificado e não verificável agora (ex.: página atrás de captcha, `.pbix` indisponível). |


## 3. Links para o código

Vale quando um documento cita código de um repositório vizinho, aqui chamado de `projeto-fonte`.

- Use link relativo entre os repositórios; a quantidade de `../` depende da pasta do documento.
- Cite as linhas **no texto**, logo depois do link, na forma `(L48-77)`, e o símbolo entre crases, para o verificador de links confirmar que ele aparece na faixa.
- **Formato duplo.** Depois do link local vem o par do GitHub entre parênteses, com o commit fixado: o local serve a quem lê no editor, e o do GitHub, a quem lê no site.
- Faixas de linhas usam a numeração do editor. Em caso de dúvida, confira com `grep -n`.
- Nomes de arquivo novos são ASCII, em minúsculas, com hífens.

## 4. Links entre documentos

- Links relativos, sempre para arquivos existentes (os stubs garantem isso desde o início).
- Todo documento termina com a seção **Veja também**, com pelo menos dois vizinhos.
- Ao mencionar um módulo, fluxo, tabela com documento próprio, requisito, ADR ou diagrama, linke-o.

## 5. Front-matter obrigatório

```yaml
---
titulo: ...
trilha: PESQ             # área a que o documento pertence
onda: 1
status: stub            # stub | rascunho | em-revisao | completo
atualizado: AAAA-MM-DD
responsavel: quem escreve
---
```

Só marque `status: completo` quando o documento passou nas verificações da seção 9.

**Cabeçalho misto (Open Knowledge Format e Docusaurus).** Depois dos campos acima, cada documento (menos `atas/`, `_modelos/`, as pastas de agente (`.agents/`, `.claude/`, `.clinerules/`, `.github/`), `fontes-abertas/`, `referencias-md/`, `Home.md` e `Knowledge-Discovery-Research.md`) traz um bloco gerado, entre os comentários `# okf:inicio` e `# okf:fim`, escrito por `python3 -I _rotinas/gerar_cabecalhos.py --executar`; não o edite à mão. O bloco tem `type` (a única chave obrigatória do [Open Knowledge Format](https://github.com/open-knowledge-format/open-knowledge-format), v0.3), `title` (igual ao título `#` do documento, para o site não mudar de rótulo), `description` (primeiro parágrafo, até 200 caracteres), `tags` (nível e tipo; o site gera as páginas em `/tags/`), `sources` (nas fichas de leitura: o PDF e o texto extraído) e três chaves próprias do git, com o prefixo `x-kdr-`: `criado` (data do primeiro commit do arquivo, seguindo renomeações), `primeiro-commit` e `autores` (nomes, nunca e-mail). Autor e data da última alteração não são gravados, porque mudam a cada commit: o site lê a data do git no build (`showLastUpdateTime`). Divergência declarada: o `status` do projeto (`stub`, `rascunho`, `completo`) não é o do OKF (`draft`, `stable`, `deprecated`), e um leitor OKF trata `completo` como "não estável". Os `links` do cabeçalho (`sources`, `resource`) aceitam caminho relativo ou URL, como o OKF permite; os textos extraídos dos PDFs, em `05-pesquisa/referencias-md/`, trazem `resource` e `sources` apontando para o PDF original e para a ficha.

## 6. Identificadores

A lista de famílias de identificadores que a rotina confere, com o documento onde cada uma vive, é a tabela `FAMILIAS` de [`checar_ids.py`](_rotinas/checar_ids.py). Os caminhos de lá são os de uma estrutura de exemplo: ajuste a tabela quando criar os documentos. As mais usadas:

| Prefixo | Uso |
|---|---|
| `Lnn` | verificação registrada em [`_progresso/verificacoes.md`](_progresso/verificacoes.md) |
| `REQ-FR/NFR/PRV/DQ/GOV-nnn` | requisito |
| `ADR-nnnn`, `DDR-nnnn`, `RDR-nnnn` | decisão de arquitetura, de dados e de pesquisa |
| `CFL-nn` | conflito conceitual |
| `RSK-nn`, `OQ-nn` | risco e questão aberta |

Nunca reutilize nem renumere um identificador.

## 7. Segredos e dados pessoais

- **Nunca** escreva valores de segredos (senhas, tokens, chaves, strings de conexão com senha). Liste só o **nome** da chave e o `arquivo:linha`.
- Leia arquivos de configuração e `.env` apenas com comandos que mascaram valores, por exemplo `grep -nE '^[a-z_]+ *=' arquivo | sed -E 's/=.*/= <MASCARADO>/'`.
- **Nunca** copie dados pessoais reais (nome de pessoa física, documento, e-mail) para os documentos. Use exemplos sintéticos ou mascarados (`J*** S***`).
- Listas de nomes não entram nos documentos.
- **Exceção, decidida pelo autor em 08/12/2026:** a segunda versão do artigo da disciplina (as fontes em `05-pesquisa/publicacoes/latex/artigo-outlook-v2/` e o PDF) traz o nome dos quatro autores do Grupo 4, na capa e nas contribuições, sem e-mail nem outro dado pessoal.
- **Exceção, decidida pelo autor em 08/12/2026:** o acesso de leitura do site publicado (usuário e senha comuns) vai escrito na seção "Disponibilidade" da segunda versão do artigo e no formulário da disciplina, e portanto no repositório público. Vale só para esse acesso, que dá leitura do que o repositório já publica; se o site passar a ter conteúdo que não está no repositório, ou a permitir escrita, a senha é trocada e sai dos documentos.
- **Exceção, decidida pelo autor em 08/12/2026:** os e-mails impressos em publicações ficam nos textos extraídos, que seguem na íntegra (`pdf_para_markdown.py --manter-emails`).
- Comandos de verificação documentados não podem imprimir linhas de arquivos de dados (CSV, planilha): restrinja o `grep` com `--include` e use padrões específicos.

## 8. Diagramas

- Fonte em `diagramas/<nome>.puml`, sempre com `!include _skin.iuml` na primeira linha após `@startuml`.
- SVG renderizado em `diagramas/img/<nome>.svg`, embutido assim: `![Descrição](../diagramas/img/<nome>.svg)` seguido de `Fonte: [<nome>.puml](../diagramas/<nome>.puml)`.
- Renderize com `plantuml -tsvg -nometadata -o img diagramas/<nome>.puml`: sem `-nometadata`, o SVG leva embutida a fonte comprimida, que as buscas por texto não enxergam.
- Cada diagrama tem um título e uma legenda de uma linha dizendo a fonte da verdade (arquivo de código, imagem ou documento).

## 9. Verificações antes de `status: completo`

1. `plantuml -checkonly -failfast2 diagramas/<seus>.puml` sem erro.
2. Todos os links relativos resolvem; faixas de linhas existem; símbolos citados aparecem nelas.
3. Nenhum segredo, nenhum dado pessoal real.
4. Toda afirmação factual tem etiqueta; afirmações `[NV]` dizem por quê.
5. Seção **Veja também** presente.

## 10. Escopo de escrita

Os documentos são escritos só neste repositório. Repositórios vizinhos que eles citam são de leitura. Não faça commit.

## 11. Estilo

Tom técnico e direto; tabelas para comparações; sem emojis; siglas expandidas na primeira ocorrência de cada documento; números sempre com a forma de reproduzi-los (comando ou `arquivo:linha`).
