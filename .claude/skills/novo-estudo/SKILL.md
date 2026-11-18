---
name: novo-estudo
description: Use quando entrar um estudo novo na pesquisa (artigo, tese, relatório, documento oficial): baixar ou registrar o PDF com o link original, extrair o texto em Markdown (tabelas e imagens), avaliar se as imagens agregam conhecimento, escrever a ficha de leitura, anotar palavras-chave e contribuição, e ligar tudo ao índice, à bibliografia e aos documentos que o citam.
---

# Novo estudo: do PDF à ficha de leitura

O fluxo inteiro está descrito em [`05-pesquisa/fluxo-de-estudos.md`](../../../05-pesquisa/fluxo-de-estudos.md). Regra de fundo: **os documentos do projeto citam a ficha de leitura**, não o PDF nem o texto extraído. O PDF de terceiros fica na máquina do autor, fora do git (o manifesto `referencias-pdf/fontes.json` guarda o link original e o SHA-256); só ficam versionados os PDFs sem endereço para baixar de novo.

Tudo roda de dentro de `inf2790-knowledge-discovery-research/`, com `python3 -I`. Nunca faça commit (o autor faz os commits, um comando por vez, sem `--amend`).

## Passos

1. **Autorização e nome.** Baixar um PDF exige **autorização explícita do autor na conversa** (regra do projeto); se ele já tem o arquivo, peça o caminho e copie com `cp`. Escolha o nome `Autor-AAAA-assunto` (por exemplo, `Autor-2000-estudo-17`) e o papel do estudo no projeto (baseline, semente, contexto jurídico, método...). Se houver dúvida sobre a obra existir ou o título bater com o DOI, rode antes a skill `auditar-referencias`.
2. **Registrar o PDF.** `python3 -I _rotinas/fontes_pdf.py --adicionar URL --nome NOME --papel "..."` baixa, confere que o conteúdo começa com `%PDF`, grava em `referencias-pdf/`, acrescenta a linha ao `INDEX.md`, refaz o `fontes.json` e o bloco do `.gitignore` (o PDF novo nasce fora do git). Depois **confira e complete a linha do `INDEX.md`**: obra (autores, título, veículo, ano), identificador (DOI ou arXiv, com formato válido), licença (`[V]` se conferida na página ou no PDF, `[NV]` se não) e papel. Para PDF copiado de `~/Downloads` (sem URL), registre a origem na linha e rode `fontes_pdf.py --gerar`; ele fica versionado, porque não há de onde baixar de novo.
3. **Extrair o texto.** `python3 -I _rotinas/pdf_para_markdown.py --so NOME`: usa o Marker de `~/.venvs/marker` (tabelas em HTML, equações, marcas de página `url#page=N`); sem o venv, cai no `pdftotext`. Para um PDF em que as figuras importam, `--marker-modo balanced` (lento: cerca de 10 s por página). O texto sai em `referencias-md/NOME.md`; o índice (`indice.json`, README, bloco da ficha) é refeito sozinho. Abra o `.md` e confira: título, resumo, tabelas principais e se há texto de verdade (PDF escaneado precisa de OCR).
4. **Avaliar as imagens.** As imagens vão para `referencias-md/imagens/` deduplicadas, mas **nem toda imagem agrega conhecimento**. Gere a folha de contato: `~/.venvs/marker/bin/python -I _rotinas/avaliar_imagens.py --folhas --saida <pasta fora do repositório> --so NOME --so-nao-avaliadas`, abra o PNG com `Read` e dê um veredito por imagem (`alto`: gráfico de resultado, diagrama de arquitetura ou de método, tabela fotografada, captura de interface que o projeto usa; `medio`: ilustração útil, mas o texto já diz o essencial; `baixo`: marginal; `descartar`: logo, foto, ícone, fundo, decoração). Grave o JSON `[{"sha": "<arquivo ou 16 hex>", "valor": "...", "tipo": "...", "motivo": "..."}]` com `--registrar` e rode `--aplicar --executar`; o que for `descartar` sai da pasta e do `.md` e não volta numa reconversão. Em caso de dúvida, mantenha como `baixo`.
5. **Escrever a ficha.** Em `05-pesquisa/fichas-de-leitura/NOME.md`, a partir do **modelo** do [README das fichas](../../../05-pesquisa/fichas-de-leitura/README.md) (10 seções: identificação, o que foi avaliado, os números e o que cada um mede, o que é comparado, limites, o que o projeto usa, o que não podemos afirmar, cálculos nossos `[I]`, referências cruzadas, para o autor reler). Leia **o texto extraído** (`referencias-md/NOME.md`, com a página de cada trecho), e use as etiquetas `[V]` (conferido no texto, com página), `[D]` (declarado pelos autores), `[I]` (inferência nossa) e `[NV]`. Cite número só com a página e a condição em que foi medido; trecho literal só curto, com fonte. Não escreva dentro do bloco `<!-- estudo:inicio -->` (é gerado). Acrescente a ficha ao README das fichas, na seção temática certa.
6. **Anotar.** Rode a skill `anotar-estudo` para as palavras-chave inferidas e a contribuição para a pesquisa; ela grava em `referencias-md/anotacoes.json` por `indexar_estudos.py --anotar`.
8. **Ligar aos documentos.** Onde o estudo for usado, link para `../fichas-de-leitura/NOME.md` (a ficha), nunca para o PDF. `python3 -I _rotinas/indexar_estudos.py --citacoes NOME` mostra onde ele já é citado.
9. **Refazer e verificar.** `python3 -I _rotinas/indexar_estudos.py`, `python3 -I _rotinas/gerar_cabecalhos.py --executar`, `python3 -I _rotinas/atualizar_home.py`, `python3 -I _rotinas/coerencia.py --so estudos,referencias,links,frontmatter` e `sh _rotinas/atualizar_grafo.sh`. O que a rotina `estudos` acusar como `DOC-LINKA-PDF` ou `ESTUDO-INDICE-DEFASADO` precisa ser resolvido; `ESTUDO-SEM-FICHA` e `ESTUDO-SEM-ANOTACAO` são a fila de trabalho.
10. **Mostrar ao autor** o que mudou (arquivos, números, imagens mantidas e descartadas) e dar os comandos de commit, um de cada vez.

## O que NÃO fazer

- Nunca baixe sem autorização explícita, nunca sobrescreva um PDF existente (o `fontes_pdf.py` recusa) nem troque um SHA-256 do manifesto à mão.
- Nunca cite o PDF ou o texto extraído em documento do projeto no lugar da ficha; nunca versione um PDF que tem link original.
- Nunca afirme na ficha o que não está no texto: se não achou, escreva `[NV]` e deixe para o autor reler.
- Nunca edite entre os marcadores `estudo:inicio` e `estudo:fim` nem o `indice.json` (são gerados).
- Nunca guarde imagem decorativa só "por garantia": o juízo de valor é parte do fluxo.
