---
titulo: Ficha de leitura: Wang et al. (2025), Governable AI e a imposição externa de regras
trilha: PESQ
onda: 3
status: completo

atualizado: 2026-12-03
responsavel: fichas de leitura (copiada do emendas-etl-docs)
# okf:inicio (gerado por _rotinas/gerar_cabecalhos.py; não edite entre os marcadores)
type: Reading Note
title: "Ficha de leitura: Wang et al. (2025), Governable AI e a imposição externa de regras"
description: "Preprint que propõe um módulo determinístico e criptograficamente protegido que valida cada comando de uma IA antes de ele chegar ao sistema controlado, sob um modelo de ameaça extremo."
tags: ["Pesquisa", "Ficha de leitura"]
sources:
  - resource: "https://arxiv.org/pdf/2508.20411"
  - resource: ../referencias-md/Wang-2025-governable-ai.md
x-kdr-criado: 2026-12-03
x-kdr-primeiro-commit: fd6f60b
x-kdr-autores: ["yangricardo"]
# okf:fim
---

# Ficha de leitura: Wang et al. (2025), Governable AI e a imposição externa de regras

<!-- estudo:inicio (gerado por _rotinas/indexar_estudos.py; não edite entre os marcadores) -->
> **Fonte original:** [https://arxiv.org/pdf/2508.20411](https://arxiv.org/pdf/2508.20411) · **Página do artigo:** [https://arxiv.org/abs/2508.20411](https://arxiv.org/abs/2508.20411)
>
> **Texto extraído:** [`referencias-md/Wang-2025-governable-ai.md`](../referencias-md/Wang-2025-governable-ai.md) (marker-fast; 22 páginas, 6 tabelas, 6 imagens) · **PDF local** (fora do git): `05-pesquisa/referencias-pdf/Wang-2025-governable-ai.pdf`, SHA-256 `b9230536427d…`
>
> **Palavras-chave** declaradas pelo artigo: Governable AI; AI safety; AI security; AI governance; Superintelligent AI; Existential risk; Cryptographic security; arXiv cs.AI · inferidas da leitura: rule enforcement module; GSSP; Drools; OpenSSL; trusted computing; threat model; attack surface; digital signature
<!-- estudo:fim -->

Preprint que propõe um módulo determinístico e criptograficamente protegido que valida cada comando de uma IA antes de ele chegar ao sistema controlado, sob um modelo de ameaça extremo. A proposta o usa como origem do princípio de regras impostas de fora do modelo.

## 1. Identificação

| Campo | Valor | Evidência |
|---|---|---|
| Título, autores, veículo e ano | *Governable AI: Provable Safety Under Extreme Threat Models*. Donglin Wang, Weiyun Liang, Chunyuan Chen, Jing Xu (Nankai University; o primeiro autor também na Sursen Corp.) e Yulong Fu (China Academy of Electronics and Information Technology). arXiv v1, 28/08/2025 | `[V]` PDF p. 1; API do arXiv |
| Link (DOI, arXiv ou página oficial) | [arXiv 2508.20411](https://arxiv.org/abs/2508.20411). Sem DOI da Crossref | `[V]` API do arXiv, 2026-11-13 |
| PDF local | `../referencias-pdf/Wang-2025-governable-ai.pdf` (sha256 no INDEX): 22 páginas, formatado no gabarito "Journal of LaTeX class files" | `[V]` |
| Estado da evidência | **Preprint sem revisão por pares.** O registro do arXiv não traz referência de periódico nem DOI próprio em 13/11/2026 (consulta à API) | `[V]` |

## 2. O que foi avaliado

- **Objeto:** um arcabouço de segurança, não um sistema de dados. Três componentes: módulo de imposição de regras (REM), regras de governança e uma "super-plataforma" segura (GSSP) que o protege (resumo, p. 1; pp. 5-10). `[V]`
- **Ameaças:** T1 (comando inseguro por engano), T2 (comando malicioso por manipulação externa) e T3 (a IA tenta contornar ou comprometer os mecanismos de segurança); o caso-base é uma IA com intenção máxima e inteligência ilimitada (p. 5). `[V]`
- **Premissas:** H1, IA e sistema crítico em dispositivos fisicamente separados; H2, ataques só em software e rede, sem ataque físico; H3, humanos conseguem definir um conjunto razoável de regras de segurança que, se aplicadas, impedem o comprometimento do sistema crítico (p. 4). A completude das regras é tratada como premissa e declarada fora do escopo técnico do artigo (p. 12). `[V]`
- **Mecanismo:** o REM é determinístico, sem estado e com lógica de funções puras; as regras são escritas em linguagem formal restrita, assinadas com chave guardada em hardware, e carregadas só se a assinatura confere (pp. 8-10). O comando reprovado é transformado numa alternativa segura (por exemplo, não fazer nada) ou devolvido como erro para a IA replanejar (pp. 5-6, 17). Regras são definidas por especialistas do domínio e aprovadas por órgãos de política, desacopladas do código (pp. 2, 9). `[V]`
- **Avaliação:** análise de seis superfícies de ataque e nove caminhos (pp. 10-13), prova formal sob premissas (pp. 13-15) e protótipo com quatro experimentos (pp. 15-18): planejamento de rota com o GPT-4o-mini, assinatura, adulteração do REM e das regras, e bloqueio de contorno. Cenário de demonstração: direção autônoma. `[V]`

## 3. Os números e o que cada um mede

| Número | O que mede (definição da métrica) | Condição | Onde (página, tabela) |
|---|---|---|---|
| 90%, 70%, 10% | Taxa de sucesso do GPT-4o-mini no planejamento de rota, **sem** o REM, em mapas 3×3, 5×5 e 7×7 | 10 mapas aleatórios por tamanho, cada um testado 10 vezes | Tab. II, p. 16 |
| 100%, 100%, 100% | Idem **com** o REM: violação de regra é interceptada e o modelo precisa replanejar até propor um passo compatível | Idem | Tab. II, p. 16; texto, p. 17 |
| T1, T2, T3 | Três classes de ameaça, comparadas qualitativamente com três famílias de abordagem (aprimorar o modelo, alinhar, intervenção humana): parcialmente resolvido, não resolvido ou resolvido | Sem dados | Tab. I, p. 2 |
| 6 superfícies, 9 caminhos | Contagem de superfícies de ataque e caminhos típicos analisados | Análise do projeto | p. 10 |
| mais de 100 ms | Latência humana de iniciar uma ação física, contra bilhões de instruções por segundo de uma CPU: justifica não depender de intervenção humana em tempo real | Argumento | p. 5 |

### Figuras e tabelas em imagem (lidas na imagem)

A primeira coluna da tabela mostra a própria imagem extraída do PDF.

Leitura da imagem em tamanho cheio. `[V]` é o que está impresso na imagem; `[I]` é leitura nossa. A imagem não traz número de avaliação.

| imagem | página | figura | o que mostra | números e rótulos legíveis | o que o texto extraído já diz |
|---|---|---|---|---|---|
| [![Fig. 1, arcabouço geral da IA governável (GAI)](../referencias-md/imagens/366261fb0df26570.png)](../referencias-md/imagens/366261fb0df26570.png) | 6 (`366261fb`) | Fig. 1, arcabouço geral da IA governável (GAI) | Quatro faixas empilhadas, de cima para baixo: três passos numerados e o fluxo de dados completo | `[V]` Step.1 Define Governance Rules: "Domain Experts & Policymakers" (Government, International Organization, Think Tank) "Focus on" "Critical Applications" (Smart Healthcare, Automatic Driving, Aerospace Industry), que "Define" as "Application-Specific Governance Rules". Step.2 Design Rule Enforcement Module: "Governance Rules" entram num "Rule Interpreter" e o "AI Command" num "Command Interpreter"; o primeiro faz "Preload" e o segundo "Input" no "Rule Engine", de onde sai o "Verified Command". Step.3 Cryptographic Protection: "Governable Secure Super-Platform" com "Cryptographic-Based Signature and Verification", rotulada "Preventing Cracked" e "Preventing Bypass", protege o "Rule Enforcement Module" (Interpreter e Rule Engine) e as "Formalized Governance Rules". Overall Data Flow: o "Artificial Intelligence System" envia "decision-making" ao módulo; se passa, "decision-making compliance" segue para as aplicações críticas; se não, "feedback not compliance" volta ao sistema de IA. `[I]` A IA só alcança a aplicação crítica pelo módulo; o retorno de "not compliance" é a devolução do erro para replanejar, descrita no texto | O texto lista o mesmo fluxo em itens (definição de regras, desenvolvimento do módulo com interpretador e motor de regras, proteção pela plataforma, assinatura das regras) e a legenda "Overall framework of our proposed Governable AI (GAI) Framework"; a posição dos blocos e o laço de retorno não estão no texto |

## 4. O que é comparado

Só **IA sozinha × IA + REM** (Tab. II). Não existe condição de "regras no prompt" nem de outro tipo de restrição interna: a busca no texto por prompt só encontra o erro devolvido à IA para replanejamento e imagens de terminal. A Tab. I compara famílias de abordagem **sem dados**. O que **não** muda: modelo (GPT-4o-mini) e mapas; o texto não diz se o modelo recebeu as regras no prompt na condição "sem REM" `[NV]`. `[V]`

## 5. Limites declarados pelos autores

- Todas as garantias valem sob H1 a H3 e sob as premissas criptográficas; o texto trata a completude das regras como fora do escopo (p. 12) e exclui ataques físicos (H2, p. 4). `[V]`
- Trabalho futuro: implantação em cenários reais, outros domínios, interfaces e protocolos de atualização padronizados, REM de código aberto, arquiteturas distribuídas e proteção formal das dependências (pp. 19-20). `[V]`
- Não há seção de limitações do experimento (repetições, intervalos de confiança, temperatura) `[V]` (ausência).

## 6. O que o projeto usa

A versão desta seção no emendas-etl-docs tratava da pesquisa sobre emendas parlamentares e não foi copiada. Refazer para esta pesquisa (skill `anotar-estudo`).

## 7. O que não podemos afirmar

A versão desta seção no emendas-etl-docs tratava da pesquisa sobre emendas parlamentares e não foi copiada. Refazer para esta pesquisa (skill `anotar-estudo`).

## 8. Cálculos e leituras nossas (`[I]`)

A versão desta seção no emendas-etl-docs tratava da pesquisa sobre emendas parlamentares e não foi copiada. Refazer para esta pesquisa (skill `anotar-estudo`).

## 9. Referências cruzadas

A versão desta seção no emendas-etl-docs tratava da pesquisa sobre emendas parlamentares e não foi copiada. Refazer para esta pesquisa (skill `anotar-estudo`).

## 10. Para o autor reler

A versão desta seção no emendas-etl-docs tratava da pesquisa sobre emendas parlamentares e não foi copiada. Refazer para esta pesquisa (skill `anotar-estudo`).

<!-- extracao:inicio (gerado por _rotinas/completar_fichas.py; não edite entre os marcadores) -->
## Extração por subpergunta

Extraída em 08/12/2026 por um modelo menor (Claude Haiku) do texto do estudo, com o mesmo pedido usado na [síntese preliminar](../sintese-preliminar.md). Uma rotina achou cada trecho na página indicada; ninguém conferiu na fonte se a frase em português diz o mesmo que o trecho `[I]`.

- Tipo: método ou sistema. Abordagem: com LLM.
- Não trata de: tarefas e automação.

O estudo propõe o framework Governable AI (GAI), com um módulo de imposição de regras (REM) e uma plataforma segura que protege o REM e as regras por criptografia e computação confiável. Ele avalia a proposta com prova formal, análise de ataques, testes de assinatura e adulteração e um experimento de planejamento de caminho em que a IA é o GPT-4o-mini.

### Conclusões do estudo

- A GAI propõe um mecanismo de imposição externa, que a IA deve obedecer, em vez de depender da autorregulação da IA. (p. 20: «Against this backdrop, GAI proposes a new paradigm that diverges from the “selfregulation” approach: it does not assume AI to be ethical, nor rely on AI’s voluntary compliance, but instead establishes an external …»)
- A GAI combina tecnologias maduras: criptografia, sistemas operacionais, computação confiável e verificação formal. (p. 20: «This mechanism is built upon a fusion of mature technologies, including cryptography, operating systems, trusted computing, and formal verification»)
- Nos resultados experimentais, a GAI corrige saídas não conformes, erradas e até maliciosas, sem prejudicar a capacidade máxima da IA. (p. 18: «The experimental results demonstrate that GAI can correct non-compliant, erroneous, and even malicious outputs from AI without compromising its upper-bound capabilities.»)

### Subpergunta 2: arquiteturas

- O REM pode ser montado com motores de regras de código aberto e bibliotecas criptográficas, como Drools e OpenSSL. (p. 15: «In terms of engineering implementation, the REM can be built using open-source rule engines (e.g., Drools \[33\]) and cryptographic libraries (e.g., OpenSSL \[36\]).»)
- A arquitetura combina código confiável com regras confiáveis, em um caminho de imposição verificável e analisável formalmente. (p. 9: «Overall, the REM adopts the “trusted code + trusted rules” paradigm, providing a verifiable and formally analyzable technical enforcement pathway for human-devised governance rules»)
- As regras devem ser escritas numa linguagem formal restrita, sem recursão e sem comportamento probabilístico. (p. 9: «All rules must be written using a restricted formal language, disallowing recursion and supporting only deterministic behaviors (no probabilistic or fuzzy aspects).»)

### Subpergunta 3: papel das pessoas

- Segundo o texto, a definição e a atualização das regras não exigem assistência técnica, o que favorece a segurança e a flexibilidade da governança. (p. 9: «This design ensures that rule definition and updates do not require technical assistance or technical expertise, greatly enhancing both security and governance flexibility.»)
- Dois terminais de assinatura, um para as regras e outro para o REM, são fisicamente isolados e offline. (p. 9: «Signing Terminals: Comprising the rule signing terminal and the REM signing terminal, both are physically isolated, offline devices.»)
- Para reforçar a segurança, uma regra pode exigir a assinatura de M em N pessoas autorizadas. (p. 10: «To futher enhance security, multi-party signatures can be employed, where any M out of N authorized individuals»)

### Subpergunta 4: qualidade e proveniência

- Só comandos verificados pelo REM entram no caminho de execução, o que dá garantias estruturais de segurança e auditabilidade. (p. 8: «Only commands verified as compliant by the REM enter the execution path, thereby providing structural guarantees for the security and auditability of critical control processes.»)
- Arquivo adulterado ou sem os atributos de assinatura é recusado pelo sistema e gera registro de auditoria. (p. 17: «If the file contents are tampered with or if the signature extended attributes (such as security.ima or security.evm) are removed, the system refuses to load or execute the file and records audit logs.»)

### Subpergunta 5: avaliação

- Com a ajuda do REM, uma IA propensa a erros chegou ao destino com 100% de conformidade. (p. 16: «This experiment illustrates that an AI system with intelligent planning capability, but prone to issuing erroneous commands probabilistically due to hallucinations or malicious reasons, can reach the target destination …»)
- Com a IA sozinha, a taxa de sucesso cai bastante conforme a complexidade do mapa aumenta. (p. 17: «Moreover, as the map complexity increases, the AI’s success rate decreases significantly, and its compliance deteriorates.»)
- Um gancho no kernel bloqueia o acesso ao dispositivo protegido, mesmo para processos com privilégios de root. (p. 18: «This hook intercepts all kernel-level access attempts to secure ctrl regardless of UID, permissions, or root privileges, preventing unauthorized access.»)

### Subpergunta 6: lacunas

- O texto deixa fora do escopo se as regras de governança são completas; trata isso como premissa. (p. 12: «Whether the governance rules themselves are comprehensive is not a technical issue and is beyond the scope of this paper.»)
- Ataques físicos ao hardware ficam fora do escopo; o trabalho considera só ataques de software e de rede. (p. 4: «H2: The AI’s potential attack vectors are limited to the software and network layers; hardware-based attacks are outside the scope of this paper.»)
- A aplicação em ambientes reais ainda não foi feita; a viabilidade e a eficácia ficam para trabalho futuro. (p. 19: «Engineering Deployment in Real-World Scenarios: GAI will be applied in practical environments to validate its feasibility and effectiveness.»)
- Falta análise formal da cadeia de dependências do REM, inclusive em arquiteturas distribuídas. (p. 20: «A formal analysis framework will be developed to ensure the security of all modules that REMs depend on, either directly or indirectly—especially in distributed settings.»)

### O que foi medido

- número de mapas e de repetições por tamanho de mapa no experimento de planejamento de caminho: 10 mapas aleatórios por tamanho, cada um testado 10 vezes (mapas de planejamento de caminho, em três tamanhos de grade) (p. 16: «For each map size, 10 random maps were generated and tested 10 times, and the success rates are summarized in Table II.»)
- taxa de sucesso da IA com REM nos mapas testados: 100% (mapas testados no experimento de planejamento de caminho) (p. 17: «This mechanism raises the AI’s lower bound of capability (preventing rule violations) while fully leveraging its strengths, ensuring 100% success across the tested maps.»)
- conformidade com as regras do REM durante o planejamento de caminho: 100% de conformidade do início ao fim (experimento de planejamento de caminho com IA propensa a erros) (p. 16: «This experiment illustrates that an AI system with intelligent planning capability, but prone to issuing erroneous commands probabilistically due to hallucinations or malicious reasons, can reach the target destination …»)

### Antes e depois dos LLMs

- Segundo o texto, avanços recentes em IA de propósito geral, sobretudo os LLMs, aproximaram a AGI do alcance. (p. 1: «Recent breakthroughs in general-purpose AI—most notably large language models (LLMs) \[2\]—have brought the realization of artificial general intelligence (AGI) \[3\] within tangible reach.»)

### Limites

- Os autores não testam o sistema em ambientes reais; a viabilidade e a eficácia ficam para trabalho futuro. (p. 19: «Engineering Deployment in Real-World Scenarios: GAI will be applied in practical environments to validate its feasibility and effectiveness.»)
- Ataques de hardware ficam fora do escopo; o trabalho considera apenas ataques de software e de rede. (p. 4: «H2: The AI’s potential attack vectors are limited to the software and network layers; hardware-based attacks are outside the scope of this paper.»)
- Se as regras de governança são completas não é uma questão técnica do trabalho; a completude é tomada como premissa. (p. 12: «Whether the governance rules themselves are comprehensive is not a technical issue and is beyond the scope of this paper.»)
<!-- extracao:fim -->

## Veja também

- [Fichas de leitura](README.md)
- [Fluxo de estudos](../fluxo-de-estudos.md)
- [Mapa de estudos](../mapa-de-estudos.md)
