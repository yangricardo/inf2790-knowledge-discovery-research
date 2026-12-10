---
titulo: 'Endereços do grupo: site e pastas no Google Drive'
trilha: PESQ
onda: 1
status: rascunho
atualizado: 2026-12-10
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Research Document
title: "Endereços do grupo: site e pastas no Google Drive"
description: "Onde ficam os materiais do Grupo 4 da disciplina INF2790 que não estão neste repositório: o site publicado destes documentos, a pasta compartilhada do grupo e a pasta dos instrutores."
tags: ["Pesquisa", "Documento de pesquisa"]
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: 1c1a053
x-kdr-autores: ["Leo Lima", "yangricardo"]
# okf:fim
---

# Endereços do grupo: site e pastas no Google Drive

Onde ficam os materiais do Grupo 4 da disciplina INF2790 que não estão neste repositório: o site publicado destes
documentos, a pasta compartilhada do grupo e a pasta dos instrutores. As listas de conteúdo são índices e podem ficar
defasadas; a fonte é sempre o endereço.

| Endereço | O que é | Acesso |
|---|---|---|
| [inf2790-knowledge-discovery-research.vercel.app](https://inf2790-knowledge-discovery-research.vercel.app/) | o site destes documentos, gerado de [`site/`](../site/README.md) e publicado na Vercel | pede login: a página inicial responde 401 e mostra "Entrar" em 2026-12-03 e em 2026-12-08 `[V]` (`curl -s -o /dev/null -w '%{http_code}' https://inf2790-knowledge-discovery-research.vercel.app/`); o acesso de leitura está na seção "Disponibilidade" da segunda versão do artigo. A versão atual de [`site/`](../site/README.md), ainda não publicada, deixa abertos só a entrada (com o seminário de 30 minutos embutido, o botão Entrar e o link do PDF do artigo) e o próprio seminário; o resto continua pedindo login `[V]` (testes do middleware e `npm run verificar-publicacao` contra o `npm run serve` local, em 2026-12-10); na Vercel só vale depois de publicar `[NV]` |
| [INF2790 - Construção de ontologias para apoiar base de conhecimento](https://drive.google.com/drive/folders/1PtH9snPGiqTSdI3VmWlZ0TZ5tFbYjOkM) | pasta compartilhada do grupo no Google Drive | qualquer pessoa com o link lê; só as contas com permissão editam `[V]` (permissões consultadas pelo conector do Google Drive em 2026-12-08) |
| [arquivos_INF2790](https://drive.google.com/drive/folders/1Z7pj5mdczVv2I-Z-MH62PiTfBzY1Y6RM) | pasta dos instrutores da disciplina `[D]` (declarado pelo autor em 2026-12-03); a pasta do grupo tem um atalho para ela | não conferido `[NV]` |

Os nomes de pessoa que aparecem em títulos de arquivos foram mascarados e os donos das pastas não são citados
(convenções, seção 7).

## Pasta do grupo

Primeiro nível, listado pelo Google Drive em 2026-12-03, sem abrir os arquivos `[D]`.

### Pastas

| Pasta | O que traz, pelo título |
|---|---|
| `00_Materiais_Curso` | materiais da disciplina |
| `01_Projeto_e_Decisoes` | projeto do grupo e decisões |
| `02_Construcao_de_Ontologias` | construção de ontologias |
| `03_Integracao_e_Atualizacao_de_Dados` | integração e atualização de dados |
| `04_Origem_Memoria_e_Historico` | origem, memória e histórico |
| `05_Uso_de_IA_RAG_e_Agentes` | uso de IA (inteligência artificial), RAG (geração aumentada por recuperação) e agentes |
| `06_Temas_Fora_do_Foco_Atual` | temas guardados para depois |
| `07_Metodologia_e_Materiais_de_Apoio` | metodologia e materiais de apoio |
| `08_Contribuicao_V***_Padronizacao_e_Evidencias` | contribuição de um integrante: padronização e evidências |
| `Dados brutos das coletas - OpenAlex, arXiv e Semantic Scholar - 2026-12-03` | dados brutos das coletas descritas em [Buscas](buscas/README.md) |
| `arquivos_INF2790` | atalho para a [pasta dos instrutores](#pasta-dos-instrutores) |

### Artigo e apresentações

| Arquivo | O que é |
|---|---|
| `INF2790_Knowledge-Discovery-v0.pdf` e `INF2790_Knowledge-Discovery-v1.pdf` | versões em PDF do artigo; ver [Publicações](publicacoes/README.md) |
| `Artigo_Technology_Outlook_INF2790_Grupo4 - Versao Y*** - Overleaf.zip` e `... v1.zip` | fontes em LaTeX exportadas do Overleaf |
| `2026-12-03-INF2790.pptx` | apresentação de 03/12 |
| `Apresentacao_Revisada_Escopo_Vocabulario_Buscas_INF2790.pptx` e a versão no Google Slides de um integrante | apresentação de escopo, vocabulário e buscas |
| `Plano_de_Execucao_Detalhado_Technology_Outlook - V***` | plano de execução, no Google Slides |
| `Seminário INF2790: Technology Outlook (30 min)` e `... (10 min)` | seminário em Google Slides (40 e 20 slides, padrão visual da PUC-Rio), enviados à raiz da pasta do grupo em 2026-12-09 e gerados do HTML de [`seminario-v2`](publicacoes/apresentacao/seminario-v2/) por `exportar_slides.py`. Na primeira exportação (37 e 16 slides), texto conferido contra o HTML: mediana de desvio 0,0 px em 929 linhas (30 min) e 480 (10 min), e as 53 e 36 animações de clique voltaram iguais na exportação `[V]`; o autor viu as animações tocarem num piloto, não nos arquivos finais `[D]`. Cada slide guarda todos os passos empilhados; a ordem aparece no modo Apresentar. Em 2026-12-10 as duas cópias foram regeradas e substituíram as anteriores (que foram para a lixeira do Drive), já com os quatro slides sobre skills: 40 e 19 slides `[V]`; o texto das novas cópias foi lido no Drive e confere com o HTML nos quatro slides novos `[V]`, mas as animações dos slides novos não foram tocadas `[NV]`. Ainda em 2026-12-10 houve uma segunda troca, depois das edições de coerência entre números e seções (perfil de 116 obras citadas, passo do Haiku na anotação, datas e nota da revisão superficial): as duas cópias foram enviadas de novo, na mesma pasta, e as anteriores foram para a lixeira do Drive (30 dias para restaurar); a contagem de slides dos `.pptx` é 40 e 19 `[V]`; o texto novo foi lido no Drive e traz as edições `[V]`; as animações não foram tocadas `[NV]`. Os endereços abaixo mudaram nessa troca; os da primeira troca deixam de abrir. Depois, ainda em 2026-12-10, só o deck de 30 min foi trocado de novo, por causa da reescrita do cartão "A ontologia garante?" no slide 36 (tese de Medeiros): novo Slides na mesma pasta, o anterior na lixeira do Drive (30 dias para restaurar); título, pasta e permissão lidos no Drive, 40 slides, e a frase nova do rodapé achada na busca de texto do Drive `[V]`; as animações não foram tocadas `[NV]`. O endereço do deck de 10 min não mudou nessa segunda troca. Por fim, ainda em 2026-12-10, as duas foram trocadas de novo, já com o slide de Disponibilidade novo (cartões do site, do repositório e do PDF do artigo, com códigos QR; o deck de 10 min passou a ter esse slide): 40 e 20 slides nos `.pptx` `[V]`, e o código QR do PDF foi decodificado a partir da imagem gerada, não da cópia do Drive `[V]`. As cópias anteriores e as duas intermediárias (que citavam um PDF já substituído) foram para a lixeira do Drive (30 dias para restaurar, e até lá os endereços antigos ainda abrem para quem os tiver). Título, pasta e permissão lidos no Drive `[V]`; o texto do cartão do PDF foi lido numa cópia intermediária do deck de 10 min, que difere das finais só pelo código QR `[V]`, e as finais ainda não tinham entrado na busca de texto do Drive `[NV]`; as animações não foram tocadas `[NV]`. Os endereços abaixo mudaram nessa troca. Endereços de leitura (qualquer pessoa com o link vê; só o grupo edita): versão de 30 min, <https://docs.google.com/presentation/d/1SYOlbrz8gDGwGg0bk-mZ5Rh3aKe9BQc2Xr8sFULVgrg/edit?usp=sharing>; versão de 10 min, <https://docs.google.com/presentation/d/13EooDH3fnwqbx7O3p1BFpW7aAJTOx8jOpRFr3Q34znM/edit?usp=sharing> |
| `Artigo INF2790: Technology Outlook (v3, 2026-12-10).pdf` | PDF do artigo v3, enviado à raiz da pasta do grupo em 2026-12-10 a pedido do autor, para o link do cabeçalho e da página pública do site, para o visualizador embutido na home e para o cartão "Artigo em PDF" do slide de Disponibilidade. É uma cópia reduzida do `build/main.pdf` (8,6 MB) feita com o Ghostscript (preset `printer`), porque o conector do Drive recusa arquivos acima de cerca de 7 MB: 5,6 MB (5 636 549 bytes, igual ao tamanho que o Drive devolveu), 133 páginas, mesmo título e autoria, 721 anotações de link e 1 índice de marcadores iguais aos do original; o texto extraído difere só em quebras de linha e em 4 palavras ligadas pela hifenização, e uma página (a 112) foi renderizada dos dois lados e parece igual `[V]`. As outras 132 páginas não foram comparadas à vista `[NV]`. Endereço de leitura (qualquer pessoa com o link lê, herdado da pasta; só o grupo edita; título, pasta e permissão lidos no Drive `[V]`): <https://drive.google.com/file/d/1DERU1jayvv0hbyBM_Cn3Yc23r-CRsMWA/view?usp=sharing>. **Este PDF não traz o usuário e a senha do site**: o texto extraído do arquivo enviado não tem os padrões de credencial, e as duas passagens do v3 que as imprimiam dizem agora que o acesso é por usuário e senha, que não constam do texto `[V]`; o PDF não foi lido de volta do Drive `[NV]`. Foram quatro envios do PDF em 2026-12-10, e este é o último: o primeiro imprimia as credenciais; o segundo, sem elas, citava cada Slide pelo endereço; o terceiro, enviado por engano, voltou a trazê-las, porque a frase do anexo de reprodutibilidade tinha sido desfeita no arquivo gerado antes da compilação (por causa que não identifiquei `[NV]`), e ficou no Drive por cerca de dois minutos, sem ligação em página, slide ou registro. Os três anteriores estão na lixeira do Drive (30 dias para restaurar, e até lá os endereços antigos ainda abrem para quem os tiver; para fechá-los de vez, esvazie a lixeira) `[V]`. O artigo não leva o próprio endereço: um PDF não pode conter o ID do arquivo que ainda vai ser criado. Pelo mesmo motivo cita as apresentações só pela pasta do grupo, e não pelo endereço de cada Slide: o código QR dos Slides cita este PDF, e se o PDF citasse os Slides cada envio mudaria o ID do outro, porque o conector não sobrescreve arquivo. **Convenção de versões** (decidida pelo autor em 2026-12-10): cada versão publicada do PDF é um arquivo próprio, com a versão e a data no nome, e o endereço dela não se troca nem se apaga; o arquivo foi renomeado no Drive de `Artigo INF2790: Technology Outlook (v3).pdf` para o nome acima, e o endereço não mudou `[V]`. Uma versão nova entra com arquivo e endereço novos, por commit do autor, em `PDF_DO_ARTIGO` (`site/middleware.ts` e `site/docusaurus.config.ts`), e ganha uma linha aqui; as versões anteriores ficam. A prévia embutida na home usa o mesmo arquivo (`.../preview`) |
| `LLMs e grafos de conhecimento - síntese de 4 artigos.pptx` | síntese de quatro artigos sobre LLMs (grandes modelos de linguagem) e grafos de conhecimento |
| `Formalização de Repositório PKB Compartilhado` | documento do Google Docs sobre um repositório PKB compartilhado (a sigla não vem expandida no título `[NV]`) |
| `Catalogo_do_Acervo` | planilha do Google Sheets com o catálogo do acervo |

### PDFs de referência

| Arquivo | Obra, pelo título do arquivo |
|---|---|
| `A.1 A Comprehensive Surveyon Automatic Knowledge Graph Construction.pdf` | levantamento sobre construção automática de grafos de conhecimento |
| `A.1.25 3618295.pdf` | mesmo tamanho em bytes do `A.1` (3.726.942); provável cópia `[I]` |
| `A.2 s11280-024-01297-w.pdf` | artigo da Springer, identificado só pelo número `[NV]` (não aberto) |
| `A.3 Unifying_Large_Language_Models_and_Knowledge_Graphs_A_Roadmap.pdf` | roteiro para unir LLMs e grafos de conhecimento |
| `25.1 1-s2.0-S0950705125005490-main.pdf` | artigo da Elsevier, identificado só pelo número `[NV]` (não aberto) |

Esses PDFs não estão no [índice dos PDFs](referencias-pdf/INDEX.md) deste repositório. Trazê-los para cá é decisão do
autor, com origem, licença e SHA-256 registrados como pede aquele índice.

## Pasta dos instrutores

Primeiro nível, listado pelo Google Drive em 2026-12-03, sem abrir os arquivos `[D]`.

| Item | O que é, pelo título |
|---|---|
| `Aula_PRISMA_Zotero_KnowledgeGraphs.pptx` | aula sobre PRISMA (roteiro de relato de revisões sistemáticas), Zotero e grafos de conhecimento |
| `PKB_genAI.pptx` | apresentação sobre PKB e IA generativa; a sigla PKB não vem expandida no título `[NV]` |
| `research-kb-lab.html` e `research-kb-lab-demo.html` | páginas HTML de um laboratório de base de conhecimento de pesquisa, com uma versão de demonstração |
| `JSON grupos` | pasta com arquivos JSON dos grupos |

## Veja também

- [Pesquisa](README.md)
- [Site da documentação](../site/README.md)
- [Buscas](buscas/README.md)
- [Publicações](publicacoes/README.md)
- [Índice dos PDFs](referencias-pdf/INDEX.md)
