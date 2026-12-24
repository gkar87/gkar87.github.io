# Does a quantum layer help intrusion detection?

> Quantum-classical intrusion detectors look strong in simulation. How much comes from the quantum layer, and what survives on real quantum hardware?

Source: https://gkar87.github.io/research/planned-quantum.html (this is a plain-text copy of that page for AI assistants and readers).

[Open projects](https://gkar87.github.io/join.html#projects) / Does a quantum layer really help? Honest benchmarks for quantum intrusion detection

Open project · Intrusion detection

Hybrid quantum-classical models have reported strong intrusion-detection results in simulation. This project asks which part of that comes from the quantum layer, and what survives on real quantum hardware.

- Open to new graduate students
- A laptop is enough to start
- Public data
- Starter code

[Try the demo](https://gkar87.github.io/research/planned-quantum.html#live-ci)

[Interested in this project? How to start →](https://gkar87.github.io/research/planned-quantum.html#interested)

## The question

Does a quantum layer really improve intrusion detection, and what survives on real quantum hardware?

## Why it matters

A large 2024 benchmark found classical models often beat quantum classifiers on small tasks, so a quantum security result has to clear a high bar.

## How we will test it

Compare quantum layers with classical twins of the same size over many random seeds, then run the same circuits on a noisy simulator and on a quantum processor.

## Is this project for you?

A good fit if you enjoy quantum computing, fair experiments and statistics. No research experience is needed: the first month below is a step-by-step plan.

- **Before you start**
  Python and linear algebra (vectors and matrices). PennyLane or Qiskit is learned in the project.

- **What you need**
  A laptop. Circuits run in a simulator first; quantum hardware runs come later.

- **Data**
  Public network flows (CIC-IDS2017 or CICIoT2023), reduced to a few features.

## Project brief

- **Goal**
  A fair comparison protocol for quantum and classical detectors with matched budgets and statistics, an open benchmark that runs on simulators and real hardware, and guidance on when a quantum layer is worth its cost.

- **Starting argument**
  Once model size, tuning budget and preprocessing are matched, most of the gap between a quantum layer and its classical twin should fall within test-set noise. The data encoding should matter more than depth, and shallow circuits should keep most of their accuracy on real hardware, at a cost that rules out frequent retraining.

- **What would prove it wrong**
  If a quantum layer beats a matched classical twin by more than the noise across many seeds, the argument is wrong, and that would be a result worth reporting.

A starting argument is the position the project begins from. The research tests it; it is not a result. The [research questions](https://gkar87.github.io/research/planned-quantum.html#research-questions) split it into parts, and the [milestones](https://gkar87.github.io/research/planned-quantum.html#milestones) and [first month](https://gkar87.github.io/research/planned-quantum.html#start-here) give the steps.

### Key terms

- **Hybrid model**
  A neural network with a small quantum circuit as one of its layers.

- **Classical twin**
  A classical layer with the same number of parameters and tuning budget, used as the fair comparison.

- **Encoding**
  How classical features are turned into qubit states, for example as rotation angles.

- **Barren plateau**
  A flat training landscape in which gradients vanish, so a deep circuit stops learning.

- **Confidence interval**
  A range that shows how much a score would vary on another sample; overlapping ranges mean no clear winner.

- **Noisy simulator**
  Software that imitates a real quantum processor's errors.

### Datasets

- [CIC-IDS2017 dataset](https://www.unb.ca/cic/datasets/ids-2017.html) Benign and attack network traffic, a common intrusion detection benchmark. **In this project:** Network flows reduced to a few features, so a small circuit can read them.
- [CICIoT2023 dataset](https://www.unb.ca/cic/datasets/iotdataset-2023.html) IoT attack traffic from a 105-device testbed, 33 attacks. **In this project:** A second, IoT-focused check of the same comparison.

## Background

**

Our hybrid quantum-classical framework (EPJ Quantum Technology, 2025) detected DDoS traffic and classified Android malware with high accuracy in simulation, and a 2026 paper I co-authored ran a hybrid model on an IonQ quantum processor. A large 2024 benchmark study found that, on the small tasks it tested, out-of-the-box classical models outperformed the quantum classifiers overall, and that removing entanglement often did not hurt. Those findings set a high bar, and meeting it honestly is what makes a quantum security result credible.

*Figure: The same traffic features go into two models: one with a small quantum circuit layer and one with a classical layer of the same size; the two are compared on simulator and on real quantum hardware*

The core experiment: give a quantum circuit layer and a classical layer with the same number of trainable parameters the same features, then compare them in simulation and on a real quantum processor.

## Research questions

1. On CIC-IDS2017 flows reduced to a few features, does a hybrid quantum layer beat a classical twin with the same parameter count and tuning budget by more than the variation across random seeds?

- **Hypothesis**
  Once size, tuning budget and preprocessing are matched, most of the gap between quantum and classical layers falls within test-set noise.
- **How we would test it**
  Paired comparisons over many random seeds, with confidence intervals and McNemar's test, and the classical twin tuned as hard as the quantum model.

2. At a fixed number of qubits, does changing the data encoding move test accuracy more than changing the circuit depth, and at what depth do gradients become too small to train?

- **Hypothesis**
  The encoding matters more than depth; deeper circuits run into flat training landscapes (barren plateaus) before they help.
- **How we would test it**
  Sweep encodings and depths at two or three qubit counts, and report test accuracy and the variance of gradients during training for every setting.

3. How much of the simulator result survives real hardware noise, and what does a run cost in time and money?

- **Hypothesis**
  Shallow circuits keep most of their simulated accuracy on current hardware, but cost and queue time rule out frequent retraining.
- **How we would test it**
  Run the same trained circuits on an ideal simulator, a noisy simulator and a quantum processor, and report accuracy, shots, wall time and cost.

### Expected contributions

- A fair comparison protocol for quantum and classical detectors, with matched budgets and statistics.
- An open benchmark that runs on simulators and real quantum hardware.
- Practical guidance on when a quantum layer is worth its cost.

## Milestones

One semester in four checkpoints. Each has something to show and a plain test for when it is done.

1. Weeks 1–2 **Reproduce**

  - One result from our EPJ Quantum Technology paper reproduced in simulation.

Done when your number falls inside the spread the paper reports.

2. Weeks 3–6 **Twins**

  - Quantum and classical twins with matched parameters and tuning budget, ten seeds each.

Done when a chart shows both with confidence intervals on two datasets.

3. Weeks 7–10 **Sweep and noise**

  - Encoding, depth and qubit sweeps, then the best setting under a hardware noise model.

Done when you can say which settings matter and how much noise costs.

4. Weeks 11–15 **Paper draft**

  - A paper draft with the comparison protocol, whatever the answer turns out to be.

Done when the draft states plainly where, if anywhere, the quantum layer helped.

## Approach, step by step

**

1. **Reproduce** Rebuild our EPJ QT pipeline and its datasets in PennyLane or Qiskit.
2. **Twin models** Swap the quantum layer for classical layers of equal size; remove entanglement.
3. **Sweep** Vary encodings, depth and qubit count; watch for vanishing gradients.
4. **Add noise** Use hardware noise models, then run the best settings on a cloud QPU.
5. **Report** Accuracy, variance across seeds, wall-clock time and cost.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

Matched hybrid and classical models, run in simulation and on real quantum hardware.

### If it works

A clear answer, whichever way it goes, on whether a quantum layer earns its place in intrusion detection.

### Where it could fail

- A null result is likely, and it is still worth publishing clearly.
- Hardware noise and a small number of runs make comparisons statistically weak.

### How we will know

Matched classical and hybrid models compared with confidence intervals, in simulation and on hardware.

## Head start

Work done before the first student joins, so you start from running code and a short reading list.

### Starter code

Trains a small variational quantum classifier in PennyLane and a classical network with the same number of parameters, over several seeds, and reports both with confidence intervals.

**Real data:** CIC-IDS2017 or CICIoT2023 flows, reduced to a few features.

[Download planned-quantum.py](https://gkar87.github.io/research/code/planned-quantum.py)

One Python file; the instructions are at the top. Without real data it runs on a built-in synthetic sample. That checks your setup; the numbers it prints are not results.

### First open questions

- With matched parameters and tuning, is there any gap between the two at all?
- Does removing the entangling gates change the quantum model's accuracy?

### Recent work

1. How quantum is the advantage? A fair, calibration- and noise-aware benchmark and attribution audit of quantum machine learning for network intrusion detection

Gillani, Baig, Shah, Ali, Siddiqui

arXiv preprint, 2026

The same question this project asks, posed this year.

[Read](https://arxiv.org/abs/2608.18155)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** A hybrid quantum model and its classical twin, compared fairly with confidence intervals.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Read the benchmark study**

  - Read the papers below, including the study that found classical models hard to beat.
  - Write down the rules that study used to make comparisons fair.

You are done when your rules list is short enough to check against any paper.

2. Step 2 · Weeks 2 and 3 **Build both models**

  - Rebuild one hybrid model in PennyLane on CIC-IDS2017 features.
  - Build a classical twin with the same number of trainable parameters and the same preprocessing.

You are done when both models train from one script and print their parameter counts.

3. Step 3 · Week 4 **Compare honestly**

  - Run both over repeated random splits (at least five) with fixed seeds.
  - Report mean scores with confidence intervals, plus training time for each.

You are done when one table shows whether the quantum model is better, worse or not distinguishable.

### Tools and data

- [PennyLane](https://pennylane.ai/qml/) Quantum machine learning tutorials and library.
- [Qiskit and IBM Quantum documentation](https://quantum.cloud.ibm.com/docs/en/guides) Build and run circuits on simulators and IBM hardware.
- [CIC-IDS2017 dataset](https://www.unb.ca/cic/datasets/ids-2017.html) Benign and attack network traffic, a common intrusion detection benchmark.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Skills you will use and learn

- Python, PyTorch
- PennyLane or Qiskit
- Linear algebra
- Experiment design and statistics
- Network security datasets

## Papers to read first

1. Supervised learning with quantum-enhanced feature spaces

V. Havlíček, A. D. Córcoles, K. Temme, A. W. Harrow, A. Kandala, J. M. Chow, J. M. Gambetta

Nature, 2019

The paper that started quantum kernel and feature-map classifiers on real hardware.

[Read](https://doi.org/10.1038/s41586-019-0980-2)

2. Quanvolutional neural networks: powering image recognition with quantum circuits

M. Henderson, S. Shakya, S. Pradhan, T. Cook

Quantum Machine Intelligence, 2020

The quanvolutional layer, a building block of hybrid models like ours.

[Read](https://doi.org/10.1007/s42484-020-00012-y)

3. Effect of data encoding on the expressive power of variational quantum machine-learning models

M. Schuld, R. Sweke, J. J. Meyer

Physical Review A, 2021

Why the way you load data into qubits limits what the model can learn.

[Read](https://doi.org/10.1103/PhysRevA.103.032430)

4. Barren plateaus in quantum neural network training landscapes

J. R. McClean, S. Boixo, V. N. Smelyanskiy, R. Babbush, H. Neven

Nature Communications, 2018

Why gradients vanish as circuits grow, and what that means for scaling.

[Read](https://doi.org/10.1038/s41467-018-07090-4)

5. Variational quantum algorithms

M. Cerezo, A. Arrasmith, R. Babbush, S. C. Benjamin, S. Endo, K. Fujii, J. R. McClean, K. Mitarai, X. Yuan, L. Cincio, P. J. Coles

Nature Reviews Physics, 2021

A readable overview of the model family this project uses.

[Read](https://doi.org/10.1038/s42254-021-00348-9)

6. Better than classical? The subtle art of benchmarking quantum machine learning models

J. Bowles, S. Ahmed, M. Schuld

arXiv preprint, 2024

The benchmark study whose standard this project adopts.

[Read](https://arxiv.org/abs/2403.07059)

7. Unified hybrid quantum classical neural network framework for detecting distributed denial of service and Android mobile malware attacks

S. Sridevi, B. Indira, S. Geetha, S. Balachandran, **G. Kar**, S. Kharbanda

EPJ Quantum Technology, 2025

Our framework, the starting point of the project.

[Read](https://doi.org/10.1140/epjqt/s40507-025-00380-z)

## Interested?

No student has started this project yet. If you are a UCM graduate student, or will be soon, and it fits your interests, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu) with your CV, the project's name and a few lines on which research question you would start with. Reading two of the papers on this page first will make that conversation much better.

- **You start with a plan.** The first-month steps, milestones and starter code on this page are ready before you arrive.
- **Students lead the papers.** Four of the six M.Sc. theses I have supervised became journal articles with the student as lead author.
- **No research experience needed.** Python and curiosity are enough to start, and the department's graduate assistantships are open to you after your first semester.

[Email me](mailto:kar@ucmo.edu?subject=Open%20project%3A%20Does%20a%20quantum%20layer%20really%20help%3F%20Honest%20benchmarks%20for%20quantum%20intrusion%20detection) [How joining my group works](https://gkar87.github.io/join.html) [All open projects](https://gkar87.github.io/join.html#projects)

## More in intrusion detection

[Published work Hybrid quantum-classical intrusion detection](https://gkar87.github.io/research/quantum-ids.html) [Published work Quantum machine learning for Raman spectroscopy](https://gkar87.github.io/research/quantum-spectra.html) [Open project Explanations you can check: explainable intrusion and malware detection](https://gkar87.github.io/research/planned-xai.html) [Open project Training intrusion detectors without pooling the data](https://gkar87.github.io/research/planned-federated.html)

- **Shares a question with other areas** [Quantum, tested honestly](https://gkar87.github.io/research.html#t-quantum)
- **Background to read first** [Study guide: intrusion detection](https://gkar87.github.io/study.html#detection)
