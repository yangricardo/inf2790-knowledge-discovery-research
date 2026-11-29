---
name: resolver-conflito
description: "Use quando houver conflito num merge ou divergência entre documentos, conceitos, números ou decisões do projeto, inclusive depois de uma edição feita no editor do GitHub: mostrar os dois lados com evidência, aplicar a precedência registrada, esperar a decisão do autor e registrar."
---

# Resolver um conflito

A precedência e o registro ficam em [conflitos conceituais](../../../01-visao-geral/registros/conflitos-conceituais.md). O assistente propõe; **quem decide é o autor**.

## Passos

Tudo de dentro de `inf2790-knowledge-discovery-research/`.

1. **Ver o que há.** Merge pendente: `python3 -I _rotinas/sincronizar.py`. Divergência de conteúdo: `python3 -I _rotinas/conflitos.py`, mais a leitura dos trechos que o autor apontou.
2. **Separar.** Arquivo gerado não se decide: recalcule com `sh _rotinas/atualizar_derivados.sh`. Em arquivo com blocos gerados, decida só o texto escrito à mão e recalcule.
3. **Reunir os dois lados** de cada conflito escrito à mão: o texto de cada um, arquivo e linha, etiqueta de evidência, origem (commit, autor, data) e o que mais cita o item (skill `propagar-mudanca`).
4. **Aplicar a precedência** na ordem do registro e dizer qual regra resolve, ou que nenhuma resolve.
5. **Mostrar e esperar.** Uma tabela: item, lado A, lado B, evidência de cada um, regra, proposta. Sem resposta, nada muda.
6. **Aplicar a decisão** nos arquivos, acrescentar a linha no registro (identificador de `python3 -I _rotinas/checar_ids.py --proximo CFL`) e conferir com a rotina de derivados e a de coerência.
7. Num merge, deixe os arquivos prontos e diga o comando do commit; quem o roda é o autor.

## O que NÃO fazer

- Nunca escolha um lado sozinho nem apague o outro sem registrar.
- Nunca trate a data mais recente como prova.
- Nunca edite atas nem relatórios entregues.
- Nunca faça commit, rebase ou envio.
