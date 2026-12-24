# Naming the app without reading the traffic

> Encryption hides what is inside a packet, but not its size, timing or direction. How much does that metadata reveal, and how can networks use or hide it?

Source: https://gkar87.github.io/research/planned-encrypted.html (this is a plain-text copy of that page for AI assistants and readers).

[Open projects](https://gkar87.github.io/join.html#projects) / Naming the app without reading the traffic

Open project · IoT device identity

Encryption hides what is inside a packet, but not its size, its timing or its direction. This project asks how much that metadata reveals, how to use it to manage and secure networks without decrypting anything, and how to protect users from the same leak.

- Open to new graduate students
- A laptop is enough
- Public data
- Starter code

[Try the demo](https://gkar87.github.io/research/planned-encrypted.html#live-flows)

[Interested in this project? How to start →](https://gkar87.github.io/research/planned-encrypted.html#interested)

## The question

How much do packet sizes and timing reveal about the app behind encrypted traffic, and how can users be protected?

## Why it matters

Operators need to manage networks without breaking encryption, and the same metadata is a privacy risk for users.

## How we will test it

Evolve small feature sets on labeled encrypted captures, compare classical models with fine-tuned language models, and measure what padding and timing defenses cost.

## Is this project for you?

A good fit if you enjoy network traffic, privacy and feature selection. No research experience is needed: the first month below is a step-by-step plan.

- **Before you start**
  Python and scikit-learn. Wireshark basics help.

- **What you need**
  A laptop.

- **Data**
  Public encrypted traffic (ISCX VPN-nonVPN).

## Project brief

- **Goal**
  A traffic classifier that never decrypts payloads, built on a small evolved feature set, an explanation-based audit of what it relies on, and a measured privacy-versus-overhead trade-off for padding and shaping defenses.

- **Starting argument**
  Encryption hides what is said, not how much or when. A small set of packet-size and timing features should identify most apps, as feature selection did for device fingerprints. Padding alone should leave timing leaks, and only combined defenses should cut accuracy sharply, at a cost in bandwidth and delay.

- **What would prove it wrong**
  If sizes and timing alone cannot identify apps reliably, the privacy risk is smaller than argued; if padding alone stops the classifier, the combined defenses are not needed.

A starting argument is the position the project begins from. The research tests it; it is not a result. The [research questions](https://gkar87.github.io/research/planned-encrypted.html#research-questions) split it into parts, and the [milestones](https://gkar87.github.io/research/planned-encrypted.html#milestones) and [first month](https://gkar87.github.io/research/planned-encrypted.html#start-here) give the steps.

### Key terms

- **Encrypted traffic classification**
  Naming the app or service behind traffic without reading its contents.

- **Metadata**
  What remains visible under encryption: packet sizes, timing, direction and handshake fields.

- **Genetic algorithm**
  A search that evolves feature sets by keeping and mixing the best ones, as in our incident identification work.

- **Padding**
  Adding bytes so packets look the same size.

- **Traffic shaping**
  Changing when packets are sent to hide timing patterns.

- **VPN**
  A virtual private network that wraps all traffic in one encrypted tunnel.

### Datasets

- [ISCX VPN-nonVPN dataset](https://www.unb.ca/cic/datasets/vpn.html) Labeled encrypted traffic across application categories. **In this project:** Labeled encrypted traffic across app categories, with and without a VPN.

## Background

**

Almost all traffic is now encrypted. Network operators still need to know which applications and devices are on their network to manage and secure it, and they should not have to break encryption to find out. The same metadata that helps them is also a privacy risk: earlier work has shown that packet sizes and timing can identify apps and websites behind encryption.

My group already identifies IoT devices from single packet headers (ICISSP 2024) and evolves compact feature sets with a genetic algorithm (Electronics 2024). This project extends that line to encrypted flows, adding explainable AI and language models fine-tuned on traffic, and it studies defenses as seriously as attacks.

## Research questions

1. On ISCX VPN-nonVPN, how few packet-size, timing and direction features does evolutionary selection need to match the accuracy of a model that uses every feature?

- **Hypothesis**
  A small, evolved subset of size and timing features identifies most apps, as feature selection did for device fingerprints.
- **How we would test it**
  Run evolutionary feature selection on labeled encrypted captures and compare accuracy and feature count with using every feature.

2. On apps held out of training, does a language model fine-tuned on packet sequences classify traffic more accurately than classical and sequence models, and at what cost in training and inference time?

- **Hypothesis**
  Fine-tuned language models help most on apps not seen in training, at a much higher compute cost; explanations show which flow traits each model relies on.
- **How we would test it**
  Compare the three kinds of model on the same split with some apps held out, and audit each model's top features with explanations.

3. After the classifier is retrained on defended traffic, how much do padding, timing changes and their combination lower its accuracy, and what does each add in bandwidth and delay?

- **Hypothesis**
  Padding alone leaves timing leaks; combined defenses cut accuracy sharply but cost bandwidth and delay.
- **How we would test it**
  Apply each defense to captured traffic, retrain the classifier on defended traffic, and report accuracy against overhead.

### Expected contributions

- A traffic classifier that never decrypts payloads, built on evolved features.
- An explanation-based audit of what such classifiers rely on.
- A measured privacy-versus-overhead trade-off for padding and shaping defenses.

## Milestones

One semester in four checkpoints. Each has something to show and a plain test for when it is done.

1. Weeks 1–2 **Baseline**

  - An app classifier on ISCX VPN-nonVPN with an honest split by capture.

Done when you report accuracy for random and capture splits.

2. Weeks 3–6 **Fewest features**

  - The smallest feature set that keeps accuracy, with explanations of what it uses.

Done when you can name the five features doing most of the work.

3. Weeks 7–10 **Defenses**

  - Padding and timing defenses, with accuracy left against bytes and delay added.

Done when one chart plots privacy against overhead for each defense.

4. Weeks 11–15 **Paper draft**

  - A paper draft and the feature pipeline.

Done when the pipeline runs on a new capture with one command.

## Approach, step by step

**

1. **Capture** Record labeled encrypted traffic from phones, laptops and IoT devices in a lab network we control.
2. **Extract** Turn each flow into sizes, timing, direction and handshake fields; never read payloads.
3. **Evolve** Select compact feature sets with a genetic algorithm, as in our incident-identification work.
4. **Model and explain** Compare classical models, sequence models and fine-tuned language models, and audit each with explanations.
5. **Defend** Apply padding and shaping, retrain the classifier, and measure accuracy against overhead.

Only traffic from our own lab devices or from public datasets is used. The project never decrypts other people's traffic.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

Sizes, timing and direction of encrypted packets are the signal.

### If it works

Networks can be managed and secured from metadata alone, and users can be protected from the same leak.

### Where it could fail

- Padding and newer protocols may hide most of the signal.
- The same methods could be used for surveillance, so defenses are part of the project.

### How we will know

Identification accuracy from encrypted flows, with and without padding defenses, and the bandwidth each defense costs.

## Head start

Work done before the first student joins, so you start from running code and a short reading list.

### Starter code

Turns each encrypted flow into size, timing and direction features, names the app, and tests a padding defense to see how much it hides and what it costs in bytes.

**Real data:** ISCX VPN-nonVPN, one row per packet with a flow id and label.

[Download planned-encrypted.py](https://gkar87.github.io/research/code/planned-encrypted.py)

One Python file; the instructions are at the top. Without real data it runs on a built-in synthetic sample. That checks your setup; the numbers it prints are not results.

### First open questions

- Which feature group (sizes, timing, direction) carries most of the accuracy?
- Which bucket size halves accuracy, and at what byte overhead?

### Recent work

1. The sweet danger of sugar: debunking representation learning for encrypted traffic classification

Zhao, Dettori, Boffa, Vassio, Mellia

ACM SIGCOMM, 2025

Strong reported results that fall apart under honest splits.

[Read](https://doi.org/10.1145/3718958.3750498)

2. I still see you: why existing IoT traffic reshaping fails

Wang, Yu, Li, Chen

EWSN, 2024

Why padding and shaping defenses leak more than expected.

[Read](https://arxiv.org/abs/2406.10358)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** An encrypted-traffic classifier built from sizes and timing only, and a measured cost for padding that defeats it.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Read the papers**

  - Read the papers below.
  - List the features each attack uses: packet sizes, timing, direction, or bursts.

You are done when your list covers every paper.

2. Step 2 · Week 2 **Turn flows into features**

  - Download the ISCX VPN-nonVPN data.
  - Split it into flows and compute, per flow, packet sizes, inter-arrival times and directions.

You are done when you have one feature table, one row per flow, with its application label.

3. Step 3 · Weeks 3 and 4 **Classify, then defend**

  - Train a nearest-profile classifier and report accuracy per application category.
  - Pad packets to fixed sizes (or add dummy packets), retrain, and measure both the new accuracy and the extra bytes sent.

You are done when one chart shows accuracy against padding overhead.

### Tools and data

- [ISCX VPN-nonVPN dataset](https://www.unb.ca/cic/datasets/vpn.html) Labeled encrypted traffic across application categories.
- [Wireshark documentation](https://www.wireshark.org/docs/) The standard packet analyzer.
- [Hugging Face Transformers](https://huggingface.co/docs/transformers/index) Library for pre-trained language and sequence models.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Skills you will use and learn

- Python
- Network traffic analysis (Wireshark, flow tools)
- Machine learning
- Genetic algorithms
- Explainable AI
- Transformers, optional

## Papers to read first

1. AppScanner: Automatic fingerprinting of smartphone apps from encrypted network traffic

V. F. Taylor, R. Spolaor, M. Conti, I. Martinovic

IEEE EuroS&P, 2016

App identification from encrypted flows without payloads: the starting point.

[Read](https://doi.org/10.1109/EuroSP.2016.40)

2. Peek-a-Boo, I still see you: Why efficient traffic analysis countermeasures fail

K. P. Dyer, S. E. Coull, T. Ristenpart, T. Shrimpton

IEEE Symposium on Security and Privacy, 2012

Why cheap padding defenses fail against coarse features.

[Read](https://doi.org/10.1109/SP.2012.28)

3. Deep fingerprinting: Undermining website fingerprinting defenses with deep learning

P. Sirinam, M. Imani, M. Juarez, M. Wright

ACM CCS, 2018

Deep learning against defended traffic, the bar any defense must clear.

[Read](https://doi.org/10.1145/3243734.3243768)

4. ET-BERT: A contextualized datagram representation with pre-training transformers for encrypted traffic classification

X. Lin, G. Xiong, G. Gou, Z. Li, J. Shi, J. Yu

The Web Conference (WWW), 2022

Pre-trained transformers for encrypted traffic, the language-model side of this project.

[Read](https://doi.org/10.1145/3485447.3512217)

5. Automated network incident identification through genetic algorithm-driven feature selection

A. Aksoy, L. Valle, **G. Kar**

Electronics, 2024

Our evolutionary feature selection, which this project reuses.

[Read](https://doi.org/10.3390/electronics13020293)

6. Comparative analysis of feature selection algorithms for automated IoT device fingerprinting

A. Aksoy, S. Varma, G. Moorthy, E. Pan, **G. Kar**

ICISSP, 2024

Our single-packet device fingerprints.

[Read](https://doi.org/10.5220/0012379100003648)

## Interested?

No student has started this project yet. If you are a UCM graduate student, or will be soon, and it fits your interests, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu) with your CV, the project's name and a few lines on which research question you would start with. Reading two of the papers on this page first will make that conversation much better.

- **You start with a plan.** The first-month steps, milestones and starter code on this page are ready before you arrive.
- **Students lead the papers.** Four of the six M.Sc. theses I have supervised became journal articles with the student as lead author.
- **No research experience needed.** Python and curiosity are enough to start, and the department's graduate assistantships are open to you after your first semester.

[Email me](mailto:kar@ucmo.edu?subject=Open%20project%3A%20Naming%20the%20app%20without%20reading%20the%20traffic) [How joining my group works](https://gkar87.github.io/join.html) [All open projects](https://gkar87.github.io/join.html#projects)

## More in IoT device identity

[Published work IoT device identity and network incidents](https://gkar87.github.io/research/iot-identity.html) [Open project Leak-free benchmarks for IoT traffic classifiers](https://gkar87.github.io/research/planned-benchmark.html) [Open project Telling radios apart by their imperfections](https://gkar87.github.io/research/planned-rf.html) [Open project Is the Internet of Things ready for post-quantum cryptography?](https://gkar87.github.io/research/planned-pqc.html)

- **Shares a question with other areas** [What signals give away](https://gkar87.github.io/research.html#t-signals) [Language models as tools and targets](https://gkar87.github.io/research.html#t-language)
- **Background to read first** [Study guide: IoT device identity](https://gkar87.github.io/study.html#iot)
