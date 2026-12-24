# Leak-free benchmarks for IoT classifiers

> Many IoT intrusion-detection and fingerprinting papers report near-perfect accuracy. How much survives once shortcuts in the data are removed?

Source: https://gkar87.github.io/research/planned-benchmark.html (this is a plain-text copy of that page for AI assistants and readers).

[Open projects](https://gkar87.github.io/join.html#projects) / Leak-free benchmarks for IoT traffic classifiers

Open project · IoT device identity

Many intrusion-detection and device-fingerprinting papers report near-perfect accuracy. This project measures how much of it survives once shortcuts in the data are removed.

- Open to new graduate students
- A laptop is enough to start
- Public data
- Starter code

[Try the demo](https://gkar87.github.io/research/planned-benchmark.html#live-leak)

[Interested in this project? How to start →](https://gkar87.github.io/research/planned-benchmark.html#interested)

## The question

How much of the near-perfect accuracy reported for IoT traffic classifiers survives once shortcuts in the data are removed?

## Why it matters

A model can score 99% because a field such as an IP address or a timestamp gives away the capture, not because it understands the device or the attack.

## How we will test it

Train on each field alone to flag shortcuts, then rerun representative pipelines under random, time, network and device splits and report the gap for each.

## Is this project for you?

A good fit if you enjoy finding flaws in data and making results others can trust. No research experience is needed: the first month below is a step-by-step plan.

- **Before you start**
  Python, pandas and scikit-learn.

- **What you need**
  A laptop. Router-class hardware comes in at the end, to time the final model.

- **Data**
  Public IoT flows (CICIoT2023 or TON_IoT).

## Project brief

- **Goal**
  An audit tool that flags shortcut fields in traffic datasets, re-measured accuracy for representative pipelines under honest splits, and a checklist for leak-free IoT benchmarks.

- **Starting argument**
  Fields that describe the capture setup, such as addresses, ports, timestamps and TTL values, explain much of the near-perfect accuracy reported on some public datasets. Accuracy should fall most when the test traffic comes from an unseen network, then from unseen devices, and least for later traffic from the same network.

- **What would prove it wrong**
  If pipelines keep their accuracy under time, network and device splits, the reported scores are honest and the shortcut worry is overstated.

A starting argument is the position the project begins from. The research tests it; it is not a result. The [research questions](https://gkar87.github.io/research/planned-benchmark.html#research-questions) split it into parts, and the [milestones](https://gkar87.github.io/research/planned-benchmark.html#milestones) and [first month](https://gkar87.github.io/research/planned-benchmark.html#start-here) give the steps.

### Key terms

- **Shortcut feature**
  A field that predicts the label in a dataset for a reason that will not hold in real use.

- **Random split**
  Shuffling all rows into train and test; it lets near-identical rows land on both sides.

- **Time, network and device splits**
  Testing on later traffic, on another network, or on devices never seen in training.

- **Data leakage**
  Any way the test set gives away its answers to the model.

- **TTL**
  Time to live: a packet header field that often reveals the operating system or the capture setup.

- **Generalization gap**
  The drop from the score on a random split to the score on an honest split.

### Datasets

- [CICIoT2023 dataset](https://www.unb.ca/cic/datasets/iotdataset-2023.html) IoT attack traffic from a 105-device testbed, 33 attacks. **In this project:** A popular IoT benchmark to audit.
- [TON_IoT datasets](https://research.unsw.edu.au/projects/toniot-datasets) IoT and industrial IoT telemetry and network data with attacks. **In this project:** A second benchmark, to see whether shortcuts are common.

## Background

**

Machine learning on network traffic often learns the wrong thing. A model can score 99% because a field such as an IP address or a timestamp tells it which capture a packet came from, not because it understands the device or the attack. Security researchers have documented such pitfalls across top venues, and the widely used CICIDS2017 dataset turned out to contain labeling and feature-extraction errors.

My group has published device fingerprinting from packet headers (ICISSP 2024) and genetic-algorithm feature selection for incident detection (Electronics 2024). This project turns the same critical eye on that kind of work, our own included, and produces a benchmark that other groups can trust.

*Figure: Packet header fields; fields that identify the capture session rather than the device, such as IP address, port and timestamp, are struck out; data is split by time so the test set comes from later traffic*

Two ideas behind a leak-free benchmark: drop fields that identify the capture rather than the behavior, and test on traffic recorded after the training traffic.

## Research questions

1. Which single fields in CICIoT2023 and TON_IoT predict the label far above chance on their own, while describing the capture setup rather than how the device or attack behaves?

- **Hypothesis**
  Fields that describe the capture setup (addresses, ports, timestamps, TTL artifacts) explain much of the accuracy reported on some public datasets.
- **How we would test it**
  Train a one-field model for every field, flag the fields that score far above chance, and check each flagged field by hand to decide whether it describes the setup or the behavior.

2. By how many points does the accuracy of representative published pipelines fall when a random split is replaced by a time split, an unseen-network split and an unseen-device split?

- **Hypothesis**
  Accuracy falls most for unseen networks, then unseen devices, and least for later traffic from the same network.
- **How we would test it**
  Re-run representative pipelines under random, time, network and device splits with the same tuning budget, and report the gap for each split.

3. Using only the features that pass the audit, how close does a model come to the original accuracy on the honest splits, and does it fit the memory and latency of a home or campus gateway?

- **Hypothesis**
  A small set of protocol-behavior features survives the audit and fits on a home or campus gateway.
- **How we would test it**
  Select features on audited data only, then measure accuracy, latency and memory on router-class hardware.

### Expected contributions

- An audit tool that flags shortcut fields in traffic datasets.
- Re-measured accuracy for representative pipelines under honest splits.
- A checklist for building leak-free IoT traffic benchmarks.

## Milestones

One semester in four checkpoints. Each has something to show and a plain test for when it is done.

1. Weeks 1–2 **Reproduce**

  - One published-style pipeline reproduced on CICIoT2023 with a random split.

Done when your accuracy is within a few points of what the paper reports.

2. Weeks 3–6 **Audit**

  - The shortcut audit run on two datasets, with every flagged field explained.

Done when each flagged field has a one-line reason it leaks (an address, a time, a tool artifact).

3. Weeks 7–10 **Honest splits**

  - Accuracy under time, network and device splits for three pipelines.

Done when one table shows the drop from random to honest splits for each pipeline.

4. Weeks 11–15 **Paper draft**

  - A paper draft, the audit tool and a short checklist for dataset builders.

Done when someone else can run the audit on a new dataset from the README alone.

## Approach, step by step

**

1. **Reproduce** Re-run our fingerprinting and feature-selection pipelines on public datasets.
2. **Audit** Search for shortcut features with ablation and simple one-feature models.
3. **Re-split** Evaluate with time-based, network-based and device-based splits.
4. **Rebuild** Select features again under the strict protocol and size a gateway model.
5. **Release** Publish the protocol, code and cleaned splits for others to use.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

This project stress-tests the fingerprints themselves: what is the model really learning?

### If it works

Others get a benchmark they can trust, and the field gets a clear account of how much reported accuracy came from shortcuts.

### Where it could fail

- Removing every shortcut may also remove real signal and make the task look harder than it is.
- Some public datasets lack the metadata needed to split cleanly by time or by device.

### How we will know

The accuracy of standard models before and after leak removal, on the same data, with the splits published.

## Head start

Work done before the first student joins, so you start from running code and a short reading list.

### Starter code

Trains a classifier with a random split and with a split by capture, and flags features that predict the capture better than the attack: the usual shortcut suspects.

**Real data:** CICIoT2023 or TON_IoT flows, with a column that says which capture each flow came from.

[Download planned-benchmark.py](https://gkar87.github.io/research/code/planned-benchmark.py)

One Python file; the instructions are at the top. Without real data it runs on a built-in synthetic sample. That checks your setup; the numbers it prints are not results.

### First open questions

- Which columns of your dataset identify the capture session rather than behavior?
- How large is the gap between random-split and group-split accuracy on it?

### Recent work

1. Errors in the CICIDS2017 dataset and the significant differences in detection performances it makes

M. Lanvin, P.-F. Gimenez, Y. Han, F. Majorczyk, L. Mé, É. Totel

CRiSIS 2022 (LNCS, 2023)

Shows how dataset errors alone change reported accuracy.

[Read](https://doi.org/10.1007/978-3-031-31108-6_2)

2. The sweet danger of sugar: debunking representation learning for encrypted traffic classification

Zhao, Dettori, Boffa, Vassio, Mellia

ACM SIGCOMM, 2025

Strong reported results that fall apart under honest splits.

[Read](https://doi.org/10.1145/3718958.3750498)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** Evidence of how much a random split inflates IoT traffic classifier scores, and which fields leak the answer.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Read about pitfalls**

  - Read the papers below, especially the dos and don'ts of machine learning in security.
  - List the pitfalls that apply to traffic classification (data snooping, spurious correlations, unfair splits).

You are done when your list has one example of each pitfall you could test on CICIoT2023.

2. Step 2 · Weeks 2 and 3 **Train with two splits**

  - Load CICIoT2023 and train the same classifier twice: once with a random split, once with a split by time or by capture.
  - Report accuracy and macro F1 for both, over several runs.

You are done when one table shows the drop from the random split to the honest split.

3. Step 3 · Week 4 **Find the leaks**

  - Drop fields that identify the capture rather than the device (addresses, timestamps, flow IDs) and retrain.
  - Measure the change under both splits.

You are done when you can name the fields that inflated the score and by how much.

### Tools and data

- [CICIoT2023 dataset](https://www.unb.ca/cic/datasets/iotdataset-2023.html) IoT attack traffic from a 105-device testbed, 33 attacks.
- [TON_IoT datasets](https://research.unsw.edu.au/projects/toniot-datasets) IoT and industrial IoT telemetry and network data with attacks.
- [scikit-learn](https://scikit-learn.org/stable/getting_started.html) Classical machine learning, pipelines and cross-validation.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Skills you will use and learn

- Python, pandas, scikit-learn
- Wireshark and Scapy
- Experiment design
- Feature selection
- Reproducible research

## Papers to read first

1. Outside the closed world: On using machine learning for network intrusion detection

R. Sommer, V. Paxson

IEEE Symposium on Security and Privacy, 2010

The classic argument for why intrusion detection is harder for ML than it looks.

[Read](https://doi.org/10.1109/SP.2010.25)

2. Dos and don'ts of machine learning in computer security

D. Arp, E. Quiring, F. Pendlebury, A. Warnecke, F. Pierazzi, C. Wressnegger, L. Cavallaro, K. Rieck

USENIX Security Symposium, 2022

A checklist of pitfalls, with evidence that they are common.

[Read](https://www.usenix.org/conference/usenixsecurity22/presentation/arp)

3. Troubleshooting an intrusion detection dataset: the CICIDS2017 case study

G. Engelen, V. Rimmer, W. Joosen

IEEE Security and Privacy Workshops, 2021

What went wrong inside a dataset everyone uses.

[Read](https://doi.org/10.1109/SPW53761.2021.00009)

4. Toward generating a new intrusion detection dataset and intrusion traffic characterization

I. Sharafaldin, A. Habibi Lashkari, A. A. Ghorbani

ICISSP, 2018

The CICIDS2017 paper itself, to read alongside the critique.

[Read](https://doi.org/10.5220/0006639801080116)

5. N-BaIoT: Network-based detection of IoT botnet attacks using deep autoencoders

Y. Meidan, M. Bohadana, Y. Mathov, Y. Mirsky, A. Shabtai, D. Breitenbacher, Y. Elovici

IEEE Pervasive Computing, 2018

A widely used IoT botnet dataset that the benchmark will cover.

[Read](https://doi.org/10.1109/MPRV.2018.03367731)

6. Comparative analysis of feature selection algorithms for automated IoT device fingerprinting

A. Aksoy, S. Varma, G. Moorthy, E. Pan, **G. Kar**

ICISSP, 2024

Our own fingerprinting pipeline, the first one to audit.

[Read](https://doi.org/10.5220/0012379100003648)

## Interested?

No student has started this project yet. If you are a UCM graduate student, or will be soon, and it fits your interests, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu) with your CV, the project's name and a few lines on which research question you would start with. Reading two of the papers on this page first will make that conversation much better.

- **You start with a plan.** The first-month steps, milestones and starter code on this page are ready before you arrive.
- **Students lead the papers.** Four of the six M.Sc. theses I have supervised became journal articles with the student as lead author.
- **No research experience needed.** Python and curiosity are enough to start, and the department's graduate assistantships are open to you after your first semester.

[Email me](mailto:kar@ucmo.edu?subject=Open%20project%3A%20Leak-free%20benchmarks%20for%20IoT%20traffic%20classifiers) [How joining my group works](https://gkar87.github.io/join.html) [All open projects](https://gkar87.github.io/join.html#projects)

## More in IoT device identity

[Published work IoT device identity and network incidents](https://gkar87.github.io/research/iot-identity.html) [Open project Naming the app without reading the traffic](https://gkar87.github.io/research/planned-encrypted.html) [Open project Telling radios apart by their imperfections](https://gkar87.github.io/research/planned-rf.html) [Open project Is the Internet of Things ready for post-quantum cryptography?](https://gkar87.github.io/research/planned-pqc.html)

- **Shares a question with other areas** [Explain it, then try to break it](https://gkar87.github.io/research.html#t-explain)
- **Background to read first** [Study guide: IoT device identity](https://gkar87.github.io/study.html#iot)
