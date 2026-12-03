---
name: iniciar-sessao
description: "Use no começo de uma sessão de trabalho, em qualquer ferramenta de agente, ou quando o autor perguntar onde paramos: ler as regras, ver o estado do repositório, as pendências, as ferramentas disponíveis e os conflitos abertos, sem alterar nada."
---

# Iniciar uma sessão

Objetivo: começar sabendo as regras e o ponto em que o trabalho está. Tudo aqui é leitura.

## Passos

1. Leia [`AGENTS.md`](../../../AGENTS.md), se a ferramenta ainda não o carregou.
2. De dentro de `inf2790-knowledge-discovery-research/`: `python3 -I _rotinas/estado_da_sessao.py`. Rode na máquina do autor: num contêiner ou máquina virtual, as ferramentas dele não aparecem, e a rotina avisa quando o sistema não é macOS.
3. Leia o quadro das fases do [plano de controle](../../../_progresso/plano-de-controle.md).
4. Confira as seções "Ferramentas" e "Ferramentas habilitadas". Esperado: `graphify`, `rtk` e `ollama` instalados; a skill do graphify no assistente; o grafo montado em `graphify-out/`; o gancho do RTK ligado no Claude Code; o servidor do Ollama respondendo, com o modelo padrão baixado. Se aparecer `fora do PATH`, ajuste o `PATH` (seção 2 do [ambiente](../../../AMBIENTE.md)) e rode de novo antes de concluir que falta algo.
5. Responda ao autor, em poucas linhas: onde o trabalho parou, o que está sem commit ou sem envio, o que depende do autor e os conflitos abertos. Para cada ferramenta ausente ou desligada, mostre o comando da seção 4 do [ambiente](../../../AMBIENTE.md) que resolve.
6. Pergunte o que fazer, ou siga o pedido que veio junto. Instalar, ligar o servidor, baixar modelo ou montar o grafo só com o OK do autor.

## O que NÃO fazer

- Não instale nem atualize ferramenta, e não ligue servidor ou contêiner sem o OK do autor.
- Não altere arquivo, não faça commit nem envio.
- Não leia nem repita valores de segredos ou arquivos de ambiente.
- Não dê uma pendência por resolvida sem conferir no arquivo ou no git.
