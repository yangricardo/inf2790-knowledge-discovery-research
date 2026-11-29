---
name: atualizar-fatos
description: Use depois de uma leitura nova da fonte de dados ou quando a rotina `fatos` acusar número ausente ou divergente, para reexecutar `_rotinas/fatos.yaml`, mostrar a diferença dos valores e propor a troca nos documentos que os citam.
---

# Atualizar os fatos numéricos

`_rotinas/fatos.yaml` guarda os números centrais (contagens, medidas de qualidade, números de sistemas externos). Cada fato diz em que documentos aparece e, quando vem do banco, a consulta que o produz.

## Passos

1. Estado atual: `python3 -I _rotinas/coerencia.py --so fatos --tudo` (sem banco) mostra ausências e divergências no texto.
2. Banco: com o `docker compose` local no ar, `python3 -I _rotinas/coerencia.py --so fatos --completo --tudo` reexecuta cada `consulta` (somente SELECT, transação somente leitura) e compara com o `valor`. Se o atalho do compose não for o padrão, passe `--dc <script>` ou defina `KDR_DC`. Sem banco, as consultas são puladas com AVISO: diga isso ao usuário, não invente o número.
3. Monte uma tabela "fato | valor no yaml | valor novo | documentos que citam" e **mostre ao usuário**. Pergunte se a leitura nova passa a ser a vigente (um número novo não apaga o antigo dos relatos históricos).
4. Registre a medição como linha nova de `_progresso/verificacoes.md` (skill `registrar-verificacao`) e use esse `Lnn` em `fonte`.
5. Para cada documento listado, procure o valor antigo em todas as formas: `grep -rnw "12.345\|12345\|12,3 mil" <documento>`. Troque **só as citações do estado atual**. Tabelas do tipo "antes → depois", relatos de execuções anteriores e alegações datadas devem manter o valor antigo.
6. Proponha as edições (arquivo, linha, antes e depois) e aplique **apenas com o OK do usuário**. Depois atualize `valor`, `data` e `fonte` no `fatos.yaml` e rode a rotina `fatos` de novo: deve sair sem ERRO.

## O que NÃO fazer

- Nunca altere um valor de sistema externo sem uma leitura nova da fonte; registre a data da leitura.
- Nunca edite documentos sem mostrar a diferença e receber o OK; nunca faça commit.
- Nunca rode consulta que escreve no banco; nunca suba nem derrube os contêineres para "fazer a consulta funcionar".
- Nunca coloque no `fatos.yaml` um valor que não esteja no texto de ao menos um documento listado.
