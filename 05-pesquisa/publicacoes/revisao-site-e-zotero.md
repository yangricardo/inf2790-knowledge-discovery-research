---
titulo: 'Site e rotinas no lugar do Zotero'
trilha: PESQ
onda: 1
status: rascunho
atualizado: 2026-12-08
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Publication
title: "Site e rotinas no lugar do Zotero"
description: "Revisão, pedida em 08/12/2026, do que o repositório e o site que o publica (Docusaurus, em site/) já suprem das estruturas pedidas pelo formulário Research KB Lab, e do que falta para substituírem o…"
tags: ["Pesquisa", "Publicações"]
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: 5d6f531
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Site e rotinas no lugar do Zotero

Revisão, pedida em 08/12/2026, do que o repositório e o site que o publica (Docusaurus, em `site/`) já suprem das estruturas pedidas pelo formulário Research KB Lab, e do que falta para substituírem o Zotero. Nada no site foi alterado `[V]`.

## Resposta curta

O trabalho de biblioteca é feito por **rotinas e convenções** do repositório. O site **mostra, busca e filtra**; só grava na tela de julgamento, que existe apenas no computador de quem pesquisa, e não exporta bibliografia `[V]`. Para a entrega, isso basta. Como substituto do Zotero no dia a dia, faltam a exportação e a situação de cada estudo `[I]`.

## Passos que o formulário atribui ao Zotero

A coluna "no formulário" repete o que está marcado em [formulario-research-kb-lab.json](formulario-research-kb-lab.json).

| Passo | No formulário | Como é feito hoje | O que falta |
|---|---|---|---|
| Buscar publicações | sim | fórmulas versionadas e coleta por rotina `[V]` | nada para o corpus |
| Importar referências | não | importação de arquivos exportados no site das bases, só para o corpus `[V]` | levar uma obra avulsa à bibliografia sem digitar |
| Verificar metadados | sim | obras citadas na primeira versão conferidas no OpenAlex `[D]`; campos do `.bib` conferidos por rotina `[V]` | conferência automática a cada obra nova |
| Obter textos completos | sim | registro com soma de verificação, conversão para texto e cópia no Google Drive `[V]` | nada |
| Organizar coleções | sim | pastas temáticas no Drive `[D]` | coleção como campo do índice, visível no site |
| Aplicar tags | não | termos do vocabulário nas páginas de estudos e etiquetas do site `[V]` | etiqueta livre por estudo |
| Anotar trechos relevantes | não | as fichas citam a página `[V]` | marcação no próprio PDF |
| Registrar notas analíticas | sim | fichas de leitura em dez seções, com revisão humana só superficial (leitura por alto, sem conferência na fonte) e, as de 08/12, nenhuma `[V]` | conferência na fonte |
| Exportar dados bibliográficos | não | não há exportador `[V]` | BibTeX, RIS e CSL JSON |
| Alimentar a base de conhecimento | sim | arquivos derivados e índice de estudos, por rotina `[V]` | nada |

A biblioteca de grupo do Zotero tem como equivalente a base compartilhada e versionada: o [repositório](https://github.com/yangricardo/inf2790-knowledge-discovery-research), o [site que o publica](https://inf2790-knowledge-discovery-research.vercel.app/), que pede usuário e senha comuns, e a [pasta do grupo no Google Drive](https://drive.google.com/drive/folders/1PtH9snPGiqTSdI3VmWlZ0TZ5tFbYjOkM), aberta a quem tem o link `[V]`. O acesso ao site está na seção "Disponibilidade" da segunda versão do artigo.

## Estruturas do formulário e o que as supre

| Estrutura pedida | Mecanismo | O que falta |
|---|---|---|
| Mapeamento e publicações | página de estudos (`/estudos`), com busca por texto e filtros por termo, lacuna, oportunidade e revisão humana `[V]` | marcar o papel de cada obra no projeto |
| Vocabulário e conceitos | página de termos (`/termos`), bilíngue, com os estudos e as páginas que cada termo alcança `[V]` | aprovar os termos candidatos |
| Grafo conceitual e bibliográfico | página de grafo (`/grafo`), de estudos e páginas por termo, e o grafo do repositório fora do site `[V]` | relações com tipo, justificativa e página; grafo de citações |
| Uso de IA | página de recursos de IA (`/recursos-ia`), filtrável por recurso, etapa e evidência `[V]` | lançar os usos que ainda não têm registro |
| Análise exploratória do corpus | página do espaço latente (`/espaco-latente`) `[V]` | decisão sobre o experimento |
| Julgamento humano | tela local de julgamento (`/julgar`), que grava em arquivo `[V]` | a mesma tela para triagem e para afirmações |
| Afirmações com fonte e página | não há; o formulário guarda as seis registradas `[V]` | registro de afirmações com trecho, página e situação |
| Proveniência de cada texto | cabeçalho de cada texto extraído e metadados no alto de cada página `[V]` | nada |
| Busca no acervo | busca local do site e etiquetas (`/tags`) `[V]` | nada |

## O que valeria construir depois

Em ordem de retorno `[I]`:

1. **Exportador do índice de estudos** para o JSON do formulário, BibTeX e RIS. Fecha o único passo sem cobertura e evita preencher o formulário à mão.
2. **Coleção e situação por estudo** (a ler, lido, usado, descartado), como campos do índice e filtros na página de estudos.
3. **Registro de afirmações**, com fonte, trecho, página e quem conferiu, julgado na mesma tela do julgamento.
4. **Grafos com relações tipadas e justificadas**, para o grafo conceitual deixar de ser escrito à mão.

O Zotero continua útil para quem quer capturar uma referência pelo navegador ou anotar o PDF `[I]`. Nada aqui impede usar os dois: o exportador do item 1 serviria de ponte.

## O que não foi testado

Os testes do site rodaram em 08/12/2026 sem as dependências instaladas: 65 passaram e um falhou por falta de um pacote, e o site não foi compilado `[V]`.

## Veja também

- [Publicações](README.md)
- [Formulário Research KB Lab: respostas sugeridas](formulario-research-kb-lab.md)
- [Pesquisa](../README.md)
