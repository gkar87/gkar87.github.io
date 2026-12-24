# Intrusion detection that fits on the device

> Most IoT devices cannot run a full intrusion detector. An open project shrinking detectors to fit a microcontroller and measuring the accuracy cost.

Source: https://gkar87.github.io/research/planned-tinyml.html (this is a plain-text copy of that page for AI assistants and readers).

[Open projects](https://gkar87.github.io/join.html#projects) / Intrusion detection that fits on the device

Open project · Intrusion detection

Most IoT devices cannot run a full intrusion detector. This project shrinks detectors until they run on a microcontroller, and measures what accuracy that costs.

- Open to new graduate students
- Needs a microcontroller board
- Public data
- Starter code

[Try the demo](https://gkar87.github.io/research/planned-tinyml.html#live-tiny)

[Interested in this project? How to start →](https://gkar87.github.io/research/planned-tinyml.html#interested)

## The question

How small can an intrusion detector get before it stops working, and can it run on a microcontroller?

## Why it matters

Most IoT devices cannot run a full detector, and one on the device keeps working even when the gateway is bypassed.

## How we will test it

Compress detectors step by step, plot detection rate and false alarms against model size, and compare model families on a microcontroller by energy per inference.

## Is this project for you?

A good fit if you enjoy embedded systems, small models and measuring energy. No research experience is needed: the first month below is a step-by-step plan.

- **Before you start**
  Python, and some C or the willingness to learn it for the microcontroller.

- **What you need**
  A laptop and a microcontroller board.

- **Data**
  Public IoT network data (TON_IoT).

## Project brief

- **Goal**
  Intrusion detectors compressed to microcontroller size with code, accuracy per kilobyte and per millijoule across model families, and an update rule that keeps learning without being poisoned.

- **Starting argument**
  A detector on packet-header features should keep its detection rate down to a few kilobytes, and quantization should cost less than pruning. Small trees should give the best accuracy per kilobyte; tiny networks should win only when timing patterns matter. Unguarded on-device learning can be poisoned by a slow attack, and gating updates on confidence should prevent most of it.

- **What would prove it wrong**
  If accuracy falls off well before the model fits a microcontroller, on-device detection needs a different approach.

A starting argument is the position the project begins from. The research tests it; it is not a result. The [research questions](https://gkar87.github.io/research/planned-tinyml.html#research-questions) split it into parts, and the [milestones](https://gkar87.github.io/research/planned-tinyml.html#milestones) and [first month](https://gkar87.github.io/research/planned-tinyml.html#start-here) give the steps.

### Key terms

- **TinyML**
  Machine learning on microcontrollers with kilobytes of memory and milliwatts of power.

- **Microcontroller**
  A small, cheap processor with its own memory, found in most IoT devices.

- **Quantization**
  Storing model weights with fewer bits, for example 8-bit integers instead of 32-bit floats.

- **Pruning**
  Removing weights or features that contribute little.

- **Energy per inference**
  How much energy one prediction takes, measured in millijoules.

- **Poisoning**
  Feeding a learning system crafted data so that it learns to accept an attack.

### Datasets

- [TON_IoT datasets](https://research.unsw.edu.au/projects/toniot-datasets) IoT and industrial IoT telemetry and network data with attacks. **In this project:** IoT network data with attacks to train and shrink the detector.

## Background

**

My group identifies IoT devices and attacks from packet headers alone, which keeps the input small. Today such detectors run on a server or gateway. Running them on the device itself, or on a cheap board beside it, would catch attacks even when the gateway is bypassed and would keep traffic data local. TinyML techniques such as pruning and 8-bit quantization now fit useful models into a few hundred kilobytes, but security detectors have their own needs: few false alarms, and robustness to traffic the model has not seen.

*Figure: A large intrusion-detection model is pruned and quantized into a small one that fits on a microcontroller inside an IoT camera; network packets stream into the device and are checked on the spot*

Shrink a detector until it fits on a microcontroller, then check packets on the spot. Illustration.

## Research questions

1. On TON_IoT, what is the smallest size to which feature selection, pruning and quantization can shrink a packet-header detector while its detection rate and false-alarm rate stay within a margin of the full model fixed in advance?

- **Hypothesis**
  Header-level detectors keep their detection rate down to a few kilobytes, and quantization costs less than pruning.
- **How we would test it**
  Compress step by step and plot detection rate and false alarms against model size on fixed test sets.

2. At the same memory budget on a microcontroller, which family (small trees, tiny neural networks or autoencoders) gives the highest detection rate per kilobyte and per millijoule?

- **Hypothesis**
  Small trees give the best accuracy per kilobyte on header features; tiny networks win only when timing patterns matter.
- **How we would test it**
  Compare families at matched memory budgets on a microcontroller, measuring energy per inference.

3. Under a slow poisoning attack during on-device learning, how long does an unguarded update rule take to start missing the attack, and does gating updates on confidence prevent it?

- **Hypothesis**
  Unguarded online updates can be poisoned by a slow attack; gating updates on confidence prevents most of it.
- **How we would test it**
  Simulate slow poisoning during online learning and compare gated and ungated update rules.

### Expected contributions

- Detectors compressed to microcontroller size, with code.
- Accuracy per kilobyte and per millijoule across model families.
- An update rule that keeps learning without being poisoned.

## Milestones

One semester in four checkpoints. Each has something to show and a plain test for when it is done.

1. Weeks 1–2 **Baseline**

  - A full-size detector and the 8-bit version, with accuracy and size for both.

Done when you know how much accuracy quantization alone costs.

2. Weeks 3–6 **Compress**

  - Feature selection, pruning and three model families, accuracy per kilobyte.

Done when one chart plots accuracy against model size for every family.

3. Weeks 7–10 **On the board**

  - The best two models running on a microcontroller, with latency and energy measured.

Done when the board classifies replayed traffic and you have per-packet timings.

4. Weeks 11–15 **Paper draft**

  - A paper draft and the deployable models.

Done when someone else can flash the board from the README.

## Approach, step by step

**

1. **Baseline** Train detectors on public IoT attack datasets with our feature selection pipeline.
2. **Compress** Prune, quantize to 8 bits and distill into small models.
3. **Deploy** Run them on boards such as an ESP32 or an Arm Cortex-M with TensorFlow Lite Micro.
4. **Measure** Accuracy, false alarms, memory, latency and energy on the board.
5. **Report** An accuracy-per-kilobyte table that others can reproduce.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

The same detector, made small enough to run on the device it protects.

### If it works

Even small networks get intrusion detection that runs on the devices themselves.

### Where it could fail

- Compression can hide a drop in accuracy on rare attacks, which are often the ones that matter.
- Microcontrollers differ widely, so results on one board may not transfer.

### How we will know

Accuracy for each attack class, plus memory, energy and latency on real microcontrollers.

## Head start

Work done before the first student joins, so you start from running code and a short reading list.

### Starter code

Trains a small network on packet-header features, quantizes it to 8-bit integers, and compares accuracy and size before and after.

**Real data:** TON_IoT network data.

[Download planned-tinyml.py](https://gkar87.github.io/research/code/planned-tinyml.py)

One Python file; the instructions are at the top. Without real data it runs on a built-in synthetic sample. That checks your setup; the numbers it prints are not results.

### First open questions

- How small can the network get before accuracy drops by more than one point?
- Does 8-bit quantization cost anything at that size?

### Recent work

1. Reliable federated TinyML deployment for IoT security

Park, Bae, Ramachandran Prabhu, Saha, Li

arXiv preprint, 2026

Recent work on keeping tiny on-device detectors up to date.

[Read](https://arxiv.org/abs/2609.27202)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** An intrusion detector small enough for a microcontroller, with measured accuracy and memory before and after shrinking it.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Read the papers**

  - Read the papers below.
  - Note the memory and speed limits of the boards they use.

You are done when you know the memory budget your model must fit.

2. Step 2 · Weeks 2 and 3 **Train a small model**

  - Train a small detector in PyTorch on TON_IoT network data.
  - Count its weights and estimate its size in memory.

You are done when your model trains from one script and prints accuracy and size.

3. Step 3 · Week 4 **Shrink and deploy**

  - Quantize the model to 8 bits and measure the accuracy change.
  - Deploy it to a microcontroller board with Edge Impulse and record accuracy, memory and time per prediction on the board.

You are done when one table compares full-size, quantized, and on-board results.

### Tools and data

- [Edge Impulse documentation](https://docs.edgeimpulse.com/) Train and deploy small models to microcontrollers.
- [PyTorch](https://pytorch.org/get-started/locally/) Deep learning framework.
- [TON_IoT datasets](https://research.unsw.edu.au/projects/toniot-datasets) IoT and industrial IoT telemetry and network data with attacks.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Skills you will use and learn

- Python, scikit-learn, TensorFlow
- TensorFlow Lite Micro
- C on microcontrollers
- Network traffic features
- Energy and latency measurement

## Papers to read first

1. Kitsune: an ensemble of autoencoders for online network intrusion detection

Y. Mirsky, T. Doitshman, Y. Elovici, A. Shabtai

NDSS, 2018

A lightweight online detector designed to run near the network edge.

[Read](https://doi.org/10.14722/ndss.2018.23204)

2. N-BaIoT: Network-based detection of IoT botnet attacks using deep autoencoders

Y. Meidan, M. Bohadana, Y. Mathov, Y. Mirsky, A. Shabtai, D. Breitenbacher, Y. Elovici

IEEE Pervasive Computing, 2018

A widely used IoT botnet dataset to start from.

[Read](https://doi.org/10.1109/MPRV.2018.03367731)

3. Deep compression: compressing deep neural networks with pruning, trained quantization and Huffman coding

S. Han, H. Mao, W. J. Dally

ICLR, 2016

The classic recipe for making models small.

[Read](https://arxiv.org/abs/1510.00149)

4. Quantization and training of neural networks for efficient integer-arithmetic-only inference

B. Jacob, S. Kligys, B. Chen, M. Zhu, M. Tang, A. Howard, H. Adam, D. Kalenichenko

IEEE/CVF CVPR, 2018

The 8-bit integer approach behind most microcontroller deployments.

[Read](https://doi.org/10.1109/CVPR.2018.00286)

5. MCUNet: tiny deep learning on IoT devices

J. Lin, W.-M. Chen, Y. Lin, J. Cohn, C. Gan, S. Han

NeurIPS, 2020

Shows how far careful design can push models on microcontrollers.

[Read](https://arxiv.org/abs/2007.10319)

6. MLPerf Tiny benchmark

C. Banbury, V. J. Reddi, P. Torelli, et al.

arXiv preprint, 2021

How to measure accuracy, latency and energy fairly on tiny devices.

[Read](https://arxiv.org/abs/2106.07597)

7. Comparative analysis of feature selection algorithms for automated IoT device fingerprinting

A. Aksoy, S. Varma, G. Moorthy, E. Pan, **G. Kar**

ICISSP, 2024

Our header-only features, a natural fit for tiny models.

[Read](https://doi.org/10.5220/0012379100003648)

## Interested?

No student has started this project yet. If you are a UCM graduate student, or will be soon, and it fits your interests, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu) with your CV, the project's name and a few lines on which research question you would start with. Reading two of the papers on this page first will make that conversation much better.

- **You start with a plan.** The first-month steps, milestones and starter code on this page are ready before you arrive.
- **Students lead the papers.** Four of the six M.Sc. theses I have supervised became journal articles with the student as lead author.
- **No research experience needed.** Python and curiosity are enough to start, and the department's graduate assistantships are open to you after your first semester.

[Email me](mailto:kar@ucmo.edu?subject=Open%20project%3A%20Intrusion%20detection%20that%20fits%20on%20the%20device) [How joining my group works](https://gkar87.github.io/join.html) [All open projects](https://gkar87.github.io/join.html#projects)

## More in intrusion detection

[Published work Hybrid quantum-classical intrusion detection](https://gkar87.github.io/research/quantum-ids.html) [Published work Quantum machine learning for Raman spectroscopy](https://gkar87.github.io/research/quantum-spectra.html) [Open project Does a quantum layer really help? Honest benchmarks for quantum intrusion detection](https://gkar87.github.io/research/planned-quantum.html) [Open project Explanations you can check: explainable intrusion and malware detection](https://gkar87.github.io/research/planned-xai.html)

- **Shares a question with other areas** [Small enough for the device](https://gkar87.github.io/research.html#t-small)
- **Background to read first** [Study guide: intrusion detection](https://gkar87.github.io/study.html#detection)
