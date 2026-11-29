---
titulo: Ambiente de trabalho
trilha: MAIN
onda: 3
status: completo
atualizado: 2026-11-29
responsavel: MAIN-B
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Document
title: "Ambiente de trabalho"
description: "O que instalar e configurar para trabalhar neste repositório, à mão ou com um assistente de código."
tags: ["Documentação"]
x-kdr-criado: 2026-11-29
x-kdr-primeiro-commit: a56c879
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ambiente de trabalho

O que instalar e configurar para trabalhar neste repositório, à mão ou com um assistente de código. Quando um programa aparece como ausente, confira primeiro o `PATH`, a lista de pastas em que o terminal procura programas: ele pode já estar instalado.

Caminhos e versões são da máquina do autor, um Mac com processador Apple, em 29/11/2026 `[V]`. Em outro computador eles mudam.

## 1. Conferir o que já existe

De dentro de `inf2790-knowledge-discovery-research/`:

```bash
python3 -I _rotinas/estado_da_sessao.py
```

Na seção "Ferramentas", as linhas de `python3`, `node`, `graphify`, `rtk` e `ollama` mostram a versão, `instalado fora do PATH, em …` ou `não encontrado`; a rotina só lê `[V]`. Para os demais programas, use `command -v` seguido do nome.

## 2. PATH

Um assistente pode abrir o terminal com um `PATH` reduzido. Com `/usr/bin:/bin:/usr/sbin:/sbin`, Node, graphify, RTK e Ollama aparecem como ausentes mesmo instalados `[V]`. Para incluir as pastas:

```bash
export PATH="$HOME/.asdf/shims:/opt/homebrew/bin:$HOME/.local/bin:/Library/TeX/texbin:/usr/local/bin:$PATH"
```

| Pasta | O que se acha nela `[V]` |
|---|---|
| `~/.asdf/shims` | `python3`, `node`, `npm` e `java`, pelo gerenciador de versões asdf |
| `/opt/homebrew/bin` | programas do Homebrew: `asdf`, `rtk`, `uv`, `plantuml`, `pdftotext`, `gh` |
| `~/.local/bin` | `graphify`, instalado pelo `uv` |
| `/Library/TeX/texbin` | `latexmk` |
| `/usr/local/bin` | `ollama` e `docker` |

A ordem importa: com a pasta do asdf primeiro, o `python3` usado é o dele, e não o do sistema `[V]`. O Node desta máquina vem do asdf, não do nvm `[V]`. A linha vale para o terminal em que roda; se o assistente abre um terminal novo a cada comando, repita a linha antes do comando ou configure o `PATH` no próprio assistente `[I]`.

## 3. Obrigatório

| Programa | Versão | Para quê |
|---|---|---|
| git | recente | histórico, cabeçalhos das páginas e conferências |
| Python | 3.11 ou mais (o fluxo do GitHub usa 3.12) `[V]` | rotinas, que usam a biblioteca padrão |
| Node.js | 24 ou mais `[V]` | site e seus testes |

O Python que vem com o macOS (`/usr/bin/python3`, versão 3.9.6) não basta: sem o módulo `tomllib`, duas conferências falhavam como se houvesse arquivo desatualizado. A rotina `atualizar_derivados.sh` agora para no início e avisa `[V]`.

### Como instalar

Os comandos abaixo não foram executados na preparação desta página, porque os programas já estavam instalados `[NV]`. Com o [Homebrew](https://brew.sh):

```bash
brew install git asdf
```

Python:

```bash
asdf plugin add python
```

```bash
asdf install python 3.13.9
```

```bash
asdf set -u python 3.13.9
```

Node:

```bash
asdf plugin add nodejs
```

```bash
asdf install nodejs 24.12.0
```

```bash
asdf set -u nodejs 24.12.0
```

O repositório não fixa essas versões em arquivo `[V]`. Sem o asdf, serve qualquer instalação que ponha no `PATH` um `python3` 3.11 ou mais e um `node` 24 ou mais `[I]`.

Dependências do site, de dentro de `inf2790-knowledge-discovery-research/site/`:

```bash
npm ci
```

Servir o site com a página de login pede credenciais, descritas na seção "Autenticação" do [README do site](site/README.md#autenticação) (`site/README.md`).

### Uma vez por cópia do repositório

- **Conferência antes de cada commit** (o autor decide se liga): `git config core.hooksPath .githooks` faz o git conferir os arquivos gerados `[V]`.
- **Repositórios vizinhos:** a coerência completa lê `../projeto-fonte` e `../projeto-fonte.wiki`, só para leitura. A partir da pasta pai, com acesso aos repositórios remotos, `git submodule update --init` os traz `[NV]`. Só com este repositório, use a opção `--ci`, como no GitHub `[V]`.
- **protótipo:** `prototipo-kdr` tem ambiente próprio, com Python 3.11 ou mais `[V]`; siga o README de lá.

## 4. Conforme a tarefa

| Tarefa | Programa | Instalação `[NV]` | Conferência |
|---|---|---|---|
| renderizar diagramas | PlantUML | `brew install plantuml` | `plantuml -version` |
| extrair texto e imagens de PDF | Poppler | `brew install poppler` | `pdftotext -v` |
| converter PDF em Markdown | Marker, em ambiente à parte | `python3 -m venv ~/.venvs/marker` e depois `~/.venvs/marker/bin/pip install marker-pdf` | `ls ~/.venvs/marker/bin/marker_single` |
| compilar relatórios (`coerencia.py --completo`) | MacTeX | `brew install --cask mactex` | `latexmk -v` |
| atualizar o grafo | graphify | `brew install uv` e depois `uv tool install graphifyy` (com dois "y") | `graphify --version` |
| encurtar a saída de comandos (opcional; nenhuma rotina depende dele) | RTK (Rust Token Killer) | `brew install rtk-ai/tap/rtk` | `rtk --version` |
| experimentos com modelo local | Ollama | aplicativo de [ollama.com](https://ollama.com) | `ollama --version` |
| conferir números no banco | Docker | aplicativo do Docker (leia antes a seção 6) | `docker --version` |

Versões nesta máquina `[V]`: PlantUML 1.2026.9, Poppler 26.10.0, graphify 0.9.15 (instalado com o extra `openai`), RTK 0.51.0 e Ollama 0.40.18. O Marker baixa modelos e usa de 3 a 4 GB de memória `[D]` (descrição em [pdf_para_markdown.py](_rotinas/pdf_para_markdown.py)). Atualizar o grafo também pede que ele já tenha sido montado uma vez; ver [Grafo cruzado](_rotinas/GRAFO.md) `[V]`.

### graphify e RTK em outros assistentes

Cada um tem instalação própria, que grava arquivos de configuração: quem roda é o autor. Nenhuma foi executada para o Antigravity.

| Comando | O que grava |
|---|---|
| `rtk init -g --agent antigravity` | na pasta do usuário, em `~/.gemini/config/plugins/rtk/` `[V]` |
| `rtk init --agent antigravity` (sem `-g`) | **dentro do repositório**, em `.agents/plugins/rtk/` `[V]` |
| `graphify install --platform antigravity` | a skill, em `~/.gemini/config/skills/graphify/` `[V]` |
| `graphify antigravity install` | a skill e também `.agents/rules/` e `.agents/workflows/` **na pasta atual** `[V]` |

As linhas do RTK foram vistas com `--dry-run`, que simula sem gravar; as do graphify, no código da versão 0.9.15.

## 5. Assistentes de código

| Assistente | De onde vêm as regras | Skills do projeto |
|---|---|---|
| Claude Code | `CLAUDE.md`, que importa o `AGENTS.md` | lista as de `.claude/skills/`, links para `.agents/skills/` `[V]` |
| Codex | `AGENTS.md` | `.agents/skills/` `[D]` |
| OpenCode e Cursor | `AGENTS.md` | leem as duas pastas `[D]` |
| GitHub Copilot | `.github/copilot-instructions.md`, que aponta o `AGENTS.md` | lê as duas pastas `[D]` |
| Cline | `.clinerules/agentes.md`, que aponta o `AGENTS.md` | abrir o `SKILL.md` pelo caminho `[NV]` |
| Gemini CLI | `.gemini/settings.json`, que indica o `AGENTS.md` | abrir o `SKILL.md` pelo caminho `[NV]` |
| Antigravity | `AGENTS.md` | procura `.agents/skills/` na pasta aberta e nas de cima `[D]` |

Em qualquer assistente dá para pedir que siga uma skill pelo nome: o texto está em `.agents/skills/<nome>/SKILL.md`. O que foi testado em cada um está no [experimento sobre skills em várias ferramentas](05-pesquisa/experimentos/02-skill-em-varias-ferramentas.md).

**Antigravity e a pasta aberta.** Com o espaço de trabalho (*workspace*) na pasta pai `kdr/`, as skills deste repositório não são listadas `[D]` (relato do próprio assistente em 29/11). Abra o *workspace* em `inf2790-knowledge-discovery-research/`; a [documentação do Antigravity](https://antigravity.google/docs/skills) descreve onde ele procura skills `[D]`. Nada disso foi testado no aplicativo `[NV]`.

## 6. O que o assistente não faz sozinho

As regras estão no [AGENTS.md](AGENTS.md). As que tocam o ambiente:

- não instalar, atualizar nem baixar sem autorização: se faltar um programa, mostrar o comando ao autor;
- não ligar o Docker sem perguntar. Os serviços do pipeline (extração, transformação e carga) têm `restart: always`: o Orquestrador e o robô do canal voltam sozinhos, e a carga semanal pode sobrescrever o banco `[V]` (seção 5 da [reprodução do banco](02-projeto-fonte/configuracao/reproducao-do-banco.md));
- não ler arquivos de ambiente, como `site/.env.servidor`.

## 7. Conferir que está tudo pronto

De dentro de `inf2790-knowledge-discovery-research/`:

```bash
sh _rotinas/atualizar_derivados.sh --verificar --ci
```

```bash
python3 -I _rotinas/coerencia.py --sem-relatorio
```

A primeira só confere os arquivos gerados; uma linha com `FALHA` pede a leitura da mensagem antes de recalcular. A segunda precisa dos repositórios vizinhos `[V]`. Para o site, de dentro de `site/`:

```bash
npm test
```

```bash
npm run build
```

## Veja também

- [Instruções para agentes](AGENTS.md)
- [Rotinas do repositório](_rotinas/README.md)
- [Site da documentação](site/README.md)
- [Grafo cruzado](_rotinas/GRAFO.md)
- [Recursos de IA](05-pesquisa/recursos-de-ia/README.md)
