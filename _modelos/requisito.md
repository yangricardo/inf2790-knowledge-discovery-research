# Modelo de entrada do registro de requisitos

Cada requisito é uma subseção de `01-visao-geral/requisitos/registro.md`.

### REQ-<TIPO>-nnn: <título curto>

| Campo | Valor |
|---|---|
| Tipo | FR (funcional) / NFR / PRV (proveniência) / DQ (qualidade de dados) / GOV (governança) |
| Fonte | ata§ / wiki / código (`arquivo:linha`) / entrevista / pesquisa |
| Stakeholder | papel (não nomes de pessoas físicas) |
| Enunciado | "O sistema deve ..." |
| Prioridade | MoSCoW |
| Estado | proposto / aceito / atendido-parcialmente / atendido |
| Impacto em proveniência | nenhum / captura / armazenamento / consulta / exibição |
| Critério de aceitação | Dado/Quando/Então + consulta SQL ou comando que verifica |
| Rastreia para | módulo, fluxo, ACH, ADR/DDR/RDR, CQ |
| Evidência | `[V]` / `[D]` / `[I]` / `[H]` / `[NV]` |
