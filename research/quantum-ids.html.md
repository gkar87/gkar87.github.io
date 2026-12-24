# Hybrid quantum-classical intrusion detection

> Can a small quantum circuit, paired with classical deep learning, help catch network attacks and mobile malware? We built one framework that does both.

Source: https://gkar87.github.io/research/quantum-ids.html (this is a plain-text copy of that page for AI assistants and readers).

[Published work](https://gkar87.github.io/research.html#dirs) / Hybrid quantum-classical intrusion detection

Published work

Can a small quantum circuit, paired with classical deep learning, help catch network attacks and mobile malware? We built one framework that does both.

- EPJ Quantum Technology, 2025
- IEEE Access, 2025
- AVS Quantum Science, 2026

[Try the demo](https://gkar87.github.io/research/quantum-ids.html#live-qubit)

## The question

Can a small quantum circuit inside a deep-learning pipeline help catch network attacks and mobile malware?

## Why it matters

A quantum layer has very few parameters, which matters for detectors that must run on gateways and phones.

## How we did it

Traffic records and app features become wavelet images, a convolutional network extracts features and a 2-qubit quantum circuit makes the final call, simulated and compared with classical networks.

## What we found

In simulation, one hybrid framework detected DDoS traffic with 99.86% accuracy and classified 12 Android malware families with 95.33%, against 86.80% and 78.94% for classical CNNs.

## One framework for DDoS and Android malware

Intrusion detectors for software-defined networks and malware classifiers for phones are usually separate systems. We designed a single hybrid quantum-classical neural network (HQCNN) that handles both: binary detection of DDoS traffic, and multiclass classification of Android malware families. Signals are turned into images with wavelets, a convolutional network extracts features, and a compact quantum layer makes the final decision.

1. **Normalize** min–max scaling
2. **Wavelet transform** discrete wavelet denoising
3. **Scaleogram** continuous wavelet → image
4. **2D CNN** feature extraction
5. **LDA** reduce to n−1 features
6. **Quantum layer** 2-qubit variational circuit
7. **Decision** classical output layer

*Figure: Two-qubit variational circuit: encoding rotations, entangling CNOT, trainable rotations, measurement; a pulse travels along the wires*

The quantum layer: features are encoded as rotations, entangled, passed through a trainable layer and measured. One layer and 500 shots worked best.

### DDoS detection, SDN DDoS dataset (104,345 records)

Hybrid quantum-classical 99.86%

Classical 2D CNN 86.80%

Data: EPJ Quantum Technology 12, 77 (2025): HQCNN average accuracy (abstract) and 2D CNN 10-fold mean (Table 8 discussion). Simulated with PennyLane Lightning.

### Android malware, 12 classes, 10-fold mean accuracy

Hybrid quantum-classical 95.33%

Classical CNN 78.94%

Data: EPJ Quantum Technology 12, 77 (2025), Fig. 13 discussion. CCCS-CIC-AndMal2020 static features, balanced to 800 samples per class.

### Android malware accuracy as classes are added

12 classes 95.13%

14 classes 94.38%

15 classes 93.56%

Data: EPJ Quantum Technology 12, 77 (2025), abstract and Table 11.

These results come from quantum simulators. The appeal for security is size: the quantum layer has very few parameters, which matters for detectors that must run on IoT gateways and phones.

## The same idea in spectroscopy

The wavelet-to-quantum pipeline also works on light. In *IEEE Access* (2025) we turned Raman spectra of human serum into wavelet scaleograms and classified COVID-19 with a quanvolutional neural network, comparing it with classical CNNs. In *AVS Quantum Science* (2026), a classical-quantum network with dual-channel feature extraction ran on an IonQ quantum processor to classify weathered microplastics from their Raman spectra. The [spectroscopy page](https://gkar87.github.io/research/quantum-spectra.html) has more, with a live quanvolution demo.

### Where this is going

Moving hybrid and compact deep models from offline benchmarks to deployable detectors for IoT gateways and mobile devices, with explanations a network operator can act on.

## Key terms

- **Hybrid quantum-classical network**
  A deep-learning model in which a small quantum circuit makes part of the decision.

- **Qubit**
  The basic unit of a quantum computer, which can be in a combination of 0 and 1.

- **DDoS**
  Distributed denial of service: flooding a network or service with traffic from many machines.

- **Wavelet transform**
  A way to break a signal into patterns at different scales; here it turns records into images a CNN can read.

- **CNN**
  Convolutional neural network: a model that learns local patterns in images.

- **Software-defined network**
  A network whose routing is controlled by software from a central controller.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

Wavelets turn traffic into images, a CNN extracts features, and a two-qubit circuit makes the final call.

### What it shows

A very small quantum circuit can sit inside a classical deep-learning pipeline and reach high accuracy on two different security tasks, DDoS detection and Android malware classification.

### Where it falls short

- These results come from quantum simulators, which have no hardware noise and no cost per run.
- Public benchmark datasets can contain shortcuts that inflate accuracy for any model, quantum or not.
- Showing that the quantum layer itself is responsible needs classical models of the same size and tuning budget.

### What it means

A quantum advantage is a hypothesis to test, not a result to assume. That is exactly what the honest quantum benchmarks project sets out to do.

## Open research questions

Questions this work leaves open. They are directions, not results; each links to the planned project that takes it up.

1. Where, if anywhere, does a quantum layer beat a classical model of the same size and tuning budget?

- **Why it is open**
  The case for hybrid models today is comparable accuracy at a very small parameter budget. A claim of advantage needs matched classical baselines and statistics.
- **Taken up in**
  [honest quantum benchmarks](https://gkar87.github.io/research/planned-quantum.html)

2. Can compact hybrid detectors run on IoT gateways and phones, with explanations an operator can act on?

- **Why it is open**
  Offline benchmarks do not show whether a detector fits a gateway's budget or whether its alerts can be trusted.
- **Taken up in**
  [on-device detection](https://gkar87.github.io/research/planned-tinyml.html) · [checkable explanations](https://gkar87.github.io/research/planned-xai.html)

3. Does the robustness of hybrid models hold up against attackers who must keep traffic valid?

- **Why it is open**
  Our hybrid quantum work measured a robustness advantage against adversarial perturbation. Whether it survives realistic, problem-space attacks is open.
- **Taken up in**
  [realistic evasion attacks](https://gkar87.github.io/research/planned-adversarial.html)

4. Can intrusion detectors be trained across many sites without pooling their traffic?

- **Why it is open**
  Gateways see different traffic and often cannot share it. Federated training keeps data local, but it opens a new door to poisoned updates.
- **Taken up in**
  [federated intrusion detection](https://gkar87.github.io/research/planned-federated.html)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** A fair classical baseline for our quantum intrusion detection results, run on the same data with the same budget.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Read our paper as a reviewer**

  - Read our EPJ Quantum Technology paper.
  - Write down every dataset, preprocessing step, model size (number of trainable parameters) and metric it reports.

You are done when you have a table someone could use to rebuild the experiments.

2. Step 2 · Week 2 **Learn the quantum tools**

  - Work through PennyLane's variational classifier tutorials until you can train one on a toy dataset.
  - Count its trainable parameters and time one training run.

You are done when your notebook trains a variational classifier and prints its parameter count.

3. Step 3 · Weeks 3 and 4 **Build the baseline every claim must beat**

  - Take CICIoT2023 or CIC-AndMal2020 with the paper's preprocessing.
  - Train a classical model (small neural network or tree model) with about the same number of parameters as the quantum model.
  - Run both over several random splits and report the mean and spread, not one number.

You are done when you have one table: quantum vs classical, same data, same parameter budget, several runs.

### Tools and data

- [PennyLane](https://pennylane.ai/qml/) Quantum machine learning tutorials and library.
- [CICIoT2023 dataset](https://www.unb.ca/cic/datasets/iotdataset-2023.html) IoT attack traffic from a 105-device testbed, 33 attacks.
- [CIC-AndMal2020 dataset](https://www.unb.ca/cic/datasets/andmal2020.html) Android malware in 14 categories and 191 families.
- [Qiskit and IBM Quantum documentation](https://quantum.cloud.ibm.com/docs/en/guides) Build and run circuits on simulators and IBM hardware.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Papers

1. Unified hybrid quantum classical neural network framework for detecting distributed denial of service and Android mobile malware attacks

S. Sridevi, B. Indira, S. Geetha, S. Balachandran, **G. Kar**, S. Kharbanda

EPJ Quantum Technology, 2025 (open access)

[Paper](https://doi.org/10.1140/epjqt/s40507-025-00380-z) [Cite](https://gkar87.github.io/publications.html#sridevi2025unified)

2. Novel quanvolutional neural network-based COVID-19 diagnosis from Raman spectroscopic signals of human serum

S. S. Dutta, S. Sandeep, S. Sridevi, R. Mistry, J. Ortega, **G. Kar**

IEEE Access, 2025 (open access)

[Paper](https://doi.org/10.1109/ACCESS.2025.3580316) [Cite](https://gkar87.github.io/publications.html#dutta2025quanvolutional)

3. A classical quantum neural network with dual-channel feature extraction on IonQ QPU for classifying weathered microplastics from Raman spectra

H. G. Kulkarni, A. R. Banerjee, T. Mandloi, S. Sridevi, S. Geetha, **G. Kar**

AVS Quantum Science, 2026

[Paper](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=dz-6amUAAAAJ&citation_for_view=dz-6amUAAAAJ:5nxA0vEk-isC) [Cite](https://gkar87.github.io/publications.html#kulkarni2026microplastics)

## More in intrusion detection

[Open project Does a quantum layer really help? Honest benchmarks for quantum intrusion detection](https://gkar87.github.io/research/planned-quantum.html) [Open project Explanations you can check: explainable intrusion and malware detection](https://gkar87.github.io/research/planned-xai.html) [Open project Training intrusion detectors without pooling the data](https://gkar87.github.io/research/planned-federated.html) [Open project Can an attacker slip past the intrusion detector?](https://gkar87.github.io/research/planned-adversarial.html)

- **Shares a question with other areas** [Quantum, tested honestly](https://gkar87.github.io/research.html#t-quantum)
- **Background to read first** [Study guide: intrusion detection](https://gkar87.github.io/study.html#detection)
