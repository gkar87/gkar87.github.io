# Which gates matter in quantum classifiers?

> An open student project: measure how much each gate in a quantum classifier contributes, with Shapley values.

Source: https://gkar87.github.io/research/planned-xai-quantum.html (this is a plain-text copy of that page for AI assistants and readers).

[Open projects](https://gkar87.github.io/join.html#projects) / Which gates matter? Explaining quantum classifiers

Open project · Intrusion detection

Quantum machine learning models are hard to look inside, even for the people who design them. This project measures how much each gate in a small quantum classifier contributes, and uses that to test claims about entanglement and to shorten circuits.

- Open to new graduate students
- A laptop is enough
- Public data
- Starter code

[Interested in this project? How to start →](https://gkar87.github.io/research/planned-xai-quantum.html#interested)

## The question

Which gates in a quantum classifier actually matter?

## Why it matters

Quantum models are hard to inspect, and claims about what entanglement adds are rarely tested.

## How we will test it

Measure each gate's contribution with Shapley values, check the ranking is stable, and prune low-value gates.

## Is this project for you?

A good fit if you enjoy quantum circuits and Shapley values. No research experience is needed: the first month below is a step-by-step plan.

- **Before you start**
  Python and NumPy, and linear algebra.

- **What you need**
  A laptop. Circuits run in simulation, then under a hardware noise model or on IBM Quantum.

- **Data**
  The iris data that ships with scikit-learn, then a small security dataset.

## Project brief

- **Goal**
  Gate-level Shapley values for small quantum classifiers with stability checks, a test of whether the entangling gates add value, and pruned circuits with their accuracy and depth.

- **Starting argument**
  In a small quantum classifier on simple data, a few rotation gates should carry most of the accuracy, the ranking should be stable across random starts, and the entangling gates should add little. If so, low-value gates can be removed to make circuits shorter and less noisy without losing accuracy.

- **What would prove it wrong**
  If gate rankings change from one random start to the next, the values do not describe the circuit; if removing entangling gates costs real accuracy, they matter more than argued.

A starting argument is the position the project begins from. The research tests it; it is not a result. The [research questions](https://gkar87.github.io/research/planned-xai-quantum.html#research-questions) split it into parts, and the [milestones](https://gkar87.github.io/research/planned-xai-quantum.html#milestones) and [first month](https://gkar87.github.io/research/planned-xai-quantum.html#start-here) give the steps.

### Key terms

- **Qubit**
  The basic unit of a quantum computer, which can be in a combination of 0 and 1.

- **Gate**
  An operation on one or two qubits; rotation gates have trainable angles.

- **Entangling gate**
  A two-qubit gate, such as CNOT, that links qubits so they cannot be described separately.

- **Variational quantum classifier**
  A circuit with trainable gate angles, trained like a small neural network.

- **Shapley value**
  A fair share of credit for each player in a game, here each gate's share of the accuracy.

- **Circuit depth**
  The number of gate layers; deeper circuits pick up more noise on real hardware.

### Datasets

- [scikit-learn](https://scikit-learn.org/stable/getting_started.html) Classical machine learning, pipelines and cross-validation. **In this project:** Ships the iris data used to check the method before any security data.

## Background

**

Our hybrid quantum-classical detectors reached good accuracy with very few parameters, and the honest-benchmark project asks whether the quantum part helps. This project asks a complementary question: inside the circuit, which gates do the work? Heese and colleagues showed how to measure each gate's contribution with Shapley values. A four-qubit circuit can be simulated on a laptop, so students can learn quantum machine learning and explainability at the same time, and test whether the entangling gates matter.

## Research questions

1. Across several random starts, do the same gates of a small variational quantum classifier rank in the top five by Shapley value?

- **Hypothesis**
  A few rotation gates carry most of the accuracy, and the ranking is stable across random starts.
- **How we would test it**
  Estimate gate Shapley values over several random starts and value functions, and compare rankings.

2. Does a circuit retrained without its entangling gates lose more accuracy than the variation across random starts?

- **Hypothesis**
  In small classifiers on simple data, entangling gates add little.
- **How we would test it**
  Compare the entangling gates' values with the rotations', and retrain a circuit without them.

3. How many of the lowest-value gates can be pruned before accuracy falls by more than the variation across random starts, in simulation and under a hardware noise model?

- **Hypothesis**
  Pruning low-value gates keeps accuracy while cutting depth.
- **How we would test it**
  Prune by value, retrain, and compare accuracy and depth in simulation and under a hardware noise model.

### Expected contributions

- Gate-level Shapley values for small quantum classifiers, with stability checks.
- A test of whether entangling gates add value in these models.
- Pruned circuits with their accuracy and depth.

## Milestones

One semester in four checkpoints. Each has something to show and a plain test for when it is done.

1. Weeks 1–2 **Re-run**

  - The starter run, then the same circuit in PennyLane, with gate values that match.

Done when both give the same ranking of gates.

2. Weeks 3–6 **Compare**

  - Gate values for accuracy and for loss, over several random starts.

Done when you can say whether the ranking is stable.

3. Weeks 7–10 **Prune**

  - Remove the least valuable gates and retrain.

Done when a chart shows accuracy against the number of gates kept.

4. Weeks 11–15 **Paper draft**

  - A short paper or poster and the notebook.

Done when every figure regenerates with one command.

## Approach, step by step

**

1. **Simulate** A four-qubit classifier in plain numpy, then PennyLane.
2. **Train** On iris, then on a small security dataset.
3. **Gate values** Monte Carlo Shapley values per gate.
4. **Prune** Drop low-value gates and retrain.
5. **Hardware** Run the pruned circuit under a noise model or on IBM Quantum.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

A quantum circuit decides; Shapley values ask which parts of it matter.

### If it works

Shorter circuits that keep their accuracy, and evidence on what entanglement adds.

### Where it could fail

- Shapley values take many circuit runs, which limits circuit size.
- Toy data may favor simple circuits.

### How we will know

Stable gate rankings across starts, and accuracy against depth after pruning.

## Head start

Work done before the first student joins, so you start from running code and a short reading list.

### Starter code

Simulates a four-qubit classifier in plain numpy, trains it on two iris classes, and estimates how much each gate contributes with Monte Carlo Shapley values. No quantum library needed.

**Real data:** The iris data that ships with scikit-learn, then a small security dataset.

[Download planned-xai-quantum.py](https://gkar87.github.io/research/code/planned-xai-quantum.py)

One Python file; the instructions are at the top. It runs on the iris data built into scikit-learn; that is a toy, so treat its numbers as a check of the method, not a finding.

### First open questions

- Are the CNOT (entangling) gates worth anything here, or do single-qubit rotations do it all?
- Does the ranking stay the same with another value function (loss instead of accuracy) or another random start?

### Recent work

1. Component based quantum machine learning explainability

B. White, K. Guha

arXiv preprint, 2025

Explains a variational quantum classifier part by part (feature map, ansatz, optimizer) with SHAP and ALE.

[Read](https://arxiv.org/abs/2506.12378)

2. QuXAI: explainers for hybrid quantum machine learning models

S. Barua, M. Rahman, S. Khaled, M. J. Sadek, R. Islam, S. Siddique

arXiv preprint, 2025

Feature importance for hybrid quantum models, a different angle from gate-level values.

[Read](https://arxiv.org/abs/2505.10167)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** Gate values for a small quantum classifier, checked in two simulators.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Run the starter**

  - Run `planned-xai-quantum.py` and open `quantum_gate_shapley.png`.
  - Read the Shapley-values paper below and match the starter's steps to theirs.

You are done when you can explain each step of the starter in your own words.

2. Step 2 · Weeks 2 and 3 **Rebuild in PennyLane**

  - Build the same circuit in PennyLane and train it on the same split.
  - Check that both versions give the same accuracy and the same top gates.

You are done when the two rankings match.

3. Step 3 · Week 4 **Test stability**

  - Repeat with five random starts and with loss instead of accuracy as the value.
  - Plot the gate rankings side by side.

You are done when you can say whether the ranking is stable.

### Tools and data

- [PennyLane](https://pennylane.ai/qml/) Quantum machine learning tutorials and library.
- [Qiskit and IBM Quantum documentation](https://quantum.cloud.ibm.com/docs/en/guides) Build and run circuits on simulators and IBM hardware.
- [scikit-learn](https://scikit-learn.org/stable/getting_started.html) Classical machine learning, pipelines and cross-validation.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Skills you will use and learn

- Python, numpy
- Quantum circuits, PennyLane
- Shapley values
- Experiment design

## Papers to read first

1. Explaining quantum circuits with Shapley values: towards explainable quantum machine learning

R. Heese, T. Gerlach, S. Mücke, S. Müller, M. Jakobs, N. Piatkowski

Quantum Machine Intelligence, 2025

Gate-level Shapley values, the method the starter re-implements.

[Read](https://doi.org/10.1007/s42484-025-00254-8)

2. Opportunities and limitations of explaining quantum machine learning

Gil-Fuster, Naujoks, Montavon, Wiegand, Samek, Eisert

arXiv preprint, 2024

What explanation methods can and cannot say about quantum models.

[Read](https://arxiv.org/abs/2412.14753)

3. A unified approach to interpreting model predictions

S. M. Lundberg, S.-I. Lee

NeurIPS (NIPS), 2017

SHAP: feature contributions grounded in Shapley values.

[Read](https://arxiv.org/abs/1705.07874)

## Interested?

No student has started this project yet. If you are a UCM graduate student, or will be soon, and it fits your interests, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu) with your CV, the project's name and a few lines on which research question you would start with. Reading two of the papers on this page first will make that conversation much better.

- **You start with a plan.** The first-month steps, milestones and starter code on this page are ready before you arrive.
- **Students lead the papers.** Four of the six M.Sc. theses I have supervised became journal articles with the student as lead author.
- **No research experience needed.** Python and curiosity are enough to start, and the department's graduate assistantships are open to you after your first semester.

[Email me](mailto:kar@ucmo.edu?subject=Open%20project%3A%20Which%20gates%20matter%3F%20Explaining%20quantum%20classifiers) [How joining my group works](https://gkar87.github.io/join.html) [All open projects](https://gkar87.github.io/join.html#projects)

## More in intrusion detection

[Published work Hybrid quantum-classical intrusion detection](https://gkar87.github.io/research/quantum-ids.html) [Published work Quantum machine learning for Raman spectroscopy](https://gkar87.github.io/research/quantum-spectra.html) [Open project Does a quantum layer really help? Honest benchmarks for quantum intrusion detection](https://gkar87.github.io/research/planned-quantum.html) [Open project Explanations you can check: explainable intrusion and malware detection](https://gkar87.github.io/research/planned-xai.html)

- **Shares a question with other areas** [Quantum, tested honestly](https://gkar87.github.io/research.html#t-quantum)
- **Background to read first** [Study guide: intrusion detection](https://gkar87.github.io/study.html#detection)
- **See it work** [7 demos in intrusion detection](https://gkar87.github.io/tryit.html#detection)
