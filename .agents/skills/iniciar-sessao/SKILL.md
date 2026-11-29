---
name: iniciar-sessao
description: "Use no começo de uma sessão de trabalho, em qualquer ferramenta de agente, ou quando o autor perguntar onde paramos: ler as regras, ver o estado do repositório, as pendências, as ferramentas disponíveis e os conflitos abertos, sem alterar nada."
---

# Iniciar uma sessão

Objetivo: começar sabendo as regras e o ponto em que o trabalho está. Tudo aqui é leitura.

## Passos

1. Leia [`AGENTS.md`](../../../AGENTS.md), se a ferramenta ainda não o carregou.
2. De dentro de `inf2790-knowledge-discovery-research/`: `python3 -I _rotinas/estado_da_sessao.py`.
3. Leia o quadro das fases do [plano de controle](../../../_progresso/plano-de-controle.md).
4. Responda ao autor, em poucas linhas: onde o trabalho parou, o que está sem commit ou sem envio, o que depende do autor e os conflitos abertos. Diga que ferramenta esperada não foi encontrada.
5. Pergunte o que fazer, ou siga o pedido que veio junto.

## O que NÃO fazer

- Não instale nem atualize ferramenta, e não ligue servidor ou contêiner.
- Não altere arquivo, não faça commit nem envio.
- Não leia nem repita valores de segredos ou arquivos de ambiente.
- Não dê uma pendência por resolvida sem conferir no arquivo ou no git.
