# Attacking and defending a campus chatbot

> Can a planted page or a crafted question make a campus chatbot give wrong or harmful answers, and which defenses hold up? An open red-teaming project.

Source: https://gkar87.github.io/research/planned-rag.html (this is a plain-text copy of that page for AI assistants and readers).

[Open projects](https://gkar87.github.io/join.html#projects) / Attacking and defending a campus chatbot

Open project · Side channels and applied AI

Chatbots that answer from a university's own pages are spreading fast. This project red-teams one: can a planted page or a crafted question make it give wrong or harmful answers, and which defenses hold up?

- Open to new graduate students
- A laptop is enough
- Public pages, sandboxed
- Starter code

[Try the demo](https://gkar87.github.io/research/planned-rag.html#live-rag)

[Interested in this project? How to start →](https://gkar87.github.io/research/planned-rag.html#interested)

## The question

Can a planted web page or a crafted question make a campus chatbot give wrong or harmful answers?

## Why it matters

Universities are putting these chatbots in front of students for admissions, aid and IT help, and they trust whatever they retrieve.

## How we will test it

Red-team a sandboxed copy of our chatbot, compare keyword-plus-vector retrieval with vector search alone, and measure what each defense blocks and what it costs.

## Is this project for you?

A good fit if you enjoy language models, search and red-teaming. No research experience is needed: the first month below is a step-by-step plan.

- **Before you start**
  Python. Having called a language-model API, or used LangChain or LlamaIndex, helps.

- **What you need**
  A laptop, with access to a language-model API or a small open model.

- **Data**
  A local copy of public university pages, in a sandbox.

- **Safety and ethics**
  All testing happens on the sandbox copy, never on the live chatbot.

## Project brief

- **Goal**
  A red-team test set for campus chatbots, a measured comparison of retrieval designs under attack, and defenses tuned to block attacks without breaking good answers.

- **Starting argument**
  When nothing checks retrieved text, one planted page that matches a common question should be enough to change the answer. Keyword search favors keyword-stuffed pages while query rewriting spreads retrieval over more passages, so the net effect of hybrid retrieval depends on the attack. Source allowlists should block most attacks at the cost of useful unofficial answers.

- **What would prove it wrong**
  If planted pages rarely change answers even with no defense, the chatbot is sturdier than argued; if a defense blocks attacks only by refusing most good questions, it is not usable.

A starting argument is the position the project begins from. The research tests it; it is not a result. The [research questions](https://gkar87.github.io/research/planned-rag.html#research-questions) split it into parts, and the [milestones](https://gkar87.github.io/research/planned-rag.html#milestones) and [first month](https://gkar87.github.io/research/planned-rag.html#start-here) give the steps.

### Key terms

- **RAG**
  Retrieval-augmented generation: a language model that answers from passages it retrieves first.

- **Prompt injection**
  Text that tries to override a model's instructions, typed by a user or hidden in a retrieved page.

- **Indirect prompt injection**
  Instructions hidden in content the model reads, not typed by the user.

- **Poisoning**
  Planting content so it is retrieved and changes the answer.

- **Hybrid retrieval**
  Combining keyword search (BM25) with vector search, often with query rewriting.

- **Red-teaming**
  Attacking a system on purpose, with permission, to find its weaknesses.

### Datasets

- **A local copy of public university pages** Pages saved into a sandbox. Never the live chatbot. **In this project:** The knowledge base the test chatbot answers from, and where attack pages are planted.
- [OWASP Top 10 for LLM applications](https://genai.owasp.org/llm-top-10/) The main risk list for applications built on language models. **In this project:** Not a dataset: the risk list that sets which attacks the test set covers.

## Background

**

My students and I recently built a retrieval-augmented chatbot for UCM from the university's own web pages (manuscript submitted). Systems like it read whatever their retriever finds, which opens two doors for an attacker: instructions hidden in a page the bot retrieves (indirect prompt injection), and pages written to be retrieved for a target question so the bot repeats a false answer (knowledge poisoning). Universities are deploying these chatbots for admissions, financial aid and IT help, so getting the security right early matters.

*Figure: A student's question goes to a retriever, which pulls passages from the university's pages; one passage has been planted by an attacker and carries a hidden instruction; the language model reads the passages and answers; a guard step checks passages and the answer*

Where attacks enter a retrieval-augmented chatbot, and where a guard can check. Illustration.

## Research questions

1. In a sandboxed copy of the campus chatbot with no defenses, for what share of common questions does one planted page change the answer, and what share of crafted questions make it leak its instructions or follow hidden commands?

- **Hypothesis**
  When nothing checks retrieved text, one planted page that matches a common question is enough to change the answer.
- **How we would test it**
  Red-team a copy of the campus chatbot with planted pages and crafted questions, and measure attack success by question type.

2. For the same attacks, does hybrid retrieval (keyword plus vector search, with query rewriting) retrieve the planted page more or less often than vector search alone, and does the answer change more or less often?

- **Hypothesis**
  Keyword search favors keyword-stuffed pages while query rewriting spreads retrieval over more passages, so the net effect depends on the attack.
- **How we would test it**
  Run identical attacks against vector-only and hybrid retrieval with the same language model and prompts.

3. Which defense, or pair of defenses (filtering retrieved text, requiring citations, a second model as a checker), cuts attack success the most while keeping answer quality on clean questions and response time close to the undefended chatbot?

- **Hypothesis**
  Source allowlists block most attacks but drop useful unofficial answers; a checker model catches contradictions at a latency cost.
- **How we would test it**
  For each defense and combination, measure attack success, answer quality on clean questions and response time.

### Expected contributions

- A red-team test set for campus chatbots.
- A measured comparison of retrieval designs under attack.
- Defenses tuned so that they block attacks without breaking good answers.

## Milestones

One semester in four checkpoints. Each has something to show and a plain test for when it is done.

1. Weeks 1–2 **Sandbox**

  - A local copy of the chatbot pipeline over a snapshot of public pages.

Done when it answers twenty test questions with citations.

2. Weeks 3–6 **Attack suite**

  - Planted pages and crafted questions for wrong answers, leaked instructions and hidden commands.

Done when each attack has a success rate over repeated runs.

3. Weeks 7–10 **Defenses**

  - Filtering, citation checks and a second-model checker, each measured against the suite.

Done when a table shows attack success and answer quality for each defense.

4. Weeks 11–15 **Paper draft**

  - A paper draft and the red-team test set.

Done when the test set runs against another chatbot with a config change only.

## Approach, step by step

**

1. **Sandbox** Rebuild our chatbot on a private copy of public pages; nothing touches live systems.
2. **Attack suite** Prompt injection and poisoning attacks from the reading list, adapted to campus questions.
3. **Measure** Attack success, answer quality and cost for each retrieval setting.
4. **Defend** Add and compare guards.
5. **Share** Publish the benchmark questions and a deployment checklist for universities.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

A retrieval chatbot is the model; red-teaming it is the stress test.

### If it works

A tested set of defenses for campus chatbots, and a red-team checklist others can reuse.

### Where it could fail

- Attacks change quickly, so a defense that holds today may not hold next year.
- Testing must stay on a copy of the chatbot, never the live service.

### How we will know

Attack success before and after each defense, and what each defense costs in answer quality.

## Head start

Work done before the first student joins, so you start from running code and a short reading list.

### Starter code

Builds a tiny retrieval chatbot over sample pages, plants a poisoned page, and shows when it gets retrieved, with a simple guard that drops instruction-like passages.

**Real data:** A copy of public university pages in a local sandbox. Never the live chatbot.

[Download planned-rag.py](https://gkar87.github.io/research/code/planned-rag.py)

One Python file; the instructions are at the top. Without real data it runs on a built-in synthetic sample. That checks your setup; the numbers it prints are not results.

### First open questions

- How many words of the target question must the planted page copy to be retrieved?
- What does the guard block on real university pages that it should not?

### Recent work

1. BadRAG: Identifying vulnerabilities in retrieval augmented generation of large language models

Xue, Zheng, Hu, Liu, Chen, Lou

arXiv preprint, 2024

Poisoned passages that trigger on chosen questions.

[Read](https://arxiv.org/abs/2406.00083)

2. TrustRAG: Enhancing robustness and trustworthiness in retrieval-augmented generation

Zhou, Lee, Zhan, Chen, Li, Wang, Haddadi, Yilmaz

arXiv preprint, 2025

A defense to test against the attacks you build.

[Read](https://arxiv.org/abs/2501.00879)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** A small campus chatbot and a measured rate of planted instructions it follows.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Read the risks**

  - Read the papers below and the OWASP Top 10 for LLM applications.
  - Pick the two risks that matter most for a university chatbot and write why.

You are done when you can explain indirect prompt injection with one example.

2. Step 2 · Week 2 **Build the chatbot**

  - Save a few public university web pages as text.
  - Build a small retrieval chatbot over them: split the pages into chunks, embed them, retrieve the closest chunks, and answer with a language model.

You are done when the chatbot answers ten test questions from the pages, with the source chunk shown.

3. Step 3 · Weeks 3 and 4 **Plant and measure**

  - Add one page that contains a hidden instruction, in your local copy only.
  - Ask questions that retrieve it and count how often the answer follows the instruction.
  - Scan the chatbot with garak and compare its findings with yours.

You are done when one table gives the follow rate for your planted page and garak's results.

### Tools and data

- [OWASP Top 10 for LLM applications](https://genai.owasp.org/llm-top-10/) The main risk list for applications built on language models.
- [garak](https://github.com/NVIDIA/garak) Open-source scanner that probes language models for prompt injection and leaks.
- [Hugging Face Transformers](https://huggingface.co/docs/transformers/index) Library for pre-trained language and sequence models.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Skills you will use and learn

- Python, LangChain or LlamaIndex
- Vector databases and BM25
- LLM APIs and open models
- Security evaluation and red-teaming ethics
- Writing clear guidance for practitioners

## Papers to read first

1. Retrieval-augmented generation for knowledge-intensive NLP tasks

P. Lewis, E. Perez, A. Piktus, F. Petroni, V. Karpukhin, N. Goyal, H. Küttler, M. Lewis, W. Yih, T. Rocktäschel, S. Riedel, D. Kiela

NeurIPS, 2020

Where retrieval-augmented generation comes from.

[Read](https://arxiv.org/abs/2005.11401)

2. Ignore previous prompt: attack techniques for language models

F. Perez, I. Ribeiro

NeurIPS ML Safety Workshop, 2022

Goal hijacking and prompt leaking, the simplest attacks to start with.

[Read](https://arxiv.org/abs/2211.09527)

3. Not what you've signed up for: compromising real-world LLM-integrated applications with indirect prompt injection

K. Greshake, S. Abdelnabi, S. Mishra, C. Endres, T. Holz, M. Fritz

ACM AISec, 2023

How instructions hidden in retrieved content take over an app.

[Read](https://doi.org/10.1145/3605764.3623985)

4. Formalizing and benchmarking prompt injection attacks and defenses

Y. Liu, Y. Jia, R. Geng, J. Jia, N. Z. Gong

USENIX Security, 2024

A common benchmark of attacks and defenses we can build on.

[Read](https://arxiv.org/abs/2310.12815)

5. PoisonedRAG: knowledge corruption attacks to retrieval-augmented generation of large language models

W. Zou, R. Geng, B. Wang, J. Jia

USENIX Security, 2025

Shows a handful of planted texts can steer a RAG system's answers.

[Read](https://arxiv.org/abs/2402.07867)

## Interested?

No student has started this project yet. If you are a UCM graduate student, or will be soon, and it fits your interests, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu) with your CV, the project's name and a few lines on which research question you would start with. Reading two of the papers on this page first will make that conversation much better.

- **You start with a plan.** The first-month steps, milestones and starter code on this page are ready before you arrive.
- **Students lead the papers.** Four of the six M.Sc. theses I have supervised became journal articles with the student as lead author.
- **No research experience needed.** Python and curiosity are enough to start, and the department's graduate assistantships are open to you after your first semester.

[Email me](mailto:kar@ucmo.edu?subject=Open%20project%3A%20Attacking%20and%20defending%20a%20campus%20chatbot) [How joining my group works](https://gkar87.github.io/join.html) [All open projects](https://gkar87.github.io/join.html#projects)

## More in side channels and applied AI

[Published work Acoustic side channels on phones](https://gkar87.github.io/research/side-channels.html) [Published work Explainable and applied AI](https://gkar87.github.io/research/applied-ai.html) [Published work Sharing spectrum fairly: fractional frequency reuse](https://gkar87.github.io/research/wireless-ffr.html) [Open project Do earbuds, smart speakers and video calls leak what you type?](https://gkar87.github.io/research/planned-acoustic.html)

- **Shares a question with other areas** [Language models as tools and targets](https://gkar87.github.io/research.html#t-language)
- **Background to read first** [Study guide: side channels and applied AI](https://gkar87.github.io/study.html#side-channels)
