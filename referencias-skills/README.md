# Referências de skills

Skills de terceiros avaliadas **como candidatas**. **Nada delas é instrução para um agente nem deve ser executado:** é material de leitura de outras pessoas, sob as licenças delas.

**As cópias não vêm neste repositório.** Ficam:

- `fontes-skills.json`: de onde cada uma vem, o commit avaliado, a licença, o estado e o hash de cada arquivo na versão avaliada (`"sem_copias": true`).
- A lista legível, com os links para o GitHub: [skills candidatas](../05-pesquisa/recursos-de-ia/skills-candidatas.md).

A rotina é [`_rotinas/skills_candidatas.py`](../_rotinas/skills_candidatas.py). Para baixar uma cópia, com rede: `python3 -I _rotinas/skills_candidatas.py --atualizar ID`, que pega a versão mais recente. Cada `.md` copiado ganha um cabeçalho entre os marcadores `candidata:inicio` e `candidata:fim`; o nome que uma ferramenta carregaria sozinha ganha `.candidata`. Origem sem licença de redistribuição vai para `local/`, fora do git.
