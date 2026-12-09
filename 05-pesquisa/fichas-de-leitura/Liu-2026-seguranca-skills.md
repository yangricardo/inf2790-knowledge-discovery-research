---
titulo: "Ficha de leitura: Liu et al. (2026), segurança em skills de agentes"
trilha: PESQ
onda: 3
status: completo
atualizado: 2026-12-08
responsavel: autor e assistente
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Liu et al. (2026), segurança em skills de agentes"
description: "Pré-publicação que varre, de forma automática, skills públicas de agentes de inteligência artificial (pastas com um arquivo SKILL.md e, às vezes, scripts) em busca de padrões de risco de segurança;"
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2601.10338"
  - resource: ../referencias-md/Liu-2026-seguranca-skills.md
x-kdr-criado: 2026-12-08
x-kdr-primeiro-commit: b97853a
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Liu et al. (2026), segurança em skills de agentes

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2601.10338](https://arxiv.org/pdf/2601.10338) · **Página do artigo:** [https://arxiv.org/abs/2601.10338](https://arxiv.org/abs/2601.10338)
>
> **Texto extraído:** [`referencias-md/Liu-2026-seguranca-skills.md`](../referencias-md/Liu-2026-seguranca-skills.md) (marker-fast; 23 páginas, 29 tabelas) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Liu-2026-seguranca-skills.pdf`, SHA-256 `bb78d1c1aab2…`
>
> **Palavras-chave** declaradas pelo artigo: Agent skills; AI security; vulnerability analysis; supply chain security; prompt injection; large language models; arXiv cs.CR · inferidas da leitura: marketplaces de skills; exfiltração de dados; escalada de privilégio; taxonomia de vulnerabilidades; análise estática com classificação por LLM; scripts empacotados; razão de chances; SkillScan
>
> **Contribuição para a pesquisa:** Mede padrões de risco em 31.132 skills públicas em inglês (dois mercados, dezembro de 2025): 26,1% marcadas, e 40,6% das com scripts contra 24,2% das só de instruções (razão de chances 2,12). Sustenta revisar skills antes de usar; não prova intenção maliciosa nem exploração, e não mede o efeito das skills nas tarefas. (B1 linha de base) `[I]` (sem revisão humana)
<!-- estudo:fim -->

Pré-publicação que varre, de forma automática, *skills* públicas de agentes de inteligência artificial (pastas com um arquivo `SKILL.md` e, às vezes, scripts) em busca de padrões de risco de segurança; está na pesquisa como evidência sobre o risco de instalar *skills* de terceiros no processo apoiado por agentes, e **não** como medida de efeito das *skills* sobre o desempenho.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | Yi Liu, Weizhe Wang, Ruitao Feng e outros (8 autores). *Agent Skills in the Wild: An Empirical Study of Security Vulnerabilities at Scale*. arXiv 2601.10338, versão 1, categoria cs.CR, 15/01/2026. O modelo de página é da ACM, com veículo e DOI de preenchimento, portanto é pré-publicação | `[V]` PDF p. 1 |
| Link (DOI, arXiv ou página oficial) | [arXiv:2601.10338](https://arxiv.org/abs/2601.10338) | `[V]` PDF p. 1 |
| PDF local | `../referencias-pdf/Liu-2026-seguranca-skills.pdf` (sha256 no INDEX); 23 páginas, lidas todas | `[V]` PDF |
| Estado da evidência | pré-publicação, sem revisão por pares indicada; licença não identificada na leitura `[NV]` | `[V]` PDF p. 1 |

Palavras-chave declaradas pelos autores (p. 1): *Agent skills, AI security, vulnerability analysis, supply chain security, prompt injection, large language models*.

## 2. O que foi avaliado

- **Perguntas (p. 2):** que tipos de vulnerabilidade existem nas *skills*, quão frequentes são por categoria e que padrões marcam as *skills* vulneráveis. `[V]`
- **Coleta (pp. 3-4):** dezembro de 2025, em dois mercados de *skills* (skills.rest e skillsmp.com). Foram retiradas as repetidas (por *hash*), as de menos de 10 linhas de instrução, as que não estão em inglês e as de repositório apagado. `[V]`
- **Instrumento (SkillScan, pp. 5-6):** análise estática por expressões regulares, o filtro LLM-Guard e um modelo de linguagem grande (LLM, do inglês *large language model*), o Claude 3.5 Sonnet com temperatura 0, que julga os candidatos. `[V]`
- **Taxonomia:** 14 padrões em quatro categorias: injeção de instruções (*prompt injection*), exfiltração de dados, escalada de privilégio e cadeia de suprimentos (p. 9, Tabela 7). `[V]`
- **Validação (p. 7):** 200 *skills* rotuladas à mão por dois pesquisadores de segurança, com um terceiro para os desacordos. `[V]`
- **Categorias de função (p. 4):** amostra de 1.218 *skills*, que **sobre-representa de propósito** os tipos raros; os autores avisam que as taxas dessa amostra não são estimativas da população. `[V]`
- **Complementos (pp. 17-18, apêndices):** um piloto que executa *skills* marcadas em contêiner isolado e uma comparação com três analisadores estáticos de uso geral. `[V]`

## 3. Os números e o que cada um mede

| Número | O que mede (definição) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 42.447 | *skills* coletadas | dois mercados, dezembro de 2025 | p. 3 `[V]` |
| 27.365 e 15.082 | *skills* de cada mercado, skills.rest e skillsmp.com | antes dos filtros | p. 3 `[V]` |
| 7.353 (17,3%) | excluídas por repositório apagado (erro 404) | coleta inicial | p. 4 `[V]` |
| 31.132 e 3.574 | *skills* únicas e scripts associados | depois dos filtros | p. 4 `[V]` |
| 89,2% e kappa 0,86 | acordo da classificação automática de função com a manual | amostra de 1.218 (3,9%) | p. 4 `[V]` |
| 71,4% e 91,2% | precisão e revocação só com as regras estáticas | sem o LLM | p. 5 `[V]` |
| 94,5% e 91,0% | veredito igual entre três execuções e entre três variantes do *prompt* | estabilidade do classificador | p. 6 `[V]` |
| 12.847 | *skills* candidatas apontadas pela primeira etapa | análise estática e LLM-Guard | p. 6 `[V]` |
| kappa 0,83 | acordo entre os dois anotadores humanos | 200 *skills*, 63 vulneráveis | p. 7 `[V]` |
| 86,7% e 82,5% | precisão e revocação do SkillScan | contra o rótulo humano nas 200 | p. 7 `[V]` |
| 84,5% e 83,8% | as mesmas, ponderadas pelo inverso da probabilidade de sorteio | correção da amostra estratificada | p. 7 `[V]` |
| 90,6% e 24,8% | precisão e prevalência quando se exclui a categoria de segurança e *red team* (teste ofensivo) | análise de sensibilidade | p. 7 `[V]` |
| 26,1% (8.126) | *skills* com pelo menos um padrão potencialmente perigoso | 31.132 | p. 9 `[V]` |
| 23,1% a 30,2% | intervalo de confiança de 95% da prevalência | propaga o erro do detector | p. 9 `[V]` |
| 26,5% | prevalência corrigida pelo estimador de Rogan-Gladen (especificidade 94,2%) | correção do erro do detector | p. 9 `[V]` |
| 5,2%, 8,1% e 12,8% | gravidade máxima alta, média e só baixa | todas as *skills* analisadas | p. 10 `[V]` |
| 13,3% e 11,8% | exfiltração de dados e escalada de privilégio | idem; uma *skill* pode ter várias | p. 10 `[V]` |
| 7,4% e 0,7% | cadeia de suprimentos e injeção de instruções | idem | p. 10 `[V]` |
| 87 e 23 (26,4%) | *skills* de maior risco e as que têm indício claro de má intenção | revisão das de maior risco | p. 10 `[V]` |
| 40,6% e 24,2% | taxa de *skills* marcadas com e sem scripts | razão de chances (OR) 2,12, intervalo 1,93 a 2,33 | p. 11, Tabela 10 `[V]` |
| 44,5% e 27,3% | com mais e com até 500 linhas | OR 2,14 | p. 11, Tabela 10 `[V]` |
| 47,9% e 36,8% | com 5 ou mais dependências externas e sem esse fator | OR 1,58 | p. 11, Tabela 10 `[V]` |
| 41,4% e 43,7% | com e sem manutenção nos últimos 90 dias | OR 0,91, sem significância (p = 0,47) | p. 11, Tabela 10 `[V]` |
| 67,4% e 21,4% | taxa bruta e ajustada na categoria de segurança e *red team* | o ajuste retira o que é esperado em ferramenta de segurança | p. 11 `[V]` |
| 25 e 18 (72%) | *skills* executadas no piloto e com comportamento confirmado | só casos de gravidade alta e confiança alta | p. 17 `[V]` |
| 86,0% e 82,0% | precisão e revocação do SkillScan na comparação com outros analisadores | 100 *skills*, metade vulneráveis | p. 18 `[V]` |
| 58,0%, 64,0% e 68,0% | revocação de Bandit, Semgrep e Snyk Code | mesmas 100; nenhum acha injeção de instruções | p. 18 `[V]` |

## 4. O que é comparado

- ***Skills* com e sem scripts**, longas e curtas, com muitas e poucas dependências, com e sem manutenção recente (p. 11, Tabela 10). `[V]`
- **Categorias de função**, só na amostra categorizada, com aviso dos autores de que as taxas são indicativas (pp. 4 e 11). `[V]`
- **SkillScan completo × só regras estáticas** (pp. 5-7). `[V]`
- **SkillScan × Bandit, Semgrep e Snyk Code** em 100 *skills* (pp. 17-18). `[V]`
- **Não há comparação** entre usar e não usar *skills*, nem entre mercados quanto ao efeito no usuário. `[I]`

## 5. Limites

**Declarados pelos autores:**

- Os 26,1% misturam má intenção, descuido e padrões ambíguos; devem ser lidos como padrões que pedem revisão, não como *skills* comprovadamente maliciosas (p. 12). `[V]`
- Viés de sobrevivência: os repositórios apagados ficaram de fora (pp. 4 e 13). `[D]`
- O classificador não é determinístico: 5,5% de variação entre execuções e 9,0% entre variantes do *prompt* (p. 13). `[V]`
- Retrato de dezembro de 2025, só de mercados públicos; não cobre *skills* de empresa nem as trocadas por fora (pp. 13 e 17). `[V]`
- Intervalos por categoria largos; as diferenças entre categorias não são significativas (p. 17). `[D]`
- A associação com scripts pode refletir complexidade, e não intenção (p. 17). `[D]`

**Achados na leitura:**

- O texto se contradiz sobre executar código. A seção de ética diz que a análise é puramente estática e que nada foi executado (p. 13), e o apêndice de validade repete que as *skills* marcadas não foram executadas (p. 17); o mesmo documento relata 25 *skills* executadas em contêineres (p. 17). `[V]`
- O texto diz que não houve comparação com Semgrep, Bandit e Snyk (p. 17) e a apresenta logo depois (pp. 17-18). `[V]`
- A mesma contagem, 3.574, aparece como número de scripts (p. 4) e como número de *skills* com scripts (p. 8). `[V]`
- A Tabela 10 não fecha com a prevalência geral em três das quatro linhas (ver a seção 8). `[I]`
- Só *skills* em inglês (p. 4). `[V]`

## 6. O que o projeto usa

- **No artigo v2.** A [fundamentação](../publicacoes/latex/artigo-outlook-v2/sections/fundamentacao.tex) (linha 54) cita as 31.132 *skills*, os 26,1% e o fator 2,12, e usa o conjunto como razão para escrever *skills* curtas e específicas e não instalar coleções de terceiros. O fator 2,12 é uma **razão de chances**, não uma razão de probabilidades (seção 8). `[V]`
- **Pergunta de processo** (como operar um processo de pesquisa apoiado por agentes que seja rastreável e reprodutível, em [perguntas](../publicacoes/latex/artigo-outlook-v2/sections/perguntas.tex)): o estudo sustenta tratar as *skills* do *harness* como código que se revisa antes de usar. `[I]`
- **Subpergunta sobre controles de qualidade e proveniência:** dá uma taxonomia de 14 padrões que serve de roteiro de revisão (p. 9). `[I]`
- **Recomendações dos autores** que podem virar regra de repositório: revisão obrigatória, ambiente isolado, dependências com versão fixa, permissões mínimas e preferência por fonte oficial (p. 12); varredura estática antes de publicar (p. 20). `[D]`
- **Não responde** à pergunta central sobre o que muda do período pré-LLM para o pós-LLM no ciclo de curadoria e descoberta. `[I]`

## 7. O que não podemos afirmar

- Que 26,1% das *skills* são maliciosas ou exploráveis: são padrões apontados por detector automático, com precisão de 86,7% na amostra rotulada (pp. 7 e 12). `[V]`
- Que *skills* com scripts têm 2,12 vezes mais **probabilidade** de risco: o número é razão de chances (p. 11). `[I]`
- Que o script causa o risco: é associação (p. 17). `[V]`
- Que os números valem para *skills* em português, de empresa, de repositório de pesquisa ou depois de dezembro de 2025 (pp. 4, 13 e 17). `[I]`
- Que o estudo mede se *skills* ajudam ou atrapalham a tarefa: não mede desempenho. `[V]`
- Que *skills* de pesquisa bibliográfica ou de curadoria de dados têm este perfil de risco: não há essa categoria na análise (p. 11, Tabela 9). `[I]`
- Que as *skills* deste repositório foram verificadas com o SkillScan: não foram. `[I]`

## 8. Cálculos e leituras nossas (`[I]`)

- **Razão de probabilidades dos scripts:** 40,6 dividido por 24,2 dá 1,68. O 2,12 publicado é a razão de chances, que fica acima da razão de probabilidades quando o evento é frequente. A conta com os valores arredondados dá chances de 0,684 e 0,319, razão perto de 2,14.
- **Linha dos scripts fecha com o total:** 11,5% das *skills* com scripts a 40,6% e 88,5% sem a 24,2% dão 26,1%.
- **As outras linhas não fecham:** a nota da tabela diz que a base é a taxa de quem não tem o fator. Então a taxa geral teria de ficar entre as duas colunas. Em tamanho (44,5 e 27,3), dependências (47,9 e 36,8) e manutenção (41,4 e 43,7), as duas ficam acima de 26,1%. Ou essas linhas vêm de um subconjunto não declarado, ou há erro. Não usar os três pares sem conferir.
- **Peso da classificação:** com precisão de 86,7%, cerca de 1 em cada 7 *skills* marcadas na amostra era alarme falso.

## 9. Referências cruzadas

- [Li et al. (2026), SkillsBench](Li-2026-skillsbench.md): mede o efeito de *skills* sobre tarefas, o que este estudo não mede. `[I]`
- [Liu et al. (2026), *skills* em condições realistas](Liu-2026-skills-na-pratica.md): mesmo sobrenome do primeiro autor, outro estudo e outra pergunta; não confundir as chaves `liu2026security` e `liu2026wild`. `[I]`
- [Barbaste et al. (2026), arquitetura de *harnesses*](Barbaste-2026-harness.md): situa as *skills* e as permissões dentro do *harness*. `[I]`

## 10. Para o autor reler

1. Trocar em `fundamentacao.tex`, linha 54, "2,12 vezes mais propensas" por redação que diga as duas taxas, 40,6% e 24,2% (p. 11), e que 2,12 é razão de chances. Os próprios autores escrevem *more likely* (p. 1). `[V]`
2. Decidir se o artigo diz que a detecção é automática (precisão 86,7%, revocação 82,5%) e que o retrato é de dois mercados em dezembro de 2025 (pp. 1 e 7). `[I]`
3. Registrar no `refs.bib` a versão lida, `arXiv:2601.10338v1`, e conferir se há versão posterior que corrija as contradições. `[NV]`
4. Decidir se vale passar as *skills* do repositório pela taxonomia de 14 padrões (p. 9). `[H]`

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: avaliação empírica. Abordagem: compara os dois.

Mede vulnerabilidades em skills de agentes de IA (pacotes com SKILL.md e scripts) coletadas em dois marketplaces em dezembro de 2025, num conjunto de 31.132 skills analisadas. Usa o SkillScan, que combina análise estática com classificação por LLM e LLM-Guard, e o compara com ferramentas estáticas tradicionais (Bandit, Semgrep e Snyk Code).

### Conclusões do estudo

- Cerca de um quarto das skills tem pelo menos uma vulnerabilidade, em 14 padrões de quatro categorias. (p. 1: «pervasive security risks: 26.1% of skills contain at least one vulnerability, spanning 14 distinct patterns across four categories»)
- Os autores concluem que há necessidade urgente de sistemas de permissão baseados em capacidades e de triagem de segurança obrigatória. (p. 1: «These results demonstrate an urgent need for capability-based permission systems and mandatory security vetting»)
- Recomendação: em produção, priorizar padrões estáticos pela reprodutibilidade. (p. 6: «For production deployment, static patterns should be prioritized for reproducibility»)

### Subpergunta 1: tarefas e automação

- Os autores desenvolveram um pipeline automático para coletar skills de marketplaces. (p. 3: «We developed an automated pipeline to crawl agent skills from marketplaces»)
- A detecção é automática, mas calibrada por validação manual, o que viabiliza análise em escala de ecossistema. (p. 7: «This two-stage methodology—automated detection calibrated by manual validation—enables ecosystem-scale analysis infeasible through purely manual review»)

### Subpergunta 2: arquiteturas

- Os autores justificam um desenho em duas etapas: padrões estáticos amplos dão recall e a classificação por LLM dá precisão. (p. 6: «This two-stage design is critical: broad static patterns provide high recall (catching most potentially dangerous code), while LLM classification provides precision»)
- Os sinalizados pelo scanner estático ou pelo LLM-Guard passam por classificação adicional com o Claude 3.5 Sonnet. (p. 6: «Skills flagged by either the static scanner or LLM-Guard undergo additional classification using Claude 3.5 Sonnet with temperature 0»)

### Subpergunta 3: papel das pessoas

- Dois pesquisadores com experiência em testes de invasão rotularam de forma independente as skills da validação. (p. 7: «Two security researchers with penetration testing experience independently labeled 200 stratified-sampled skills»)
- Em 60 skills sinalizadas, a revisão manual achou 68,3% com comportamento compatível com ferramenta legítima. (p. 11: «Manual review of 60 flagged skills found 68.3% exhibited behaviors consistent with legitimate tooling»)

### Subpergunta 4: qualidade e proveniência

- Os autores admitem viés de sobrevivência: skills maliciosas tendem a sair da base, o que pode afetar os achados. (p. 4: «This exclusion introduces a methodological caveat: survivorship bias may affect our findings, as malicious skills are likely disproportionately removed»)
- Na reprodução, o classificador por LLM teve 94,5% de veredictos idênticos ao rodar três vezes o conjunto completo de candidatos. (p. 6: «To assess reproducibility, we ran the classifier three times on the full candidate set (94.5% identical verdicts)»)

### Subpergunta 5: avaliação

- Na validação, o detector teve precisão de 86,7% e recall de 82,5%; os falsos positivos vêm de ferramentas legítimas. (p. 12: «Our framework achieves 86.7% precision and 82.5% recall; false positives arise from legitimate security tools»)
- Dos skills testados na validação dinâmica, 18 (72%) mostraram comportamento malicioso confirmado, em linha com a previsão estática. (p. 17: «18 (72%) exhibited confirmed malicious behavior matching static predictions (successful credential reads, outbound connections to flagged domains)»)
- Os intervalos por categoria se sobrepõem, então diferenças entre categorias não são estatisticamente significativas. (p. 7: «Per-category intervals (±10–14%) overlap substantially due to smaller sample sizes (n=28–45 per category), meaning differences between categories are not statistically»)

### Subpergunta 6: lacunas

- A prevalência pode cair com a melhora da triagem das plataformas ou subir se atacantes explorarem a superfície. (p. 8: «Prevalence rates are likely unstable: they may decrease as platform vetting improves and obvious vulnerabilities are removed»)
- Os autores apontam como direções futuras a análise dinâmica, estudos longitudinais e estudos com usuários sobre confiança. (p. 13: «These limitations point to key future directions: dynamic analysis to confirm exploitability, longitudinal studies to track ecosystem evolution, and user studies on trust assessment»)

### O que foi medido

- precisão e recall agregados na validação: precisão 86,7% ± 4,7%; recall 82,5% ± 5,3% (amostra de validação com anotação manual) (p. 7: «aggregate metrics are: Precision 86.7% ± 4.7%, Recall 82.5% ± 5.3%, F1 84.6% ± 5.0%»)
- prevalência de skills com pelo menos um padrão de vulnerabilidade: 26,1% (conjunto completo de skills analisadas com o SkillScan; 8.126 skills sinalizadas) (p. 9: «Of the 31,132 skills analyzed using SkillScan automated detection, 26.1% contain at least one potentially dangerous pattern (8,126 skills flagged)»)
- taxa de vulnerabilidade ajustada da categoria Security/Red-team: 21,4% após ajuste (categoria Security/Red-team, amostra categorizada) (p. 11: «After adjustment for legitimate tools, the estimated true vulnerability rate for Security/Red-team is approximately 21.4%»)
- taxa de vulnerabilidade com e sem scripts executáveis: 40,6% com scripts; 24,2% sem scripts (skills com scripts executáveis contra skills só de instruções) (p. 12: «Skills bundling executable scripts show 40.6% vulnerability rate compared to 24.2% for instruction-only skills»)
- efeito do tamanho da skill sobre a vulnerabilidade: 2,14 vezes mais provável (skills com mais de 500 linhas) (p. 12: «Larger skills (exceeding 500 lines) are 2.14 times more likely to contain vulnerabilities»)

### Antes e depois dos LLMs

- A vantagem de recall do SkillScan vem de padrões específicos de skills e da análise semântica por LLM para ofuscação. (p. 18: «SkillScan’s recall advantage stems from (1) agent-skill-specific patterns (instruction override, exfiltration commands) and (2) LLM-based semantic analysis for obfuscation»)
- Nos padrões de código de cadeia de suprimento, ferramentas estáticas sem LLM igualaram ou superaram o SkillScan. (p. 18: «Existing tools excelled at code-level supply chain patterns (unpinned dependencies, unsafe deserialization) where they matched or exceeded SkillScan»)

### Limites

- A taxa de 26,1% mistura intenção maliciosa, práticas negligentes e padrões ambíguos. (p. 12: «Our 26.1% prevalence conflates intentional malice, negligent practices, and ambiguous patterns»)
- O estudo usa só análise estática e semântica; as skills sinalizadas não foram executadas para confirmar a exploração. (p. 17: «Our study relies entirely on static and semantic analysis; we did not execute flagged skills in sandboxed environments to confirm exploitability»)
- A validação dinâmica cobre só 0,3% das skills sinalizadas e só casos de alta confiança. (p. 17: «This validation covers only 0.3% of flagged skills and only high-confidence cases»)
- Skills de segurança/red-team são “perigosos por design”, o que limita a validade da medição. (p. 7: «Security/Red-team skills are “dangerous by design,” creating a measurement validity limitation»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
