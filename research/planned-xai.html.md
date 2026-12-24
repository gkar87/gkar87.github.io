# Explanations you can check for detectors

> Do explanation methods tell security analysts the truth about why a detector fired? An open project testing them and building checkable ones.

Source: https://gkar87.github.io/research/planned-xai.html (this is a plain-text copy of that page for AI assistants and readers).

[Open projects](https://gkar87.github.io/join.html#projects) / Explanations you can check: explainable intrusion and malware detection

Open project · Intrusion detection

Security analysts are asked to act on alerts from models they cannot see inside. This project tests whether today's explanation methods tell them the truth about why a detector fired, and builds explanations an analyst can check.

- Open to new graduate students
- A laptop is enough
- Public data
- Starter code

[Try the demo](https://gkar87.github.io/research/planned-xai.html#live-deletion)

[Interested in this project? How to start →](https://gkar87.github.io/research/planned-xai.html#interested)

## The question

Do today's explanation methods tell a security analyst the truth about why a detector fired?

## Why it matters

Analysts must act on alerts quickly, explanation methods can disagree, and a convincing explanation can still be wrong about what the model used.

## How we will test it

Measure agreement and faithfulness of LIME, SHAP and gradient methods on several detectors, plant known shortcuts to see which explainers find them, and run a study with analysts.

## Is this project for you?

A good fit if you enjoy explainable AI, security data and how people use model output. No research experience is needed: the first month below is a step-by-step plan.

- **Before you start**
  Python and scikit-learn.

- **What you need**
  A laptop.

- **Data**
  Public intrusion and malware features (CIC-IDS2017 or CIC-AndMal2020).

- **Safety and ethics**
  The analyst study is small and runs only with IRB approval.

## Project brief

- **Goal**
  A faithfulness test suite for explanations of security models, evidence on whether explanations reveal planted shortcuts, small readable detectors where they can match black boxes, and a study with analysts.

- **Starting argument**
  Explanation methods should agree on the top reason for an alert far more often than on the full ranking, and how faithful they are should depend on the model. Faithful explainers should reliably reveal a planted shortcut; unfaithful ones can hide it. Explanations may speed up analysts while also making them too confident in wrong alerts.

- **What would prove it wrong**
  If all methods are equally faithful, choosing between them does not matter; if none of them reveals a planted shortcut, explanations cannot be used to audit detectors.

A starting argument is the position the project begins from. The research tests it; it is not a result. The [research questions](https://gkar87.github.io/research/planned-xai.html#research-questions) split it into parts, and the [milestones](https://gkar87.github.io/research/planned-xai.html#milestones) and [first month](https://gkar87.github.io/research/planned-xai.html#start-here) give the steps.

### Key terms

- **Explainer**
  A method that says which inputs drove a model's decision, such as LIME, SHAP or a gradient method.

- **Faithfulness**
  Whether an explanation reflects what the model really used.

- **Deletion test**
  Remove the inputs an explanation ranks highest; if the prediction does not change, the explanation was not faithful.

- **Planted shortcut**
  A fake clue added to the training data on purpose, to see which explainers find it.

- **Surrogate model**
  A small, readable model, such as a shallow tree, trained to copy a black box.

- **Triage**
  Sorting alerts so the most likely real incidents get looked at first.

### Datasets

- [CIC-AndMal2020 dataset](https://www.unb.ca/cic/datasets/andmal2020.html) Android malware in 14 categories and 191 families. **In this project:** Android malware with families, for the malware detector.
- [CIC-IDS2017 dataset](https://www.unb.ca/cic/datasets/ids-2017.html) Benign and attack network traffic, a common intrusion detection benchmark. **In this project:** Network traffic with attacks, for the intrusion detector.

## Background

**

Explainability already runs through my applied AI work: our food fraud study (Expert Systems, 2025) compared LIME, SHAP and Google's What-If Tool on one model and showed what each can and cannot tell a food-safety analyst, and our employee attrition paper (LA-CCI, 2025) used explanations to find the factors behind people leaving. Security raises the stakes. An intrusion or malware alert has to be acted on quickly, different explanation methods can disagree about the same alert, and an explanation that looks convincing can still be wrong about what the model actually used. An honest explanation can also expose a detector that learned a shortcut, which links this project to the leak-free benchmark project.

*Figure: A network flow enters a detector, which raises an alert; an explanation then shows how much each feature pushed the decision as growing bars; the top bar is a capture timestamp, flagged as a possible shortcut rather than real attack behavior*

The idea: for each alert, show how much each input pushed the decision, then check whether the top reasons are real attack behavior or artifacts of how the data was collected. Illustration, not results.

## Research questions

1. Which of LIME, SHAP and a gradient method is most faithful to an intrusion or malware detector, measured by how much deleting each method's top-ranked features changes the prediction?

- **Hypothesis**
  How faithful a method is depends on the model family, and the methods agree on the top reason far more often than on the full ranking.
- **How we would test it**
  Run deletion and insertion tests for each method on several detectors and datasets, and report rank agreement between the methods alongside.

2. When a known shortcut is planted in the training data, how often does each explainer rank it among the top three reasons for an alert?

- **Hypothesis**
  Faithful explainers surface a planted shortcut reliably; unfaithful ones can hide it.
- **How we would test it**
  Plant known shortcuts in training data and count how often each explainer names them as a top reason.

3. For which traffic types does a shallow tree or rule list, distilled from the black-box detector, agree with it on almost every prediction, and how large does it have to be?

- **Hypothesis**
  On header-level features, a shallow tree or rule list matches the black box on most traffic types.
- **How we would test it**
  Distill each detector into trees and rule lists, and report fidelity to the original, accuracy and model size.

4. When some of the alerts are wrong, do explanations make people triage more accurately, or only faster and more confident?

- **Hypothesis**
  Explanations speed up triage but can also make analysts more confident in wrong alerts.
- **How we would test it**
  A controlled study with students and practitioners triaging the same alert set, which includes wrong alerts, with and without explanations; measure accuracy, time and confidence on the wrong alerts.

### Expected contributions

- A faithfulness test suite for explanations of security models.
- Evidence on whether explanations reveal shortcuts.
- Small, readable detectors that match black boxes where they can, and a user study on analyst triage.

## Milestones

One semester in four checkpoints. Each has something to show and a plain test for when it is done.

1. Weeks 1–2 **Explain**

  - A malware or intrusion detector with two explanation methods on twenty alerts.

Done when each alert has two saved feature rankings.

2. Weeks 3–6 **Faithfulness**

  - Deletion tests and sanity checks for every method on two detectors.

Done when one chart per method shows ranked against random deletion.

3. Weeks 7–10 **Shortcut hunt**

  - A planted artifact in the training data, and which methods find it.

Done when you can say which method caught the planted shortcut and how often.

4. Weeks 11–15 **Paper draft**

  - A paper draft and the test suite as a small library.

Done when the suite runs on a new model and dataset with one command.

## Approach, step by step

**

1. **Detectors** Train intrusion and Android malware detectors on public datasets from our earlier work.
2. **Explain** Generate LIME, SHAP and gradient-based explanations for the same alerts.
3. **Measure** Score faithfulness by removing top features, plus stability and sparsity.
4. **Shortcut hunt** Plant known artifacts in the data and see which methods find them.
5. **Analyst study** A small, IRB-approved study with student analysts triaging alerts.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

Explanations are put to the test the same way detectors are.

### If it works

Analysts get explanations they can verify, and learn when not to trust one.

### Where it could fail

- Faithfulness is hard to measure without ground truth; planted features help but are artificial.
- A faithful explanation can still be too complex to act on.

### How we will know

Whether explanations recover planted features, how far different methods agree, and whether they help an analyst decide.

## Head start

Work done before the first student joins, so you start from running code and a short reading list.

### Starter code

Trains a detector, explains alerts with occlusion and SHAP, and runs a deletion test: if an explanation is faithful, removing its top features should hurt the model more than removing random ones.

**Real data:** CIC-AndMal2020 or CIC-IDS2017 features.

[Download planned-xai.py](https://gkar87.github.io/research/code/planned-xai.py)

One Python file; the instructions are at the top. Without real data it runs on a built-in synthetic sample. That checks your setup; the numbers it prints are not results.

### First open questions

- On your detector, does the ranked deletion curve fall clearly faster than random?
- How often do the methods share a top-3 feature, and on which alerts do they disagree?

### Recent work

1. SoK: Explainable machine learning in adversarial environments

Noppel, Wressnegger

IEEE Symposium on Security and Privacy, 2024

How explanations themselves can be attacked or fooled.

[Read](https://oaklandsok.github.io/papers/noppel2024.pdf)

2. Evaluating explanation quality in X-IDS using feature alignment metrics

M. Alquliti, E. Karafili, B. Kang

arXiv preprint, 2025

Scores intrusion-detector explanations by whether they point at the features experts link to each attack, not only by fidelity.

[Read](https://arxiv.org/abs/2505.08006)

3. Evaluating explainable AI for deep learning-based network intrusion detection system alert classification

R. Kalakoti, R. Vaarandi, H. Bahşi, S. Nõmm

arXiv preprint, 2025

LIME, SHAP, integrated gradients and DeepLIFT compared on real campus alerts, with faithfulness and robustness scores you can reuse.

[Read](https://arxiv.org/abs/2506.07882)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** A security detector with explanations, and a deletion test showing whether those explanations can be trusted.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Read the explanation papers**

  - Read the papers below.
  - Note how each one decides whether an explanation is faithful to the model.

You are done when you can describe at least two ways to test an explanation.

2. Step 2 · Weeks 2 and 3 **Train and explain**

  - Train a malware detector on CIC-AndMal2020 features, or an intrusion detector.
  - Explain twenty alerts with SHAP and with a gradient method from Captum, and save both rankings.

You are done when each alert has two feature rankings saved to disk.

3. Step 3 · Week 4 **Run the deletion test**

  - For each alert, remove the top features in ranked order and watch the model's score fall.
  - Repeat with features removed in random order, and compare the two curves for each method.

You are done when one chart per method shows ranked vs random deletion, averaged over the twenty alerts.

### Tools and data

- [SHAP](https://shap.readthedocs.io/en/latest/) Explanations based on Shapley values.
- [Captum](https://captum.ai/) Model interpretability for PyTorch.
- [CIC-AndMal2020 dataset](https://www.unb.ca/cic/datasets/andmal2020.html) Android malware in 14 categories and 191 families.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Skills you will use and learn

- Python, scikit-learn, PyTorch
- SHAP and LIME libraries
- Network and malware datasets
- Experiment design and statistics
- Basic user-study methods

## Papers to read first

1. "Why should I trust you?" Explaining the predictions of any classifier

M. T. Ribeiro, S. Singh, C. Guestrin

ACM SIGKDD (KDD), 2016

LIME: explain one prediction by fitting a simple model around it.

[Read](https://doi.org/10.1145/2939672.2939778)

2. A unified approach to interpreting model predictions

S. M. Lundberg, S.-I. Lee

NeurIPS (NIPS), 2017

SHAP: feature contributions grounded in Shapley values.

[Read](https://arxiv.org/abs/1705.07874)

3. Peeking inside the black-box: a survey on explainable artificial intelligence (XAI)

A. Adadi, M. Berrada

IEEE Access, 2018

A broad map of the field and its vocabulary.

[Read](https://doi.org/10.1109/ACCESS.2018.2870052)

4. LEMNA: explaining deep learning based security applications

W. Guo, D. Mu, J. Xu, P. Su, G. Wang, X. Xing

ACM CCS, 2018

An explanation method designed for security models such as binary analysis.

[Read](https://doi.org/10.1145/3243734.3243792)

5. Evaluating explanation methods for deep learning in security

A. Warnecke, D. Arp, C. Wressnegger, K. Rieck

IEEE EuroS&P, 2020

How to judge whether an explanation is any good for security; the yardstick this project starts from.

[Read](https://doi.org/10.1109/EuroSP48549.2020.00018)

6. Stop explaining black box machine learning models for high stakes decisions and use interpretable models instead

C. Rudin

Nature Machine Intelligence, 2019

The case for interpretable models, behind research question 3.

[Read](https://doi.org/10.1038/s42256-019-0048-x)

7. Food fraud detection using explainable artificial intelligence

O. Buyuktepe, C. Catal, **G. Kar**, Y. Bouzembrak, H. Marvin, A. Gavai

Expert Systems, 2025

Our comparison of LIME, SHAP and the What-If Tool on one model.

[Read](https://doi.org/10.1111/exsy.13387)

## Interested?

No student has started this project yet. If you are a UCM graduate student, or will be soon, and it fits your interests, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu) with your CV, the project's name and a few lines on which research question you would start with. Reading two of the papers on this page first will make that conversation much better.

- **You start with a plan.** The first-month steps, milestones and starter code on this page are ready before you arrive.
- **Students lead the papers.** Four of the six M.Sc. theses I have supervised became journal articles with the student as lead author.
- **No research experience needed.** Python and curiosity are enough to start, and the department's graduate assistantships are open to you after your first semester.

[Email me](mailto:kar@ucmo.edu?subject=Open%20project%3A%20Explanations%20you%20can%20check%3A%20explainable%20intrusion%20and%20malware%20detection) [How joining my group works](https://gkar87.github.io/join.html) [All open projects](https://gkar87.github.io/join.html#projects)

## More in intrusion detection

[Published work Hybrid quantum-classical intrusion detection](https://gkar87.github.io/research/quantum-ids.html) [Published work Quantum machine learning for Raman spectroscopy](https://gkar87.github.io/research/quantum-spectra.html) [Open project Does a quantum layer really help? Honest benchmarks for quantum intrusion detection](https://gkar87.github.io/research/planned-quantum.html) [Open project Training intrusion detectors without pooling the data](https://gkar87.github.io/research/planned-federated.html)

- **Shares a question with other areas** [Explain it, then try to break it](https://gkar87.github.io/research.html#t-explain)
- **Background to read first** [Study guide: intrusion detection](https://gkar87.github.io/study.html#detection)
