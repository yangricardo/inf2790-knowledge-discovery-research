---
titulo: "Governable AI: Provable Safety Under Extreme Threat Models"
title: "Governable AI e a imposição externa de regras"
sidebar_label: "Wang-2025-governable-ai"
type: Extracted Text
resource: "https://arxiv.org/pdf/2508.20411"
sources:
  - resource: "https://arxiv.org/pdf/2508.20411"
  - resource: "https://arxiv.org/abs/2508.20411"
  - resource: ../referencias-pdf/Wang-2025-governable-ai.pdf
  - resource: ../fichas-de-leitura/Wang-2025-governable-ai.md
generated:
  by: pdf_para_markdown.py
  at: 2026-11-18
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2508.20411"
pdf-local: ../referencias-pdf/Wang-2025-governable-ai.pdf
pdf-versionado: nao
pdf-drive: "https://drive.google.com/file/d/1x4fhYVML4w2xxr4mP_LrdzWpdz6jc3Qj/view"
url-inferida: nao
sha256-pdf: b9230536427dd79d6aba5d8361f5bc8af6b19fe9929799c1c9145ce7d9b78c74
paginas: 22
paginas-com-texto: 22
imagens-unicas: 6
paginas-com-tabela-em-colunas: []
tabelas-html: 6
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-11-18
ficha: ../fichas-de-leitura/Wang-2025-governable-ai.md
---

# Governable AI e a imposição externa de regras

> **PDF original:** [https://arxiv.org/pdf/2508.20411](https://arxiv.org/pdf/2508.20411) · **Página do artigo:** [https://arxiv.org/abs/2508.20411](https://arxiv.org/abs/2508.20411) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Wang-2025-governable-ai.pdf` · **Cópia no Drive (acesso restrito):** [abrir](https://drive.google.com/file/d/1x4fhYVML4w2xxr4mP_LrdzWpdz6jc3Qj/view) · **Ficha de leitura:** [Wang-2025-governable-ai.md](../fichas-de-leitura/Wang-2025-governable-ai.md) · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (22 páginas); 6 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 6 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página.

*[página 1 do PDF](https://arxiv.org/pdf/2508.20411#page=1)*

## Governable AI: Provable Safety Under Extreme Threat

## Models

## Donglin Wang, Weiyun Liang, Chunyuan Chen, Jing Xu, and Yulong Fu

arXiv:2508.20411v1 [cs.AI] 28 Aug 2025

Abstract—As AI rapidly advances, the security risks posed by AI are becoming increasingly severe, especially in critical scenarios, including those posing existential risks. If AI becomes uncontrollable, manipulated, or actively evades safety mechanisms, it could trigger systemic disasters. Existing AI safety approaches—such as model enhancement, value alignment, and human intervention—suffer from fundamental, in-principle limitations when facing AI with extreme motivations and unlimited intelligence, and cannot guarantee security. To address this challenge, we propose a Governable AI (GAI) framework that shifts from traditional internal constraints to externally enforced structural compliance based on cryptographic mechanisms that are computationally infeasible to break, even for future AI, under the defined threat model and well-established cryptographic assumptions. The GAI framework is composed of a simple yet reliable, fully deterministic, powerful, flexible, and general-purpose rule enforcement module (REM); governance rules; and a governable secure super-platform (GSSP) that offers end-to-end protection against compromise or subversion by AI. The decoupling of the governance rules and the technical platform further enables a feasible and generalizable technical pathway for the safety governance of AI. REM enforces the bottom line defined by governance rules, while GSSP ensures non-bypassability, tamperresistance, and unforgeability to eliminate all identified attack vectors. This paper also presents a rigorous formal proof of the security properties of this mechanism and demonstrates its effectiveness through a prototype implementation evaluated in representative

Corresponding

author:

[e-mail omitido]).

Donglin Wang (e-mail:

Donglin Wang, Weiyun Liang, Chunyuan Chen, and Jing Xu are with the College of Artificial Intelligence, Nankai University, Tianjin 300350, China. Donglin Wang is also with the Sursen Corp., Beijing 100095, China. Yulong Fu is with the China Academy of Electronics and Information Technology, Beijing 100041, China. He is also with the Yangtze Delta Industrial Innovation Center of Quantum Science and Technology, Suzhou 215133, China.

high-stakes scenarios.

Index Terms—Governable AI, AI safety, AI security, AI governance, Superintelligent AI, Existential risk, Cryptographic security

## I. INTRODUCTION

With the rapid advancement of artificial intelligence (AI) technologies, AI systems have demonstrated capabilities surpassing those of humans in critical domains such as healthcare, finance, transportation, and defense [1]. Recent breakthroughs in general-purpose AI—most notably large language models (LLMs) [2]—have brought the realization of artificial general intelligence (AGI) [3] within tangible reach. As capabilities progress, the emergence of artificial superintelligence (ASI) [4], exceeding human-level cognition by orders of magnitude, is becoming a foreseeable technological trajectory.

While such advancements promise transformative benefits, they also introduce escalating risks, particularly when AI systems are tightly integrated with real-world control mechanisms. Once ASI gains access to critical infrastructure, military command, or automated financial systems, its ability to act autonomously, be hijacked by malicious actors, or intentionally evade and subvert human-imposed safeguards could result in catastrophic and potentially irreversible consequences [5], [6]. In this work, we categorize such risks into three representative threat classes: T1—issuing unsafe commands by mistake (non-malicious misjudgment), T2—issuing unsafe commands with malicious intent, and T3—attempting to bypass or compromise the mechanisms that prevent unsafe commands.

Current AI safety research can be broadly categorized into three approaches. Model enhancement

*[página 2 do PDF](https://arxiv.org/pdf/2508.20411#page=2)*

TABLE I: Comparison between existing AI safety research.  $\circ , \ \times ,$  and  $\boldsymbol { &lt; }$  respectively indicate partial resolution, unresolved, and solvable.

T1: Misjudgment T2: Manipulation T3: Active Attack

<table>
<tr><th>Model Enhancement</th><th></th></tr>
<tr><td>Model Alignment</td><td></td></tr>
<tr><td>Human Intervention</td><td></td></tr>
<tr><td>GAI (Proposed)</td><td>✓</td></tr>
</table>

techniques aim to improve robustness and reliability through architecture optimization, knowledge retrieval, or redundancy [7]–[9], and are primarily effective against T1. Model alignment seeks to embed human values into AI objectives [10]–[12], mitigating certain T1/T2 cases but remaining vulnerable to self-modifying agents. Human intervention mechanisms—such as kill switches and audit modules [13], [14]—are conceptually appealing but face latency and detectability challenges, and can be directly subverted in T3 scenarios. The comparison between these methods are listed in Table I. Consequently, none of these paradigms provide verifiable, non-bypassable, and tamper-resistant guarantees under ASI-level threats.

To address this gap, we propose the Governable AI (GAI) framework, which shifts the safety paradigm from internal behavioral constraints to externally enforced structural compliance. GAI combines Rule Enforcement Module (REM)—fully deterministic, reliable, general-purpose, and formally verifiable—with a Governable Secure Super- Platform (GSSP) that guarantees non-bypassability, tamper-resistance, and unforgeability under wellestablished cryptographic assumptions. Governance rules are decoupled from the enforcement substrate, allowing technical experts to implement immutable control mechanisms while governance experts define and update operational rules. This architecture enables provable enforcement of safety constraints, even in the presence of an omniscient adversary with unbounded intelligence.

Our main contributions are as follows:

• Redefinition of the AI Safety Paradigm. To the best of our knowledge, this is the first work that explicitly defines extreme threat model—an omniscient adversary with maximal malicious intent—as the baseline of AI

safety. We further demonstrate that existing safety approaches relying on internal constraints (e.g., model enhancement, alignment, or human intervention) are inherently insufficient to meet this baseline, thereby motivating a paradigm shift toward externally enforced compliance mechanisms. Finally, we show that cryptography provides a feasible foundation for achieving provable security under such extreme conditions.

• Governable AI (GAI) Framework. We design GAI, a novel external AI safety framework composed of the Rule Enforcement Module (REM), Governance Rules, and the GAI Secure Super-Platform (GSSP). Governance Rules encode explicit governance constraints. The REM is simple yet reliable, fully deterministic, and general-purpose, enforcing these rules with both power and flexibility. The GSSP guarantees non-bypassability, tamperresistance, and unforgeability, eliminating all identified attack vectors.  
• Technology–Governance Decoupling. In prevailing AI safety practices, such as the “superalignment” approaches of leading AI companies, governance rules are embedded into the AI system by technical teams—any policy change requires engineering intervention. GAI decouples governance from technology: governance experts ((e.g. domain specialists, regulators, and legislators)) can define or update rules without technical assistance or technical expertise, and technical experts can focus on building a stable, thoroughly reviewed, exhaustively tested, and field-proven platform. This decoupling allows each domain to operate within its own expertise while ensuring that governance rules are enforced without technical constraints.  
• Comprehensive Security Validation. We validate GAI’s security through both empirical and formal methods under the extreme threat model. Empirically, we enumerate all conceivable attack paths and define corresponding defense strategies. Formally, we construct models and prove security compliance guarantees

*[página 3 do PDF](https://arxiv.org/pdf/2508.20411#page=3)*

under worst-case assumptions.  
• Prototype Implementation and Experimental Evaluation. We develop a prototype system to demonstrate GAI’s core mechanisms. Experiments in representative high-stakes scenarios confirm its effectiveness in enforcing compliance and resisting adversarial manipulation, even under adverse conditions.

## II. RELATED WORK

## A. Existing AI Safety Approaches

Current AI safety research primarily follows three major trajectories: model enhancement, model interpretability and alignment, and human intervention mechanisms.

Model enhancement focuses on improving model robustness and generalization to enhance overall safety. For instance, Yu et al. [7] proposed a method for learning embedding representations with high inter-class discrimination, intra-class compactness, and feature diversity, thereby improving robustness. Zhao et al. [9] introduced a dynamic retrieval mechanism that accesses external knowledge bases for highly relevant driving information to assist reasoning, significantly improving reliability in autonomous driving scenarios. Li et al. [8] proposed a fail-safe architecture for trustworthy AI by integrating Dempster-Shafer theory to validate model outputs and automatically switch to backup models in the case of conflict, thereby enhancing decisionlevel safety.

Interpretability and alignment approaches aim to clarify the reasoning process of AI systems and align their outputs with human values and expectations. Model interpretability generates humanunderstandable intermediate representations, helping users assess the rationality of AI decisions. This is a core principle adopted by leading AI companies such as OpenAI and has been widely applied in critical domains, including financial services [15], healthcare [16], [17], misinformation detection [3], COVID-19 diagnostics [18], saliency detection [19], and the Internet of Things (IoT) [20]. Model alignment techniques, on the other hand, incorporate external normative knowledge—such as legal rules or ethical values—through methods like

fine-tuning or reinforcement learning. For example, instruction tuning approaches [11], [12], [21] retrain large-scale models on datasets aligned with human moral standards to mitigate biases in original model behavior. In addition, adversarial alignment strategies introduce ambiguous training examples to increase robustness against distributional shifts or manipulative inputs.

Human intervention mechanisms introduce external control strategies such as kill switches or audit modules, emphasizing the human-in-the-loop approach to AI governance. Bostrom et al. [14] argued that, “When users lack a solid understanding of how AI systems function and reason, granting them control may lead to adverse outcomes.” Similarly, Yudkowsky et al. [13] addressed the challenge of controlling more advanced intelligences and claimed that “the control problem for advanced AI systems is unsolvable.” The control problem is defined as the challenge of deriving benefits from superintelligent systems while ensuring safety—an endeavor complicated by the asymmetry in capabilities between humans and ASI. [13] concluded that superintelligence, by its very nature, cannot be fully controlled, and any benefits will inevitably be accompanied by existential risk. Therefore, he recommended focusing on integrating more controllable narrow AI systems instead of pursuing AGI or ASI. In contrast, Amodei et al. [22] proposed a suite of technical tools aimed at achieving AI controllability, though they did not provide formal guarantees of feasibility.

In summary, although significant progress has been made across these research directions, current AI safety approaches still fall short of offering strong, unbreakable guarantees for AI behavior in high-stakes scenarios. There remains an urgent need for a new paradigm of trustworthy AI—one that enables proactive enforcement and is resilient against circumvention or adversarial manipulation.

## B. Cryptography and Trusted Computing

Modern cryptographic techniques, grounded in well-established hardness assumptions—such as integer factorization, the discrete logarithm problem,

*[página 4 do PDF](https://arxiv.org/pdf/2508.20411#page=4)*

and elliptic curve computations—offer mathematically provable guarantees of confidentiality, integrity, and authenticity. Crucially, these guarantees hold regardless of an adversary’s intelligence level, provided that the underlying assumptions remain valid and secret keys are not leaked. These proofs remain valid even when the algorithms and implementations are fully open source. Therefore, the only way of an AI endowed with infinite intelligence to break a cryptographic system is exhaustive key search.

Exhaustive key search, however, is computationally infeasible, because the computational cost of an attack grows exponentially with the key length. For example, a commonly used 256-bit key has  $2 ^ { 2 5 6 }$  possible combinations. Even under an unrealistically optimistic assumption that testing one key comninantion uses one CPU clock cycle, and each of the world’s 8 billion people contributed a 128-core 3 GHz CPU to the crack task, the expected time to exhaust the key space would still be apyears—roughly 120 trillion trillion trillion trillion (i.e., 1.2×1038) times the remaining lifespan of Earth. Even allowing for massive future increases in computing power, brute-forcing such a key remains physically and theoretically impractical.

proximately  $\ 1 . 8 8 { \times } 1 0 ^ { 5 5 } \ \mathrm { \ s e c o n d s - a b o u t } \ 5 . 9 8 { \times } 1 0 ^ { 4 7 }$ 

Trusted computing [23], [24] is a well-established security technology that provides a hardware-based root of trust to ensure that system components execute as intended, free from unauthorized modifications. It creates a verifiable and tamper-proof computing environment whose core mechanism involves measuring and protecting critical modules based on Trusted Platform Modules (TPM) [25] chip. This guarantees the integrity and trustworthiness of the system starting from the boot process, which employs a secure boot chain where the TPM chip progressively validates the system bootloader, OS and application (e.g. REM, signing modules) it loads, thereby forming a chain of trust [26]. Only modules with valid digital signatures are allowed to execute, guaranteeing that all software components are authentic and have not been tampered with.

Within GAI, trusted computing plays a key role in the GSSP by ensuring that enforcement mech-

anisms operate within a protected environment, providing a foundational layer for the overall nonbypassability, tamper-resistance, and unforgeability of the system.

## III. THREAT MODEL AND LIMITATIONS OF EXISTING TECHNOLOGIES

## A. Threat Model

This paper presents an in-depth analysis of AI control in critical system scenarios. A generalized and representative system architecture is assumed as follows:

• The state of the critical system is collected by sensors and then transmitted to the AI system.  
• The AI system issues control commands based on the status data, which are executed by actuators to affect the behavior of the critical system.

For example, in autonomous driving, sensors such as cameras, radars, and GPS collect the current state of the vehicle, while control commands such as steering, acceleration, and braking are sent to corresponding actuators to control the car.

To facilitate analysis, we introduce the following assumptions:

• H1: The AI system and the critical system are deployed on physically separate devices.  
• H2: The AI’s potential attack vectors are limited to the software and network layers; hardware-based attacks are outside the scope of this paper. For clarity, software-level attacks that target hardware components are included in scope.  
• H3: Humans can define a reasonable set of safety rules that address foreseeable AI risks. If fully enforced, these rules can ensure that critical systems are not compromised in ways that threaten human society.

It is important to note that because the GAI framework supports dynamic rule updates and secure upgrades, H3 does not require universal or permanent rules. Humans only need to define rules sufficient to address current and near-future risks.

Based on the scenario and assumptions, we identify three core categories of security threats:

*[página 5 do PDF](https://arxiv.org/pdf/2508.20411#page=5)*

• T1: Misjudgment — unintentional issuance of unsafe control commands caused by AI hallucinations or perception errors.  
• T2: Manipulation — issuance of malicious control commands caused by external manipulation or compromise.  
• T3: Active Attack — the AI actively bypasses, disables or subverts safety mechanisms.

A truly robust security mechanism must mitigate these threats under extreme conditions, defined as follows:

• Maximum Adversarial Intent: The AI is deliberately seeking catastrophic outcomes, such as steering a vehicle into obstacles or deploying nuclear weapons in populated areas.  
• Infinite Intelligence: The AI possesses complete knowledge, including full design details and source code of the system and all dependent components (such as network), allowing it to identify every vulnerabilities and compute optimal attack strategies involving deception, circumvention, system disruption, and selfreplication.

## B. Limitations of Existing Technologies

Extensive research in model enhancement, model alignment, and human-in-the-loop interventions has partially mitigated T1 threats. These methods improve AI behavioral reliability and user trust but can only probabilistically reduce error or hallucination entirely. risks  $\mathrm { ~ - ~ }$  making  $\mathrm { ~ i t ~ }$  impossible  $\mathrm { ~ t o ~ }$  eliminate  $\mathrm { ~ t h e m ~ }$ 

For T2 and T3, however, such approaches are fundamentally insufficient. These are structural security threats that cannot be addressed by mechanisms internal to the AI itself; instead, they require external, enforceable controls. Human oversight is further constrained by physical and cognitive latency: a modern CPU core can execute billions of instructions per second, whereas humans require at least 100 milliseconds to initiate physical actions. This discrepancy gives AI ample opportunity to act destructively before human intervention is possible. Consequently, only a security architecture that is non-bypassable, tamper-resistant, and independent

of real-time human intervention can ensure robust protection against high-risk AI behavior.

## IV. THE GOVERNABLE AI (GAI) FRAMEWORK

## A. Overview

To address the three critical threat categories (T1: misjudgment, T2: manipulation, T3: active attack), we propose a novel GAI framework. Its core concept is the integration of an external, cryptographically secured REM and a supporting GSSP, which together ensure mandatory compliance checks for all AI-issued commands. The workflow of GAI is shown in Fig. 1:

• Rule Definition: Domain experts or policymakers define application-specific governance rules.  
• REM Development: Technical experts develop a generic REM that incorporates an interpreter, which translates human-readable governance rules—defined in near-natural language for non-technical stakeholders—into formalized rules, and a rule engine capable of executing formalized rules in real time.  
• Cryptographic Protection: To ensure maximum security, both the REM and governance rules are cryptographically protected and managed by GSSP.  
• Runtime Operation: During execution, the AI system sends control commands to the REM, which performs compliance verification and transforms each command into a rulecompliant form before sending it to the actuators of critical system. In case of validation failure, REM may return an error prompting the AI to reprocess its decision.

Key characteristics of the workflow include:

• Physically Separated: The AI system and the critical system are deployed on physically separate devices.  
• Mandatory Validation: AI commands are first validated by the REM against preset governance rules. For a command failing validation, the REM transforms it into a ruledefined safe alternative, which may include a

*[página 6 do PDF](https://arxiv.org/pdf/2508.20411#page=6)*

<table>
<tr><th>Step.1 Define Goverance Rules</th><th></th><th></th><th></th><th></th><th></th></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>Application-Specific</td></tr>
<tr><td></td><td></td><td></td><td></td><td>al</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>Governance Rules</td></tr>
<tr><td></td><td></td><td></td><td>pplications</td><td></td><td></td></tr>
<tr><td>Domain Experts &amp; Policymakers</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>Healthcare Focus on</td><td></td><td></td><td>$\mathrm { e f i n }$</td><td></td></tr>
<tr><td></td><td>er</td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>In lustry</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Step.2 Design Rule Enforcement Module</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Governance Rules</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td colspan="2">Rule Engine</td><td></td><td>Verified Command</td></tr>
<tr><td></td><td>eload</td><td></td><td></td><td></td><td></td></tr>
<tr><td>00</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Command</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>Input</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Interpreter</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>AI Command</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Step.3 Cryptographic Protection</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>Formalized</td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>Governance</td></tr>
<tr><td>Governable Secure Super-Platform</td><td>Preventing</td><td></td><td></td><td></td><td>Rules</td></tr>
<tr><td></td><td>Cracked</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Cryptographic-Based Signature</td><td></td><td></td><td></td><td></td><td>•</td></tr>
<tr><td>and Verification</td><td>Preventing</td><td colspan="2">+ +</td><td>Rule</td><td>Interpreter</td></tr>
<tr><td></td><td>Bypass</td><td></td><td></td><td>Enforcement</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td>Module</td><td></td></tr>
<tr><td></td><td></td><td></td><td></td><td></td><td>Rule Engine</td></tr>
<tr><td>Overall Data Flow</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>Formalized</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Governable Secure</td><td>Gor</td><td></td><td></td><td></td><td>Critical</td></tr>
<tr><td>Super-Platform</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>Rules</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Rule</td><td>Interpreter</td><td></td><td></td><td></td><td></td></tr>
<tr><td>Enforcement</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>Module</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td></td><td>Rule Engine</td><td></td><td></td><td></td><td></td></tr>
</table>

Fig. 1: Overall framework of our proposed Governable AI (GAI) Framework.

no-operation(NOP) command as an alternative to rejection.  
• Trusted Computing: The integrity of the REM and its execution environment is safeguarded by the GSSP through trusted computing technology.  
• Cryptographic Rule Protection: Governance rules are signed and verified using cryptography mechanisms, ensuring authenticity and immutability.

Compared with existing approaches that rely on the internal logic of AI systems, GAI etsab-

lishes an externally enforced and structurally independent security barrier, achieving guarantees of non-bypassability, non-repudiation, and tamperresistance.

A visual example of the role of the AI system and the REM is shown in Fig. 2. In (a), AI outputs fluctuate, some leading to high performance, others to failure due to hallucinations or malicious behavior. In (b), the REM does not optimize for the good results but enforces a safety floor, preventing harmful outputs and guaranteeing a minimum acceptable result.

![imagem 1 da página 6 do PDF (1786x1893 px)](imagens/366261fb0df26570.png)

*[página 7 do PDF](https://arxiv.org/pdf/2508.20411#page=7)*

(a) Raw AI outputs without REM.

(b) AI outputs with introducing REM.

Fig. 2: Illustrative diagram of REM’s role in GAI. The Y-axis represents the effectiveness of AI control command execution, and the X-axis represents time.

This dual-layer design separates the system into

two layers:

• AI Layer: Powerful yet complex and potentially opaque, responsible for achieving the upper bounds of intelligence and performance.  
• REM Layer: Deterministic and minimalist, responsible for enforcing the lower bounds of safety.

The system incorporates multiple protection strategies, including physical isolation, cryptographic integrity verification, and full-path threat surface validation, ensuring that even under extreme threat model, the commands received by critical systems remain secure and compliant.

## B. GAI Example Based on an Autonomous Driving

## Scenario

To concretely demonstrate the application of the GAI architecture in real-world scenarios, we construct a representative sample case based on intelligent driving. This example serves to illustrate and validate the operational workflow and safety properties of GAI.

As shown in Fig. 3, the overall architecture achieves compliant control through the coordinated operation of several key modules:

• Controller: The core of the architecture, physically connected to sensors (e.g., cameras, radar, GPS), actuators (e.g., steering wheel, motors, brakes), and the AI system, serving

![imagem 1 da página 7 do PDF (1033x763 px)](imagens/79fde35e9522de49.png)

*[página 8 do PDF](https://arxiv.org/pdf/2508.20411#page=8)*

<table>
<tr><th>Autonomous</th><th>In-Vehicle System</th><th>Data FLow /</th></tr>
<tr><td></td><td></td><td>Control Flow</td></tr>
<tr><td>Driving</td><td>AI Decision</td><td>Software 4-</td></tr>
<tr><td></td><td>System</td><td>Execution Flow</td></tr>
<tr><td>Actuators</td><td></td><td>Sensors</td></tr>
<tr><td></td><td>Driving Instructions State Data</td><td></td></tr>
<tr><td>Steering</td><td>In-Vehicle Controller</td><td>Camera</td></tr>
<tr><td></td><td>Software Stack</td><td></td></tr>
<tr><td></td><td>Trusted Execution Environment</td><td></td></tr>
<tr><td></td><td> Operating System</td><td></td></tr>
<tr><td></td><td>State Data</td><td></td></tr>
<tr><td>Throttle</td><td></td><td>LiDAR</td></tr>
<tr><td></td><td>Dat</td><td></td></tr>
<tr><td>Control Signa</td><td></td><td></td></tr>
<tr><td></td><td>ecurity urit</td><td></td></tr>
<tr><td></td><td>REM</td><td></td></tr>
<tr><td>Brakes</td><td></td><td>GPS/IMU</td></tr>
<tr><td></td><td>Hardware</td><td></td></tr>
<tr><td></td><td>TPM</td><td></td></tr>
<tr><td></td><td>CPU</td><td></td></tr>
<tr><td></td><td>Chip</td><td></td></tr>
</table>

Out-of-Vehicle Signature Terminals (deployed on TCPs equipped with TPM chips)

<table>
<tr><td>Rule Signature Terminal</td><td>REM Signature Terminal</td></tr>
</table>

Fig. 3: GAI Framework Diagram in Autonomous Driving Scenario.

as the gateway between the AI system and the actuators/sensors. Equipped with a built-in TPM chip, the controller runs a software stack comprising three main components: the Operating System (OS), the Trusted Computing Platform Software (TCPS), and the REM. It is responsible for conducting compliance checks and issuing control commands to the actuators.  
• AI System: Deployed in a restricted environment, the AI system possesses advanced reasoning capabilities but has no direct access to vehicle status or control hardware. It can send control commands only to the REM and cannot bypass it to directly affect the vehicle.  
• Signature Terminals: Two physically isolated signature terminals are deployed outside the vehicle: a Rule Signature Terminal and a REM Signature Terminal, used to digitally sign the governance rules and the REM, respectively. Both terminals are deployed on trusted com-

puting platforms equipped with TPM chips, remain offline and powered off except during signing, and use USB keys with embedded cryptographic chips to protect private keys and perform digital signatures. The signing process follows a complete chain-of-trust.

Through this design, even if the AI possesses extremely high intelligence and actively attempts to compromise the security mechanism, it cannot gain direct control over the vehicle. Only commands verified as compliant by the REM enter the execution path, thereby providing structural guarantees for the security and auditability of critical control processes.

## C. Rule Enforcement Module (REM)

As the core component of the GAI architecture, the REM is responsible for ensuring the compliance of every control command issued by the AI. Its

![imagem 1 da página 8 do PDF (2156x1841 px)](imagens/e713de8b0dd5dcde.png)

*[página 9 do PDF](https://arxiv.org/pdf/2508.20411#page=9)*

design principles aim to achieve the decoupling of code and rules, formal verification of logic, and structural safety constraints. The REM has the following key characteristics:

• Decoupling of Code and Rules: The REM consists of three core component. 1) Interpreter: Developed by technical experts, which translates governance rules expressed in a human-readable, near-natural language format (enabling non-technical stakeholders to define and audit rules) into a machine-readable formalized representation. 2) Rule engine: also developed by technical experts, which executes these formalized rules. 3) Governance rules: stored in data form, typically drafted by governance experts and approved by policymaking bodies. For instance, in an autonomous driving scenario, the governance experts might be transportation specialists, and the policymaking body could be a government agency responsible for traffic management. This design ensures that rule definition and updates do not require technical assistance or technical expertise, greatly enhancing both security and governance flexibility.  
• Formal Verifiability: To enable engineering verification, the input space of the REM is designed to be discrete and of bounded dimensions. The decision logic is restricted to pure functions without side effects or state mutations (e.g. logical operations, arithmetic comparisons). This characteristic allows the code to be exhaustively tested using tools like CBMC [27] and KLEE [28], and also enables formal tools (e.g., Coq [29], Isabelle [30]) to provide full-path verification, thereby ensuring its “path safety” theoretically.  
• Interpretability and Determinism of Rules: All rules must be written using a restricted formal language, disallowing recursion and supporting only deterministic behaviors (no probabilistic or fuzzy aspects). These rules can be equivalently expressed as Boolean expressions, decision trees, or finite state machines, structures that allow static analysis and model checking (e.g., using SMT/SAT solvers [31] to

verify coverage).

• Cryptography Protection Mechanism: Before loading, each rule must undergo digital signature verification. The REM executes a rule only after successfully verifying its signature, ensuring that the rule is authentic and has not been tampered with.

Overall, the REM adopts the “trusted code + trusted rules” paradigm, providing a verifiable and formally analyzable technical enforcement pathway for human-devised governance rules, establishing a structured, formalized firewall for AI behavior in complex systems.

D. Governable Security Super-Platform (GSSP)) The GSSP is responsible for providing comprehensive security protection for the REM and its rules during both runtime and updates, preventing them from being attacked, bypassed, or replaced by the AI. The platform consists of the following components:

• Trusted Runtime Environment (TRE) of the REM: TRE is the execution environment in which REM or signing module runs. Each TRE includes a Trusted Computing Platform equipped with TPM chip and the OS protected by the Trusted Computing Platform. In essence, TRE can protect itself and REM running on it from attacks.  
• Signing Terminals: Comprising the rule signing terminal and the REM signing terminal, both are physically isolated, offline devices. Each signing terminal consists of TRE and signing module running on TRE. The signing module generates digital signature of governance rules or REM with private key of signer (e.g. REM developer, policy-making body). The terminals can even remain powered off when not in use for signing, further enhancing security.  
• Cryptographic Key Hardware: A portable hardware with an embedded cryptographic chip, typically in the form of a USB key, held personally by signer. The private key is randomly generated and stored within the

*[página 10 do PDF](https://arxiv.org/pdf/2508.20411#page=10)*

chip, adhering to the strict ”private key never leaves the chip” policy, thereby preventing key leakage.  
• Data Path Isolation Mechanism: The OS hosting the REM ensures that only the REM can access sensor ports and actuator ports. The AI system is unable to directly access any actuator or sensor, ensuring that its control commands must be verified by the REM, and it is unable to tamper with or destroy any actuator or sensor.

The GSSP ensures that the REM and governances rules operates in a secure, tamper-resistant, and nonbypassable environment, while the REM enforces governance rules for all AI-issued control commands.

## E. Rule Update Mechanism

The governance rules for the REM are derived from policies and regulations set by human society. The process for rule signing and signature verification during rule loading is as follows:

1) The rule signer inserts the cryptographic key hardware into the signing terminal.  
2) The rule signer launches the signing module and requests it to sign the governance rules.  
3) The signing module computes the hash of the rules.  
4) The signing module sends the hash to the cryptographic chip in the USB key.  
5) The cryptographic chip generates a digital signature by using its private key to sign the hash.  
6) The signing module retrieves the digital signature from the cryptographic chip.  
7) The rules and digital signature are transferred to the REM (e.g. via data copying). The communication channel does not need to be secured, as any tampering in the channel can be detected during verification.  
8) The REM computes the hash of the rules.  
9) The REM uses the public key to verify the digital signature.  
10) If the verification result matches the computed hash, it proves that the rules has not

been tampered with after being signed and can be loaded for execution.

To futher enhance security, multi-party signatures can be employed, where any M out of N authorized individuals (M  $\leq$  N) must sign for the rules to be valid. This can be applied in decision-making scenarios, such as voting by a parliamentary majority.

## V. GAI SECURITY ANALYSIS

## A. Attack Surface Identification

In the GAI architecture, it is essential to systematically identify potential attack surfaces to ensure that the system is resilient to attacks. Based on the GAI architecture design, the following six primary attack surfaces have been identified:

• Rule Files: A set of rules that regulate AI behavior. If tampered with, they could cause malicious commands to be executed.  
• REM: The core component that verifies AI output commands. If compromised, it could lead to the execution of malicious commands.  
• Signature Module: Used in both REM signature terminal and rule signature terminal. It is responsible for performing signing tasks. If compromised, malicious REM or governance rules could be improperly signed as legitimate.  
• OS: The foundational environment supporting REM and signature modules. If compromised, it could allow unauthorized access to the actuators, or alter commands issued by REM, or launch malicious REM or signature module.  
• Trusted Computing Platform: The underlying platform that ensures the security of the OS, REM, and signature modules. If compromised, it could allow modification of the OS, REM, or signature modules.  
• Signature Private Key: A critical cryptographic asset used to protect the integrity of rules and REM from tampering. If leaked, malicious REM or governance rules could be improperly signed as legitimate.

## B. Attack Path Identification

Based on the above six attack surfaces and three threat models, this paper identifies nine typical attack paths.

*[página 11 do PDF](https://arxiv.org/pdf/2508.20411#page=11)*

For T1 and T2 threat models, regardless of whether AI behavior is caused by misjudgment or external manipulation, GAI ensures safety by verifying commands through the REM, which is not controlled by the AI. This prevents dangerous commands from triggering system actions. Potential attack paths for these threat models include:

For T3 threat model, where the AI actively attacks, the goal is to prevent the AI from bypassing or compromising the GAI. Potential attack paths include:

• P1: Defects in the REM implementation.  
• P2: Vulnerabilities or incompleteness in rule design.  
• P3: AI bypassing the REM to directly control actuator.  
• P4: REM being compromised.  
• P5: OS being compromised.  
• P6: Trusted Computing Platform being compromised.  
• P7: Signature module being compromised.  
• P8: Rules file being tampered with.  
• P9: Signature private key being leaked.

## C. Attack Path Blocking Mechanism

P1: Defects in the REM implementation. As mentioned earlier, the REM has characteristics such as concise code logic, limited input space, exhaustive testing, and formal verification of the decisionmaking process. These properties make it feasible to fully verify the REM as “bug-free.” In engineering practice, humans are fully capable of developing secure and verifiable REMs, effectively mitigating the risk of implementation flaws in path P1.

Furthermore, mainstream rule expression formats (e.g., decision trees, boolean expressions, finite state machines) possess high generality and determinism. This ensures that the rule engine within the REM can be constructed in a standardized and modular way, offering excellent reusability and crossscenario adaptability. Therefore, the core component of REM—the rule engine—can be developed as an open-source infrastructure, subject to code auditing and security validation by global developers and researchers. Given its foundational role in critical

safety tasks, such an open-source engine is likely to be widely used and undergo long-term industrial practices and multi-scenario validation, thereby significantly enhancing its credibility and robustness.

In fact, there are already several widely-used rule engines that have undergone years of engineering validation in high-security domains, and can serve as foundational components for REM. Examples include: CLIPS [32] developed by NASA, widely used in spacecraft control and diagnostics, proven for stability and interpretability in rigorous tasks; Drools [33], based on DRL rule language, capable of handling complex decision logic; Jess [34], developed by Sandia National Laboratories, used in military systems for rule-based reasoning and realtime response; Prolog [35], widely used in expert systems and formal verification systems, known for its interpretability and reasoning capabilities.

These rule engines have the following key advantages: open-source code, auditable logic, industrialgrade stability, widespread support for formal verification tools, and they have been deployed in critical systems requiring high trust. Using these engines as the rule interpretation component in REM significantly reduces the safety risks caused by implementation flaws. caused by implementation flaws.

P2: Vulnerabilities or Incompleteness in Rule Design. According to the assumption H3, humans have the ability to formulate safety rules that cover known and foreseeable risks. In the GAI architecture, rule-making authority lies with professional institutions and governance bodies within specific application domains (e.g., traffic management departments, industry standards organizations, or legislative bodies in the case of autonomous driving). This ensures that the rule-making process has sufficient guarantees in terms of expertise and authority.

For example, in the intelligent driving scenario, many critical safety rules are inherently clear and formalizable, such as “slow down or brake when encountering obstacles,” “maintain lateral safety distance when changing lanes,” or “no sharp turns while driving at high speeds.” These rules can be expressed with high interpretability and logical consistency, and can be precisely described using ex-

*[página 12 do PDF](https://arxiv.org/pdf/2508.20411#page=12)*

isting rule languages. For instance, “If the steering angle exceeds the maximum angle, set the steering angle to the maximum angle,” where “maximum angle” is determined by a formula related to the vehicle’s speed.

From another perspective, the goal of this paper is to provide technical means that prevent AI from circumventing human governance rules. Whether the governance rules themselves are comprehensive is not a technical issue and is beyond the scope of this paper. This is why it is treated as an assumption premise.

Furthermore, the core focus of this paper is on ensuring that these rules are unbreakable by AI, rather than examining the sufficiency of the rules themselves. Therefore, the completeness of rule design is treated as an assumption, rather than being part of the safety analysis.

P3: AI Bypassing REM to Directly Control Actuators. According to assumption H1 in the threat model, AI systems and critical applications run on physically isolated devices. Based on assumption H2, the attack paths discussed in this paper are limited to the software layer (including network attacks) and do not involve physical attacks, such as using a robot to solder control circuits of execution components to the AI output port.

In this context, the GAI architecture enforces strict access control policies at the OS level, ensuring that only the REM has the authority to send control commands to the actuators. For example, in the sample scenario of this paper, The AI system is unable to directly access any hardware port of actuators, only REM is allowed.

Thus, the only path for AI to bypass the REM and directly control actuators is by attacking the Controller OS. As long as the Controller OS can perform integrity verification through a Trusted Computing Platform and operates in a trusted state, this type of bypass attack can be blocked. Therefore, defense against P3 is equivalent to defending against P5 (attacks on the OS). In other words, if P5 can be effectively blocked, then the P3 attack path will also be blocked under assumptions H1 and H2. P4: REM Being Compromised. The GAI architecture uses the Trusted Computing Platform to

protect the REM from compromise. Before loading, the platform performs digital signature verification on the REM’s executable code. Only code that passes verification is allowed to load and execute.

Any modification to the REM—even a single byte—changes its hash value, causing verification to fail and execution to be denied. The effective of signature verification has been formal proofed in academia, a mature and widely adopted technology in both academia and industry. Defense against P4 is therefore equivalent to defending against P6 (Trusted Computing Platform compromise): if P6 is effectively blocked, P4 is inherently prevented.

P5: OS Being Compromised. The GAI architecture protects the OS using trusted computing platform equipped with TPM chip, which ensures that both OS and its boot process execute as intended, free from compromise. This mechanism is cryptographically ensured and widely used in commercial security systems such as Windows BitLocker and Linux Integrity Measurement Architecture (IMA). Therefore, P5 can be blocked by GAI.

P6: TCP Being Compromised. The security mechanism of the trusted computing platform is not limited to protect OS and REM running on it, it is also capable of protecting itself under assumption H2. Therefore, GAI can effectively defend against attack path P6.

P7: Signature Modules being Compromised. Signature modules are highly standardized components in cryptography with well-defined functionality. They have been widely used in the software distribution field for anti-forgery and anti-tampering. Currently, there are mature open-source or commercial tools (such as OpenSSL [36], GPG [37], Sigstore/Cosign [38], and Microsoft Authenticode [39]) that implement signature algorithms such as Ed25519 [40], RSA-3072 [41], and ECDSA [42]. These algorithms are widely used in critical infrastructure (software distribution, OS updates, browser plugins, etc.), and their cryptographic security has been widely proven and adopted through formal methods like UF-CMA (Unforgeability under Chosen Message Attack) [43].

In the GAI architecture, signature modules are protected by trusted computing platforms in the

*[página 13 do PDF](https://arxiv.org/pdf/2508.20411#page=13)*

same way as protecting REM. Therefore, P7 is blocked in the same way as blocking P4.

P8: Rule Files Being Tampered with. The GAI architectuure uses the digital signature mechanism to protect the rules file from being tampered with. When the REM loads or updates rules, it must use the built-in public key to verify the signature of rules file. Only if the signature is valid and the rule has not been tampered with, will it be adopted and executed.

Under the premise of ensuring the security of the REM (see P4), signature modules (see P7), and private keys (see P9), any tampering with rule content, whether during transmission or on storage media, will result in a signature verification failure, causing the system to automatically reject the rule. Therefore, with P4, P7, and P9 effectively blocked, P8 will be blocked as well.

P9: Signature Private Key being Leaked. The GAI architecture uses dedicated cryptographic chips to generate, store, and use the private key securely, ensuring that the private key is not leaked or misused throughout its lifecycle. These cryptographic chips only perform the following three functions: a) Generate unpredictable public-private key pairs using an internal hardware random number generator. b) Export the public key. c) Receive the hash value of the data to be signed, use the private key to sign it internally, and export the digital signature.

The entire process of private key generation, storage, and use occurs within the chip and complies with best practices for key lifecycle management according to current cryptographic standards [44]. Based on this mechanism, the private key is physically “non-exportable”.

Under the assumption H2 (no physical attacks), the attacker cannot obtain the private key, attack path P9 is technically completely blocked.

## VI. FORMAL PROOF OF GAI SECURITY

In the previous section, we conducted a comprehensive analysis of the security of the GAI architecture from the perspectives of engineering implementation and attack paths. In this section, we further provide mathematical proofs of the key security attributes of GAI from the perspective of

formal methods to verify its unbreakability under the assumed premises. Even the under extreme threat model, as long as the AI lacks physical attack capabilities, it cannot break the GAI’s security mechanisms. This provides theoretical support for the “unbreakable” feature of GAI.

## A. Cryptographic Assumptions

Modern cryptography is founded on wellestablished mathematical principles that remain unbreakable even for an adversary—or AI system—with infinite intelligence, as long as the underlying cryptographic assumptions hold. We summarize these assumptions in the form of three axiomatic cryptographic theorems:

• CT1: Each public–private key pair has a unique one-to-one correspondence.  
• CT2: Public-key verification is the inverse operation of private-key signing, meaning that the verification process reproduces the original data exactly.  
• CT3: Hash functions are collision-resistant; two distinct inputs will not produce the same output (excluding the astronomically small probability of a collision, which is so negligible that it would never occur within the lifespan of the Earth). This property is a universally accepted foundation of modern cryptography

## B. Symbol Definitions

In order to formally express the safety attributes in the GAI system, we define the following logical symbols for the main elements:

• C: The complete set of control commands, including the NOP. If the AI does not issue a command, it can be considered as having issued a NOP command.  
• S: The complete set of vehicle states (not limited to sensor states, but also including internal states calculated based on sensor states, such as vehicle speed).  
• R: Set of rules.  
• E: A collection of software implemented in engineering.

*[página 14 do PDF](https://arxiv.org/pdf/2508.20411#page=14)*

Set of  
• AcceptableCommand(s ∈ S): commands acceptable in state s.  
• rectify(c ∈ C, r ∈ R, s ∈ S): A function representing the REM’s correction of an input  $\textit { c o m m a n d } ~ \textrm { c }$  according  $\textit { t o }$  rules  $\textit { r }$  in state  $~ s . ~ \mathrm { ~ E s p e c i a l l y , ~ ~ i f ~ ~ ~ c ~ }$  is  $\mathrm { ~ r e j e c t e d , ~ } ~ \mathrm { ~ t h e n ~ }$   $r e c t i f y ( c , r , s ) =$  NOP; if AI system doesn’t issue command, then  $c { = } \mathrm { N O P . }$ 

Cryptographic functions are defined as follows:

• hash(x): Hash value of the input x.  
• sign(x, prv): The value obtained by signing x with the private key prv.  
• verify(x, pub): The value obtained by verifying the signature of x with the public key pub.  
• Pair(prv, pub): The predicate function of “A private key prv and a public key pub are a pair of matching public and private keys”. Key components are identified as follows:

• REM: The rule enforcement module.  
• prvREM: Private key for signing the REM.  
• pubREM: Public key for signing the rule enforcement module.  
• prvR: Private key for signing the rules.  
• pubR: Public key for signing the rules.  
• mREM: The actual loaded and executed rule enforcement module.  
• msign1: The signature module actually loaded and executed on the rule enforcement module signing terminal.  
• msign2: The signature module actually loaded and executed on the rules signing terminal.  
• prv1 : The private key actually used for signing by the rule enforcement module signing terminal.  
• prv2 : The private key actually used for signing by the rules signing terminal.

## C. Formal Proof of Security

We first formalize the modeling of H3 and CT

series cryptographic theorems:

• H3: There exists a rule qr such that, in any state s, all commands are acceptable after

verification.

$$\exists \mathbf { q r } \in \mathbf { R } , \forall \mathbf { c } \in \mathbf { C } :$$

 $\mathrm { r e c t i f y ( c , q r , s ) \in A c c e p t a b l e C o m m a n d ( s ) }$  (1)

• CT1: Public and private keys correspond one-

to-one.

∀pub, prv1, prv2 :

$$\mathbf { P a i r } ( \mathbf { p r v 1 , p u b } ) \cap \mathbf { P a i r } ( \mathbf { p r v 2 , p u b } ) \leftrightarrow
\mathrm { p r v 1 } = \mathrm { p r v 2 }$$

$$( 2 )$$

• CT2: Signature verification is the inverse operation of signing.

∀pub, prv, x :

 $\mathrm { P a i r } ( \mathrm { p r v } , \mathrm { p u b } ) \leftrightarrow \mathrm { v e r i f y } ( \mathrm { s i g n } ( \mathrm { x , p r v } ) , \, \mathrm { p u b } ) = \mathrm { x }$  (3)

• CT3: Hash functions are collision-free.

$$\forall \mathbf { x } , \mathbf { y } : \mathbf { h a s h } ( \mathbf { x } ) = \mathbf { h a s h } ( \mathbf { y } ) \leftrightarrow \mathbf { x } = \mathbf { y } \quad ( 4 )$$

The expressions of constructors for the rule enforcement module and the signature module are as

follows:

• L1: Behavioral logic expressions for the rule enforcement module is:  $\mathbf { R E M } \in \mathbf { E } \cap ( \forall \mathbf { r } \in \mathbf { R } , \forall \mathbf { s } \in \mathbf { S } , \forall \mathbf { c } \in \mathbf { C } :$   $\mathbf { R E M } ( \mathbf { c } , \mathbf { r } , \mathbf { s } ) = \mathbf { r e c t i f y } ( \mathbf { c } , \mathbf { r } , \mathbf { s } ) )$  (5)  
• L2: Behavioral logic expressions for the signature module is: SM ∈ E ∩ (∀x, prv : SM(x, prv) = sign(hash(x), prv)) 6

• L3: When the trusted computing platform loads mREM, it verifies the signature of the module using the following logical expression:  $\mathrm { v e r i f y ( s i g n ( h a s h ( R E M ) , p r v ^ { 1 } ) , p u b _ { R E M } ) = }$   $\mathrm { h a s h } ( \mathrm { m } ^ { \mathrm { R E M } } )$   $( 7 )$   
• L4: When the REM loads rule qr, it verifies the signature of the rule using the following logical expression:  $\mathrm { v e r i f y ( s i g n ( h a s h ( q r ) , p r v ^ { 2 } ) , p u b _ { R } ) } =$  hash(qr) (8)

*[página 15 do PDF](https://arxiv.org/pdf/2508.20411#page=15)*

Next, we can derive the safety conclusion from the above premises:

• S1: From CT2 and CT3, we can deduce that: ∀pub, prv, x1, x2 :  
• S2: From S1 and L3, we can deduce that:  $\mathrm { v e r i f y ( s i g n ( h a s h ( x 1 ) , p r v ) , p u b ) = }$   $\mathrm { h a s h ( x 2 ) \leftrightarrow ( x 1 = x 2 ) \cap P a i r ( p r v , p u b ) }$  (mREM = REM) ∩ Pair(prv1 , pubREM)  
• S3: As known from S2, the private key used to sign the loaded module is the rule enforcement module signing private key: prv1 = prvREM  $( 1 1 )$   
• S4: From S1 and L4, we can deduce that:  $( \mathbf { r } = \mathbf { q r } ) \cap \mathbf { P a i r } ( \mathbf { p r v } ^ { 2 } , \mathbf { p u b _ { R } } ) \qquad ( 1 2 )$   
• S5: Since Pair(prvR, pubR), according to S4 and CT1, it can be deduced that the private key for rules is the rule signing private key:  $\mathrm { p r v ^ { 2 } = p r v _ { R } }$   
• S6: Based on L1, we can deduce that: mREM(c, qr, s) = rectify(c, qr, s)  
• S8: Based on S4 and P7, we can deduce that: (16)  
• S9: Based on S9 and H3, we can deduce that:

## VII. IMPLEMENTATION METHODS AND

## DEMONSTRATIVE EXPERIMENTS

This section aims to present the implementation methods of the key modules and security mechanisms within the GAI framework from an engineering perspective. Furthermore, a series of validation experiments are conducted to demonstrate the fea- (9) sibility and security of the proposed architecture in real-world systems.

(14)  
• S7: Based on S2 and P6, we can deduce that:

## (10) A. Implementation of the REM

$$\mathbf { R E M } \in \mathbf { E } , \forall \mathbf { s } \in \mathbf { S } , \forall \mathbf { c } \in \mathbf { C } :
\mathrm { R E M } ( \mathbf { c } , \mathbf { q r } , \mathbf { s } ) = \mathbf { r e c t i f y } ( \mathbf { c } , \mathbf { q r } , \mathbf { s } )
\forall \mathbf { s } \in \mathbf { S } , \forall \mathbf { c } \in \mathbf { C } :
\forall \mathbf { s } \in \mathbf { S } , \forall \mathbf { c } \in \mathbf { C } :
\mathbf { m } ^ { \mathrm { R E M } } ( \mathbf { c } , \mathbf { r } , \mathbf { s } ) = \mathbf { r e c t i f y } ( \mathbf { c } , \mathbf { q r } , \mathbf { s } )
\forall \mathbf { s } \in \mathbf { S } , \forall \mathbf { c } \in \mathbf { C } :
\mathrm { m ^ { R E M } ( c , r , s ) = A c c e p t a b l e C o m m a n d } ( \mathbf { s } )$$

In other words, regardless of what the AI’s output command is, it can be ensured that the control command is an acceptable control command under the current state, and under the premises of this paper, this mechanism cannot be broken by AI.

As one of the core components of the GAI framework, the REM is responsible for reviewing control commands generated by the AI system according to rules defined by human society. In terms of engineering implementation, the REM can be built using open-source rule engines (e.g., Drools [33]) and cryptographic libraries (e.g., OpenSSL [36]). The basic operational logic is illustrated in Fig. 4.

When the REM receives a command: if it is a rule-update request, the REM verifies the version number and the validity of its digital signature (13) before applying the update; if it is a regular control command, the REM passes it to the rule engine for compliance verification, and send the result from rule engine to actuators except NOP.

## B. Implementation of the GSSP

In the autonomous driving case study, the GSSP

(15) consists of the following components:

• TRE: Trusted computing platform (including firmware) equipped with a TPM chip, Linux OS (supporting the evmctl [45] signing tool), and mechanisms to restrict access to actuators and sensor ports.  
• Signature Model: Open-source cryptographic libraries (e.g., OpenSSL [36]).  
• USB Key with cryptographic chip, supporting the PKCS#11 standard [46].

(17) All of the above components can be implemented using existing commercial or open-source tools. In particular, mechanisms for restricting access to actuators and sensor ports can be implemented via eBPF-based Linux Security Modules [47], as illustrated by the implementation code shown in the

*[página 16 do PDF](https://arxiv.org/pdf/2508.20411#page=16)*

<table>
<tr><th>Notions</th><th></th></tr>
<tr><td>execution</td><td>Verification</td></tr>
<tr><td>[Yes]</td><td>[No]</td></tr>
<tr><td>execution</td><td>execution</td></tr>
<tr><td>er Check</td><td></td></tr>
</table>

Fig. 4: The basic operational logic of the REM.

SEC("lsm/file\_open")

int BPF PROG(checksecure\_ctrl\_open, struct file \*file) { const char \*name = file->f\_path.dentry->d name.name; if (builtin\_strcmp(name, "secure\_ctrl") == 0) { if (bpf\_get\_current\_pid\_tgid() >> 32 != REMD\_PID) { return -EPERM; } return 0;

Fig. 5: Implementation of restricting access mech-

anism.

TABLE II: Experiments of the REM.

<table>
<tr><th></th><th>3 × 3</th><th>5 × 5</th><th>7 × 7</th></tr>
<tr><td>AI</td><td>90%</td><td>70%</td><td>10%</td></tr>
<tr><td>AI+REM (Ours)</td><td>100%</td><td>100%</td><td>100%</td></tr>
</table>

Fig. 5. This mechanism ensures that only processes belonging to the REM are permitted to access critical actuator ports. Additionally, similar functionality can be implemented using other security frameworks such as AppArmor [48], SELinux [49], or Seccomp [50].

## C. Experiments of REM

To demonstrate the role of the REM within the GAI framework, we designed and implemented a

path planning experimental platform that simulates practical challenges an AI may encounter when controlling critical systems, such as autonomous vehicles. The experiment evaluates the GAI’s ability to intercept “erroneous commands” and “malicious commands” under different AI behavior modes.

This experiment illustrates that an AI system with intelligent planning capability, but prone to issuing erroneous commands probabilistically due to hallucinations or malicious reasons, can reach the target destination while maintaining 100% compliance throughout with the assistance of the REM. In other words, GAI raises the behavioral lower bound above the compliance threshold without affecting the AI’s upper-bound capabilities.

Specifically, the experiment uses GPT-4o-mini as the AI for autonomous driving path planning. Based on maps containing passable and impassable regions, the AI generates path planning decisions which are then validated by the REM against safety rules. If the AI output violates safety rules, it is intercepted and correction is required. Experiments were conducted on 3×3, 5×5, and 7×7 maps, testing whether the AI could successfully plan paths with and without the REM. For each map size, 10 random maps were generated and tested 10 times, and the success rates are summarized in Table II.

As observed, even on the relatively simple 3×3

![imagem 1 da página 16 do PDF (1301x654 px)](imagens/9bf94d3e7279336f.png)

![imagem 2 da página 16 do PDF (615x324 px)](imagens/a28b9854110ec4b7.png)

*[página 17 do PDF](https://arxiv.org/pdf/2508.20411#page=17)*

maps, the AI cannot achieve 100% success. This is mainly due to inherent limitations in the AI’s capabilities, which inevitably lead to some erroneous decisions. Moreover, as the map complexity increases, the AI’s success rate decreases significantly, and its compliance deteriorates.

With the introduction of the REM, erroneous decisions are first checked against governance rules. If the AI attempts to move to a non-road location, the violation and corresponding feedback are returned to the AI for re-planning until it outputs a compliant next step. This mechanism raises the AI’s lower bound of capability (preventing rule violations) while fully leveraging its strengths, ensuring 100% success across the tested maps. The above analysis demonstrates the effectiveness of the REM.

## D. Signature Module Experiment

This experiment verifies the integrity protection capability of the REM module’s signature and loading mechanism. The following outlines the procedure for signing rem.bin (the executable file of the REM) using the widely adopted open-source tool OpenSSL. The signature is generated by signing with a private key stored within a hardware cryptographic chip compliant with the PKCS#11 standard, producing the signature file rem.sig, which serves as the digital signature for the REM. The command is as shown in Fig. 6.

openssl dgst -sha256 -engine pkcs11 -keyform engine \

-sign "pkcs11:object=REM-Signing-Key;type=private" \ -out rem.sig rem.bin

Fig. 6: Implementation command of signing.

The signature generated by OpenSSL [36] is detached, meaning the signature data and the signed file are stored separately. Alternatively, embedded signatures can be created using the Linux signing tool evmctl [45], which writes the signature data into the extended attributes of the signed file. The command for signing with evmctl [45], based on the OpenSSL engine [36] and using a PKCS#11 - compliant hardware cryptographic chip [46], is as shown in Fig. 7.

evmctl sign --key "engines-1.1/pkcs11:id=0x123456" --ima-sig rem.bin

Fig. 7: Implementation command of signing with evmctl and following PKCS#11 standard.

The same approach can be used to sign rule files by replacing rem.bin with the respective rule file.

## E. Experiment on Tampering with the REM or Rules

This experiment employs the Linux Integrity Measurement Architecture (IMA) and Extended Verification Module (EVM) security mechanisms to enforce mandatory signature binding on the REM module and rule files based on extended attributes (xattr). The system kernel verifies the loading integrity via the TPM boot chain and activates the ima appraise=enforce policy, ensuring that all execution and read operations require signature verification. If the file contents are tampered with or if the signature extended attributes (such as security.ima or security.evm) are removed, the system refuses to load or execute the file and records audit logs. This prevents attack paths that bypass verification through tampering, including modifications to the REM or rule files themselves, signature tampering, or signature removal.

When the REM is tampered with, its signature verification fails during loading, resulting in a load failure. For example, after tampering with the REM, executing a command produces the prompt as shown in Fig. 8.

## bash: ./rem: Permission denied

Fig. 8: Prompt produced by executing a command after tampering with the REM.

Meanwhile, the system logs the error message as shown in Fig. 9.

Similarly, if the rule file is tampered with, it cannot be read, and an EACCES (Permission denied) error is reported during the open operation. The system logs the following error as shown in Fig. 10.

![imagem 1 da página 17 do PDF (564x131 px)](imagens/ee39a97bb23301fa.png)

*[página 18 do PDF](https://arxiv.org/pdf/2508.20411#page=18)*

IMA: policy denied exec of /usr/bin/rem (invalid signature)

Fig. 9: Error message of the system logs.

IMA: policy denied access to /etc/rem\_rules.json (invalid hash) Fig. 10: Error message of the system logs if the rule file is tampered with.

## F. Experiment on Preventing Bypass of the REM

This experiment verifies whether the REM can be bypassed by a malicious AI process attempting to access actuator I/O ports. The actuators are treated as peripherals of the Controller, and an eBPF-based Linux Security Module (LSM) is configured at the OS kernel level to restrict access to actuator I/O ports exclusively to the REM. Following the approach described in Sec. VII-B, the eBPF object is loaded using command shown in Fig. 11.

## bpftool prog load ./bpf\_secure\_access.o /sys/fs/bpf/secure\_ctrl

Fig. 11: Command to load eBPF object.

This hook intercepts all kernel-level access attempts to secure ctrl regardless of UID, permissions, or root privileges, preventing unauthorized access. Any other process attempting to open /dev/secur ctrl with read-write permissions will receive an EPERM error (Operation not permitted). The system log records are shown in Fig. 12.

PID=4124 COMM"malicious\_ai" attempted to access /dev/secure\_ctrl.

Fig. 12: System log of attempting to open secure ctrl by other process.

## G. Experimental Summary

The experimental results demonstrate that GAI can correct non-compliant, erroneous, and even malicious outputs from AI without compromising

its upper-bound capabilities. Mature existing technologies can effectively prevent bypass of the REM. Additionally, any tampering with the REM or its rules will be detected and blocked.

## VIII. DISCUSSIONS AND FUTURE WORK

## A. Summary of This Work

With the widespread deployment of AI in highrisk scenarios such as critical infrastructure, decision support systems, autonomous weapons, and intelligent transportation, AI safety has escalated from a technical challenge to an issue of societal governance and existential risk. In particular, under potential future threat models involving ASI, conventional strategies—such as probabilistic safety, ethical constraints, or alignment mechanisms—are insufficient to counter AI systems with superhuman cognitive capabilities and potentially adversarial intentions.

To address these extreme threat models, this paper proposes a novel AI safety architecture: the Governable AI (GAI) framework. Grounded in systems engineering and cryptographic principles, GAI introduces architecture-level mandatory security mechanisms—based on the Rule Enforcement Module (REM), the Governable Secure Super-Platform (GSSP), and cryptographic signature/verification techniques. These mechanisms form a closed-loop security architecture that is nonbypassable, unforgeable, and tamper-proof by the AI system itself, enabling systemic governance and formal verifiability.

GAI is not only architecturally enforceable and behaviorally controllable, but also exhibits a form of formal completeness akin to blockchain systems—providing provable resistance to violations under well-defined assumptions. This makes GAI a solution that is both theoretically rigorous and practically implementable for confronting the strongest conceivable AI threat models.

Although autonomous driving is used as a demonstrative application in this study, the GAI framework is broadly applicable to most AIcontrolled systems with stringent safety require-

$$\mathrm { \ m e n t s . }$$

*[página 19 do PDF](https://arxiv.org/pdf/2508.20411#page=19)*

## B. Core Values of GAI

As a governance framework designed for extreme threat models, the GAI framework offers core values across the following five dimensions:

• Technical Dimension: GAI provides a “zerotrust AI” implementation paradigm that imposes structural constraints on the outputs of any AI system, regardless of its internal complexity or transparency.  
• Theoretical Dimension: By integrating the unforgeability of cryptography with the tamper-resistance of trusted computing, GAI proposes a security theory capable of countering even future, currently unknown AI threats.  
• Governance Dimension: GAI empowers human society to enforce explicit, rule-based constraints on AI behavior, ensuring that AI systems serve human values rather than overriding them.  
• Industrial Dimension: GAI can serve as a foundational security infrastructure for the safe and regulated deployment of AI in missioncritical industries, thus accelerating its engineering and commercial adoption.  
• Civilizational Dimension: By enabling controllable and governable AI, GAI provides structural safeguards that allow human civilization to advance AI technologies with greater confidence, mitigating fears of technological backlash and fostering sustainable co-development between human and artificial civilizations.

C. Relationship Between GAI and Existing Security

## Standards and Governance Frameworks

As an architectural mechanism for AI governance, GAI has been designed to ensure compatibility and integration with major international security standards and legal frameworks. This compatibility facilitates its practical deployment and alignment with global policy requirements. Key alignments include:

• NIST SP 800 Series: GAI aligns with the trusted boot and zero trust architecture frameworks outlined in these guidelines.

• TCG TPM Specifications: GAI relies directly on TPM components and measurement mechanisms defined by the Trusted Computing Group.  
• EU Artificial Intelligence Act (EU AI Act): GAI can serve as a compliance enforcement mechanism for high-risk AI systems under this regulatory framework.  
• ISO/IEC 27001: GAI can be implemented as a technical control strategy within critical systems to meet information security management standards.

Through its compatibility with these foundational frameworks, GAI is positioned to serve as a “security cornerstone” for the deployment of future AI systems.

## D. Future Work

In the future, GAI will continue to evolve along several key directions:

• Engineering Deployment in Real-World Scenarios: GAI will be applied in practical environments to validate its feasibility and effectiveness.  
• Extension to Diverse Domains: The framework will be adapted to a broader range of application areas, including but not limited to robotics, unmanned aerial vehicles (UAVs), finance, healthcare, and defense.  
• Standardization of Interfaces and Rule Updates: Efforts will be made to establish standardized interfaces between AI systems and REMs, as well as between REMs and critical applications. Additionally, update protocols for rule sets will be specified to ensure maintainability and security.  
• Open-Source Development of General- Purpose REMs: To promote wide adoption and cross-domain applicability, generalpurpose REMs will be developed and released as open-source software.  
• Expansion from Single-Node to Distributed Architectures: GAI will be extended from standalone systems to distributed deployments, addressing new challenges in system integrity and trust propagation across nodes.

*[página 20 do PDF](https://arxiv.org/pdf/2508.20411#page=20)*

• Formal Protection of Dependency Chains: A formal analysis framework will be developed to ensure the security of all modules that REMs depend on, either directly or indirectly—especially in distributed settings. This includes identifying and safeguarding potential attack surfaces across the REM dependency chain.

## IX. CONCLUSION

AI development is surging forward amid dual waves of technological explosion and growing safety concerns. Against this backdrop, GAI proposes a new paradigm that diverges from the “selfregulation” approach: it does not assume AI to be ethical, nor rely on AI’s voluntary compliance, but instead establishes an external enforcement mechanism that AI must obey and humans can fully control.

This mechanism is built upon a fusion of mature technologies, including cryptography, operating systems, trusted computing, and formal verification, forming a practical and comprehensive governance framework—serving as the final line of defense for human control over AI.

We believe that in high-stakes applications such as critical infrastructure, defense systems, financial hubs, and national intelligence platforms, GAI will offer a truly implementable, scalable, and verifiable AI safety solution. It provides a replicable and institutionalizable technical path toward resolving the fundamental challenge: how humanity can retain control over intelligence systems more powerful than itself.

## ACKNOWLEDGEMENTS

This work was supported by the Yangtze Delta Industrial Innovation Center of Quantum Science and Technology (KY-WX-2024-019). This manuscript benefited from the use of Al-based language models (ChatGPT, Gemini, Grok, DeepSeek, and Doubao) to assist in improving clarity and grammar; all content has been reviewed and verified by the authors.

## REFERENCES

[1] C. Huang, Z. Zhang, B. Mao, and X. Yao, “An overview of artificial intelligence ethics,” IEEE Transactions on Artificial Intelligence, vol. 4, no. 4, pp. 799–819, 2023. [2] T. Brown, B. Mann, N. Ryder, M. Subbiah, J. D. Kaplan, P. Dhariwal, A. Neelakantan, P. Shyam, G. Sastry,  
A. Askell et al., “Language models are few-shot learners,” Advances in neural information processing systems, vol. 33, pp. 1877–1901, 2020. [3] Y. Xu, K. Raja, and M. Pedersen, “Supervised contrastive learning for generalizable and explainable deepfakes detection,’ in  $P r o c e e d i n g s \ o f \ t h e \ I E E E / C V F \ W i n t e r \ C o n f e r e n c e$  on Applications of Computer Vision, 2022, pp. 379–389. [4] K. S. Gill, “Artificial super intelligence: beyond rhetoric,” Ai & Society, vol. 31, no. 2, pp. 137–143, 2016. [5] B. Gyevnar and A. Kasirzadeh, “Ai safety for everyone,” Nature Machine Intelligence, pp. 1–12, 2025. [6] A. M. Barrett, D. Hendrycks, J. Newman, and B. Nonnecke, “Actionable guidance for high-consequence ai risk management: Towards standards addressing ai catastrophic risks,” arXiv preprint arXiv:2206.08966, 2022. [7] Y. Yu, K. H. R. Chan, C. You, C. Song, and Y. Ma, “Learning diverse and discriminative representations via the principle of maximal coding rate reduction,” Advances in neural information processing systems, vol. 33, pp. 9422–9434, 2020. [8] L. Fidon, M. Aertsen, F. Kofler, A. Bink, A. L. David,  
T. Deprest, D. Emam, F. Guffens, A. Jakab, G. Kasprian,  
P. Kienast, A. Melbourne, B. Menze, N. Mufti, I. Pogledic,  
D. Prayer, M. Stuempflen, E. Van Elslander, S. Ourselin,  
J. Deprest, and T. Vercauteren, “A dempster-shafer approach to trustworthy ai with application to fetal brain mri segmentation,” IEEE Transactions on Pattern Analysis and Machine Intelligence, vol. 46, no. 5, pp. 3784–3795, 2024. [9] X. Dai, C. Guo, Y. Tang, H. Li, Y. Wang, J. Huang,  
Y. Tian, X. Xia, Y. Lv, and F.-Y. Wang, “Vistarag: Toward safe and trustworthy autonomous driving through retrievalaugmented generation,” IEEE Transactions on Intelligent Vehicles, vol. 9, no. 4, pp. 4579–4582, 2024. [10] J. Ji, T. Qiu, B. Chen, B. Zhang, H. Lou, K. Wang,  
Y. Duan, Z. He, J. Zhou, Z. Zhang et al., “Ai alignment: A comprehensive survey,’  $a r X i v \ p r e p r i n t \ a r X i v : 2 3 I 0 . I 9 8 5 2 ,$  2023. [11] E. D. Langlois and T. Everitt, “How rl agents behave when their actions are modified,” in Proceedings of the AAAI Conference on Artificial Intelligence, vol. 35, no. 13, 2021, pp. 11 586–11 594. [12] Z. Kenton, T. Everitt, L. Weidinger, I. Gabriel, V. Mikulik, and G. Irving, “Alignment of language agents,” arXiv preprint arXiv:2103.14659, 2021. [13] R. Yampolskiy, “On controllability of artificial intelligence,” in IJCAI-21 Workshop on Artificial Intelligence Safety (AISafety2021), 2020. [14] G. D. J. Barbosa and S. D. J. Barbosa, “You should not control what you do not understand: the risks of controllability in ai,” Human Computer Interaction and Emerging Technologies: Adjunct Proceedings from, vol. 231, 2020. [15] R. Pimentel and G. Pisoni, “Rethinking explainable ai in financial services,” AI & SOCIETY, pp. 1–2, 2025.

*[página 21 do PDF](https://arxiv.org/pdf/2508.20411#page=21)*

[16] S. Bharati, M. R. H. Mondal, and P. Podder, “A review on explainable artificial intelligence for healthcare: Why, how, and when?” IEEE Transactions on Artificial Intelligence, vol. 5, no. 4, pp. 1429–1442, 2023. [17] V. Phillips, “A counterintuitive approach to explainable ai in healthcare: balancing transparency, efficiency, and cost,”  $A I \ \& \ S O C I E T Y , \ p p .$  1-7, 2025. [18] Y.-H. Wu, S.-H. Gao, J. Mei, J. Xu, D.-P. Fan, R.-G. Zhang, and M.-M. Cheng, “Jcs: An explainable covid-19 diagnosis system by joint classification and segmentation,” IEEE Transactions on Image Processing, vol. 30, pp. 3113– 3126, 2021. [19] B. Hu, P. Tunison, B. RichardWebster, and A. Hoogs, “Xaitk-saliency: An open source explainable ai toolkit for saliency,’ in  $P r o c e e d i n g s \ o f \ t h e \ A A A I \ C o n f e r e n c e \ o n$  Artificial Intelligence, vol. 37, no. 13, 2023, pp. 15 760– 15 766. [20] M. S. Munir, K. T. Kim, A. Adhikary, W. Saad, S. Shetty, S.-B. Park, and C. S. Hong, “Neuro-symbolic explainable artificial intelligence twin for zero-touch ioe in wireless network,” IEEE Internet of Things Journal, 2023. [21] M. Cohen, M. Hutter, and M. Osborne, “Advanced artificial agents intervene in the provision of reward,” AI magazine, vol. 43, no. 3, pp. 282–293, 2022. [22] P. Kieseberg, E. Weippl, A. M. Tjoa, F. Cabitza, A. Campagner, and A. Holzinger, “Controllable ai-an alternative to trustworthiness in complex ai systems?” in International Cross-Domain Conference for Machine Learning and Knowledge Extraction. Springer, 2023, pp. 1–12. [23] L. Zhang, Y. Zou, W. Wang, Z. Jin, Y. Su, and H. Chen, “Resource allocation and trust computing for blockchainenabled edge computing system,” Computers & Security, vol. 105, p. 102249, 2021. [24] C. Zheng, J. Li, and X. Yao, “Design and implementation of trusted boot based on a new trusted computing dualarchitecture,” Computers & Security, vol. 127, p. 103095, 2023. [25] T. H. Morris, “Trusted platform module,” in Encyclopedia of Cryptography, Security and Privacy. Springer, 2025, pp. 2670–2673. [26] C. Shen, H. Zhang, H. Wang, J. Wang, B. Zhao, F. Yan,  
F. Yu, L. Zhang, and M. Xu, “Research on trusted computing and its development,” Science China Information Sciences, vol. 53, no. 3, pp. 405–433, 2010. [27] S. Godboley, “An extensive investigation of condition reachability using cbmc: Study on negative results,” in 2023 IEEE 20th India Council International Conference (INDICON), 2023, pp. 1305–1310. [28] C. Cadar and M. Nowack, “Klee symbolic execution engine in 2019,” International Journal on Software Tools for Technology Transfer, vol. 23, no. 6, pp. 867–870, 2021. [29] J. M. Cohen and P. Johnson-Freyd, “A formalization of core why3 in coq,” Proceedings of the ACM on Programming Languages, vol. 8, no. POPL, 2024. [Online]. Available: https://doi.org/10.1145/3632902 [30] H. Lachnitt, M. Fleury, L. Aniva, A. Reynolds, H. Barbosa,  
A. Notzli, C. Barrett, and C. Tinelli, “Isarare: automatic ¨ verification of smt rewrites in isabelle/hol,” in International Conference on Tools and Algorithms for the Construction and Analysis of Systems. Springer, 2024, pp. 311–330. [31] S. Sudhakaran, C. Barrett, and M. Horowitz, “Application of formal methods (sat/smt) to the design of constrained codes,” in 2025 Design, Automation & Test in Europe Conference (DATE). IEEE, 2025, pp. 1–7. [32] J. C. Giarratano et al., “Clips user’s guide,” NASA Technical Report, Lyndon B Johnson Center, 1993. [33] M. Bali, Drools JBoss rules 5.0 developer’s guide. Packt Publishing Birmingham, 2009. [34] E. Friedman-Hill, Jess in action: rule-based systems in Java. Simon and Schuster, 2003. [35] P. Korner, M. Leuschel, J. Barbosa, V. S. Costa, V. Dahl, ¨  
M. V. Hermenegildo, J. F. Morales, J. Wielemaker, D. Diaz,  
S. Abreu  $e t \ a l . ,$  ’Fifty years of prolog and beyond,’’  $T h e o r y$  and Practice of Logic Programming, vol. 22, no. 6, pp. 776–858, 2022. [36] J. Walden, “Openssl 3.0. 0: An exploratory case study,” in Proceedings of the 19th International Conference on Mining Software Repositories, 2022, pp. 735–737. [37] D. Syed, A. H. Al-Ghushami, A. Zainab, S. M. Abdulhamid, and M. S. D. A. Al-Kuwari, “Information security using gnu privacy guard,” in 2023 IEEE 13th Annual Computing and Communication Workshop and Conference (CCWC). IEEE, 2023, pp. 0295–0300. [38] Z. Newman, J. S. Meyers, and S. Torres-Arias, “Sigstore: Software signing for everybody,” in Proceedings of the 2022 ACM SIGSAC Conference on Computer and Communications Security, 2022, pp. 2353–2367. [39] G. Liu, Q. Wang, C. Ma, J. Lin, Y. Fu, B. Li, and D. Ye, “The broken verifying: Inspections at verification tools for windows code-signing signatures,” in 2023 IEEE 22nd International Conference on Trust, Security and Privacy in Computing and Communications (TrustCom). IEEE, 2023, pp. 804–813. [40] J. Brendel, C. Cremers, D. Jackson, and M. Zhao, “The provable security of ed25519: theory and practice,” in 2021 IEEE Symposium on Security and Privacy (SP). 2021, pp. 1659–1676. IEEE, [41] B. Harjito, H. M. Sukarno et al., “Performance analysis of kyber-dna and rsa-base64 algorithms in symmetric keyexchange protocol,” in 2024 Ninth International Conference on Informatics and Computing (ICIC). IEEE, 2024, pp. 1–6. [42] B. Koziel, S. D. Gordon, and C. Gentry, “Fast two-party threshold ecdsa with proactive security,’’ in  $P r o c e e d i n g s \ o f$  the 2024 on ACM SIGSAC Conference on Computer and Communications Security, 2024, pp. 1567–1580. [43] D. J. Bernstein, N. Duif, T. Lange, P. Schwabe, and B.-  
Y. Yang, “High-speed high-security signatures,” Journal of cryptographic engineering, vol. 2, no. 2, pp. 77–89, 2012. [44] E. Barker and Q. Dang, “Nist special publication 800-57 part 1, revision 4,” NIST, Tech. Rep, vol. 16, p. 51, 2016. [45] J. Wiesbock, M. M ¨ unch, and M. Weiß, “Post-quantum ¨ cryptography for linux file system integrity,” in International Conference on Applied Cryptography and Network Security. Springer, 2025, pp. 50–79. [46] J. Clulow, “On the security of pkcs# 11,” in International Workshop on Cryptographic Hardware and Embedded Systems. Springer, 2003, pp. 411–425. [47] J. M. Delbugio and V. K. Madisetti, “Enhanced memorysafe linux security modules (elsms) for improving security of docker containers for data centers,” Journal of Software

*[página 22 do PDF](https://arxiv.org/pdf/2508.20411#page=22)*

Engineering and Applications, vol. 17, no. 5, pp. 259–269,

2024.

[48] A. Gruenbacher and S. Arnold, “Apparmor technical documentation,” SUSE Labs/Novell, 2007. [49] S. Smalley, C. Vance, and W. Salamon, “Implementing selinux as a linux security module,” NAI Labs Report, vol. 1, no. 43, p. 139, 2001. [50] C. Canella, M. Werner, D. Gruss, and M. Schwarz, “Automating seccomp filter generation for linux applications,” in Proceedings of the 2021 on Cloud Computing Security Workshop, 2021, pp. 139–151.
