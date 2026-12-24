# Quantum machine learning for Raman spectra

> Hybrid quantum-classical models tested on Raman spectra, the light fingerprints of molecules: one-dimensional, noisy and costly to label.

Source: https://gkar87.github.io/research/quantum-spectra.html (this is a plain-text copy of that page for AI assistants and readers).

[Published work](https://gkar87.github.io/research.html#dirs) / Quantum machine learning for Raman spectroscopy

Published work

Hybrid quantum-classical models are not only for network traffic. Raman spectra, the light fingerprints of molecules, are a natural test bed: one-dimensional, noisy and costly to label.

- IEEE Access, 2025
- AVS Quantum Science, 2026

[Try the demo](https://gkar87.github.io/research/quantum-spectra.html#live-quanv)

## The question

Can hybrid quantum-classical models classify Raman spectra, the light fingerprints of molecules?

## Why it matters

Spectra are one-dimensional, noisy and costly to label, which makes them a natural test bed for small quantum models.

## How we did it

Raman spectra became wavelet images that small quantum circuits read the way a convolution filter does; we compared the result with classical networks and ran one hybrid model on a real IonQ processor.

## What we found

A quanvolutional network classified COVID-19 from the Raman spectra of serum, and a hybrid network classified weathered microplastics while running on a real IonQ quantum processor.

## What a quanvolution layer does

A classical convolution slides a small filter over its input. A quanvolution layer slides a small quantum circuit instead: each window of input values is encoded as rotations of a few qubits, the circuit entangles them, and the measured expectation values become a new feature map that a classical network then reads. The live figure above computes one such feature exactly for a toy circuit.

1. **Window** a few neighboring spectrum values
2. **Encode** each value rotates one qubit
3. **Entangle** a small fixed or trained circuit
4. **Measure** expectation values become features
5. **Classify** a classical network reads the feature map

## COVID-19 from the Raman spectra of serum

In *IEEE Access* (2025), with S. S. Dutta, S. Sandeep, S. Sridevi, R. Mistry and J. Ortega, we turned Raman spectra of human serum into wavelet scaleograms and classified COVID-19 with a quanvolutional neural network, comparing it with classical CNNs. It is the same wavelet-to-quantum pipeline we use for [intrusion detection](https://gkar87.github.io/research/quantum-ids.html), applied to light instead of traffic.

### COVID-19 versus healthy serum: test accuracy by model

Our quanvolutional network 98.92%

Earlier quanvolutional network 97.85%

MobileNet 96.77%

Vanilla CNN 94.62%

Xception 94.62%

VGG-16 80.65%

Reported results: Dutta et al., IEEE Access 13 (2025), Table 5. Both quantum models use one layer and 1,000 shots. The data set has 309 Raman spectra (150 healthy, 159 SARS-CoV-2) split 70/30, so the test set is small.

**100%** precision of our network: no healthy sample was flagged

**97.73%** recall: share of COVID-19 samples found

Data: IEEE Access 13 (2025), abstract and Table 5.

## Weathered microplastics on a real quantum processor

In *AVS Quantum Science* (2026), with H. G. Kulkarni, A. R. Banerjee, T. Mandloi, S. Sridevi and S. Geetha, a classical-quantum neural network with dual-channel feature extraction ran on an IonQ quantum processor to classify weathered microplastics from their Raman spectra. Running on hardware, not only a simulator, is what makes the results a test of today's machines.

## Key terms

- **Raman spectrum**
  The pattern of light a sample scatters under a laser; each molecule has its own fingerprint.

- **Quanvolution**
  A convolution in which a small quantum circuit, instead of a classical filter, slides over the input.

- **Expectation value**
  The average result of measuring a qubit many times; it becomes the feature the network reads.

- **Entanglement**
  A link between qubits so that they cannot be described separately.

- **QPU**
  Quantum processing unit: real quantum hardware, here an IonQ processor, as opposed to a simulator.

- **Weathered microplastics**
  Small plastic particles changed by sun and water, which makes them harder to identify.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

Spectra become scaleograms or dual-channel features, and one hybrid model ran on a real IonQ quantum processor.

### What it shows

Raman spectra are a natural test bed for small quantum models, and the microplastics study ran its hybrid network on real quantum hardware, not only in simulation.

### Where it falls short

- Spectral datasets are small, so results depend on careful validation.
- Time on quantum hardware is limited and costly, so the number of runs is small.
- The classical parts of the pipeline do much of the work; isolating what the quantum part adds needs matched baselines.

### What it means

Real-hardware runs are where the field needs evidence, and they are now part of how my group works.

## Open research questions

Questions this work leaves open. They are directions, not results; each links to the planned project that takes it up.

1. How much of a hybrid model's accuracy on spectra survives real quantum hardware, and what does each run cost?

- **Why it is open**
  One of these studies already ran on an IonQ processor. Separating what the quantum part adds from what the classical pipeline does needs matched baselines.
- **Taken up in**
  [honest quantum benchmarks](https://gkar87.github.io/research/planned-quantum.html)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** A rebuilt quanvolution filter that runs on a simulator and, if possible, on real quantum hardware.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Redraw the pipeline**

  - Read the papers below.
  - Redraw the quanvolution pipeline by hand: input spectrum, how a window becomes qubit rotations, the circuit, the measured outputs, and the classifier.

You are done when your drawing names every step and the size of the data between steps.

2. Step 2 · Weeks 2 and 3 **Rebuild the filter**

  - In PennyLane, write a one-dimensional quanvolution filter that slides over a spectrum.
  - Apply it to a public spectrum and plot the input next to the filter's outputs.

You are done when the filter runs on the default simulator and your plot shows its outputs.

3. Step 3 · Week 4 **Simulator vs hardware**

  - Make a free IBM Quantum account and run the same small circuit there through Qiskit.
  - Compare the hardware outputs with the simulator for the same input, and note the queue time and number of shots.

You are done when you have a side-by-side plot and a paragraph on where noise changed the result.

### Tools and data

- [PennyLane](https://pennylane.ai/qml/) Quantum machine learning tutorials and library.
- [Qiskit and IBM Quantum documentation](https://quantum.cloud.ibm.com/docs/en/guides) Build and run circuits on simulators and IBM hardware.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Papers

1. Novel quanvolutional neural network-based COVID-19 diagnosis from Raman spectroscopic signals of human serum

S. S. Dutta, S. Sandeep, S. Sridevi, R. Mistry, J. Ortega, **G. Kar**

IEEE Access, 2025 (open access)

[Paper](https://doi.org/10.1109/ACCESS.2025.3580316) [Cite](https://gkar87.github.io/publications.html#dutta2025quanvolutional)

2. A classical quantum neural network with dual-channel feature extraction on IonQ QPU for classifying weathered microplastics from Raman spectra

H. G. Kulkarni, A. R. Banerjee, T. Mandloi, S. Sridevi, S. Geetha, **G. Kar**

AVS Quantum Science, 2026

[Paper](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=dz-6amUAAAAJ&citation_for_view=dz-6amUAAAAJ:5nxA0vEk-isC) [Cite](https://gkar87.github.io/publications.html#kulkarni2026microplastics)

## More in intrusion detection

[Open project Does a quantum layer really help? Honest benchmarks for quantum intrusion detection](https://gkar87.github.io/research/planned-quantum.html) [Open project Explanations you can check: explainable intrusion and malware detection](https://gkar87.github.io/research/planned-xai.html) [Open project Training intrusion detectors without pooling the data](https://gkar87.github.io/research/planned-federated.html) [Open project Can an attacker slip past the intrusion detector?](https://gkar87.github.io/research/planned-adversarial.html)

- **Shares a question with other areas** [Quantum, tested honestly](https://gkar87.github.io/research.html#t-quantum)
- **Background to read first** [Study guide: intrusion detection](https://gkar87.github.io/study.html#detection)
