---
name: auditar-adversarialmente
description: "Use antes de dar por pronto um trabalho que importa (rotina, decisão, texto que vai a terceiros) ou quando o autor pedir revisão: um leitor sem o histórico tenta refutar o resultado, cada achado é conferido e o autor decide o que corrigir."
---

# Auditar adversarialmente

Quem fez o trabalho tende a confirmar o que fez. O revisor recebe o material, não a conclusão. Tudo de dentro de `inf2790-knowledge-discovery-research/`. Nunca faça commit.

## Passos

1. **Alvo:** arquivos ou afirmações, o que cada um deveria garantir e o que contaria como falha.
2. **Revisor sem o histórico:** outra pessoa, outra sessão ou um agente auxiliar. Só leitura no repositório; para executar, uma cópia em pasta temporária, apagada ao fim (confira o espaço em disco antes).
   - Em Claude Code: ferramenta Agent sem `fork`, com o pedido autossuficiente.
3. **Relato do revisor:** achado, arquivo e linha, cenário em que falha, como conferiu; separado em verificado e suspeita; o que não foi olhado.
4. **Conferir** cada achado no arquivo ou executando, antes de agir. Classifique em confirmado ou rejeitado, com motivo.
5. **Mostrar ao autor** todos, inclusive os rejeitados; corrija só o aprovado e ensaie cada correção com um caso que falhava antes.
6. Registre com `registrar-uso-de-ia`.

## O que NÃO fazer

- Nunca entregue ao revisor a conclusão esperada.
- Nunca aceite achado sem conferir, nem esconda achado rejeitado.
- Nunca deixe o revisor alterar o repositório, enviar algo ou ler segredo.
- Nunca conte revisão de agente como revisão humana.

## Origem e referências

Texto próprio, a partir da prática do projeto: em 28/11/2026, uma revisão assim achou defeitos que os testes não cobriam ([hipótese 6](../../../05-pesquisa/experimentos/06-edicao-pela-web.md)) `[D]`. Nada foi copiado.
