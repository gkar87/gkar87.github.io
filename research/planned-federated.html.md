# Training intrusion detectors without pooling

> Training a shared intrusion detector across many sites while the data stays where it was collected, and asking what happens when one site is malicious.

Source: https://gkar87.github.io/research/planned-federated.html (this is a plain-text copy of that page for AI assistants and readers).

[Open projects](https://gkar87.github.io/join.html#projects) / Training intrusion detectors without pooling the data

Open project · Intrusion detection

Every gateway sees different traffic, and most cannot share it. This project trains a shared intrusion detector across many sites while the data stays where it was collected, and asks what happens when one of those sites is malicious.

- Open to new graduate students
- A laptop is enough to start
- Public data
- Starter code

[Try the demo](https://gkar87.github.io/research/planned-federated.html#live-fed)

[Interested in this project? How to start →](https://gkar87.github.io/research/planned-federated.html#interested)

## The question

Can gateways train one intrusion detector together without pooling their traffic, even when one of them is malicious?

## Why it matters

Traffic is private and often cannot leave the site that recorded it, and any site can send a poisoned update.

## How we will test it

Split public IoT intrusion datasets across simulated gateways, compare federated, local and pooled models, and measure how few poisoned sites it takes to plant a backdoor under each aggregation rule.

## Is this project for you?

A good fit if you enjoy distributed learning, IoT and robustness. No research experience is needed: the first month below is a step-by-step plan.

- **Before you start**
  Python and some PyTorch.

- **What you need**
  A laptop simulates many sites. Gateway-class boards come in later for profiling.

- **Data**
  Public IoT flows (CICIoT2023 or TON_IoT), then the same experiment in Flower.

## Project brief

- **Goal**
  A federated intrusion-detection benchmark with controlled data skew across sites, a comparison of aggregation rules under poisoning with their cost to unusual honest sites, and gateway-level profiles of training traffic, time and energy.

- **Starting argument**
  With mildly different traffic at each site, a federated model should come close to one trained on pooled data, and the gap should widen as sites become more distinct unless each keeps a small local layer. One client that scales its update can steer plain averaging; median-style rules resist it, but they also push aside honest sites whose normal traffic looks unusual.

- **What would prove it wrong**
  If robust aggregation stops poisoning without hurting unusual honest sites, the trade-off the project starts from does not exist.

A starting argument is the position the project begins from. The research tests it; it is not a result. The [research questions](https://gkar87.github.io/research/planned-federated.html#research-questions) split it into parts, and the [milestones](https://gkar87.github.io/research/planned-federated.html#milestones) and [first month](https://gkar87.github.io/research/planned-federated.html#start-here) give the steps.

### Key terms

- **Federated learning**
  Training one model across many sites that share model updates, never their data.

- **Client**
  One participating site, here a gateway.

- **Aggregation rule**
  How the server combines client updates: plain averaging, median, trimmed mean and others.

- **Non-IID data**
  When each site's data come from a different distribution, such as different devices and attacks.

- **Backdoor**
  A hidden behavior planted in a model, such as ignoring one attack.

- **Personalization**
  Keeping a small part of the model local to each site.

### Datasets

- [CICIoT2023 dataset](https://www.unb.ca/cic/datasets/iotdataset-2023.html) IoT attack traffic from a 105-device testbed, 33 attacks. **In this project:** IoT attack traffic split across simulated gateways.
- [TON_IoT datasets](https://research.unsw.edu.au/projects/toniot-datasets) IoT and industrial IoT telemetry and network data with attacks. **In this project:** A second dataset to check that the findings hold.

## Background

**

An intrusion detector learns best from many networks, but traffic is private and often cannot leave the site that recorded it. Federated learning trains one model across sites by sending model updates instead of data. It brings two new problems. Sites see very different traffic, so one shared model may serve some of them badly, and any site can send a poisoned update that plants a backdoor in everyone's detector.

My group's detectors are built to be small enough for IoT gateways (EPJ Quantum Technology, 2025; ICISSP 2024). Gateways are also the natural places to train federated models, so this project connects the lightweight-detection line with the device-identity line: who sends an update matters as much as what is in it.

## Research questions

1. How much detection rate does a federated detector lose against one trained on pooled data, as each simulated gateway's traffic becomes more different from the others'?

- **Hypothesis**
  With mildly skewed data the federated model comes close to one trained on pooled data; as each site's traffic becomes more distinct, the gap widens unless each site keeps a small local layer.
- **How we would test it**
  Split public IoT intrusion datasets across simulated gateways with controlled skew, and compare federated, local-only and pooled models on held-out sites and held-out attack types.

2. How many poisoned clients does it take to plant a backdoor under plain averaging and under median-style rules, and how much accuracy does each rule cost honest sites whose traffic is unusual?

- **Hypothesis**
  A single client that scales its update can steer plain averaging; median-style rules resist it, but they also drift away from minority sites whose normal traffic looks unusual.
- **How we would test it**
  Run poisoning and backdoor attacks with a growing share of malicious clients, and measure attack success and clean accuracy for each aggregation rule, including on minority sites.

3. Can each training round fit within a gateway's uplink and compute budget, and how much detection is lost when updates are compressed to fit?

- **Hypothesis**
  Compressed updates and fewer, larger local steps keep traffic small enough for gateway uplinks with little loss in detection.
- **How we would test it**
  Profile training rounds on gateway-class boards and measure upload size, round time and energy against detection quality.

### Expected contributions

- A federated intrusion-detection benchmark with controlled data skew across sites.
- A measured comparison of aggregation rules under poisoning and backdoor attacks, including their cost to minority sites.
- Gateway-level profiles of training traffic, time and energy.

## Milestones

One semester in four checkpoints. Each has something to show and a plain test for when it is done.

1. Weeks 1–2 **Baseline**

  - Federated and pooled training on CICIoT2023 with even and uneven splits.

Done when one chart compares both as sites differ more.

2. Weeks 3–6 **Poison**

  - Backdoor and label-flip attacks with one to five bad clients.

Done when you report how few clients it takes to plant a backdoor.

3. Weeks 7–10 **Defend**

  - Robust aggregation rules, and what they cost honest but unusual sites.

Done when a table shows attack success and honest-site accuracy per rule.

4. Weeks 11–15 **Paper draft**

  - A paper draft and the experiment in Flower.

Done when the Flower run reproduces the main table.

## Approach, step by step

**

1. **Split** Divide public IoT intrusion datasets across simulated sites with controlled skew.
2. **Train** Run federated averaging and robust aggregation rules in an open-source framework.
3. **Attack** Add poisoning and backdoor clients with growing share and stealth.
4. **Defend** Compare robust aggregation, update checks and client reputation.
5. **Deploy** Profile rounds on gateway-class boards.

Attacks run only inside our own simulations and lab devices.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

One shared detector, trained where the data lives, and attacked by a dishonest site.

### If it works

Sites share what they learn without sharing their traffic.

### Where it could fail

- Sites see very different traffic, which can stall training.
- A malicious site can poison the shared model.

### How we will know

Accuracy against a model trained on pooled data, robustness with poisoned sites, and communication cost.

## Head start

Work done before the first student joins, so you start from running code and a short reading list.

### Starter code

Splits data across simulated gateways, trains with federated averaging, adds a poisoned client, and compares mean, median and trimmed-mean aggregation.

**Real data:** CICIoT2023 or TON_IoT flows, then the same experiment in Flower.

[Download planned-federated.py](https://gkar87.github.io/research/code/planned-federated.py)

One Python file; the instructions are at the top. Without real data it runs on a built-in synthetic sample. That checks your setup; the numbers it prints are not results.

### First open questions

- How much does accuracy fall with one attacker under mean, median and trimmed mean?
- Does the answer change when sites see very different traffic (non-IID)?

### Recent work

1. Intrusion detection based on federated learning: a systematic review

Hernández-Ramos et al.

arXiv preprint, 2023

A map of federated intrusion detection and its open problems.

[Read](https://arxiv.org/abs/2308.09522)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** A federated intrusion detector across simulated sites, and a measured effect of one poisoned client.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Read the papers**

  - Read the papers below, starting with federated averaging.
  - Write down how averaging works and how one bad client can pull the model.

You are done when you can describe a poisoning attack in two sentences.

2. Step 2 · Weeks 2 and 3 **Simulate ten sites**

  - Follow the Flower quickstart, then switch it to simulation.
  - Split CICIoT2023 across ten simulated sites and train a shared detector.

You are done when your federated model reaches a score close to one trained on all the data.

3. Step 3 · Week 4 **Add a bad client**

  - Make one client send scaled or flipped updates.
  - Compare mean and median aggregation with and without the bad client.

You are done when one chart shows accuracy over rounds for the four cases.

### Tools and data

- [Flower](https://flower.ai/docs/) Open-source framework for federated learning, with simulation.
- [CICIoT2023 dataset](https://www.unb.ca/cic/datasets/iotdataset-2023.html) IoT attack traffic from a 105-device testbed, 33 attacks.
- [TON_IoT datasets](https://research.unsw.edu.au/projects/toniot-datasets) IoT and industrial IoT telemetry and network data with attacks.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Skills you will use and learn

- Python
- PyTorch
- Federated learning frameworks
- Intrusion detection datasets
- Adversarial machine learning
- Embedded profiling

## Papers to read first

1. Communication-efficient learning of deep networks from decentralized data

H. B. McMahan, E. Moore, D. Ramage, S. Hampson, B. Agüera y Arcas

AISTATS, 2017

Federated averaging, the method everything else modifies.

[Read](https://arxiv.org/abs/1602.05629)

2. DÏoT: A federated self-learning anomaly detection system for IoT

T. D. Nguyen, S. Marchal, M. Miettinen, H. Fereidooni, N. Asokan, A.-R. Sadeghi

IEEE ICDCS, 2019

An early federated detector for IoT devices, close to our setting.

[Read](https://arxiv.org/abs/1804.07474)

3. How to backdoor federated learning

E. Bagdasaryan, A. Veit, Y. Hua, D. Estrin, V. Shmatikov

AISTATS, 2020

Why one malicious client is enough against plain averaging.

[Read](https://proceedings.mlr.press/v108/bagdasaryan20a.html)

4. Machine learning with adversaries: Byzantine tolerant gradient descent

P. Blanchard, E. M. El Mhamdi, R. Guerraoui, J. Stainer

NeurIPS, 2017

Robust aggregation, the first line of defense.

[Read](https://proceedings.neurips.cc/paper/2017/hash/f4b9ec30ad9f68f89b29639786cb62ef-Abstract.html)

5. Evaluating federated learning for intrusion detection in Internet of Things: Review and challenges

E. M. Campos et al.

Computer Networks, 2022

What has been tried for federated IoT intrusion detection, and the open gaps.

[Read](https://doi.org/10.1016/j.comnet.2021.108661)

6. Comparative analysis of feature selection algorithms for automated IoT device fingerprinting

A. Aksoy, S. Varma, G. Moorthy, E. Pan, **G. Kar**

ICISSP, 2024

Our compact header features, a good input for models trained at the gateway.

[Read](https://doi.org/10.5220/0012379100003648)

## Interested?

No student has started this project yet. If you are a UCM graduate student, or will be soon, and it fits your interests, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu) with your CV, the project's name and a few lines on which research question you would start with. Reading two of the papers on this page first will make that conversation much better.

- **You start with a plan.** The first-month steps, milestones and starter code on this page are ready before you arrive.
- **Students lead the papers.** Four of the six M.Sc. theses I have supervised became journal articles with the student as lead author.
- **No research experience needed.** Python and curiosity are enough to start, and the department's graduate assistantships are open to you after your first semester.

[Email me](mailto:kar@ucmo.edu?subject=Open%20project%3A%20Training%20intrusion%20detectors%20without%20pooling%20the%20data) [How joining my group works](https://gkar87.github.io/join.html) [All open projects](https://gkar87.github.io/join.html#projects)

## More in intrusion detection

[Published work Hybrid quantum-classical intrusion detection](https://gkar87.github.io/research/quantum-ids.html) [Published work Quantum machine learning for Raman spectroscopy](https://gkar87.github.io/research/quantum-spectra.html) [Open project Does a quantum layer really help? Honest benchmarks for quantum intrusion detection](https://gkar87.github.io/research/planned-quantum.html) [Open project Explanations you can check: explainable intrusion and malware detection](https://gkar87.github.io/research/planned-xai.html)

- **Shares a question with other areas** [Small enough for the device](https://gkar87.github.io/research.html#t-small)
- **Background to read first** [Study guide: intrusion detection](https://gkar87.github.io/study.html#detection)
