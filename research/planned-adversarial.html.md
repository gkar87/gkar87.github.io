# Can attackers slip past intrusion detectors?

> How robust are network intrusion detectors against attackers who must keep packets valid and the attack working? An open project measuring it.

Source: https://gkar87.github.io/research/planned-adversarial.html (this is a plain-text copy of that page for AI assistants and readers).

[Open projects](https://gkar87.github.io/join.html#projects) / Can an attacker slip past the intrusion detector?

Open project · Intrusion detection

Machine-learning detectors can be fooled by small changes to their input. For network traffic, the attacker cannot change just anything: packets must stay valid and the attack must still work. This project measures how robust detectors really are against attackers who play by those rules.

- Open to new graduate students
- A laptop is enough
- Public data
- Starter code

[Try the demo](https://gkar87.github.io/research/planned-adversarial.html#live-adv)

[Interested in this project? How to start →](https://gkar87.github.io/research/planned-adversarial.html#interested)

## The question

Can an attacker fool a network intrusion detector when the traffic must stay valid and the attack must still work?

## Why it matters

Attacks that change features freely can overstate the risk, and defenses tested only against them give false comfort.

## How we will test it

Attack the same detectors once in feature space and once under realistic constraints, compare evasion rates, then test defenses against adaptive attacks they have not seen.

## Is this project for you?

A good fit if you enjoy attacking models, network traffic and careful measurement. No research experience is needed: the first month below is a step-by-step plan.

- **Before you start**
  Python and scikit-learn. Knowing how network flows are built helps.

- **What you need**
  A laptop.

- **Data**
  Public network flows (CIC-IDS2017).

## Project brief

- **Goal**
  A library of evasion attacks that keep network traffic valid, re-measured robustness of common detectors under those limits, and evidence on which defenses hold against adaptive attackers and at what false-alarm cost.

- **Starting argument**
  Many attacks that change features freely produce traffic that could not exist or no longer attacks anything. Once packets must stay valid and the attack must still work, far fewer evasions should remain, so the reported weakness of intrusion detectors is overstated. Training on realistic adversarial traffic should harden a detector at a modest false-alarm cost, though adaptive attackers will still find gaps.

- **What would prove it wrong**
  If realistic, constraint-respecting attacks evade detectors about as often as unconstrained ones, the reported weakness is real.

A starting argument is the position the project begins from. The research tests it; it is not a result. The [research questions](https://gkar87.github.io/research/planned-adversarial.html#research-questions) split it into parts, and the [milestones](https://gkar87.github.io/research/planned-adversarial.html#milestones) and [first month](https://gkar87.github.io/research/planned-adversarial.html#start-here) give the steps.

### Key terms

- **Evasion attack**
  Changing an input at test time so a trained model misclassifies it.

- **Feature space vs problem space**
  Changing the numbers a model sees, versus changing the real packets; only the second has to stay valid.

- **Constraint**
  A rule the attack must keep, such as valid packet sizes or a working attack.

- **Adversarial training**
  Adding attack examples to training so the model learns to resist them.

- **Adaptive attacker**
  An attacker who knows the defense and designs around it.

- **Evasion rate**
  The share of attack samples that get past the detector.

### Datasets

- [CIC-IDS2017 dataset](https://www.unb.ca/cic/datasets/ids-2017.html) Benign and attack network traffic, a common intrusion detection benchmark. **In this project:** Network flows with attacks: the detectors under test and the traffic to perturb.

## Background

**

Much of the work on adversarial attacks against intrusion detectors changes feature values freely, as if traffic were an image. Real traffic is not like that. A flood that is slowed down to evade a detector may no longer be a flood, and a packet field cannot take any value it likes. Results from unconstrained attacks can overstate the risk, and defenses tested only against them can give false comfort.

Our hybrid quantum-classical detector (EPJ Quantum Technology, 2025) showed a measured robustness advantage against adversarial perturbation. This project asks how much of that, and of the robustness claimed for other detectors, holds once attacks must respect what traffic can actually look like.

## Research questions

1. On CIC-IDS2017, how much lower is the evasion rate of attacks that must keep packets valid and the attack working than that of attacks that change features freely?

- **Hypothesis**
  Many feature-space attacks that look successful break the traffic they describe; once packets must stay valid and the attack must still work, far fewer evasions remain.
- **How we would test it**
  Attack the same detectors twice, once in feature space and once with constraints that keep the traffic valid and the attack functional, and compare evasion rates.

2. After adversarial training on realistic attacks, what evasion rate do adaptive attacks the detector never saw reach, and how many extra false alarms does the training cost?

- **Hypothesis**
  Training on realistic adversarial traffic hardens a detector against the attacks it saw at a modest cost in false alarms; adaptive attackers will still find gaps.
- **How we would test it**
  Train detectors with and without adversarial examples, then attack them with adaptive attacks they did not see, reporting evasion and false-alarm rates together.

3. Under the same realistic attacks, is a hybrid quantum-classical detector harder to evade than a classical model with the same parameter count and input encoding?

- **Hypothesis**
  Our hybrid quantum work measured a robustness advantage against adversarial perturbation; part of it may come from model size and input encoding rather than the quantum layer.
- **How we would test it**
  Compare hybrid models against classical models with matched parameter counts and encodings under the same realistic attacks.

### Expected contributions

- A library of realistic, constraint-respecting evasion attacks on network traffic.
- Re-measured robustness of common detectors when attacks must keep traffic valid.
- Evidence on which defenses hold against adaptive attackers, and at what false-alarm cost.

## Milestones

One semester in four checkpoints. Each has something to show and a plain test for when it is done.

1. Weeks 1–2 **Detectors**

  - Two detectors on CIC-IDS2017, and the list of features an attacker can really change.

Done when each feature is marked controllable or not, with a reason.

2. Weeks 3–6 **Constrained attack**

  - Evasion under those limits, compared with unconstrained attacks.

Done when one table shows how much of the reported weakness survives.

3. Weeks 7–10 **Defenses**

  - Two defenses, against attackers who know about them.

Done when a table shows evasion and false alarms before and after.

4. Weeks 11–15 **Paper draft**

  - A paper draft and the attacked traffic, replayed through a real detector.

Done when the replay confirms or contradicts the offline numbers.

## Approach, step by step

**

1. **Detectors** Train representative detectors on public intrusion datasets, including our hybrid models.
2. **Constraints** Write down what an attacker can change in each feature without breaking the traffic or the attack.
3. **Attack** Run feature-space and constrained attacks side by side.
4. **Defend** Retrain with adversarial examples and test against adaptive attacks.
5. **Replay** Turn the strongest attacks into real packets in a lab network and confirm they still work.

All attack traffic stays inside an isolated lab network.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

The detector is attacked by someone who has to keep the traffic valid.

### If it works

Intrusion detectors get an honest robustness number under realistic attacker rules.

### Where it could fail

- The rules that keep traffic valid are hard to encode completely.
- Training for robustness can lower accuracy on normal traffic.

### How we will know

Evasion success under constrained attacks, before and after defenses, and what each defense costs in accuracy.

## Head start

Work done before the first student joins, so you start from running code and a short reading list.

### Starter code

Trains a detector, then nudges only the features an attacker controls, within limits that keep the traffic valid, and reports how many attacks slip through.

**Real data:** CIC-IDS2017 flows.

[Download planned-adversarial.py](https://gkar87.github.io/research/code/planned-adversarial.py)

One Python file; the instructions are at the top. Without real data it runs on a built-in synthetic sample. That checks your setup; the numbers it prints are not results.

### First open questions

- Which columns of your dataset can an attacker change without breaking the attack?
- How much lower is evasion when only those columns may move?

### Recent work

1. Review on the feasibility of adversarial evasion attacks and defenses for network intrusion detection systems

Debicha, Cochez, Kenaza, Debatty, Dricot, Mees

arXiv preprint, 2023

Which published evasion attacks would work on real traffic.

[Read](https://arxiv.org/abs/2303.07003)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** An attacked intrusion detector, and a comparison of what the attack achieves with and without realistic limits.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Read the papers**

  - Read the papers below, especially the one on attacks in the problem space.
  - Explain in your own words why changing features freely is not a real attack.

You are done when you have a paragraph on feature space vs problem space.

2. Step 2 · Weeks 2 and 3 **Train and attack**

  - Train a detector on CIC-IDS2017.
  - Attack it with the Adversarial Robustness Toolbox (for example fast gradient or projected gradient methods) and record how many attacks are missed.

You are done when you have detection rate before and after the unconstrained attack.

3. Step 3 · Week 4 **Attack under real limits**

  - List which features an attacker can really change (packet sizes and timing) and which follow from them.
  - Repeat the attack changing only those, and compare.

You are done when one table compares no attack, unconstrained attack and realistic attack.

### Tools and data

- [Adversarial Robustness Toolbox](https://github.com/Trusted-AI/adversarial-robustness-toolbox) Python library of evasion, poisoning and defense methods.
- [CIC-IDS2017 dataset](https://www.unb.ca/cic/datasets/ids-2017.html) Benign and attack network traffic, a common intrusion detection benchmark.
- [Scapy](https://scapy.readthedocs.io/en/latest/) Python library to read, build and send packets.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Skills you will use and learn

- Python
- Adversarial machine learning
- Network traffic generation
- Intrusion detection
- Statistics
- PennyLane, optional

## Papers to read first

1. Evasion attacks against machine learning at test time

B. Biggio, I. Corona, D. Maiorca, B. Nelson, N. Šrndić, P. Laskov, G. Giacinto, F. Roli

ECML PKDD, 2013

The classic formulation of evasion attacks.

[Read](https://doi.org/10.1007/978-3-642-40994-3_25)

2. Intriguing properties of adversarial ML attacks in the problem space

F. Pierazzi, F. Pendlebury, J. Cortellazzi, L. Cavallaro

IEEE Symposium on Security and Privacy, 2020

Why attacks must respect what real inputs can look like.

[Read](https://arxiv.org/abs/1911.02142)

3. Modeling realistic adversarial attacks against network intrusion detection systems

G. Apruzzese, M. Andreolini, L. Ferretti, M. Marchetti, M. Colajanni

Digital Threats: Research and Practice, 2022

A framework for realistic attackers against network detectors.

[Read](https://doi.org/10.1145/3469659)

4. Outside the closed world: On using machine learning for network intrusion detection

R. Sommer, V. Paxson

IEEE Symposium on Security and Privacy, 2010

Why network detection is harder for machine learning than it looks.

[Read](https://doi.org/10.1109/SP.2010.25)

5. Unified hybrid quantum classical neural network framework for detecting distributed denial of service and Android mobile malware attacks

S. Sridevi, B. Indira, S. Geetha, S. Balachandran, **G. Kar**, S. Kharbanda

EPJ Quantum Technology, 2025

Our hybrid detector, one of the models to test.

[Read](https://doi.org/10.1140/epjqt/s40507-025-00380-z)

## Interested?

No student has started this project yet. If you are a UCM graduate student, or will be soon, and it fits your interests, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu) with your CV, the project's name and a few lines on which research question you would start with. Reading two of the papers on this page first will make that conversation much better.

- **You start with a plan.** The first-month steps, milestones and starter code on this page are ready before you arrive.
- **Students lead the papers.** Four of the six M.Sc. theses I have supervised became journal articles with the student as lead author.
- **No research experience needed.** Python and curiosity are enough to start, and the department's graduate assistantships are open to you after your first semester.

[Email me](mailto:kar@ucmo.edu?subject=Open%20project%3A%20Can%20an%20attacker%20slip%20past%20the%20intrusion%20detector%3F) [How joining my group works](https://gkar87.github.io/join.html) [All open projects](https://gkar87.github.io/join.html#projects)

## More in intrusion detection

[Published work Hybrid quantum-classical intrusion detection](https://gkar87.github.io/research/quantum-ids.html) [Published work Quantum machine learning for Raman spectroscopy](https://gkar87.github.io/research/quantum-spectra.html) [Open project Does a quantum layer really help? Honest benchmarks for quantum intrusion detection](https://gkar87.github.io/research/planned-quantum.html) [Open project Explanations you can check: explainable intrusion and malware detection](https://gkar87.github.io/research/planned-xai.html)

- **Shares a question with other areas** [Explain it, then try to break it](https://gkar87.github.io/research.html#t-explain)
- **Background to read first** [Study guide: intrusion detection](https://gkar87.github.io/study.html#detection)
