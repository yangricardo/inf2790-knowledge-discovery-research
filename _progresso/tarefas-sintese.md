---
titulo: 'Tarefas: síntese preliminar, nota interna, links e bibliografia'
trilha: PROG
onda: 1
status: rascunho
atualizado: 2026-12-08
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Work Log
title: "Tarefas: síntese preliminar, nota interna, links e bibliografia"
description: "Controle do plano aprovado em 08/12/2026. A entrega é em 10/12. Caminho da entrega: fases 0, 1, 6 e 7 e a bibliografia do artigo. O resto pode terminar depois."
tags: ["Progresso", "Registro de trabalho"]
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: ca1747f
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Tarefas: síntese preliminar, nota interna, links e bibliografia

Controle do plano aprovado em 08/12/2026. A entrega é em 10/12. **Caminho da entrega:** fases 0, 1, 6 e 7 e a bibliografia do artigo. O resto pode terminar depois.

## Fase 0. Controle e pré-prompt

- [x] Lista de tarefas e linha no plano de controle
- [x] Pré-prompt de extração (`_rotinas/modelos/tarefa-extracao.txt`)
- [x] Modo `extracao` em `_rotinas/preparar_lotes.py`
- [x] Conferência de trechos (`_rotinas/conferir_extracao.py`)
- [x] Anotação à mão dos 4 textos do piloto, antes das saídas
- [x] Piloto com Haiku e registro em [`prompt-de-extracao.md`](../05-pesquisa/recursos-de-ia/prompt-de-extracao.md): passou na rodada 2 (29 de 39 pontos; 3 itens esticam um detalhe)

## Fase 1. Leitura extensiva (Haiku)

- [x] Lotes dos 68 estudos
- [x] Leitura em levas
- [x] Conferência dos trechos e matriz por estudo (1.921 itens, todos os trechos achados)

## Fase 2. Nota interna

- [x] Resolver as fontes (arXiv, DOI, PubMed) e tirar repetidas
- [x] **Do autor:** autorizar os downloads (autorizado em 08/12, com os dois arquivos acima de 10 MB)
- [x] Registrar, converter e extrair: 26 textos, 797 itens, todos os trechos achados
- [x] Reavaliar as afirmações da nota na [ficha dela](../05-pesquisa/fichas-de-leitura/Interno-2026-curadoria-de-dados-moderna.md) (48 afirmações) e acrescentar a seção 9 à síntese
- [x] Classificar as 362 imagens pendentes (sem descartar nenhuma) e descrever as 103 úteis ainda sem leitura: [figuras das fontes da nota](../05-pesquisa/figuras-das-fontes-da-nota.md) e 7 fichas
- [x] Aprovado pelo autor: apagar 205 imagens de enfeite e amostras soltas, repor a transparência em 55, restaurar 5 de conteúdo e corrigir as fichas afetadas
- [ ] Ajustar o conversor para aplicar a máscara de transparência em PDFs novos
- [ ] Depois: fichas de leitura das 26 obras novas
- [ ] **Do autor:** o artigo e o formulário seguem com a contagem de antes (118 estudos; a base tem 144); decidir se mudam

## Fase 3. Cabeçalhos e links

- [x] Comparar o SHA-256 dos PDFs públicos de Almentero e Cormack
- [x] `fontes.json`: dois endereços e 22 DOIs publicados
- [x] Rotinas de cabeçalho (DOI, acesso, "versionado", marcas de página)
- [x] Regenerar cabeçalhos e religar os PDFs

## Fase 4. Tese de Medeiros

- [x] Ficha de leitura, dizendo que não está publicada

## Fase 5. Bibliografia

- [x] `.bib` do artigo: 28 obras citadas pela síntese (83 no total) e a versão lida
- [x] `05-pesquisa/referencias.bib`: uma entrada por estudo da base (144, com as 26 fontes da nota)

## Fase 6. Documento da síntese

- [x] [`05-pesquisa/sintese-preliminar.md`](../05-pesquisa/sintese-preliminar.md) e os [dados da extração](../05-pesquisa/sintese-preliminar-extracao.json)

## Fase 7. Artigo

- [x] `sintese.tex` e o que ela contradiz
- [x] Formulário (`.md`, `.json`, aplicativo); três respostas de maturidade passaram de "Não" a "Parcial" (do autor confirmar)
- [x] PDF da v2 (85 páginas) e SHA-256
- [ ] **Do autor:** ler as páginas novas e exportar o JSON no aplicativo

## Fase 8. Fecho

- [x] Registro do uso de IA e situação no relatório dos cabeçalhos
- [x] Derivados, coerência (sem erro) e grafo
- [ ] **Do autor:** commit e envio

## Fontes da nota (baixadas em 08/12/2026)

Resolvidas por metadados e pedido de cabeçalho (HEAD) e baixadas depois da autorização, para `05-pesquisa/referencias-pdf/`, fora do git. A licença de cada uma não foi conferida `[NV]`.

| Arquivo | Origem | MB |
|---|---|--:|
| Northcutt-2019-confident-learning | [arXiv 1911.00068](https://arxiv.org/abs/1911.00068) | 7,5 |
| Bourtoule-2019-machine-unlearning | [arXiv 1912.03817](https://arxiv.org/abs/1912.03817) | 1,4 |
| Jarrahi-2022-principios-data-centric-ai | [arXiv 2211.14611](https://arxiv.org/abs/2211.14611) | 1,2 |
| Gadre-2023-datacomp | [arXiv 2304.14108](https://arxiv.org/abs/2304.14108) | 2,8 |
| Soldaini-2024-dolma | [arXiv 2402.00159](https://arxiv.org/abs/2402.00159) | 9,3 |
| Park-2024-data-centric-modelo | [arXiv 2403.01832](https://arxiv.org/abs/2403.01832) | 0,1 |
| Bhardwaj-2024-praticas-curadoria-ml | [arXiv 2405.02703](https://arxiv.org/abs/2405.02703) | 1,6 |
| Belgoumri-2024-qualidade-edge-ml | [arXiv 2406.02600](https://arxiv.org/abs/2406.02600) | 1,5 |
| Penedo-2024-fineweb | [arXiv 2406.17557](https://arxiv.org/abs/2406.17557) | 3,1 |
| Evans-2024-selecao-conjunta | [arXiv 2406.17711](https://arxiv.org/abs/2406.17711) | 1,6 |
| Borji-2024-nota-colapso | [arXiv 2410.12954](https://arxiv.org/abs/2410.12954) | 1,2 |
| Chen-2024-diversidade-sinteticos | [arXiv 2410.15226](https://arxiv.org/abs/2410.15226) | 1,3 |
| Dong-2025-curadoria-vlm | [arXiv 2501.05952](https://arxiv.org/abs/2501.05952) | 4,8 |
| Wang-2025-data-centric-ai-levantamento | [arXiv 2501.10555](https://arxiv.org/abs/2501.10555) | 2,8 |
| Desai-2025-curadoria-contrastiva | [arXiv 2502.08134](https://arxiv.org/abs/2502.08134) | 0,5 |
| Xu-2025-curadoria-multimodal | [arXiv 2502.08211](https://arxiv.org/abs/2502.08211) | 7,7 |
| Messmer-2025-selecao-multilingue | [arXiv 2502.10361](https://arxiv.org/abs/2502.10361) | 0,7 |
| Nolte-2025-implicacoes-legais | [arXiv 2503.01630](https://arxiv.org/abs/2503.01630) | 0,7 |
| Sun-2025-curadoria-deteccao | [arXiv 2511.14197](https://arxiv.org/abs/2511.14197) | 9,7 |
| Wu-2025-hunyuanvideo | [arXiv 2511.18870](https://arxiv.org/abs/2511.18870) | 8,8 |
| Olmo-2025-olmo3 | [arXiv 2512.13961](https://arxiv.org/abs/2512.13961) | 6,8 |
| Khan-2026-durableun | [arXiv 2605.02196](https://arxiv.org/abs/2605.02196) | 1,5 |
| Schelpe-2026-deduplicacao-rag | [arXiv 2605.09611](https://arxiv.org/abs/2605.09611) | 0,5 |
| Chen-2026-rotulos-retina | [Research Square](https://doi.org/10.21203/rs.3.rs-10775714/v1) | 2,5 |

Com os dois abaixo, 26 arquivos, cerca de 111 MB.

**Acima de 10 MB**, também baixados: SemDeDup ([arXiv 2303.09540](https://arxiv.org/abs/2303.09540), 18,8 MB) e Labeling Copilot ([arXiv 2509.22631](https://arxiv.org/abs/2509.22631), 12,7 MB).

**Sem baixar:** o artigo sobre adjudicação de rótulos ([10.14814/phy2.71127](https://doi.org/10.14814/phy2.71127)) foi lido pelo conector do PubMed. Já na base: Zha e Shumailov.

**Não obtidas:** o capítulo sobre contratos de dados ([10.1007/978-3-031-98033-6_2](https://doi.org/10.1007/978-3-031-98033-6_2), fechado) e o levantamento no SSRN ([10.2139/ssrn.5267741](https://doi.org/10.2139/ssrn.5267741), recusa pedidos automáticos).

## Revisão do artigo v2 (noite de 08/12)

Segundo plano aprovado pelo autor, em oito blocos.

- [x] Extração dos 49 estudos restantes e seção "Extração por subpergunta" em 116 fichas (`_rotinas/completar_fichas.py`); a ficha da ferramenta da NVIDIA não tem texto
- [x] Contradições entre ficha e extração: 2 erros de ficha e 2 de extração corrigidos; incoerências dos próprios estudos anotadas
- [x] Citações do artigo contra as fontes: [conferência](../05-pesquisa/publicacoes/coerencia-citacoes-v2.md)
- [x] Formulário fora do texto ([o que liga os dois](../05-pesquisa/publicacoes/artigo-e-formulario.md)), revisão superficial x triagem, seção 13.3 e apêndice A.1
- [x] Expressões do corpus, anos inteiros nos mapas de termos e [glossário](../01-visao-geral/glossario.md) com 30 termos
- [x] Tipos de revisão: onde o trabalho se situa
- [x] Perfil das referências
- [x] Apêndice sobre o site, com capturas
- [x] Fecho: PDF, SHA-256, derivados, coerência, grafo e registro do uso de IA
- [ ] **Do autor:** ler por alto o que foi escrito nesta rodada antes de enviar
- [x] Pedidos de ficha e extração transcritos no artigo e ligações para skills e rotinas (`_rotinas/gerar_anexo_ferramentas.py`)
- [x] `_rotinas/expressoes.py` restaurada: a contagem por período, que a tinha sobrescrito, passou para `expressoes_periodo.py`
- [x] Palavras-chave: declaradas em 64 estudos e inferidas nos 147 (`indexar_estudos.py --so-palavras`)
- [ ] Os três artigos de método baixados hoje seguem sem texto extraído, ficha e entrada em `referencias.bib`
- [ ] **Do autor:** reimportar e exportar o formulário; commit e envio

## Veja também

- [Plano de controle](plano-de-controle.md)
