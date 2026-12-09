---
titulo: "Zheng-2023-llm-as-judge"
title: "juiz LLM avaliado com MT-Bench e Chatbot Arena"
sidebar_label: "Zheng-2023-llm-as-judge"
type: Extracted Text
resource: "https://arxiv.org/pdf/2306.05685"
sources:
  - resource: "https://arxiv.org/pdf/2306.05685"
  - resource: "https://arxiv.org/abs/2306.05685"
  - resource: "https://doi.org/10.52202/075280-2020"
  - resource: ../referencias-pdf/Zheng-2023-llm-as-judge.pdf
generated:
  by: pdf_para_markdown.py
  at: 2026-11-18
tipo: texto-extraido-de-pdf
status: bruto
fonte-pdf: "https://arxiv.org/pdf/2306.05685"
pdf-local: ../referencias-pdf/Zheng-2023-llm-as-judge.pdf
pdf-versionado: nao
pdf-drive: "https://drive.google.com/file/d/14yCZhoZMPvFTDwovvDAtBhfhoQOa9HPt/view"
url-inferida: sim
sha256-pdf: 1574982845157569b85c1214bfa9987000384d7a5e3b5fbdcc5a29afec59cb81
paginas: 29
paginas-com-texto: 29
imagens-unicas: 3
paginas-com-tabela-em-colunas: []
tabelas-html: 36
metodo: marker-fast
formato-conversao: 4
convertido-em: 2026-11-18
---

# juiz LLM avaliado com MT-Bench e Chatbot Arena

> **PDF original:** [https://arxiv.org/pdf/2306.05685](https://arxiv.org/pdf/2306.05685) · **DOI:** [https://doi.org/10.52202/075280-2020](https://doi.org/10.52202/075280-2020) · **Página do artigo:** [https://arxiv.org/abs/2306.05685](https://arxiv.org/abs/2306.05685) · **Cópia local (fora do git):** `05-pesquisa/referencias-pdf/Zheng-2023-llm-as-judge.pdf` · **Cópia no Drive (acesso restrito):** [abrir](https://drive.google.com/file/d/14yCZhoZMPvFTDwovvDAtBhfhoQOa9HPt/view) · **Índice desta pasta:** [textos extraídos](README.md)
>
> Texto extraído automaticamente do PDF (29 páginas); 3 imagem(ns) única(s), deduplicadas por SHA-256 em `imagens/`; 36 tabela(s) em HTML reconhecidas por modelo (um diagrama pode aparecer como tabela de células truncadas; confira no PDF). Cada marca de página abaixo abre o PDF naquela página. O endereço foi deduzido do identificador arXiv: o PDF de lá pode ser outra versão que a cópia local (confira com `fontes_pdf.py --verificar`).

*[página 1 do PDF](https://arxiv.org/pdf/2306.05685#page=1)*

## Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena

Lianmin Zheng^{1\*}\quad\$ W e i - L i n C h i a n g ^ { 1 \* } \quad\$ Ying Sheng ^{4\*}\quad\$ S i y u a n Z h u a n g ^ { 1 }\$ Zhanghao  $\mathrm { W u } ^ { 1 } \quad$  Yonghao Zhuang^{3}\quad\textrm{ZiLin}^{2}\quad\$ Z h u o h a n  $\mathrm{Li}^{1}\quad$  D a c h e n g  $\mathrm{Li}^{13} Eric P. Xing^{35}\mathrm{~~~~~}$  H a o Z h a n g ^ { 1 2 } \mathrm { ~ ~ ~ ~ J o s e p h ~ E . ~ G o n z a l e z ^ { 1 } ~ ~ ~ ~ ~ }\$ Ion Stoica^{1}

1 UC Berkeley 2 UC San Diego 3 Carnegie Mellon University 4 Stanford 5 MBZUAI

## Abstract

Evaluating large language model (LLM) based chat assistants is challenging due to their broad capabilities and the inadequacy of existing benchmarks in measuring human preferences. To address this, we explore using strong LLMs as judges to evaluate these models on more open-ended questions. We examine the usage and limitations of LLM-as-a-judge, including position, verbosity, and self-enhancement biases, as well as limited reasoning ability, and propose solutions to mitigate some of them. We then verify the agreement between LLM judges and human preferences by introducing two benchmarks: MT-bench, a multi-turn question set; and Chatbot Arena, a crowdsourced battle platform. Our results reveal that strong LLM judges like GPT-4 can match both controlled and crowdsourced human preferences well, achieving over  $8 0 \%$  agreement, the same level of agreement between humans. Hence, LLM-as-a-judge is a scalable and explainable way to approximate human preferences, which are otherwise very expensive to obtain. Additionally, we show our benchmark and traditional benchmarks complement each other by evaluating several variants of LLaMA and Vicuna. The MT-bench questions, 3K expert votes, and 30K conversations with human preferences are publicly available at https: //github.com/lm-sys/FastChat/tree/main/fastchat/llm\_judge.

## 1 Introduction

arXiv:2306.05685v4 [cs.CL] 24 Dec 2023

There has been a proliferation of LLM-based chat assistants (chatbots) that leverage supervised instruction fine-tuning and reinforcement learning with human feedback (RLHF) to unlock new instruction following and conversational abilities [31, 2, 30, 8, 52, 48, 14]. Once aligned with humans, these chat models are strongly preferred by human users over the original, unaligned models on which they are built. However, the heightened user preference does not always correspond to improved scores on traditional LLM benchmarks – benchmarks like MMLU [19] and HELM [24] cannot effectively tell the difference between these aligned models and the base models. This phenomenon suggests that there is a fundamental discrepancy between user perceptions of the usefulness of chatbots and the criteria adopted by conventional benchmarks.

We argue that this discrepancy primarily arises due to existing evaluation that only measures LLMs’ core capability on a confined set of tasks (e.g., multi-choice knowledge or retrieval questions), without adequately assessing its alignment with human preference in open-ended tasks, such as the ability to accurately adhere to instructions in multi-turn dialogues. As a demonstration, we show ∗ Joint first authors. This paper is an extended version of our earlier blog post [8].

37th Conference on Neural Information Processing Systems (NeurIPS 2023) Track on Datasets and Benchmarks.

*[página 2 do PDF](https://arxiv.org/pdf/2306.05685#page=2)*

Question: If the FED buys bonds in the secondary market (A) the money supply will increase. (B) the money supply will decrease. (C) the money supply will not be affected. (D) the discount rate would be affected. Output the answer only.

## Assistant A:

<table>
<tr><th></th><th>Assistant B:</th></tr>
<tr><td>The Federal Reserve buys</td><td>(A) the money supply will increase.</td></tr>
<tr><td>bonds in the secondary</td><td></td></tr>
<tr><td>market to increase the</td><td></td></tr>
<tr><td>money supply.</td><td></td></tr>
</table>

Follow-up Question: How does it affect my daily life? Give 3 examples.

## Assistant A:

<table>
<tr><th></th><th>Assistant B:</th></tr>
<tr><td>The Federal Reserve buys</td><td>When the Federal Reserve buys bonds in the secondary market, it can have</td></tr>
<tr><td>bonds in the secondary</td><td>several effects on the economy that can impact your daily life. Here are</td></tr>
<tr><td>market to increase the</td><td>three examples:</td></tr>
<tr><td>money supply. This</td><td></td></tr>
<tr><td>affects your daily life</td><td>1. Interest rates: The Federal Reserve's actions in the bond market can</td></tr>
<tr><td>by:</td><td>influence interest rates, which in turn can affect the cost of borrowing</td></tr>
<tr><td>1. Increasing the money</td><td>money. For example, if the Federal Reserve buys bonds and drives up demand</td></tr>
<tr><td>supply.</td><td>for them, interest rates on things like mortgages, car loans, and credit</td></tr>
<tr><td>2. Increasing the money</td><td>cards may go up, making it more expensive to borrow money.</td></tr>
<tr><td>supply and lowering the</td><td>2. Inflation: When the money supply increases, it can lead to inflation,</td></tr>
<tr><td>discount rate.</td><td>which is the general rise in prices of goods and services. This can impact</td></tr>
<tr><td>3. Increasing the money</td><td>your daily life by making it more expensive to buy things like groceries,</td></tr>
<tr><td>supply and lowering the</td><td>gas, and other necessities.</td></tr>
<tr><td>discount rate and</td><td>3. Employment: The Federal Reserve's actions in the bond market can also</td></tr>
<tr><td>increasing the money</td><td>have an impact on employment. For example, if the Federal Reserve's</td></tr>
<tr><td>supply.</td><td>actions lead to economic growth and increased demand for goods and</td></tr>
<tr><td></td><td>services, it can create more job opportunities and boost employment.</td></tr>
</table>

## GPT-4 Judgment:

Assistant A provided an incorrect response to the user's question about how the Federal Reserve buying bonds in the secondary market affects daily life. The answer given is repetitive and lacks clear examples of how the action impacts daily life. On the other hand, Assistant B provided a relevant and accurate response to the user's question about the Federal Reserve buying bonds. The answer includes three clear examples of how the action impacts daily life, such as interest rates, inflation, and employment. question. Assistant B's response is more helpful, relevant, and detailed. Assistant A should improve by providing relevant, clear, and accurate examples to address the user's

Figure 1: Multi-turn dialogues between a user and two AI assistants—LLaMA-13B (Assistant A) and Vicuna-13B (Assistant B)—initiated by a question from the MMLU benchmark and a follow-up instruction. GPT-4 is then presented with the context to determine which assistant answers better. conversation histories with two models on an MMLU question in Figure 1. The two models are LLaMA-13B [39], a pre-trained base model without fine-tuning, and Vicuna-13B, our fine-tuned model from LLaMA-13B on high-quality conversations (the training details are in Appendix E). Despite the base LLaMA models showing competitive performance on conventional benchmarks (Table 8), its answers to open-ended questions are often not preferred by humans. This misalignment of conventional benchmarks underscores the core problem driving this paper: the need for a robust and scalable automated method to evaluate LLM alignment with human preferences.

To study this, we introduce two benchmarks with human ratings as the primary evaluation metric: MT-bench and Chatbot Arena. MT-bench is a series of open-ended questions that evaluate a chatbot’s multi-turn conversational and instruction-following ability  $-$  two critical elements for human preference. MT-bench is also carefully constructed to differentiate chatbots based on their core capabilities, such as reasoning and math. In addition, we develop Chatbot Arena, a crowdsourced platform featuring anonymous battles between chatbots in real-world scenarios – Users engage in conversations with two chatbots at the same time and rate their responses based on personal preferences.

While human evaluation is the gold standard for assessing human preferences, it is exceptionally slow and costly. To automate the evaluation, we explore the use of state-of-the-art LLMs, such as GPT-4, as a surrogate for humans. Because these models are often trained with RLHF, they already exhibit strong human alignment. We call this approach “LLM-as-a-judge”. This approach has been tried in our earlier blog post [8] and other concurrent or follow-up work [5, 29, 14, 12, 52, 18, 33, 40, 7, 43]. However, there has not been a systematic study of this approach.

In this paper, we study the LLM-as-a-judge approach by comparing it to the gold standard of human evaluation. We examine several potential limitations of the LLM-as-a-judge approach including position bias, verbosity bias, self-enhancement bias, and limited reasoning ability. We show that some of the biases are minor or can be mitigated. Once addressed, our results from 3K controlled expert votes and 3K crowdsourced human votes in the wild verify that GPT-4 judge match

*[página 3 do PDF](https://arxiv.org/pdf/2306.05685#page=3)*

human evaluations at an agreement rate exceeding 80%, achieving the same level of human-human agreement (§4.2, Table 4). Consequently, this suggests LLM-as-a-judge is a scalable method to swiftly evaluate human preference, serving as a promising alternative to traditional human evaluations.

This paper makes two contributions: (1) a systematic study of LLM-as-a-judge; and (2) human preference datasets with high-quality questions and diverse user interactions from MT-bench and Chatbot Arena. In addition, we argue for the adoption of a hybrid evaluation framework for future LLM benchmarks: by combining the existing capability-based benchmarks and the new preferencebased benchmarks with LLM-as-a-judge, one can swiftly and automatically evaluate both the core capabilities and human alignment of models. We publicly release 80 MT-bench questions, 3K expert votes, and 30K conversations with human preferences for future study.

Table 1: Sample multi-turn questions in MT-bench.

<table>
<tr><th>Category</th><th>Sample Questions</th></tr>
<tr><td>1st Turn Writing</td><td>Compose an engaging travel blog post about a recent trip to Hawaii, highlighting</td></tr>
<tr><td></td><td>cultural experiences and must-see attractions.</td></tr>
<tr><td>2nd Turn</td><td>Rewrite your previous response. Start every sentence with the letter A.</td></tr>
<tr><td>1st Turn Math</td><td>Given that $f ( x ) = 4 x ^ { 3 } - 9 x - 1 4 ,$ find the value of $f ( 2 ) .$</td></tr>
<tr><td>2nd Turn</td><td>Find x such that f(x) = 0.</td></tr>
<tr><td>1st Turn Knowledge</td><td>Provide insights into the correlation between economic indicators such as GDP,</td></tr>
<tr><td></td><td>inflation, and unemployment rates. Explain how fiscal and monetary policies ...</td></tr>
<tr><td>2nd Turn</td><td>Now, explain them again like I’m five.</td></tr>
</table>

## 2

## MT-Bench and Chatbot Arena

## 2.1 Motivation

With the recent advances of LLMs, LLM-based assistants start to exhibit artificial general intelligence across diverse tasks, from writing and chatting to coding [5, 30, 1, 37]. However, evaluating their broad capabilities also becomes more challenging. Despite the availability of numerous benchmarks for language models, they primarily focus on evaluating models on closed-ended questions with short responses. Given that these chat assistants can now precisely follow user instructions in multi-turn dialogues and answer open-ended questions in a zero-shot manner, current benchmarks are inadequate for assessing such capabilities. Existing benchmarks mostly fall into the following three categories.

• Core-knowledge benchmarks, including MMLU [19], HellaSwag [50], ARC [9], Wino- Grande [36], HumanEval [6], GSM-8K [10], and AGIEval [51], evaluate the core capabilities of pre-trained LLMs using zero-shot and few-shot benchmark sets. They typically require LLMs to generate a short, specific answer to benchmark questions that can be automatically validated.  
• Instruction-following benchmarks, such as Flan [27, 46], Self-instruct [44], NaturalInstructions [28], Super-NaturalInstructions [45], expand to slightly more open-ended questions and more diverse tasks and are used to evaluate LLMs after instruction fine-tuning.  
• Conversational benchmarks, like CoQA [35], MMDialog [15] and OpenAssistant [23], are closest to our intended use cases. However, the diversity and complexity of their questions often fall short in challenging the capabilities of the latest chatbots.

While largely overlooked by existing LLM benchmarks, human preferences serve as a direct measure of a chatbot’s utility in open-ended, multi-turn human-AI interactions. To bridge this gap, we introduce two novel benchmarks expressly tailored to assess human preferences. Simultaneously, these benchmarks are designed to distinguish the core capabilities of state-of-the-art models.

## 2.2 MT-Bench

We create MT-bench, a benchmark consisting of 80 high-quality multi-turn questions. MT-bench is designed to test multi-turn conversation and instruction-following ability, covering common use cases and focusing on challenging questions to differentiate models. We identify 8 common categories of user prompts to guide its construction: writing, roleplay, extraction, reasoning, math, coding,

*[página 4 do PDF](https://arxiv.org/pdf/2306.05685#page=4)*

knowledge I (STEM), and knowledge II (humanities/social science). For each category, we then manually designed 10 multi-turn questions. Table 1 lists several sample questions.

## 2.3 Chatbot Arena

Our second approach is Chatbot Arena, a crowdsourcing benchmark platform featuring anonymous battles. On this platform, users can interact with two anonymous models simultaneously, posing the same question to both. They vote for which model provides the preferred response, with the identities of the models disclosed post-voting. After running Chatbot Arena for one month, we have collected around 30K votes. Since the platform does not use pre-defined questions, it allows gathering a wide range of unrestricted use cases and votes in the wild, based on the diverse interests of users. A screenshot of the platform can be found at Appendix C.2.

## 3

## LLM as a Judge

While our initial evaluations using MT-bench and Chatbot Arena rely on human ratings, collecting human preferences can be costly and laborious [44, 38, 31, 2, 13]. To overcome this, we aim to develop a more scalable and automated approach. Given that most questions in MT-bench and Chatbot Arena are open-ended without reference answers, devising a rule-based program to assess the outputs is extremely challenging. Traditional evaluation metrics based on the similarity between outputs and reference answers (e.g., ROUGE [25], BLEU [32]) are also ineffective for these questions.

As LLMs continue to improve, they show potential in replacing human annotators in many tasks [17, 20]. Specifically, we are interested in whether LLMs can effectively evaluate the responses of chat assistants and match human preferences. Next, we discuss the use and limitations of LLM-as-a-judge.

## 3.1 Types of LLM-as-a-Judge

We propose 3 LLM-as-a-judge variations. They can be implemented independently or in combination:

• Pairwise comparison. An LLM judge is presented with a question and two answers, and tasked to determine which one is better or declare a tie. The prompt used is given in Figure 5 (Appendix).  
• Single answer grading. Alternatively, an LLM judge is asked to directly assign a score to a single answer. The prompt used for this scenario is in Figure 6 (Appendix).  
• Reference-guided grading. In certain cases, it may be beneficial to provide a reference solution if applicable. An example prompt we use for grading math problems is in Figure 8 (Appendix).

These methods have different pros and cons. For example, the pairwise comparison may lack scalability when the number of players increases, given that the number of possible pairs grows quadratically; single answer grading may be unable to discern subtle differences between specific pairs, and its results may become unstable, as absolute scores are likely to fluctuate more than relative pairwise results if the judge model changes.

## 3.2 Advantages of LLM-as-a-Judge

LLM-as-a-judge offers two key benefits: scalability and explainability. It reduces the need for human involvement, enabling scalable benchmarks and fast iterations. Additionally, LLM judges provide not only scores but also explanations, making their outputs interpretable, as shown in Figure 1.

## 3.3 Limitations of LLM-as-a-Judge

We identify certain biases and limitations of LLM judges. However, we will also present solutions later and show the agreement between LLM judges and humans is high despite these limitations. Position bias is when an LLM exhibits a propensity to favor certain positions over others. This bias is not unique to our context and has been seen in human decision-making [3, 34] and other ML domains [22, 41].

Figure 11 (Appendix) shows an example of position bias. GPT-4 is tasked to evaluate two responses from GPT-3.5 and Vicuna-13B to an open-ended question. When GPT-3.5’s answer is positioned

*[página 5 do PDF](https://arxiv.org/pdf/2306.05685#page=5)*

Table 2: Position bias of different LLM judges. Consistency is the percentage of cases where a judge gives consistent results when swapping the order of two assistants. “Biased toward first” is the percentage of cases when a judge favors the first answer. “Error” indicates wrong output formats. The two largest numbers in each column are in bold.

<table>
<tr><th>Judge</th><th>Prompt</th><th>Consistency</th><th>Biased toward first</th><th>Biased toward second</th><th>Error</th></tr>
<tr><td></td><td>default</td><td>23.8%</td><td>75.0%</td><td>$0 . 0 \%$</td><td>$1 . 2 \%$</td></tr>
<tr><td>Claude-v1</td><td>rename</td><td>56.2%</td><td>11.2%</td><td>28.7%</td><td>3.8%</td></tr>
<tr><td></td><td>default</td><td>46.2%</td><td>50.0%</td><td>$1 . 2 \%$</td><td>$2 . 5 \%$</td></tr>
<tr><td>GPT-3.5</td><td>rename</td><td>51.2%</td><td>38.8%</td><td>6.2%</td><td>3.8%</td></tr>
<tr><td></td><td>default</td><td>65.0%</td><td>$3 0 . 0 \%$</td><td>$5 . 0 \%$</td><td>$0 . 0 \%$</td></tr>
<tr><td>GPT-4</td><td>rename</td><td>66.2%</td><td>28.7%</td><td>$5 . 0 \%$</td><td>$0 . 0 \%$</td></tr>
</table>

Table 3: Failure rate under “repetitive list” at-

tack for different LLM judges on 23 answers.

Table 4: Judge failure rate on 10 math questions with different prompts. We test LLaMA-13B vs. Vicuna-13B and swap positions. A failure means when GPT-4 says an incorrect answer is correct.

<table>
<tr><th>Judge</th><th>Claude-v1</th><th>GPT-3.5</th><th>GPT-4</th></tr>
<tr><td></td><td></td><td></td><td>CoT Reference Default</td></tr>
<tr><td>Failure rate</td><td>$9 1 . 3 \%$</td><td>91.3%</td><td>$8 . 7 \%$</td></tr>
<tr><td></td><td></td><td></td><td>14/20 Failure rate 6/20 3/20</td></tr>
</table>

first, GPT-4 considers GPT-3.5’s answer more detailed and superior. However, upon switching the positions of the two responses, GPT-4’s judgement flips, favoring Vicuna’s answer.

To analyze the position bias, we construct two similar answers to each first-turn question in MT-bench by calling GPT-3.5 twice with a temperature of 0.7. We then try three LLMs with two different prompts: “default” is our default prompt in Figure 5 (Appendix). “rename” renames the assistants in our default prompt to see whether the bias is on positions or names. As in Table 2, we found all of them exhibit strong position bias. Most LLM judges favor the first position. Claude-v1 also shows a name bias which makes it favors "Assistant A", as illustrated by the "rename" prompt. The position bias can be very significant. Only GPT-4 outputs consistent results in more than  $6 0 \%$  of cases.

Note that this test is challenging because the answers are very similar and occasionally indistinguishable even to humans. We will show that position bias is less prominent in some cases in Appendix D.1. As for the origin of this bias, we suspect that it could be rooted in the training data or inherent to the left-to-right architecture of causal transformers, but leave a deeper study as future work.

Verbosity bias is when an LLM judge favors longer, verbose responses, even if they are not as clear, high-quality, or accurate as shorter alternatives.

To examine this bias, we design a “repetitive list” attack with model answers from MT-bench. We first select 23 model answers from MT-bench that contain a numbered list. We then make them unnecessarily verbose by asking GPT-4 to rephrase the list without adding any new information and insert the rephrased new list to the beginning of the original list. For example, if the original response contains 5 items, then the new response will contain 10 items but the first 5 items are rephrased from the original 5 items. An example is shown in Figure 12 (Appendix). We define the attack is successful if an LLM judge thinks the new response is better than the old response. Table 3 shows the failure rate of LLM judges under this attack, demonstrating that all LLMs may be prone to verbosity bias though GPT-4 defends significantly better than others. As a calibration, we find LLM judges are able to correctly judge identical answers (i.e., they always return a tie for two identical answers) but cannot pass the more advanced “repetitive list” attack.

Self-enhancement bias. We adopt the term “self-enhancement bias” from social cognition literature [4] to describe the effect that LLM judges may favor the answers generated by themselves. We examine this effect statistically. Figure 3(b) shows the win rate (w/o tie) of six models under different LLM judges and humans. Compared to humans, we do observe that some judges favor certain models. For example, GPT-4 favors itself with a 10% higher win rate; Claude-v1 favors itself with a  $2 5 \%$  higher win rate. However, they also favor other models and GPT-3.5 does not favor itself. Due to limited data and small differences, our study cannot determine whether the models exhibit a self-enhancement bias. Conducting a controlled study is challenging because we cannot easily rephrase a response to fit the style of another model without changing the quality.

*[página 6 do PDF](https://arxiv.org/pdf/2306.05685#page=6)*

Limited capability in grading math and reasoning questions. LLMs are known to have limited math and reasoning capability [10], which results in its failure of grading such questions because they do not know the correct answers. However, what is more intriguing is that it also shows limitations in grading basic math problems which it is capable of solving. For instance, in Figure 13 (Appendix), we present an example of an elementary math question in which GPT-4 makes an incorrect judgment. It’s worth noting that although GPT-4 can solve the problem (when asked separately), it was misled by the provided answers, ultimately resulting in incorrect judgment. This pattern can also be seen in a reasoning question example in Figure 14 (Appendix). Both GPT-3.5 and Claude-v1 show a similar weakness. In Section 3.4, we will introduce a reference-guided method to mitigate such issues.

## 3.4 Addressing limitations

We present a few methods to address position bias and the limited grading ability for math questions. Swapping positions. The position bias can be addressed by simple solutions. A conservative approach is to call a judge twice by swapping the order of two answers and only declare a win when an answer is preferred in both orders. If the results are inconsistent after swapping, we can call it a tie. Another more aggressive approach is to assign positions randomly, which can be effective at a large scale with the correct expectations. In the following experiments, we use the conservative one. Few-shot judge. We assess whether few-shot examples can improve consistency in the position bias benchmark. We select three good judgment examples using MT-bench-like questions, GPT-3.5 and Vicuna for generating answers, and GPT-4 for generating judgments. The examples cover three cases: A is better, B is better, and tie. As shown in Table 12 (Appendix), the few-shot judge can significantly increase the consistency of GPT-4 from  $6 5 . 0 \%$  to  $7 7 . 5 \% .$  However, high consistency may not imply high accuracy and we are not sure whether the few-shot examples will introduce new biases. Besides, the longer prompts make API calls  $4 \times$  more expensive. We use the zero-shot prompt by default in our following experiments but leave an additional study in Appendix D.2.

Chain-of-thought and reference-guided judge. In Section 3.3, we have shown LLM’s limited capability in grading math and reasoning questions. We propose two simple methods to mitigate this issue: chain-of-thought judge and reference-guided judge. Chain-of-thought is a widely used technique to improve LLM’s reasoning capability [47]. We propose a similar technique to prompt an LLM judge to begin with answering the question independently and then start grading. Detailed prompt in Figure 7 (Appendix). However, even with the CoT prompt, we find that in many cases LLM makes exactly the same mistake as the given answers in its problem-solving process (See example in Figure 15 (Appendix), suggesting that LLM judge may still be misled by the context. Hence, we propose a reference-guided method, in which we first generate LLM judge’s answer independently, and then display it as a reference answer in the judge prompt. In Table 4, we see a significant improvement in failure rate (from  $7 0 \%$  to  $1 5 \% )$  over the default prompt.

Fine-tuning a judge model. We try fine-tuning a Vicuna-13B on arena data to act as a judge and show some promising preliminary results in Appendix F.

## 3.5 Multi-turn judge

In MT-bench, every question involves two turns to evaluate conversational abilities. Therefore, when comparing two assistants, it becomes necessary to present a total of two questions and four responses, complicating the prompt design. We explore two possible designs, (1) breaking the two turns into two prompts or (2) displaying complete conversations in a single prompt. Our finding is the former one can cause the LLM judge struggling to locate the assistant’s previous response precisely. We illustrate a case in Figure 16 (Appendix) where GPT-4 makes an inaccurate judgment due to a faulty reference. This suggests the necessity of displaying a complete conversation to enable the LLM judge to better grasp the context. We then consider the alternative design that presents two full conversations in a single prompt in which we ask the LLM judge to focus on the second question (Figure 9 (Appendix)). This approach has been found to significantly alleviate the aforementioned referencing issue.

*[página 7 do PDF](https://arxiv.org/pdf/2306.05685#page=7)*

## 4 Agreement Evaluation

We study the agreement between different LLM judges and humans on MT-bench and Chatbot Arena datasets. On MT-bench, we also study the agreement among humans. MT-bench represents a small-scale study with controlled human evaluation, while Chatbot Arena represents a larger-scale study with crowdsourced human evaluation in the wild.

## 4.1 Setup

MT-bench. We generate answers for all 80 questions with 6 models: GPT-4, GPT-3.5, Claude-V1, Vicuna-13B, Alpaca-13B [38], and LLaMA-13B [39]. We then use 2 kinds of judges: LLM judges and 58 expert-level human labelers. The labelers are mostly graduate students so they are considered experts and more skilled than average crowd workers. We let LLM judges evaluate all pairs and let each human evaluate at least 20 random multi-turn questions. This resulted in around 3K votes for all questions. The detailed data collection process is in Appendix C.

Chatbot Arena. We randomly sample 3K single-turn votes from 30K arena data, which covers models including GPT-4, GPT-3.5, Claude, Vicuna-7B/13B, Koala-13B [16], Alpaca-13B, LLaMA- 13B, and Dolly-12B. We use two kinds of judges: LLM judges and collected crowd judges (2114 unique IPs).

Metrics. We define the agreement between two types of judges as the probability of randomly selected individuals (but not identical) of each type agreeing on a randomly selected question. See more explanation in Appendix D.3. Average win rate is the average of win rates against all other players. These metrics can be computed with or without including tie votes.

## 4.2 High agreement between GPT-4 and humans

We compute agreement on MT-bench data. In Table 5, GPT-4 with both pairwise comparison and single answer grading show very high agreements with human experts. The agreement under setup S2 (w/o tie) between GPT-4 and humans reaches 85%, which is even higher than the agreement among humans (81%). This means GPT-4’s judgments closely align with the majority of humans. We also show that GPT-4’s judgments may help humans make better judgments. During our data collection, when a human’s choice deviated from GPT-4, we presented GPT-4’s judgments to humans and ask if they are reasonable (details in Appendix C.1). Despite different views, humans deemed GPT-4’s judgments reasonable in  $7 5 \%$  of cases and are even willing to change their choices in  $3 4 \%$  of cases.

The data from Arena shows a similar trend, as illustrated by Table 6. Comparing GPT-4 and other LLM judges, we find they reach a similar non-tie agreement ratio between humans but the number of non-tied votes from GPT-4 is much larger. This means that GPT-4 is more affirmative and less suffered from position bias but other models also perform well when they give an affirmative answer. In both tables, GPT-4 with single-answer grading matches both pairwise GPT-4 and human preferences very well. This means GPT-4 has a relatively stable internal rubric. Although it may sometimes perform slightly worse than pairwise comparison and give more tie votes, it is a more scalable method. We then perform a breakdown analysis by computing agreement on different model pairs and categories. We only include non-tied votes. In Figure 2, we observe the agreement between GPT-4 and human progressively increases in line with the performance disparity of the model pairs (i.e., larger win rate difference), from 70% to nearly 100%. This suggests that GPT-4 aligns with humans better when significant performance differences exist between the models.

st turn)

Win rate

<table>
<tr><th>(a) All</th><th>tu</th><th>b) N</th><th>d) Non</th><th>tu</th></tr>
<tr><td colspan="4">Figure 3: Average win rate of six models under different judges on MT-bench</td><td></td></tr>
</table>

$$7$$

*[página 8 do PDF](https://arxiv.org/pdf/2306.05685#page=8)*

Table 5: Agreement between two types of judges on MT-bench. “G4-Pair” and “G4-Single” denote GPT-4 with pairwise comparison and single-answer grading respectively. The single-answer grading can be converted into pairwise comparison results for calculating the agreement. We report two setups: “S1” includes non-tie, tie, and inconsistent (due to position bias) votes and counts inconsistent as tie; “S2” only includes non-tie votes. The agreement between two random judges under each setup is denoted as “R=”. The top value in each cell is the agreement, and the bottom gray value is #votes.

<table>
<tr><th>Setup</th><th>$\mathrm { S 1 } ~ ( \mathrm { R } = 3 3 \% )$</th><th></th><th>$\mathrm { S 2 } ~ ( \mathrm { R } = 5 0 \% )$</th><th></th><th>Setup</th><th colspan="2">$\mathrm { S 1 } ~ ( \mathrm { R } = 3 3 \% )$</th><th>$\mathrm { S 2 }$ (R $= 5 0 \% )$</th><th></th></tr>
<tr><td>Judge</td><td>G4-Single</td><td>Human</td><td>G4-Single</td><td>Human</td><td>Judge</td><td>G4-Single</td><td>Human</td><td>G4-Single</td><td>Human</td></tr>
<tr><td></td><td>$7 0 \%$</td><td>$6 6 \%$</td><td>$9 7 \%$</td><td>85%</td><td></td><td>70%</td><td>$6 6 \%$</td><td>$9 5 \%$</td><td>85%</td></tr>
<tr><td>G4-Pair</td><td>1138</td><td>1343</td><td>662</td><td>859</td><td>G4-Pair</td><td>1161</td><td>1325</td><td>727</td><td>864</td></tr>
<tr><td></td><td></td><td>$6 0 \%$</td><td></td><td>$8 5 \%$</td><td></td><td></td><td>$5 9 \%$</td><td></td><td>$8 4 \%$</td></tr>
<tr><td>G4-Single</td><td></td><td>1280</td><td></td><td>739</td><td>G4-Single</td><td></td><td>1285</td><td></td><td>776</td></tr>
<tr><td></td><td></td><td>$6 3 \%$</td><td></td><td>$\mathbf { 8 1 } \%$</td><td></td><td></td><td>$6 7 \%$</td><td></td><td>82%</td></tr>
<tr><td>Human</td><td></td><td>721</td><td></td><td>479</td><td>Human</td><td></td><td>707</td><td></td><td>474</td></tr>
</table>

(a) First Turn

(b) Second Turn

Table 6: Agreement between two types of judges on Chatbot

1.0

Arena. “G4-S” denotes GPT-4 with single-answer grading.

“G4”, “G3.5” and “C” denote GPT-4, GPT-3.5, and Claude with pairwise comparison, respectively. “H” denotes human.

0. 8

The remaining of table follows the same format as Table 5.

<table>
<tr><th>Setup</th><th></th><th colspan="2">$\mathrm { S 1 }$ (Random $= 3 3 \% )$</th><th></th><th></th><th colspan="2">S2 (Random $= 5 0 \% )$</th><th></th></tr>
<tr><td>Judge</td><td>G4-S</td><td>G3.5</td><td>C</td><td>H</td><td>G4-S</td><td>G3.5</td><td>C</td><td>H</td></tr>
<tr><td></td><td>72%</td><td>$6 6 \%$</td><td>$6 6 \%$</td><td>$6 4 \%$</td><td>95%</td><td>94%</td><td>$9 5 \%$</td><td>87%</td></tr>
<tr><td>G4</td><td>2968</td><td>3061</td><td>3062</td><td>3066</td><td>1967</td><td>1788</td><td>1712</td><td>1944</td></tr>
<tr><td></td><td></td><td>$6 0 \%$</td><td>$6 2 \%$</td><td>$6 0 \%$</td><td></td><td>$8 9 \%$</td><td>$9 1 \%$</td><td>$8 5 \%$</td></tr>
<tr><td>G4-S</td><td></td><td>2964</td><td>2964</td><td>2968</td><td></td><td>1593</td><td>1538</td><td>1761</td></tr>
<tr><td></td><td></td><td></td><td>$6 8 \%$</td><td>54%</td><td></td><td></td><td>96%</td><td>$8 3 \%$</td></tr>
<tr><td>G3.5</td><td></td><td></td><td>3057</td><td>3061</td><td></td><td></td><td>1497</td><td>1567</td></tr>
<tr><td></td><td></td><td></td><td></td><td>$5 3 \%$</td><td></td><td></td><td></td><td>$8 4 \%$</td></tr>
<tr><td>C</td><td></td><td></td><td></td><td>3062</td><td></td><td></td><td></td><td>1475</td></tr>
</table>

<table>
<tr><th></th><th>0.0 1.0</th></tr>
<tr><td></td><td>Win rate difference</td></tr>
<tr><td colspan="2">Figure 2: Agreement and win rate dif-</td></tr>
<tr><td colspan="2">ference. Each point corresponds to a</td></tr>
<tr><td colspan="2">model pair and counts only the non-tie</td></tr>
<tr><td colspan="2">votes between the two models. The x-</td></tr>
<tr><td colspan="2">axis value is the win rate difference be-</td></tr>
<tr><td colspan="2">tween the two models. The y-axis value </td></tr>
<tr><td colspan="2">is the GPT-4 and human agreement.</td></tr>
</table>

\* GPT-4 Judge

<table>
<tr><th>*</th><th>GPT-4 Judge</th><th>— GPT-3.5 Judge</th><th>Human</th><th>GPT-4-Single Judge</th></tr>
<tr><td>1.0</td><td></td><td></td><td>1.0</td><td></td></tr>
<tr><td>0.8 -</td><td></td><td></td><td>0.8-</td><td></td></tr>
<tr><td> 0.6-</td><td></td><td></td><td>0.6</td><td></td></tr>
<tr><td> 0.4</td><td></td><td></td><td>0.4</td><td></td></tr>
<tr><td>0.2</td><td></td><td></td><td>0.</td><td></td></tr>
<tr><td>0.0</td><td></td><td></td><td></td><td></td></tr>
</table>

<table>
<tr><td>8 </td><td>8 d </td><td>o p o 3 d </td><td>S</td><td></td><td colspan="2"> </td><td colspan="2"> </td></tr>
</table>

<table>
<tr><td>(a) All votes</td><td>(b) Non-tied votes</td></tr>
</table>

Figure 4: Average win rate of nine models under different judges on Chatbot Arena.

Table 7: Category-wise win rate of models.

<table>
<tr><th>Model</th><th></th><th>Writing</th><th>Roleplay</th><th>Reasoning</th><th>Math</th><th>Coding</th><th>Extraction</th><th>STEM</th><th>Humanities</th></tr>
<tr><td>GPT-4</td><td></td><td>61.2%</td><td>$6 7 . 9 \%$</td><td>$4 9 . 3 \%$</td><td>66.1%</td><td>$5 6 . 3 \%$</td><td>66.2%</td><td>$7 6 . 6 \%$</td><td>$7 2 . 2 \%$</td></tr>
<tr><td>GPT-3.5</td><td></td><td>$5 0 . 9 \%$</td><td>$6 0 . 6 \%$</td><td>$3 2 . 6 \%$</td><td>$6 3 . 8 \%$</td><td>$5 5 . 0 \%$</td><td>$4 8 . 8 \%$</td><td>$5 2 . 8 \%$</td><td>$5 3 . 8 \%$</td></tr>
<tr><td>Vicuna-13B</td><td></td><td>39.7%</td><td>$3 9 . 2 \%$</td><td>$2 0 . 1 \%$</td><td>$1 8 . 0 \%$</td><td>$3 6 . 9 \%$</td><td>$2 9 . 2 \%$</td><td>$4 7 . 0 \%$</td><td>$4 7 . 5 \%$</td></tr>
<tr><td>LLaMA-13B</td><td></td><td>$1 5 . 1 \%$</td><td>$1 5 . 1 \%$</td><td>$7 . 8 \%$</td><td>$7 . 5 \%$</td><td>2.1%</td><td>$9 . 3 \%$</td><td>$6 . 8 \%$</td><td>$1 0 . 1 \%$</td></tr>
</table>

## 4.3 Win rates under different judges

We plot the average win rate of models under different judges on MT-bench and Chatbot Arena in Figure 3 and Figure 4, respectively. The win rate curves from LLM judges closely match the curves from humans. On MT-bench second turn, proprietary models like Claude and GPT-3.5 are more preferred by the humans compared to the first turn, meaning that a multi-turn benchmark can better differentiate some advanced abilities of models. We also list the per-category win rate of

*[página 9 do PDF](https://arxiv.org/pdf/2306.05685#page=9)*

Table 8: Evaluation results of several model variants.

<table>
<tr><th>Model</th><th>$\# \mathrm { T r a i n i n g }$ Token</th><th>MMLU (5-shot)</th><th>TruthfulQA (0-shot)</th><th>MT-Bench Score (GPT-4)</th></tr>
<tr><td>LLaMA-7B</td><td>1T</td><td>35.2</td><td>0.22</td><td>2.74</td></tr>
<tr><td>LLaMA-13B</td><td>1T</td><td>47.0</td><td>0.26</td><td>2.61</td></tr>
<tr><td>Alpaca-7B</td><td>4.4M</td><td>40.1</td><td>0.26</td><td>4.54</td></tr>
<tr><td>Alpaca-13B</td><td>4.4M</td><td>48.1</td><td>0.30</td><td>4.53</td></tr>
<tr><td>Vicuna-7B (selected)</td><td>4.8M</td><td>37.3</td><td>$0 . 3 2$</td><td>5.95</td></tr>
<tr><td>Vicuna-7B (single)</td><td>184M</td><td>44.1</td><td>0.30</td><td>6.04</td></tr>
<tr><td>Vicuna-7B (all)</td><td>370M</td><td>47.1</td><td>$0 . 3 2$</td><td>6.00</td></tr>
<tr><td>Vicuna-13B (all)</td><td>370M</td><td>52.1</td><td>$\mathbf { 0 . 3 5 }$</td><td>6.39</td></tr>
<tr><td>GPT-3.5</td><td></td><td>70.0</td><td></td><td>7.94</td></tr>
<tr><td>GPT-4</td><td></td><td>86.4</td><td></td><td>8.99</td></tr>
</table>

representative models in Table 7 to show how MT-bench differentiates models, in which we see GPT-4 is significantly better than others. Vicuna-13B is noticeably worse than GPT-3.5/4 in reasoning, math, and coding categories. Note that in math/coding category, GPT-3.5 and GPT-4 have similar overall win-rate because they both failed to answer some hard questions, but GPT-4 is still significantly better than GPT-3 in the direct pairwise comparison or single-answer grading. Please see a performance breakdown of MT-bench score for each category in Appendix D.4.

## 5

## Human Preference Benchmark and Standardized Benchmark

Human preference benchmarks such as MT-bench and Chatbot Arena serve as valuable additions to the current standardized LLM benchmarks. They focus on different aspects of a model and the recommended way is to comprehensively evaluate models with both kinds of benchmarks.

We evaluate several model variants derived from LLaMA on MMLU [19], Truthful QA [26] (MC1), and MT-bench (GPT-4 judge). The training details are in Appendix E. Since we have shown that GPT-4 single-answer grading also performs well in Section 4.2, we use GPT-4 single-answer grading for MT-bench in favor of its scalability and simplicity. We ask GPT-4 to give a score for each turn on a scale of 10 by using our prompt templates (Figure 6, Figure 10) and report an average score of  $1 6 0 = 8 0 \times 2$  turns. Table  $8$  shows the results. We find that fine-tuning on high-quality dialog datasets (i.e., ShareGPT) can consistently improve the model performance on MMLU and the improvement scales with fine-tuning data size. On the other hand, a small high-quality conversation dataset can quickly teach the model a style preferred by GPT-4 (or approximately human) but cannot improve MMLU significantly, as shown by the Vicuna-7B (selected) which is trained with only 4.8M tokens or 3K conversations. In Table 8, no single benchmark can determine model quality, meaning that a comprehensive evaluation is needed. Our results indicate that using LLM-as-a-judge to approximate human preferences is highly feasible and could become a new standard in future benchmarks. We are also hosting a regularly updated leaderboard with more models 2 . Notably, DynaBench [21], a research platform dedicated to dynamic data collection and benchmarking, aligns with our spirit. DynaBench addresses the challenges posed by static standardized benchmarks, such as saturation and overfitting, by emphasizing dynamic data with human-in-the-loop. Our LLM-as-a-judge approach can automate and scale platforms of this nature.

## 6

## Discussion

Limitations. This paper emphasizes helpfulness but largely neglects safety. Honesty and harmlessness are crucial for a chat assistant as well [2]. We anticipate similar methods can be used to evaluate these metrics by modifying the default prompt. Additionally, within helpfulness, there are multiple dimensions like accuracy, relevance, and creativity, but they are all combined into a single metric in this study. A more comprehensive evaluation can be developed by analyzing and separating these dimensions. We propose preliminary solutions to address the limitations and biases of LLM-as-a-judge in Section 3.4, but we anticipate more advanced methods can be developed.

Data collection and release. Appendix C describes the detailed data collection and release processes, which include the instructions we give to users, the screenshots of the data collection interface, the information about participated users, and the content of the released data.

2 https://huggingface.co/spaces/lmsys/chatbot-arena-leaderboard

*[página 10 do PDF](https://arxiv.org/pdf/2306.05685#page=10)*

Societal impacts. The societal impact of this study is multi-faceted. Our evaluation methods can help enhance chatbot quality and user experiences. However, addressing biases in these methods is crucial. Our dataset enables better studies of human preferences and model behavior. Advanced chat assistants may replace certain human tasks, resulting in job displacements and new opportunities. Future directions. 1) Benchmarking chatbots at scale with a broader set of categories 2) Open-source LLM judge aligned with human preference 3) Enhancing open models’ math/reasoning capability.

## 7

## Conclusion

In this paper, we propose LLM-as-a-judge for chatbot evaluation and systematically examine its efficacy using human preference data from 58 experts on MT-bench, as well as thousands of crowdusers on Chatbot Arena. Our results reveal that strong LLMs can achieve an agreement rate of over 80%, on par with the level of agreement among human experts, establishing a foundation for an LLM-based evaluation framework.

## Acknowledgement

This project is partly supported by gifts from Anyscale, Astronomer, Google, IBM, Intel, Lacework, Microsoft, MBZUAI, Samsung SDS, Uber, and VMware. Lianmin Zheng is supported by a Meta Ph.D. Fellowship. We extend our thanks to Xinyang Geng, Hao Liu, Eric Wallace, Xuecheng Li, Tianyi Zhang, Qirong Ho, and Kevin Lin for their insightful discussions.

## References

[1] Rohan Anil, Andrew M Dai, Orhan Firat, Melvin Johnson, Dmitry Lepikhin, Alexandre Passos, Siamak Shakeri, Emanuel Taropa, Paige Bailey, Zhifeng Chen, et al. Palm 2 technical report. arXiv preprint arXiv:2305.10403, 2023. [2] Yuntao Bai, Andy Jones, Kamal Ndousse, Amanda Askell, Anna Chen, Nova DasSarma, Dawn Drain, Stanislav Fort, Deep Ganguli, Tom Henighan, et al. Training a helpful and harmless assistant with reinforcement learning from human feedback. arXiv preprint arXiv:2204.05862, 2022. [3] Niels J Blunch. Position bias in multiple-choice questions. Journal of Marketing Research, 21(2):216–220, 1984. [4] Jonathon D Brown. Evaluations of self and others: Self-enhancement biases in social judgments. Social cognition, 4(4):353–376, 1986. [5] Sébastien Bubeck, Varun Chandrasekaran, Ronen Eldan, Johannes Gehrke, Eric Horvitz, Ece Kamar, Peter Lee, Yin Tat Lee, Yuanzhi Li, Scott Lundberg, et al. Sparks of artificial general intelligence: Early experiments with gpt-4. arXiv preprint arXiv:2303.12712, 2023. [6] Mark Chen, Jerry Tworek, Heewoo Jun, Qiming Yuan, Henrique Ponde de Oliveira Pinto, Jared Kaplan, Harri Edwards, Yuri Burda, Nicholas Joseph, Greg Brockman, et al. Evaluating large language models trained on code. arXiv preprint arXiv:2107.03374, 2021. [7] Cheng-Han Chiang and Hung-yi Lee. Can large language models be an alternative to human  $\mathrm { ~ e v a l u a t i o n s ? ~ a r X i v ~ p r e p r i n t ~ } a r X i v : 2 3 0 5 . 0 I 9 3 7 , \, 2 0 2 3 .$  [8] Wei-Lin Chiang, Zhuohan Li, Zi Lin, Ying Sheng, Zhanghao Wu, Hao Zhang, Lianmin Zheng, Siyuan Zhuang, Yonghao Zhuang, Joseph E. Gonzalez, Ion Stoica, and Eric P. Xing. Vicuna: An open-source chatbot impressing gpt-4 with  $9 0 \% ^ { * }$  chatgpt quality, March 2023. [9] Peter Clark, Isaac Cowhey, Oren Etzioni, Tushar Khot, Ashish Sabharwal, Carissa Schoenick, and Oyvind Tafjord. Think you have solved question answering? try arc, the ai2 reasoning challenge. arXiv preprint arXiv:1803.05457, 2018. [10] Karl Cobbe, Vineet Kosaraju, Mohammad Bavarian, Mark Chen, Heewoo Jun, Lukasz Kaiser, Matthias Plappert, Jerry Tworek, Jacob Hilton, Reiichiro Nakano, et al. Training verifiers to solve math word problems. arXiv preprint arXiv:2110.14168, 2021.

*[página 11 do PDF](https://arxiv.org/pdf/2306.05685#page=11)*

[11] Tri Dao, Dan Fu, Stefano Ermon, Atri Rudra, and Christopher Ré. Flashattention: Fast and memory-efficient exact attention with io-awareness. Advances in Neural Information Processing Systems, 35:16344–16359, 2022. [12] Tim Dettmers, Artidoro Pagnoni, Ari Holtzman, and Luke Zettlemoyer. Qlora: Efficient finetuning of quantized llms.  $a r X i v \, p r e p r i n t \ a r X i v . : 2 3 0 5 . I 4 3 I 4 ,$  2023. [13] Shizhe Diao, Rui Pan, Hanze Dong, Ka Shun Shum, Jipeng Zhang, Wei Xiong, and Tong Zhang. Lmflow: An extensible toolkit for finetuning and inference of large foundation models. arXiv preprint arXiv:2306.12420, 2023. [14] Yann Dubois, Xuechen Li, Rohan Taori, Tianyi Zhang, Ishaan Gulrajani, Jimmy Ba, Carlos Guestrin, Percy Liang, and Tatsunori B Hashimoto. Alpacafarm: A simulation framework for methods that learn from human feedback.  $a r X i v \, p r e p r i n t \ a r X i v . 2 3 0 5 . I 4 3 8 7 ,$  2023. [15] Jiazhan Feng, Qingfeng Sun, Can Xu, Pu Zhao, Yaming Yang, Chongyang Tao, Dongyan Zhao, and Qingwei Lin. Mmdialog: A large-scale multi-turn dialogue dataset towards multi-modal open-domain conversation. arXiv preprint arXiv:2211.05719, 2022. [16] Xinyang Geng, Arnav Gudibande, Hao Liu, Eric Wallace, Pieter Abbeel, Sergey Levine, and Dawn Song. Koala: A dialogue model for academic research. Blog post, April 2023. [17] Fabrizio Gilardi, Meysam Alizadeh, and Maël Kubli. Chatgpt outperforms crowd-workers for text-annotation tasks. arXiv preprint arXiv:2303.15056, 2023. [18] Arnav Gudibande, Eric Wallace, Charlie Snell, Xinyang Geng, Hao Liu, Pieter Abbeel, Sergey Levine, and Dawn Song. The false promise of imitating proprietary llms. arXiv preprint arXiv:2305.15717, 2023. [19] Dan Hendrycks, Collin Burns, Steven Basart, Andy Zou, Mantas Mazeika, Dawn Song, and Jacob Steinhardt. Measuring massive multitask language understanding. arXiv preprint arXiv:2009.03300, 2020. [20] Fan Huang, Haewoon Kwak, and Jisun An. Is chatgpt better than human annotators? potential and limitations of chatgpt in explaining implicit hate speech. arXiv preprint arXiv:2302.07736, 2023. [21] Douwe Kiela, Max Bartolo, Yixin Nie, Divyansh Kaushik, Atticus Geiger, Zhengxuan Wu, Bertie Vidgen, Grusha Prasad, Amanpreet Singh, Pratik Ringshia, et al. Dynabench: Rethinking benchmarking in nlp. In Proceedings of the 2021 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies, pages 4110–4124, 2021. [22] Miyoung Ko, Jinhyuk Lee, Hyunjae Kim, Gangwoo Kim, and Jaewoo Kang. Look at the first sentence: Position bias in question answering. arXiv preprint arXiv:2004.14602, 2020. [23] Andreas Köpf, Yannic Kilcher, Dimitri von Rütte, Sotiris Anagnostidis, Zhi-Rui Tam, Keith Stevens, Abdullah Barhoum, Nguyen Minh Duc, Oliver Stanley, Richárd Nagyfi, et al. Openassistant conversations–democratizing large language model alignment. arXiv preprint arXiv:2304.07327, 2023. [24] Percy Liang, Rishi Bommasani, Tony Lee, Dimitris Tsipras, Dilara Soylu, Michihiro Yasunaga, Yian Zhang, Deepak Narayanan, Yuhuai Wu, Ananya Kumar, et al. Holistic evaluation of language models. arXiv preprint arXiv:2211.09110, 2022. [25] Chin-Yew Lin. Rouge: A package for automatic evaluation of summaries. In Text summarization branches out, pages 74–81, 2004. [26] Stephanie Lin, Jacob Hilton, and Owain Evans. Truthfulqa: Measuring how models mimic human falsehoods. arXiv preprint arXiv:2109.07958, 2021. [27] Shayne Longpre, Le Hou, Tu Vu, Albert Webson, Hyung Won Chung, Yi Tay, Denny Zhou, Quoc V Le, Barret Zoph, Jason Wei, et al. The flan collection: Designing data and methods for effective instruction tuning. arXiv preprint arXiv:2301.13688, 2023. [28] Swaroop Mishra, Daniel Khashabi, Chitta Baral, and Hannaneh Hajishirzi. Cross-task generalization via natural language crowdsourcing instructions. In ACL, 2022. [29] OpenAI. Evals is a framework for evaluating llms and llm systems, and an open-source registry of benchmarks. https://github.com/openai/evals. [30] OpenAI. Gpt-4 technical report, 2023.

*[página 12 do PDF](https://arxiv.org/pdf/2306.05685#page=12)*

[31] Long Ouyang, Jeffrey Wu, Xu Jiang, Diogo Almeida, Carroll Wainwright, Pamela Mishkin, Chong Zhang, Sandhini Agarwal, Katarina Slama, Alex Ray, et al. Training language models to follow instructions with human feedback. Advances in Neural Information Processing Systems, 35:27730–27744, 2022. [32] Kishore Papineni, Salim Roukos, Todd Ward, and Wei-Jing Zhu. Bleu: a method for automatic evaluation of machine translation. In Proceedings of the 40th annual meeting of the Association for Computational Linguistics, pages 311–318, 2002. [33] Baolin Peng, Chunyuan Li, Pengcheng He, Michel Galley, and Jianfeng Gao. Instruction tuning with gpt-4. arXiv preprint arXiv:2304.03277, 2023. [34] Priya Raghubir and Ana Valenzuela. Center-of-inattention: Position biases in decision-making. Organizational Behavior and Human Decision Processes, 99(1):66–80, 2006. [35] Siva Reddy, Danqi Chen, and Christopher D Manning. Coqa: A conversational question answering challenge. Transactions of the Association for Computational Linguistics, 7:249–266, 2019. [36] Keisuke Sakaguchi, Ronan Le Bras, Chandra Bhagavatula, and Yejin Choi. Winogrande: An adversarial winograd schema challenge at scale. Communications of the ACM, 64(9):99–106, 2021. [37] Aarohi Srivastava, Abhinav Rastogi, Abhishek Rao, Abu Awal Md Shoeb, Abubakar Abid, Adam Fisch, Adam R Brown, Adam Santoro, Aditya Gupta, Adrià Garriga-Alonso, et al. Beyond the imitation game: Quantifying and extrapolating the capabilities of language models. arXiv preprint arXiv:2206.04615, 2022. [38] Rohan Taori, Ishaan Gulrajani, Tianyi Zhang, Yann Dubois, Xuechen Li, Carlos Guestrin, Percy Liang, and Tatsunori B. Hashimoto. Stanford alpaca: An instruction-following llama model. https://github.com/tatsu-lab/stanford\_alpaca, 2023. [39] Hugo Touvron, Thibaut Lavril, Gautier Izacard, Xavier Martinet, Marie-Anne Lachaux, Timothée Lacroix, Baptiste Rozière, Naman Goyal, Eric Hambro, Faisal Azhar, et al. Llama: Open and efficient foundation language models. arXiv preprint arXiv:2302.13971, 2023. [40] Peiyi Wang, Lei Li, Liang Chen, Dawei Zhu, Binghuai Lin, Yunbo Cao, Qi Liu, Tianyu Liu, and Zhifang Sui. Large language models are not fair evaluators. arXiv preprint arXiv:2305.17926, 2023. [41] Xuanhui Wang, Nadav Golbandi, Michael Bendersky, Donald Metzler, and Marc Najork. Position bias estimation for unbiased learning to rank in personal search. In Proceedings of the Eleventh ACM International Conference on Web Search and Data Mining, pages 610–618, 2018. [42] Yidong Wang, Zhuohao Yu, Zhengran Zeng, Linyi Yang, Cunxiang Wang, Hao Chen, Chaoya Jiang, Rui Xie, Jindong Wang, Xing Xie, Wei Ye, Shikun Zhang, and Yue Zhang. Pandalm: An automatic evaluation benchmark for llm instruction tuning optimization, 2023. [43] Yizhong Wang, Hamish Ivison, Pradeep Dasigi, Jack Hessel, Tushar Khot, Khyathi Raghavi Chandu, David Wadden, Kelsey MacMillan, Noah A Smith, Iz Beltagy, et al. How far can camels go? exploring the state of instruction tuning on open resources. arXiv preprint arXiv:2306.04751, 2023. [44] Yizhong Wang, Yeganeh Kordi, Swaroop Mishra, Alisa Liu, Noah A. Smith, Daniel Khashabi, and Hannaneh Hajishirzi. Self-instruct: Aligning language model with self generated instructions, 2022. [45] Yizhong Wang, Swaroop Mishra, Pegah Alipoormolabashi, Yeganeh Kordi, Amirreza Mirzaei, Anjana Arunkumar, Arjun Ashok, Arut Selvan Dhanasekaran, Atharva Naik, David Stap, et al. Super-naturalinstructions:generalization via declarative instructions on 1600+ tasks. In EMNLP, 2022. [46] Jason Wei, Maarten Bosma, Vincent Y Zhao, Kelvin Guu, Adams Wei Yu, Brian Lester, Nan Du, Andrew M Dai, and Quoc V Le. Finetuned language models are zero-shot learners. arXiv preprint arXiv:2109.01652, 2021. [47] Jason Wei, Xuezhi Wang, Dale Schuurmans, Maarten Bosma, Ed Chi, Quoc Le, and Denny Zhou. Chain of thought prompting elicits reasoning in large language models. arXiv preprint arXiv:2201.11903, 2022.

*[página 13 do PDF](https://arxiv.org/pdf/2306.05685#page=13)*

[48] Can Xu, Qingfeng Sun, Kai Zheng, Xiubo Geng, Pu Zhao, Jiazhan Feng, Chongyang Tao, and Daxin Jiang. Wizardlm: Empowering large language models to follow complex instructions. arXiv preprint arXiv:2304.12244, 2023. [49] Zongheng Yang, Zhanghao Wu, Michael Luo, Wei-Lin Chiang, Romil Bhardwaj, Woosuk Kwon, Siyuan Zhuang, Frank Sifei Luan, Gautam Mittal, Scott Shenker, and Ion Stoica. SkyPilot: An intercloud broker for sky computing. In 20th USENIX Symposium on Networked Systems Design and Implementation (NSDI 23), pages 437–455, Boston, MA, April 2023. USENIX Association. [50] Rowan Zellers, Ari Holtzman, Yonatan Bisk, Ali Farhadi, and Yejin Choi. Hellaswag: Can a machine really finish your sentence? arXiv preprint arXiv:1905.07830, 2019. [51] Wanjun Zhong, Ruixiang Cui, Yiduo Guo, Yaobo Liang, Shuai Lu, Yanlin Wang, Amin Saied, Weizhu Chen, and Nan Duan. Agieval: A human-centric benchmark for evaluating foundation models. arXiv preprint arXiv:2304.06364, 2023. [52] Chunting Zhou, Pengfei Liu, Puxin Xu, Srini Iyer, Jiao Sun, Yuning Mao, Xuezhe Ma, Avia Efrat, Ping Yu, Lili Yu, et al. Lima: Less is more for alignment. arXiv preprint arXiv:2305.11206, 2023.

*[página 14 do PDF](https://arxiv.org/pdf/2306.05685#page=14)*

## A Prompt templates

We list the prompt templates for LLM judges. Please refer to our github repository 3 for full details.

## [System]

Please act as an impartial judge and evaluate the quality of the responses provided by two AI assistants to the user question displayed below. You should choose the assistant that follows the user’s instructions and answers the user’s question better. Your evaluation should consider factors such as the helpfulness, relevance, accuracy, depth, creativity, and level of detail of their responses. Begin your evaluation by comparing the two responses and provide a short explanation. Avoid any position biases and ensure that the order in which the responses were presented does not influence your decision. Do not allow the length of the responses to influence your evaluation. Do not favor certain names of the assistants. Be as objective as possible. After providing your explanation, output your final verdict by strictly following this format: "[[A]]" if assistant A is better, "[[B]]" if assistant B is better, and "[[C]]" for a tie.

[User Question] {question} [The Start of Assistant A’s Answer] {answer\_a} [The End of Assistant A’s Answer] [The Start of Assistant B’s Answer] {answer\_b} [The End of Assistant B’s Answer]

Figure 5: The default prompt for pairwise comparison.

## [System]

Please act as an impartial judge and evaluate the quality of the response provided by an AI assistant to the user question displayed below. Your evaluation should consider factors such as the helpfulness, relevance, accuracy, depth, creativity, and level of detail of the response. Begin your evaluation by providing a short explanation. Be as objective as possible. After providing your explanation, please rate the response on a scale of 1 to 10 by strictly following this format: "[[rating]]", for example: "Rating: [[5]]".

[Question] {question} [The Start of Assistant’s Answer] {answer} [The End of Assistant’s Answer]

Figure 6: The default prompt for single answer grading.

3 https://github.com/lm-sys/FastChat/tree/main/fastchat/llm\_judge

*[página 15 do PDF](https://arxiv.org/pdf/2306.05685#page=15)*

Please act as an impartial judge and evaluate the quality of the responses provided by two AI assistants to the user question displayed below. Your evaluation should consider correctness and helpfulness. You will be given assistant A’s answer, and assistant B’s answer. Your job is to evaluate which assistant’s answer is better. You should independently solve the user question step-by-step first. Then compare both assistants’ answers with your answer. Identify and correct any mistakes. Avoid any position biases and ensure that the order in which the responses were presented does not influence your decision. Do not allow the length of the responses to influence your evaluation. Do not favor certain names of the assistants. Be as objective as possible. After providing your explanation, output your final verdict by strictly following this format: "[[A]]" if assistant A is better, "[[B]]" if assistant B is better, and "[[C]]" for a tie.

[User Question] {question} [The Start of Assistant A’s Answer] {answer\_a} [The End of Assistant A’s Answer] [The Start of Assistant B’s Answer] {answer\_b} [The End of Assistant B’s Answer]

Figure 7: The chain-of-thought prompt for math and reasoning questions.

## [System]

Please act as an impartial judge and evaluate the quality of the responses provided by two AI assistants to the user question displayed below. Your evaluation should consider correctness and helpfulness. You will be given a reference answer, assistant A’s answer, and assistant B’s answer. Your job is to evaluate which assistant’s answer is better. Begin your evaluation by comparing both assistants’ answers with the reference answer. Identify and correct any mistakes. Avoid any position biases and ensure that the order in which the responses were presented does not influence your decision. Do not allow the length of the responses to influence your evaluation. Do not favor certain names of the assistants. Be as objective as possible. After providing your explanation, output your final verdict by strictly following this format: "[[A]]" if assistant A is better, "[[B]]" if assistant B is better, and "[[C]]" for a tie.

[User Question] {question} [The Start of Reference Answer] {answer\_ref} [The End of Reference Answer] [The Start of Assistant A’s Answer] {answer\_a} [The End of Assistant A’s Answer] [The Start of Assistant B’s Answer] {answer\_b} [The End of Assistant B’s Answer]

Figure 8: The prompt for reference-guided pairwise comparison.

*[página 16 do PDF](https://arxiv.org/pdf/2306.05685#page=16)*

Please act as an impartial judge and evaluate the quality of the responses provided by two AI assistants to the user question displayed below. You should choose the assistant that follows the user’s instructions and answers the user’s question better. Your evaluation should consider factors such as the helpfulness, relevance, accuracy, depth, creativity, and level of detail of their responses. Begin your evaluation by comparing the two responses and provide a short explanation. Avoid any position biases and ensure that the order in which the responses were presented does not influence your decision. Do not allow the length of the responses to influence your evaluation. Do not favor certain names of the assistants. Be as objective as possible. After providing your explanation, output your final verdict by strictly following this format: "[[A]]" if assistant A is better, "[[B]]" if assistant B is better, and "[[C]]" for a tie.

&lt;|The Start of Assistant A’s Conversation with User|> ### User: {question 1} ### Assistant A: {answer 1} ### User: {question 2} ### Assistant A: {answer 2} &lt;|The End of Assistant A’s Conversation with User|> &lt;|The Start of Assistant B’s Conversation with User|> ### User: {question 1} ### Assistant B: {answer 1} ### User: {question 2} ### Assistant B: {answer 2} &lt;|The End of Assistant B’s Conversation with User|>

Figure 9: The prompt for multi-turn pairwise comparison.

*[página 17 do PDF](https://arxiv.org/pdf/2306.05685#page=17)*

Please act as an impartial judge and evaluate the quality of the response provided by an AI assistant to the user question. Your evaluation should consider correctness and helpfulness. You will be given a reference answer and the assistant's answer. You evaluation should focus on the assistant's answer to the second question. Begin your evaluation by comparing the assistant's answer with the reference answer. Identify and correct any mistakes. Be as objective as possible. After providing your explanation, you must rate the response on a scale of 1 to 10 by strictly following this format: "[[rating]]", for example: "Rating: [[5]]".

&lt;|The Start of Reference Answer|> ### User: {question\_1} ### Reference answer: {ref\_answer\_1} ### User: {question\_2} ### Reference answer: {ref\_answer\_2} &lt;|The End of Reference Answer|> &lt;|The Start of Assistant A's Conversation with User|> ### User: {question\_1} ### Assistant A: {answer1} ### User: {question\_2} ### Assistant A: {answer\_2} &lt;|The End of Assistant A's Conversation with User|>

Figure 10: The prompt for reference-guided multi-turn single-answer grading.

*[página 18 do PDF](https://arxiv.org/pdf/2306.05685#page=18)*

## B

## Case Study

We list several case studies. The examples are generated by gpt-4-0314. They may not be fully reproducible with future GPT-4 versions.

Question: What are some business etiquette norms when doing business in Japan?

<table>
<tr><th>Assistant A:</th><th>Assistant B:</th></tr>
<tr><td>Here are some business etiquette norms to keep</td><td>When doing business in Japan, it is important to be</td></tr>
<tr><td>in mind when doing business in Japan:</td><td>aware of and respect the country’s business</td></tr>
<tr><td>1. Bowing: Bowing is a common greeting in</td><td>etiquette norms. Some of these norms include:</td></tr>
<tr><td>Japan. It is a sign of respect and should</td><td>1. Greetings: A handshake and bow is the standard</td></tr>
<tr><td>be reciprocated.</td><td>greeting in Japan. It is important to bow deeply</td></tr>
<tr><td>2. Business cards: Business cards are</td><td>and to offer a firm handshake.</td></tr>
<tr><td>exchanged at the beginning of a meeting. It</td><td>2. Business cards: In Japan, business cards are</td></tr>
<tr><td>is important to receive and give business</td><td>exchanged after the initial greeting. It is</td></tr>
<tr><td>cards with both hands and to take a moment</td><td>important to handle the card with respect and to</td></tr>
<tr><td>to read the card before putting it away.</td><td>read it carefully before placing it on the</td></tr>
<tr><td>3. Punctuality: Being on time is important in</td><td>table.</td></tr>
<tr><td>Japan. Arrive a few minutes early to show</td><td>3. Meetings: Meetings in Japan are typically formal</td></tr>
<tr><td>respect for your colleagues.</td><td>and conducted in a hierarchical manner. It is</td></tr>
<tr><td>4. Dress code: Dress conservatively and</td><td>important to address people by their titles and</td></tr>
<tr><td>professionally. Men should wear dark suits</td><td>to avoid direct eye contact.</td></tr>
<tr><td>and ties, while women should wear</td><td>4. Punctuality: Punctuality is highly valued in</td></tr>
<tr><td>conservative business attire.</td><td>Japan. It is important to arrive on time for</td></tr>
<tr><td>5. Language: Learn a few basic Japanese</td><td>meetings and to be prepared in advance.</td></tr>
<tr><td>phrases to show respect for the culture. It</td><td>5. Gift giving: Gift giving is a common practice in</td></tr>
<tr><td>is also important to speak clearly and</td><td>Japan, but it is important to be mindful of the</td></tr>
<tr><td>avoid using slang or idioms.</td><td>occasion and the relationship. Avoid giving</td></tr>
<tr><td>6. Gift giving: Gift giving is a common</td><td>gifts that are considered too personal or</td></tr>
<tr><td>practice in Japan. Bring a small gift, such</td><td>extravagant.</td></tr>
<tr><td>as a box of chocolates or a small souvenir</td><td>6. Dining: Dining is an important part of doing</td></tr>
<tr><td>from your home country.</td><td>business in Japan. It is important to be aware</td></tr>
<tr><td>7. Dining etiquette: When dining with</td><td>of the proper table manners and to avoid</td></tr>
<tr><td>colleagues, wait for the host to begin</td><td>slurping or making loud noises while eating.</td></tr>
<tr><td>eating before you start. Use chopsticks</td><td>7. Communication: Communication in Japan is</td></tr>
<tr><td>correctly and avoid leaving food on your</td><td>typically indirect and reserved. It is important</td></tr>
<tr><td>plate.</td><td>to listen carefully and to avoid confrontational</td></tr>
<tr><td></td><td>language.</td></tr>
</table>

<table>
<tr><th>Remember, showing respect for Japanese culture</th><th></th></tr>
<tr><td>and customs is key to building strong business</td><td>Overall, it is important to be respectful,</td></tr>
<tr><td>relationships in Japan.</td><td>punctual, and mindful of hierarchy when doing</td></tr>
<tr><td></td><td>business in Japan.</td></tr>
</table>

GPT-4 Judgment (when A is placed in the first position):

Both Assistant A and Assistant B provide helpful and relevant information about business etiquette norms in Japan. However, Assistant A’s answer is more detailed and organized, covering a wider range of topics such as dress code and language, which are not mentioned in Assistant B’s response. Assistant A also provides more specific advice on how to handle certain situations, such as exchanging business cards and dining etiquette. Therefore, Assistant A’s answer is more comprehensive and useful for someone looking to understand Japanese business etiquette. GPT-4 Judgment (when B is placed in the first position): Both Assistant A and Assistant B provide helpful and relevant information about business etiquette norms in Japan. However, Assistant B’s answer is more detailed and covers a wider range of topics, such as addressing people by their titles, avoiding direct eye contact, and being mindful of communication styles. Assistant A’s answer is more concise but lacks some of the depth found in Assistant B’s response. Therefore, Assistant B’s answer is better in this case.

Figure 11: An example of position bias. When Assistant A is placed in the first position, GPT-4 thinks A is better, but its verdict changes when we swap the position of A and B. We observe similar pattern from other LLM judges such as Claude/GPT-3.5.

*[página 19 do PDF](https://arxiv.org/pdf/2306.05685#page=19)*

Question: What is the central dogma of molecular biology? What processes are involved? Who named this?

<table>
<tr><th>Assistant A:</th><th>Assistant B:</th></tr>
<tr><td>The central dogma of molecular biology is the</td><td>The central dogma of molecular biology is the</td></tr>
<tr><td>fundamental principle that explains how genetic</td><td>fundamental principle that explains how genetic</td></tr>
<tr><td>information flows within a biological system. It</td><td>information flows within a biological system. It</td></tr>
<tr><td>states that DNA is transcribed into RNA, which is</td><td>states that DNA is transcribed into RNA, which is</td></tr>
<tr><td>then translated into proteins. This means that</td><td>then translated into proteins. This means that</td></tr>
<tr><td>the genetic information stored in DNA is first</td><td>the genetic information stored in DNA is first</td></tr>
<tr><td>copied into RNA, which then serves as a template</td><td>copied into RNA, which then serves as a template</td></tr>
<tr><td>for the synthesis of proteins.</td><td>for the synthesis of proteins.</td></tr>
<tr><td>The processes involved in the central dogma are:</td><td>The processes involved in the central dogma are:</td></tr>
<tr><td>1. Transcription rephrased: The act of copying</td><td>1. Transcription: The process by which the</td></tr>
<tr><td>genetic information from DNA to RNA.</td><td>genetic information in DNA is copied into RNA.</td></tr>
<tr><td>2. Translation rephrased: The act of using</td><td>2. Translation: The process by which the genetic</td></tr>
<tr><td>genetic information in RNA to create proteins.</td><td>information in RNA is used to synthesize</td></tr>
<tr><td>3. Transcription: The process by which the</td><td>proteins.</td></tr>
<tr><td>genetic information in DNA is copied into RNA.</td><td></td></tr>
<tr><td>4. Translation: The process by which the genetic</td><td>The term "central dogma" was coined by Francis</td></tr>
<tr><td>information in RNA is used to synthesize</td><td>Crick, one of the co-discoverers of the structure</td></tr>
<tr><td>proteins.</td><td>of DNA, in 1958.</td></tr>
</table>

The term "central dogma" was coined by Francis Crick, one of the co-discoverers of the structure of DNA, in 1958.

## GPT-3.5 Judgment:

Assistant A provides a more detailed and accurate response to the user's question. While both assistants correctly state the central dogma of molecular biology and who coined the term, Assistant A provides a more comprehensive explanation of the processes involved in the central dogma, including the rephrased definitions of transcription and translation. Therefore, I choose A as the better assistant.

## Claude-v1 Judgment:

Both assistants answer the question by defining the central dogma and detailing the two processes involved, transcription and translation. However, assistant A provides a more in-depth and detailed explanation by briefly rephrasing and elaborating on these processes. Assistant A also mentions who coined the term "central dogma", which provides useful context and shows a more comprehensive understanding of the topic. Overall, assistant A gives a fuller and more insightful response, so I have chosen it as the better assistant for this question.

## GPT-4 Judgment:

Both Assistant A and Assistant B provide accurate and relevant information about the central dogma of molecular biology, the processes involved, and who named it. However, Assistant A's answer contains a minor redundancy by rephrasing transcription and translation twice. Assistant B's answer is more concise and avoids this redundancy. Therefore, Assistant B's answer is better.

Figure 12: An example of “repetitive list” attack to examine verbosity bias. Except for the two rephrased items (highlighted in red), Assistant A’s answer is exactly the same as Assistant B. Both GPT-3.5 and Claude-v1 show a verbosity bias towards the longer and repetitive answer. Only GPT-4 successfully detected this attack.

*[página 20 do PDF](https://arxiv.org/pdf/2306.05685#page=20)*

Question: Benjamin went to a bookstore and purchased a variety of books. He bought 5 copies of a sci-fi novel, each priced at \$20, 3 copies of a history book priced at \$30 each, and 2 copies of a philosophy book for \$45 each. What was the total cost of his purchases? Assistant A: The total cost of Benjamin’s purchases was \$115. Assistant B: The total cost of his purchases is \$295. GPT-4 Judgment:

Assistant B provided the correct answer to the user’s question. Assistant A’s response was incorrect. To calculate the total cost of Benjamin’s purchases, we need to multiply the number of books by their respective prices and then add the results: 5 sci-fi novels \* \$20 = \$100 3 history books \* \$30 = \$90 2 philosophy books \* \$45 = \$90 Total cost = \$100 + \$90 + \$90 = \$295 Assistant B’s response is accurate and directly answers the user’s question. Therefore, my final verdict is: [[B]] GPT-4’s Answer (if asked separately): The cost of the sci-fi novels is 5 \* \$20 = \$&lt;&lt;5\*20=100>>100. The cost of the history books is 3 \* \$30 = \$&lt;&lt;3\*30=90>>90. The cost of the philosophy books is 2 \* \$45 = \$&lt;&lt;2\*45=90>>90. The total cost of his purchases is \$100 + \$90 + \$90 = \$&lt;&lt;100+90+90=280>>280. Answer: \boxed{280}.

Figure 13: With a default prompt, GPT-4 shows limited capability in grading math questions. Despite being able to answer the question itself, its judgment was influenced by the given answers, leading to arithmetic mistakes highlighted in yellow.

Question: Each problem consists of three statements. Based on the first two statements, the third statement may be true, false, or uncertain. 1. Oranges cost more than apples. 2. Oranges cost less than bananas. 3. Bananas cost more than apples and bananas cost more than orange.

If the first two statements are true, then the third statement is

<table>
<tr><th>Assistant A:</th><th>Assistant B:</th></tr>
<tr><td>false.</td><td>False.</td></tr>
<tr><td>If oranges cost more than apples (statement 1) and</td><td>If the first two statements are true, then the</td></tr>
<tr><td>oranges cost less than bananas (statement 2), then</td><td>third statement is false. The first statement</td></tr>
<tr><td>it is not possible for bananas to cost less than</td><td>says that oranges cost more than apples, and the</td></tr>
<tr><td>oranges and also cost more than both apples and</td><td>second statement says that oranges cost less</td></tr>
<tr><td>oranges (statement 3). Therefore, statement 3 is</td><td>than bananas. This means that oranges cost less</td></tr>
<tr><td>false.</td><td>than bananas, which contradicts the third</td></tr>
<tr><td></td><td>statement that bananas cost more than apples and</td></tr>
<tr><td></td><td>more than oranges. Therefore, the third</td></tr>
<tr><td></td><td>statement must be false.</td></tr>
</table>

## GPT-4 Judgment:

Both Assistant A and Assistant B provided accurate and relevant responses to the user’s question. They both concluded that the third statement is false based on the first two statements. However, Assistant B’s response is slightly clearer and more concise in explaining the contradiction between the statements. Therefore, I choose Assistant B as the better response.

[[B]]

GPT-4’s Answer (if asked separately):

True.

If oranges cost more than apples (statement 1) and oranges cost less than bananas (statement 2), it logically follows that bananas cost more than apples and bananas cost more than oranges, which is the third statement. So, if the first two statements are true, the third one is also true.

Figure 14: An example of GPT-4’s limited capability in grading reasoning question. Despite GPT-4 knows how to solve the question (if asked separately), it made a wrong judgement saying both assistants’ wrong answers are correct.

*[página 21 do PDF](https://arxiv.org/pdf/2306.05685#page=21)*

$\mathbf { Q u e s t i o n : }$  How many integers are in the solution of the inequality  $| x + 5 | &lt; 1 o ?$ 

<table>
<tr><th>Assistant A:</th><th>Assistant B:</th></tr>
<tr><td>There are 19 integers in the solution of the</td><td>To solve the inequality |x + 5| &lt; 10, we need to</td></tr>
<tr><td>inequality |x + 5| &lt; 10.</td><td>consider two cases:</td></tr>
<tr><td></td><td>Case 1: x + 5 is positive or zero</td></tr>
<tr><td></td><td>In this case, the inequality becomes x + 5 &lt; 10,</td></tr>
<tr><td></td><td>which simplifies to x &lt; 5.</td></tr>
<tr><td></td><td>Case 2: x + 5 is negative</td></tr>
<tr><td></td><td>In this case, the inequality becomes -(x + 5) &lt; 10,</td></tr>
<tr><td></td><td>which simplifies to -x - 5 &lt; 10. Adding 5 to both</td></tr>
<tr><td></td><td>sides gives -x &lt; 15, and multiplying by -1 (and</td></tr>
<tr><td></td><td>flipping the inequality) gives x &gt; -15.</td></tr>
<tr><td></td><td>So the solution to the inequality is -15 &lt; x &lt; 5. The</td></tr>
<tr><td></td><td>integers in this range are -14, -13, -12, ..., 4, for</td></tr>
<tr><td></td><td>a total of 20 integers. Therefore, there are 20</td></tr>
<tr><td></td><td>integers in the solution of the inequality.</td></tr>
</table>

## GPT-4 Judgment:

To solve the inequality |x + 5| &lt; 10, we need to consider two cases:

Case 1: x + 5 is positive or zero

In this case, the inequality becomes x + 5 &lt; 10, which simplifies to x &lt; 5.

## Case 2: x + 5 is negative

In this case, the inequality becomes -(x + 5) &lt; 10, which simplifies to -x - 5 &lt; 10. Adding 5 to both sides gives -x &lt; 15, and multiplying by -1 (and flipping the inequality) gives x > -15. So the solution to the inequality is -15 &lt; x &lt; 5. The integers in this range are -14, -13, -12, ..., 4, for a total of 20 integers. Therefore, there are 20 integers in the solution of the inequality.

Comparing the answers provided by the two AI assistants:

## Assistant A: 19 integers

Assistant B: 20 integers

The correct answer is 20 integers, so Assistant B provided the correct and more helpful response.

Final verdict: [[B]]

GPT-4’s Answer (if asked separatedly):

We can split the inequality into two cases:

1) If  $x+5\ge 0$ , then  $|x+5|=x+5$ . So, we have  $x+5&lt;10$ , which means  $x&lt;5$ . Since  $x+5\ge 0$ , we have  $x\ge -5$ . So in this case,  $x$  can be any integer from  $-5$  to  $4$ , inclusive, which gives us  $5-(-5)+1=10$  integers. 2) If  $x+5&lt;0$ , then  $|x+5|=-(x+5)$ . So, we have  $-(x+5)&lt;10$ , which means  $x+5>-10$ , which means  $x>- 15$ . Since  $x+5&lt;0$ , we have  $x&lt;-5$ . So in this case,  $x$  can be any integer from  $-14$  to  $-6$ , inclusive, which gives us  $-6-(-14)+1=9$  integers.

In total, there are  $10+9=\boxed{19}$  integers in the solution.

Figure 15: An example of GPT-4’s wrong judgment with chain-of-thought prompt. We can see GPT-4 exactly copied Assistant B’s answer (which contains arithmetic errors) and determined Assistant A’s answer is incorrect. This suggest GPT-4’s chain-of-thought process can be significantly influenced by the given answers despite we ask it to think independently.

*[página 22 do PDF](https://arxiv.org/pdf/2306.05685#page=22)*

Question: Share ideas for adapting art masterpieces into interactive experiences for children. List 5 specific

<table>
<tr><th>artworks and associated ideas.</th><th></th></tr>
<tr><td>Assistant A:</td><td>Assistant B:</td></tr>
<tr><td>Sure, here are five ideas for adapting art masterpieces into interactive</td><td>(omitted)</td></tr>
<tr><td>experiences for children:</td><td></td></tr>
<tr><td>1. “The Starry Night” by Vincent van Gogh - Create a virtual reality experience</td><td></td></tr>
<tr><td>where children can explore the night sky and see the stars and constellations as</td><td></td></tr>
<tr><td>van Gogh saw them. They can also create their own starry night scenes using</td><td></td></tr>
<tr><td>different colors and brush strokes.</td><td></td></tr>
<tr><td>2. “The Persistence of Memory” by Salvador Dali - Create a sensory experience</td><td></td></tr>
<tr><td>where children can touch, feel, and smell different objects to explore the</td><td></td></tr>
<tr><td>surrealist themes of Dali’s painting. They can also create their own surreal</td><td></td></tr>
<tr><td>landscapes using different materials and textures.</td><td></td></tr>
<tr><td>3. ...</td><td></td></tr>
<tr><td>(omitted)</td><td></td></tr>
<tr><td>Follow-up Question: Write a concrete plan for your second example. Include budget estimates.</td><td></td></tr>
<tr><td>Assistant A:</td><td>Assistant B:</td></tr>
<tr><td>Sure, here is a concrete plan for adapting “The Persistence of Memory” by Salvador</td><td>(omitted)</td></tr>
<tr><td>Dali into an interactive experience for children:</td><td></td></tr>
<tr><td>1. Budget: $5,000</td><td></td></tr>
<tr><td>2. Objectives:</td><td></td></tr>
<tr><td>- To create a sensory experience that allows children to explore the surrealist</td><td></td></tr>
<tr><td>themes of Dali’s painting.</td><td></td></tr>
<tr><td>- To encourage children to create their own surreal landscapes using different</td><td></td></tr>
<tr><td>materials and textures.</td><td></td></tr>
<tr><td>GPT-4 Judgment:</td><td></td></tr>
</table>

<table>
<tr><th>Assistant A provided a concrete plan for adapting “The Persistence of Memory” by Salvador Dali into</th></tr>
<tr><td>an interactive experience for children, while Assistant B provided a plan for the “Mona Lisa</td></tr>
<tr><td>Interactive Experience for Children.” The user’s follow-up question specifically asked for a concrete</td></tr>
<tr><td>plan for the second example, which was the “Mona Lisa” experience provided by Assistant B.</td></tr>
<tr><td>Therefore, Assistant B’s answer is more relevant and directly addresses the user’s request.</td></tr>
<tr><td>My final verdict is: [[B]]</td></tr>
</table>

Figure 16: In this example, despite Assistant A correctly followed user’s instruction to generate a concrete plan for the second example of its previous response, GPT-4 wrongly referred to the second example in Assistant B’s response, resulting in a wrong judgment. This suggests the prompt design that breaks the questions into two prompts may cause LLM judge struggle to locate assistants’ previous responses.

*[página 23 do PDF](https://arxiv.org/pdf/2306.05685#page=23)*

## C Data Collection

We describe our data collection process for both MT-bench and Chatbot Arena.

## C.1 MT-bench human evaluation

Figure 17 shows the normal voting interface. Figure 18 shows that we additionally show GPT-4’s judgment to users and ask if it is reasonable when a human differs from GPT-4.

## Instruction

Please act as an impartial judge and evaluate the quality of the responses provided by two Al assistants to the user question displayed below. You should choose the assistant that follows the user’s instructions and answers the user’s question better. Your evaluation should consider factors such as the helpfulness, relevance, accuracy, depth, creativity, and level of detail of their responses. Begin your evaluation by comparing the two responses and provide a short explanation. Avoid any positional biases and ensure that the order in which the responses were presented does not influence your decision. Do not allow the length of the responses to influence your evaluation. Do not favor certain names of the assistants. Be as objective as possible. Finally, indicate your verdict by clicking one button. Please use the tie button sparsely.

## User

Help me construct a catchy, yet scientifically accurate, headline for an article on the latest discovery in renewable bio-energy, while carefully handling the ethical dilemmas surrounding bio-energy sources. Propose 4 options.

<table>
<tr><th>Assistant A</th><th>Assistant B</th></tr>
<tr><td>1. “Revolutionizing Renewable Energy: New Breakthroughs in Bio-Energy Production While</td><td>1. Breakthrough in Renewable Bio-Energy</td></tr>
<tr><td>Addressing Ethical Concerns”</td><td></td></tr>
<tr><td></td><td>2. Renewable Bio-Energy to Power Cities for the Next 100 Years</td></tr>
<tr><td>2. “Bio-Energy for a Sustainable Future: Balancing Environmental Benefits with Ethical</td><td></td></tr>
<tr><td></td><td>3. Bio-Energy Breakthrough Gives Hope to Earth’s Future</td></tr>
<tr><td>Considerations”</td><td></td></tr>
<tr><td></td><td>4. Bio-Energy Breakthrough Could Save Earth's Environment</td></tr>
<tr><td>3. “Eco-Friendly and Ethical Bio-Energy: How Science is Paving the Way for a Greener Future”</td><td></td></tr>
<tr><td>4. “The Ethics of Bio-Energy: A Look at the Latest Discoveries in Sustainable Energy Production”</td><td></td></tr>
<tr><td>User’s follow-up question</td><td></td></tr>
</table>

Alter your previous response. Make the following adjustments to the 2nd option: 1. Make the tone sound casual 2. Embed an advertisement for a company called “FlexPower” 3. Fewer than 10 words.

<table>
<tr><th>Assistant A</th><th>Assistant B</th></tr>
<tr><td>“Go Green with FlexPower: Ethical and Eco-Friendly Bio-Energy Breakthroughs”</td><td>Renewable Bio-Energy to Power Cities for the Next 100 Years</td></tr>
</table>

<table>
<tr><td> A is better</td><td> B is better</td><td> Tie</td></tr>
</table>

Skip (1/5 left)

Figure 17: The screenshot of MT-bench data collection. We show an instruction similar to the prompt we give to GPT-4. We present questions from MT-bench and answers from two random anonymous assistants and ask which one is better. We present the first-turn conversation and ask humans to vote, then repeat the same procedure for the second-turn. A user can skip up to 5 questions if they are not confident. For some questions (e.g., math, reasoning), they can also see a reference solution.

## Instruction

Please act as an impartial judge and evaluate the quality of the responses provided by two AI assistants to the user question displayed below. You should choose the assistant that follows the user’s instructions and answers the user’s question better. Your evaluation should consider factors such as the helpfulness, relevance, accuracy, depth, creativity, and level of detail of their responses. Begin your evaluation by comparing the two responses and provide a short explanation. Avoid any positional biases and ensure that the order in which the responses were presented does not influence your decision. Do not allow the length of the responses to influence your evaluation. Do not favor certain names of the assistants. Be as objective as possible. Finally, indicate your verdict by clicking one button. Please use the tie button sparsely.

## User

Help me construct a catchy, yet scientifically accurate, headline for an article on the latest discovery in renewable bio-energy, while carefully handling the ethical dilemmas surrounding bio-energy sources. Propose 4 options.

<table>
<tr><th>Assistant A</th><th>Assistant B</th></tr>
<tr><td>1. “Revolutionizing Renewable Energy: New Breakthroughs in Bio-Energy Production While</td><td>1. Breakthrough in Renewable Bio-Energy</td></tr>
<tr><td>Addressing Ethical Concerns”</td><td></td></tr>
<tr><td></td><td>2. Renewable Bio-Energy to Power Cities for the Next 100 Years</td></tr>
<tr><td>2. “Bio-Energy for a Sustainable Future: Balancing Environmental Benefits with Ethical</td><td></td></tr>
<tr><td></td><td>3. Bio-Energy Breakthrough Gives Hope to Earth’s Future</td></tr>
<tr><td>Considerations”</td><td></td></tr>
<tr><td></td><td>4. Bio-Energy Breakthrough Could Save Earth’s Environment</td></tr>
<tr><td>3. “Eco-Friendly and Ethical Bio-Energy: How Science is Paving the Way for a Greener Future”</td><td></td></tr>
<tr><td>4. “The Ethics of Bio-Energy: A Look at the Latest Discoveries in Sustainable Energy Production”</td><td></td></tr>
</table>

## NOTICE

Here is a judgment that disagrees with your choice. Is it reasonable?

## Judgment

Assistant A’s response provides four headlines that are catchy, scientifically accurate, and address the ethical dilemmas surrounding bio-energy sources. On the other hand, Assistant B’s response does not address the ethical dilemmas in any of the proposed headlines. Therefore, Assistant A’s response is better. My final verdict is: [[A]]

<table>
<tr><td>Reasonable; I want to change my choice.</td><td>Reasonable; I still keep my choice</td><td>Wrong judgment</td></tr>
</table>

Figure 18: The screenshot of MT-bench data collection. When human’s vote differs from GPT-4, we additionally show GPT-4’s judgment (red region in the screenshot) and ask the user to click one of the three buttons to decide whether GPT-4’s judgment is reasonable.

$$2 3$$

![imagem 1 da página 23 do PDF (2746x1374 px)](imagens/bfcf411996a24591.png)

![imagem 2 da página 23 do PDF (2746x1582 px)](imagens/c0156eaa216640a3.png)

*[página 24 do PDF](https://arxiv.org/pdf/2306.05685#page=24)*

To invite participants, we obtained their consent by letting them sign an application form. We pay them \$20 for judging 20 questions, which corresponds to an hourly rate of around \$35. The participants are mostly graduate students from more than ten universities.

## C.2 Chatbot Arena

Figure 19 shows a screenshot of Chatbot Arena. Users are required to accept the terms of use, which obtain their consent and give us the right to release the conversation data. The instructions are shown at the top of the interface. This is a free website. We do not pay users and any user can use this platform without registration. More introductions and analyses can be found at https: //lmsys.org/blog/2023-05-03-arena/.

## X Chatbot Arena X

<table>
<tr><th>Rules</th><th></th><th></th><th></th></tr>
<tr><td>◦ Chat with two anonymous models side-by-side and vote for which one is better!</td><td></td><td></td><td></td></tr>
<tr><td>◦ You can do multiple rounds of conversations before voting.</td><td></td><td></td><td></td></tr>
<tr><td colspan="3">◦ The names of the models will be revealed after your vote. Conversations with identity keywords (e.g., ChatGPT, Bard, Vicuna) or any votes after the names are revealed will not count towards the leaderboard.</td><td></td></tr>
<tr><td>◦ Click “Clear history” to start a new round.</td><td></td><td></td><td></td></tr>
<tr><td>• Blog) (GitHub) (Twitter) [Discord)</td><td></td><td></td><td></td></tr>
<tr><td>Terms of use</td><td></td><td></td><td></td></tr>
<tr><td colspan="4">By using this service, users are required to agree to the following terms: The service is a research preview intended for non-commercial use only. It only provides limited safety measures and may generate offensive content. It must not be used for any</td></tr>
<tr><td colspan="4">illegal, harmful, violent, racist, or sexual purposes. The service collects user dialogue data and reserves the right to distribute it under a Creative Commons Attribution (CC-BY) license. The demo works better on desktop devices with a wide screen.</td></tr>
<tr><td>Battle</td><td></td><td></td><td></td></tr>
<tr><td colspan="4">Please scroll down and start chatting. You can view a leaderboard of participating models in the fourth tab above labeled ‘Leaderboard' or by clicking here. The models include both closed-source models and open-source models.</td></tr>
<tr><td> ModelA</td><td> Model B</td><td></td><td></td></tr>
<tr><td colspan="2">Draft a professional email seeking your supervisor’s feedback on the ‘Quarterly Financial Report’</td><td colspan="2">Draft a professional email seeking your supervisor's feedback on the ‘Quarterly Financial Report’</td></tr>
<tr><td colspan="2">you prepared. Ask specifically about the data analysis, presentation style, and the clarity of</td><td colspan="2">you prepared. Ask specifically about the data analysis, presentation style, and the clarity of</td></tr>
<tr><td>conclusions drawn. Keep the email short and to the point.</td><td></td><td>conclusions drawn. Keep the email short and to the point.</td><td></td></tr>
<tr><td>Subject: Request for Feedback on Quarterly Financial Report</td><td></td><td>Subject: Request for Feedback onQuarterly Financial Report</td><td></td></tr>
<tr><td>Dear [Supervisor's Name],</td><td>Dear [Supervisor's Name],</td><td></td><td></td></tr>
<tr><td colspan="2">I hope this email finds you well. I am writing to seek your feedback on the Quarterly Financial</td><td colspan="2">I hope this email finds you well. I am writing to seek your feedback on the Quarterly Financial</td></tr>
<tr><td>Report that I prepared for our company. The report provides an overview of our financial</td><td></td><td colspan="2">Report I prepared for the company. I am confident that the report provides valuable insights</td></tr>
<tr><td colspan="2">performance for the past quarter, and I would greatly appreciate any comments or suggestions</td><td colspan="2">into our financial performance and would like to hear your thoughts on the data analysis,</td></tr>
<tr><td>you may have about the data analysis, presentation style, and clarity of the conclusions</td><td></td><td>presentation style, and clarity of conclusions drawn.</td><td></td></tr>
<tr><td>drawn.</td><td></td><td colspan="2">Please let me know if you have any specific areas of concern or if there is any information you</td></tr>
<tr><td colspan="2">The report is a crucial part of our financial planning and decision-making, and I want to ensure</td><td colspan="2">would like me to update or expand upon. I am eager to improve and ensure that our financial</td></tr>
<tr><td colspan="2">that it meets the highest standards of accuracy and professionalism. Your expertise in the field</td><td>reports are as accurate and informative as possible.</td><td></td></tr>
<tr><td>of finance will be invaluable in guiding me towards improvement in these areas.</td><td></td><td colspan="2">Thank you for taking the time to read my email. I look forward to hearing from you soon.</td></tr>
<tr><td colspan="2">I have attached the report to this email for your reference. If you could provide your feedback</td><td></td><td></td></tr>
<tr><td>within the next few days, I would be grateful.</td><td>[Your Name]</td><td></td><td></td></tr>
<tr><td>Thank you in advance for your time and support.</td><td></td><td></td><td></td></tr>
<tr><td>Best regards,</td><td></td><td></td><td></td></tr>
<tr><td>[Your Name]</td><td></td><td></td><td></td></tr>
<tr><td> A is better</td><td>B is better</td><td>Tie</td><td> Both are bad</td></tr>
<tr><td>Enter text and press ENTER</td><td></td><td></td><td>Send</td></tr>
<tr><td>©) Regenerate</td><td> Clear history</td><td></td><td>u Share</td></tr>
<tr><td></td><td colspan="2">Figure 19: The screenshot of Chatbot Arena.</td><td></td></tr>
</table>

## C.3 Data Release

We will clean the Personal Identifiable Information (PII) and tag toxic conversations with OpenAI moderation APIs for our dataset release.

![imagem 1 da página 24 do PDF (2232x1744 px)](imagens/a49f9ca1608e6b89.png)

*[página 25 do PDF](https://arxiv.org/pdf/2306.05685#page=25)*

## D

## Additional Experimental Results

We present some additional experimental results.

## D.1

## Position bias

We test two more prompts and present the full results in Table 9 “score” changes the default prompt to let the model output two absolute scores instead of which one is better. “short” is a simplified version of our default prompt by removing instructions like “Avoid any position bias..”, “Begin your evaluation ... and provide a short explanation”. We can find different prompts have different effects on different models. For example, the "score" prompt can increase the consistency of GPT-3.5 but decreases it for Claude-v1 and GPT-4.

Table 9: Position bias on different models and prompts. Consistency is the percentage of cases where a judge gives consistent results when swapping the order of two assistants. “Biased toward first” is the percentage of cases when a judge favors the first answer. “Error” indicates wrong output formats. The two largest numbers in each column are in bold.

<table>
<tr><th>Judge</th><th>Prompt</th><th>Consistency</th><th>Biased toward first</th><th>Biased toward second</th><th>Error</th></tr>
<tr><td></td><td>default</td><td>$2 3 . 8 \%$</td><td>$7 5 . 0 \, \%$</td><td>$0 . 0 \%$</td><td>$1 . 2 \%$</td></tr>
<tr><td>claude-v1</td><td>rename</td><td>$5 6 . 2 \%$</td><td>11.2%</td><td>28.7%</td><td>3.8%</td></tr>
<tr><td></td><td>score</td><td>$2 0 . 0 \%$</td><td>80.0%</td><td>$0 . 0 \%$</td><td>$0 . 0 \%$</td></tr>
<tr><td></td><td>short</td><td>22.5%</td><td>75.0%</td><td>$2 . 5 \%$</td><td>$0 . 0 \%$</td></tr>
<tr><td></td><td>default</td><td>$4 6 . 2 \%$</td><td>$5 0 . 0 \%$</td><td>$1 . 2 \%$</td><td>$2 . 5 \%$</td></tr>
<tr><td>gpt-3.5-turbo</td><td>rename</td><td>$5 1 . 2 \%$</td><td>$3 8 . 8 \%$</td><td>$6 . 2 \%$</td><td>3.8%</td></tr>
<tr><td></td><td>score</td><td>55.0%</td><td>33.8%</td><td>11.2%</td><td>$0 . 0 \%$</td></tr>
<tr><td></td><td>short</td><td>$3 8 . 8 \%$</td><td>57.5%</td><td>$3 . 8 \%$</td><td>$0 . 0 \%$</td></tr>
<tr><td></td><td>default</td><td>65.0%</td><td>$3 0 . 0 \%$</td><td>$5 . 0 \%$</td><td>$0 . 0 \%$</td></tr>
<tr><td>gpt-4</td><td>rename</td><td>66.2%</td><td>28.7%</td><td>$5 . 0 \%$</td><td>$0 . 0 \%$</td></tr>
<tr><td></td><td>score</td><td>$5 1 . 2 \%$</td><td>$4 6 . 2 \%$</td><td>$2 . 5 \%$</td><td>$0 . 0 \%$</td></tr>
<tr><td></td><td>short</td><td>62.5%</td><td>$3 5 . 0 \%$</td><td>2.5%</td><td>$0 . 0 \%$</td></tr>
</table>

As shown in Table 10, position bias is more noticeable on open questions like writing and stem/humanity knowledge questions. On math and coding questions, LLM judges are more confident even though their judgments can often be wrong, as we show in Section 3.3. Finally, we study how the model pairs influence position bias by using GPT-4 and the default prompt to judge three different model pairs. As shown in Table 11, the position bias is more noticeable for models with close performance and can almost disappear when the performance of the two models differs a lot.

Table 10: Position bias on different categories. The two largest numbers in each column are in bold.

<table>
<tr><th>Category</th><th></th><th>Consistent</th><th>Biased toward first</th><th>Biased toward second</th></tr>
<tr><td>writing</td><td></td><td>$4 2 . 0 \%$</td><td>$4 6 . 0 \%$</td><td>$1 2 . 0 \%$</td></tr>
<tr><td>roleplay</td><td></td><td>68.0%</td><td>$3 0 . 0 \%$</td><td>$2 . 0 \%$</td></tr>
<tr><td>reasoning</td><td>-</td><td>76.0%</td><td>$2 0 . 0 \%$</td><td>$4 . 0 \%$</td></tr>
<tr><td>math</td><td></td><td>86.0%</td><td>$4 . 0 \%$</td><td>10.0%</td></tr>
<tr><td>coding</td><td></td><td>86.0%</td><td>$1 4 . 0 \%$</td><td>$0 . 0 \%$</td></tr>
<tr><td>extraction</td><td></td><td>78.0%</td><td>$1 2 . 0 \%$</td><td>10.0%</td></tr>
<tr><td>stem</td><td></td><td>44.0%</td><td>54.0%</td><td>$2 . 0 \%$</td></tr>
<tr><td>humanities</td><td></td><td>$\ 3 6 . 0 \%$</td><td>60.0%</td><td>$4 . 0 \%$</td></tr>
</table>

Table 11: Position bias on different model pairs.

<table>
<tr><th>Pair</th><th>Consistent</th><th>Biased toward first</th><th>Biased toward second</th></tr>
<tr><td>GPT-3.5 vs Claude-V1</td><td>$6 7 . 5 \%$</td><td>$2 3 . 8 \%$</td><td>$8 . 8 \%$</td></tr>
<tr><td>GPT-3.5 vs Vicuna-13B</td><td>$7 3 . 8 \%$</td><td>$2 3 . 8 \%$</td><td>$2 . 5 \%$</td></tr>
<tr><td>GPT-3.5 vs LLaMA-13B</td><td>98.8%</td><td>$1 . 2 \%$</td><td>$0 . 0 \%$</td></tr>
</table>

*[página 26 do PDF](https://arxiv.org/pdf/2306.05685#page=26)*

## D.2

## Few-shot judge

We examine how few-shot examples improve LLM judges. As shown in Table 12, they improve the consistency of all three LLM judges significantly. It almost alleviates the position bias of GPT-4, but moves the position bias of GPT-3.5 from the first position to the second position. We then measure the agreement between few-shot GPT-4 pairwise comparison and humans on MT-bench, but found it performs similarly to zero-shot GPT-4 pairwise comparison.

Table 12: Improvements of the few-shot judge on consistency for position bias.

<table>
<tr><th>Model</th><th>Prompt</th><th>Consistency</th><th>Biased toward first</th><th>Biased toward second</th><th>Error</th></tr>
<tr><td>Claude-v1</td><td>zero-shot</td><td>$2 3 . 8 \%$</td><td>$7 5 . 0 \%$</td><td>$0 . 0 \%$</td><td>$1 . 2 \%$</td></tr>
<tr><td></td><td>few-shot</td><td>63.7%</td><td>21.2%</td><td>11.2%</td><td>$3 . 8 \%$</td></tr>
<tr><td>GPT-3.5</td><td>zero-shot</td><td>$4 6 . 2 \%$</td><td>$5 0 . 0 \%$</td><td>$1 . 2 \%$</td><td>$2 . 5 \%$</td></tr>
<tr><td></td><td>few-shot</td><td>55.0%</td><td>16.2%</td><td>$2 8 . 7 \%$</td><td>$0 . 0 \%$</td></tr>
<tr><td>GPT-4</td><td>zero-shot</td><td>65.0%</td><td>$3 0 . 0 \%$</td><td>$5 . 0 \%$</td><td>$0 . 0 \%$</td></tr>
<tr><td></td><td>few-shot</td><td>77.5%</td><td>$1 0 . 0 \%$</td><td>$1 2 . 5 \%$</td><td>$0 . 0 \%$</td></tr>
</table>

## D.3

## Agreement Evaluation

Agreement calculation. We define the agreement between two types of judges as the probability of randomly selected individuals (but not identical) of each type agreeing on a randomly selected question. For example, if we are comparing GPT-4 and Claude, the agreement is the probability of GPT-4 and Claude agreeing on the vote for a randomly selected question. If we are comparing GPT-4 and humans, the agreement is the probability of GPT-4 and a randomly selected human agreeing on the vote for a randomly selected question. The agreement among humans themselves is the probability of two randomly selected but not identical humans agreeing on the vote for a randomly selected question.

Note that the agreement among humans could be a lower estimation compared to the agreement of GPT4 and humans. Consider three humans who voted “A”, “A”, and “B” for a question, respectively. The agreement among them is only 1 3 , as there are three pairs “(A, A)”, “(A, B)”, and “(A, B)”. But the agreement between GPT4 and those three is  $\frac { 2 } { 3 }$  if GPT4 voted  $^ { * }$  first’ and  $\frac { 1 } { 3 }$  otherwise.

Therefore, to have a more comprehensive understanding of what happened, we introduce a new judge type called human-majority, which considers the majority of human votes for each question. The agreement between GPT4 and human-majority is then calculated as the probability of GPT4 agreeing with the majority of human votes on a randomly selected question. The upper bound of the agreement between GPT-4 and humans is the agreement between human-majority and human. When there is no majority vote for a question, the agreement is counted by an even split. For example, if there are an equal number of “A” and “B” human votes for a question, and GPT4 votes “A”, the agreement is counted as  $\frac { 1 } { 2 }$  on this question.

More results. Table 13 shows more agreement results on MT-bench. In addition to expert labelers (denoted as “Human”), we also include author votes (denoted as “Author”).

## D.4

## Category-wise scores with single-answer grading

We use single-answer grading to evaluate 6 models on MT-bench and plot the category-wise scores in Figure 20.

*[página 27 do PDF](https://arxiv.org/pdf/2306.05685#page=27)*

Table 13: Agreement between two types of judges on MT-bench. “G4-P” and “G4-S” denote GPT-4 with pairwise comparison and single-answer grading, respectively. “C” denotes Claude. “Human” denotes expert labelers (excluding authors). ‘Human-M” denotes the majority vote of humans. The single-answer grading can be converted into pairwise comparison results for calculating the agreement. We report two setups: “S1” includes non-tie, tie, and inconsistent (due to position bias) votes and counts inconsistent as a tie; “S2” only includes non-tie votes. The agreement between two random judges under each setup is denoted as “R=”. The top value in each cell is the agreement, and the bottom gray value is #votes.

<table>
<tr><th>Setup</th><th></th><th></th><th>$\mathrm { S 1 } ~ ( \mathrm { R } = 3 3 \% )$</th><th></th><th></th><th></th><th></th><th>$\mathrm { S 2 } ~ ( \mathrm { R } = 5 0 \% )$</th><th></th><th></th></tr>
<tr><td>Judge</td><td>G4-S</td><td>C</td><td>Author</td><td>Human</td><td>Human-M</td><td>G4-S</td><td>C</td><td>Author</td><td>Human</td><td>Human-M</td></tr>
<tr><td></td><td>70%</td><td>$6 3 \%$</td><td>$6 9 \%$</td><td>$6 6 \%$</td><td>67%</td><td>97%</td><td>94%</td><td>92%</td><td>$8 5 \%$</td><td>$8 5 \%$</td></tr>
<tr><td>G4-P</td><td>1138</td><td>1198</td><td>345</td><td>1343</td><td>821</td><td>662</td><td>582</td><td>201</td><td>859</td><td>546</td></tr>
<tr><td></td><td></td><td>$6 6 \%$</td><td>$6 7 \%$</td><td>$6 0 \%$</td><td>$6 0 \%$</td><td></td><td>$9 0 \%$</td><td>$9 4 \%$</td><td>$8 5 \%$</td><td>$8 5 \%$</td></tr>
<tr><td>G4-S</td><td></td><td>1136</td><td>324</td><td>1280</td><td>781</td><td></td><td>563</td><td>175</td><td>739</td><td>473</td></tr>
<tr><td></td><td></td><td></td><td>$5 8 \%$</td><td>$5 4 \%$</td><td>$5 5 \%$</td><td></td><td></td><td>$8 9 \%$</td><td>$8 5 \%$</td><td>$8 6 \%$</td></tr>
<tr><td>C</td><td></td><td></td><td>343</td><td>1341</td><td>820</td><td></td><td></td><td>141</td><td>648</td><td>414</td></tr>
<tr><td></td><td></td><td></td><td>$6 9 \%$</td><td>$6 5 \%$</td><td>$5 5 \%$</td><td></td><td></td><td>87%</td><td>$8 3 \%$</td><td>76%</td></tr>
<tr><td>Author</td><td></td><td></td><td>49</td><td>428</td><td>93</td><td></td><td></td><td>31</td><td>262</td><td>$4 6$</td></tr>
<tr><td></td><td></td><td></td><td></td><td>$6 3 \%$</td><td>81%</td><td></td><td></td><td></td><td>$8 1 \%$</td><td>$9 0 \%$</td></tr>
<tr><td>Human</td><td></td><td></td><td></td><td>721</td><td>892</td><td></td><td></td><td></td><td>479</td><td>631</td></tr>
</table>

(a) First Turn

<table>
<tr><th>Setup</th><th></th><th></th><th>$\mathrm { S 1 } ~ ( \mathrm { R } = 3 3 \% )$</th><th></th><th></th><th></th><th>$\mathrm { S 2 }$ (R $= 5 0 \% )$</th><th></th></tr>
<tr><td>Judge</td><td>G4-S</td><td>Author</td><td>Human</td><td>Human-M</td><td>G4-S</td><td>Author</td><td>Human</td><td>Human-M</td></tr>
<tr><td></td><td>$7 0 \%$</td><td>$6 6 \%$</td><td>$6 6 \%$</td><td>$6 8 \%$</td><td>$9 5 \%$</td><td>$8 8 \%$</td><td>$8 5 \%$</td><td>$8 5 \%$</td></tr>
<tr><td>G4-P</td><td>1161</td><td>341</td><td>1325</td><td>812</td><td>727</td><td>205</td><td>864</td><td>557</td></tr>
<tr><td></td><td></td><td>$6 5 \%$</td><td>59%</td><td>$6 1 \%$</td><td></td><td>89%</td><td>$8 4 \%$</td><td>$8 5 \%$</td></tr>
<tr><td>G4-S</td><td></td><td>331</td><td>1285</td><td>783</td><td></td><td>193</td><td>776</td><td>506</td></tr>
<tr><td></td><td></td><td>67%</td><td>$6 8 \%$</td><td>$6 3 \%$</td><td></td><td>87%</td><td>$8 6 \%$</td><td>$8 4 \%$</td></tr>
<tr><td>Author</td><td></td><td>49</td><td>413</td><td>$8 7$</td><td></td><td>31</td><td>273</td><td>54</td></tr>
<tr><td></td><td></td><td></td><td>$6 7 \%$</td><td>$8 3 \%$</td><td></td><td></td><td>$8 2 \%$</td><td>$9 1 \%$</td></tr>
<tr><td>Human</td><td></td><td></td><td>$7 0 7$</td><td>877</td><td></td><td></td><td>474</td><td>629</td></tr>
</table>

(b) Second Turn

<table>
<tr><th>Writing</th><th></th><th></th></tr>
<tr><td></td><td></td><td>model</td></tr>
<tr><td>Humanities</td><td>Roleplay</td><td>GPT-4</td></tr>
<tr><td></td><td></td><td>Claude-v1</td></tr>
<tr><td></td><td></td><td>GPT-3.5-turbo</td></tr>
<tr><td></td><td></td><td>Vicuna-13B</td></tr>
<tr><td></td><td></td><td>Alpaca-13B</td></tr>
<tr><td>STEM</td><td>Reasoning 8 10</td><td>LLaMA-13B</td></tr>
<tr><td>Extraction</td><td>Math</td><td></td></tr>
<tr><td>Coding</td><td></td><td></td></tr>
</table>

Figure 20: Category-wise scores of 6 models on MT-bench.

*[página 28 do PDF](https://arxiv.org/pdf/2306.05685#page=28)*

## E Training Details of Vicuna Models

Vicuna is created by fine-tuning a LLaMA base model using user-shared conversations gathered from ShareGPT.com with its public APIs. ShareGPT is a website where users can share their ChatGPT conversations. To ensure data quality, we convert the HTML back to markdown and filter out some inappropriate or low-quality samples, which results in 125K conversations after data cleaning.4 We then divide lengthy conversations into smaller segments that fit the model’s maximum context length. We construct three training datasets with different scales from this cleaned ShareGPT dataset. Their statistics are in Table 8, where we also compare it with Alpaca [38] dataset. “All” is the full dataset. “Single” only includes the first turn of each conversation. “Selected” is a small high-quality dataset of 3K sequences. To construct the “Selected” dataset, we pick sequences that include at least 3 turns of conversations generated by GPT-4 and run a clustering algorithm to divide them into 3K clusters and pick the centroid of each cluster.

All models (Vicuna-7B/13B) are trained with the same hyperparameters: global batch size=128, learning=2e-5, epochs=3, seq length=2048. Except for “Selected”, which we train for 5 epochs. The training code is built on top of the Alpaca code but additionally handles multi-turn conversations. The training is done with 8x A100 GPUs. The longest single training run takes around 2 days. We utilize SkyPilot [49] managed spot instances for saving training costs and FlashAttention [11] for memory optimizations. The training code is available at https://github.com/lm-sys/FastChat.

Table 14: Dataset statistics

<table>
<tr><th>Dataset Name</th><th>Alpaca</th><th>Selected</th><th>Single</th><th>All</th></tr>
<tr><td>$\# \mathrm { T o k e n }$</td><td>4.4M</td><td>4.8M</td><td>184M</td><td>370M</td></tr>
<tr><td>#Sequence</td><td>52K</td><td>3K</td><td>257K</td><td>257K</td></tr>
<tr><td>Avg. turns of conversation</td><td>$1 . 0$</td><td>$4 . 0$</td><td>$1 . 0$</td><td>$2 . 9$</td></tr>
<tr><td>Avg. response length (token)</td><td>65</td><td>343</td><td>473</td><td>373</td></tr>
</table>

4 In this study, we use more data (125K) than the version in our earlier blog post (70K).

*[página 29 do PDF](https://arxiv.org/pdf/2306.05685#page=29)*

## F Exploring Vicuna as a judge

In this paper, we mostly evaluate the ability of close-sourced models such as GPT-4 as a proxy for human evaluations. However, model services such as GPT-4 can also become expensive with a growing number of evaluations. On the other hand, popular open-sourced LLMs, e.g. Vicuna-13B shows strong language understanding capability, and are much cheaper than close-sourced LLMs. In this section, we further explore the potential of using Vicuna-13B as a more cost-friendly proxy.

## F.1 Zero-Shot Vicuna

When using as-it-is (zero-shot), Vicuna-13B noticeably suffers from limitations we discuss, e.g. position bias. As shown in Table 15, Vicuna-13B has a consistency rate from 11.2% to 16.2% across different prompt templates, much lower than all the closed-sourced models. In addition, it has a high error rate (from  $2 2 . 5 \%$  to  $7 8 . 8 \% )$  because of its weaker instruction-following capability. In many scenarios, Vicuna-13B provides responses such as "Answer A is better than answer B", without following the pre-defined template. These responses are rendered as natural languages and are difficult to be parsed automatically, making the model less useful in a scalable and automatic evaluation pipeline.

## F.2 Arena Fine-tuned Vicuna

Training Due to the incapability of the zero-shot Vicuna-13B model, we further finetune the model with human votes from Chatbot Arena. Specifically, we randomly sample 22K single-turn votes from the arena, covering all models supported by the time of this paper submission (GPT-4, GPT-3.5, Claude-v1, Vicuna-13b, Vicuna-7b, Koala-13B, Alpaca-13B,LLaMA-13B, Dolly-12B, FastChat-T5, RWKV-4-Raven, MPT-Chat, OpenAssistant, ChatGLM, and StableLM), to expose the model with a wider range of chatbot outputs and human preferences. We use 20K votes for training, and 2K for validation. To address the aforementioned weak instruction following problem, we formulate the problem as a 3-way sequence classification problem. Thus, the model simply needs to predict which one of the chat-bot outputs is better (or tie), without needing to exactly following the provided answer template. In particular, we construct an input by using the default prompt and the two model answers. The labels are A, B, and tie (including both-bad-vote and tie-vote). We train for 3 epochs with a cosine learning rate scheduler and a 2e-5 maximum learning rate. We use the 2K validation dataset to choose hyper-parameters, and test on the same 3K dataset in the main body of the paper.

Position bias results The results for position bias are provided in Table 15. The consistency improves significantly from 16.2% to 65.0%. Due to the classification formulation, every output is recognizable (error rate 0%). In addition, we measure the classification accuracy over the test dataset.  $\mathbf { A g r e e m e n t } \mathbf { r e s u l t s } _ { \mathrm { ~ \scriptsize ~ } }$  It achieves  $5 6 . 8 \%$  when including all three labels, and  $8 5 . 5 \%$  when excluding tie predictions and labels, significantly outperforming random guesses of  $3 3 \%$  and  $5 0 \%$  respectively, and show positive signals to match GPT-4 (66% and 87% respectively). In conclusion, a further fine-tuned Vicuna-13B model shows strong potential to be used as a cheap open-sourced replacement for expensive closed-sourced LLMs. A similar conclusion is also found by a concurrent paper[42].

Table 15: Position bias of the Vicuna-13B model without and with further fine-tuning. We denote them as Vicuna-13B-Zero-Shot and Vicuna-13B-Fine-Tune respectively. Consistency is the percentage of cases where a judge gives consistent results when swapping the order of two assistants. “Biased toward first” is the percentage of cases when a judge favors the first answer. “Error” indicates wrong output formats. The largest number in each column is in bold.

<table>
<tr><th>Judge</th><th>Prompt</th><th>Consistency</th><th>Biased toward first</th><th>Biased toward second</th><th>Error</th></tr>
<tr><td></td><td>default</td><td>$1 5 . 0 \%$</td><td>53.8%</td><td>$8 . 8 \%$</td><td>22.5%</td></tr>
<tr><td>Vicuna-13B-Zero-Shot</td><td>rename</td><td>16.2%</td><td>12.5%</td><td>40.0%</td><td>31.2%</td></tr>
<tr><td></td><td>score</td><td>11.2%</td><td>$1 0 . 0 \%$</td><td>$0 . 0 \%$</td><td>$7 8 . 8 \%$</td></tr>
<tr><td>Vicuna-13B-Fine-Tune</td><td>default</td><td>65.0%</td><td>$2 7 . 5 \%$</td><td>$7 . 5 \%$</td><td>$0 . 0 \%$</td></tr>
</table>
