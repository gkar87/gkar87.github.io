# Can a language model triage security alerts?

> Can a language model that reads the context around each security alert put real incidents first, and how do we catch it when it gets the facts wrong?

Source: https://gkar87.github.io/research/planned-llmsoc.html (this is a plain-text copy of that page for AI assistants and readers).

[Open projects](https://gkar87.github.io/join.html#projects) / Can a language model help triage security alerts?

Open project · Side channels and applied AI

Security teams face far more alerts than they can read, and most turn out to be harmless. This project tests whether a language model that reads the context around each alert can put the real incidents first, and how to catch it when it gets the facts wrong.

- Open to new graduate students
- A laptop is enough
- Public data
- Starter code

[Try the demo](https://gkar87.github.io/research/planned-llmsoc.html#live-soc)

[Interested in this project? How to start →](https://gkar87.github.io/research/planned-llmsoc.html#interested)

## The question

Can a language model that reads the records around each alert put real incidents ahead of false alarms?

## Why it matters

Analysts are buried in false positives, and a confident wrong answer can close a real incident.

## How we will test it

Replay labeled alerts, rank them by rule severity, by a model alone and by a model with retrieved context, and check every claim the model makes against the records.

## Is this project for you?

A good fit if you enjoy security operations, language models and evaluation. No research experience is needed: the first month below is a step-by-step plan.

- **Before you start**
  Python and pandas.

- **What you need**
  A laptop, with access to a language-model API or an open model.

- **Data**
  Public security data (Boss of the SOC v3), plus alerts you label by hand.

## Project brief

- **Goal**
  An alert-triage test set with labeled incidents and analyst-style context, a comparison of rule, model and retrieval-based triage at fixed analyst budgets, and a claim checker for triage notes.

- **Starting argument**
  Adding asset records, recent tickets and related alerts should let a language model separate real incidents from noisy rule hits better than severity labels alone. Most of its errors should come from context it claims but the records do not contain, so checking each claim against the records should catch many of them. Text an attacker controls inside an alert can carry instructions into the model.

- **What would prove it wrong**
  If the model with context ranks alerts no better than rule severity within the analyst's budget, it does not earn its cost.

A starting argument is the position the project begins from. The research tests it; it is not a result. The [research questions](https://gkar87.github.io/research/planned-llmsoc.html#research-questions) split it into parts, and the [milestones](https://gkar87.github.io/research/planned-llmsoc.html#milestones) and [first month](https://gkar87.github.io/research/planned-llmsoc.html#start-here) give the steps.

### Key terms

- **SOC**
  Security operations center: the team that watches alerts and responds to incidents.

- **Alert triage**
  Deciding which alerts to look at first.

- **False positive**
  An alert that turns out not to be an attack.

- **Analyst budget**
  How many alerts an analyst can check in a shift; triage is scored on what lands inside it.

- **Hallucination**
  A confident statement by a model that the sources do not support.

- **Retrieval**
  Fetching records related to an alert to give the model context.

### Datasets

- [Boss of the SOC v3 dataset](https://github.com/splunk/botsv3) Public security operations dataset of logs and alerts. **In this project:** Logs and alerts from a staged attack; you label twenty or more alerts by hand.
- [MITRE ATT&CK](https://attack.mitre.org/) Knowledge base of adversary tactics and techniques. **In this project:** Not a dataset: the shared names for attacker techniques, used to tag the labeled incidents.

## Background

**

Analysts in security operations centers report being buried in false positives, and rule-based severity labels are a weak guide to what matters. Language models can read an alert together with asset records, recent tickets and related events, which is what an experienced analyst does. They can also state context that is not there, and an attacker who controls a log field can try to talk to them.

Our university chatbot answers questions from retrieved university pages, and the planned chatbot-security project studies how retrieval can be poisoned. This project moves the same ideas into security operations, where a confident wrong answer can close a real incident.

## Research questions

1. On alerts labeled from Boss of the SOC v3, does a language model with retrieved context put more real incidents within a fixed analyst budget than rule severity and than the same model without context?

- **Hypothesis**
  Adding asset records, recent tickets and related alerts lets the model separate real incidents from noisy rule hits better than severity labels alone.
- **How we would test it**
  Replay labeled alerts from public datasets and lab attacks, rank them with rules, a model without context and a model with retrieved context, and compare how many real incidents fall within a fixed analyst budget.

2. What share of the factual claims in the model's triage notes are not supported by the source records, and what share of those does a second-pass checker flag?

- **Hypothesis**
  Most errors come from context the model claims but the records do not contain; checking each claim against the retrieved records catches many of them.
- **How we would test it**
  Label every factual claim in the model's triage notes against the source records, then measure how many unsupported claims a second-pass checker flags.

3. How often do instruction-like strings planted in alert fields make the model close a real incident, with and without isolating the untrusted fields?

- **Hypothesis**
  Text an attacker controls, such as a file name or a log message, can carry instructions into the model; isolating untrusted fields reduces this.
- **How we would test it**
  Plant instruction-like strings in log fields and measure how often alerts are wrongly closed, with and without input isolation.

### Expected contributions

- An alert-triage test set with labeled incidents and analyst-style context records.
- A measured comparison of rule, model and retrieval-based triage at fixed analyst budgets.
- A claim checker for triage notes, and tests of prompt injection through alert fields.

## Milestones

One semester in four checkpoints. Each has something to show and a plain test for when it is done.

1. Weeks 1–2 **Labeled alerts**

  - Twenty to fifty alerts from Boss of the SOC v3, labeled with ATT&CK techniques.

Done when two people agree on every label.

2. Weeks 3–6 **Rank**

  - Severity, context score and a language model with retrieved context, compared.

Done when one chart shows how many incidents each puts in the top five.

3. Weeks 7–10 **Check and attack**

  - Every claim in the model's notes checked against the records, then planted instructions in log fields.

Done when you report how often the model is wrong and how often it is steered.

4. Weeks 11–15 **Paper draft**

  - A paper draft and the labeled alert set.

Done when the evaluation runs on a new alert file with one command.

## Approach, step by step

**

1. **Alerts** Build a labeled alert set from public datasets and attacks staged in our lab.
2. **Context** Add the records an analyst would check: assets, tickets, related alerts.
3. **Rank** Compare rules, a model alone and a model with retrieved context.
4. **Check** Verify every claim in the model's notes against the records.
5. **Attack** Plant instruction-like text in log fields and measure the effect.

The project uses lab and public data only; no real organization's alerts or logs.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

A language model ranks alerts; the stress test is catching it when it gets facts wrong.

### If it works

Analysts read the real incidents first, and the model's mistakes are caught before they matter.

### Where it could fail

- Language models can state wrong facts with confidence.
- Alert data is sensitive, so models may need to run locally.

### How we will know

How high real incidents rank, how often the model's stated facts are wrong, and analyst time saved in a simulated queue.

## Head start

Work done before the first student joins, so you start from running code and a short reading list.

### Starter code

Ranks alerts by rule severity and by a context score (bursts of alerts on the same host), and has a stub where your language-model ranker plugs in.

**Real data:** Boss of the SOC v3, with twenty or more alerts labeled by hand.

[Download planned-llmsoc.py](https://gkar87.github.io/research/code/planned-llmsoc.py)

One Python file; the instructions are at the top. Without real data it runs on a built-in synthetic sample. That checks your setup; the numbers it prints are not results.

### First open questions

- Which context (host history, asset value, rule precision) moves real incidents up most?
- What would a language model need to see to beat the context baseline?

### Recent work

1. CORTEX: Collaborative LLM agents for high-stakes alert triage

Wei, Tay, Liu, Pan, Luo, Zhu, Jordan

arXiv preprint, 2025

A recent language-model triage design to measure against.

[Read](https://arxiv.org/abs/2510.00311)

## Start here

A first month for a student joining this work, in 4 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** A first test of whether a language model with context ranks security alerts better than severity alone.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Read the studies**

  - Read the SOC analyst study and the papers below.
  - Write down how analysts decide which alert to look at first.

You are done when you have a short list of what analysts weigh.

2. Step 2 · Week 2 **Pick the alerts**

  - Set up the Boss of the SOC v3 data following its repository instructions.
  - Pick twenty alerts whose outcome is known (real incident or not).

You are done when you have twenty alerts with labels in one file.

3. Step 3 · Week 3 **Rank two ways**

  - Rank the alerts by severity.
  - Rank them again with a language model that also sees retrieved context (related logs and asset notes).
  - Count the real incidents in the top five of each ranking.

You are done when one table compares the two rankings.

4. Step 4 · Week 4 **Label consistently**

  - Map each real incident to MITRE ATT&CK techniques.
  - Check that the model's explanations name techniques that match your labels.

You are done when every incident has ATT&CK labels and a note on whether the model agreed.

### Tools and data

- [Boss of the SOC v3 dataset](https://github.com/splunk/botsv3) Public security operations dataset of logs and alerts.
- [MITRE ATT&CK](https://attack.mitre.org/) Knowledge base of adversary tactics and techniques.
- [Wazuh documentation](https://documentation.wazuh.com/current/index.html) Open-source security monitoring platform for a lab alert pipeline.
- [garak](https://github.com/NVIDIA/garak) Open-source scanner that probes language models for prompt injection and leaks.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Skills you will use and learn

- Python
- Language models and retrieval
- Security monitoring (SIEM) data
- Evaluation design
- Prompt-injection testing

## Papers to read first

1. 99% false positives: A qualitative study of SOC analysts' perspectives on security alarms

B. A. Alahmadi, L. Axon, I. Martinovic

USENIX Security Symposium, 2022

What analysts actually face, in their own words.

[Read](https://www.usenix.org/conference/usenixsecurity22/presentation/alahmadi)

2. Large language models for cyber security: A systematic literature review

H. Xu et al.

arXiv preprint, 2024

A survey of where language models are being tried in security.

[Read](https://arxiv.org/abs/2405.04760)

3. Retrieval-augmented generation for knowledge-intensive NLP tasks

P. Lewis et al.

NeurIPS, 2020

The retrieval idea behind adding context to each alert.

[Read](https://arxiv.org/abs/2005.11401)

4. Not what you've signed up for: Compromising real-world LLM-integrated applications with indirect prompt injection

K. Greshake, S. Abdelnabi, S. Mishra, C. Endres, T. Holz, M. Fritz

ACM AISec, 2023

How text in the data can steer a model.

[Read](https://doi.org/10.1145/3605764.3623985)

5. Automated network incident identification through genetic algorithm-driven feature selection

A. Aksoy, L. Valle, **G. Kar**

Electronics, 2024

Our incident identification, the classical baseline to beat.

[Read](https://doi.org/10.3390/electronics13020293)

## Interested?

No student has started this project yet. If you are a UCM graduate student, or will be soon, and it fits your interests, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu) with your CV, the project's name and a few lines on which research question you would start with. Reading two of the papers on this page first will make that conversation much better.

- **You start with a plan.** The first-month steps, milestones and starter code on this page are ready before you arrive.
- **Students lead the papers.** Four of the six M.Sc. theses I have supervised became journal articles with the student as lead author.
- **No research experience needed.** Python and curiosity are enough to start, and the department's graduate assistantships are open to you after your first semester.

[Email me](mailto:kar@ucmo.edu?subject=Open%20project%3A%20Can%20a%20language%20model%20help%20triage%20security%20alerts%3F) [How joining my group works](https://gkar87.github.io/join.html) [All open projects](https://gkar87.github.io/join.html#projects)

## More in side channels and applied AI

[Published work Acoustic side channels on phones](https://gkar87.github.io/research/side-channels.html) [Published work Explainable and applied AI](https://gkar87.github.io/research/applied-ai.html) [Published work Sharing spectrum fairly: fractional frequency reuse](https://gkar87.github.io/research/wireless-ffr.html) [Open project Do earbuds, smart speakers and video calls leak what you type?](https://gkar87.github.io/research/planned-acoustic.html)

- **Shares a question with other areas** [Language models as tools and targets](https://gkar87.github.io/research.html#t-language)
- **Background to read first** [Study guide: side channels and applied AI](https://gkar87.github.io/study.html#side-channels)
