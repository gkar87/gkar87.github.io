# Explaining phishing URL detectors

> An open student project: explain a phishing URL detector and check whether its accuracy comes from real warning signs.

Source: https://gkar87.github.io/research/planned-xai-phishing.html (this is a plain-text copy of that page for AI assistants and readers).

[Open projects](https://gkar87.github.io/join.html#projects) / Why is this link phishing? Explaining phishing detectors

Open project · Side channels and applied AI

Phishing detectors trained on large lists of links often report near-perfect accuracy. This project explains what those detectors rely on and checks whether the accuracy comes from real warning signs or from quirks of how the dataset was built.

- Open to new graduate students
- A laptop is enough
- Public data
- Starter code

[Interested in this project? How to start →](https://gkar87.github.io/research/planned-xai-phishing.html#interested)

## The question

Do phishing detectors catch real warning signs, or quirks of their training data?

## Why it matters

Reported accuracy is often near perfect, which can hide a shortcut that fails on new links.

## How we will test it

Explain a detector on a large public URL dataset, flag features that are too good to be true, and compare the model's reasons with a reader's.

## Is this project for you?

A good fit if you enjoy web security, data auditing and explaining a model. No research experience is needed: the first month below is a step-by-step plan.

- **Before you start**
  Python and scikit-learn.

- **What you need**
  A laptop.

- **Data**
  Public phishing URLs (PhiUSIIL, 235,795 URLs).

## Project brief

- **Goal**
  A shortcut audit of a large phishing URL dataset, a comparison of model explanations with what readers point to, and a test on links from a newer source.

- **Starting argument**
  Near-perfect accuracy on a phishing dataset can come from how the legitimate and phishing pages were collected rather than from real warning signs. Some ready-made features should score almost perfectly on their own for that reason, and a detector that leans on them should lose accuracy on newer links.

- **What would prove it wrong**
  If no single feature scores suspiciously well and accuracy holds on newer links, the dataset is sounder than argued.

A starting argument is the position the project begins from. The research tests it; it is not a result. The [research questions](https://gkar87.github.io/research/planned-xai-phishing.html#research-questions) split it into parts, and the [milestones](https://gkar87.github.io/research/planned-xai-phishing.html#milestones) and [first month](https://gkar87.github.io/research/planned-xai-phishing.html#start-here) give the steps.

### Key terms

- **Phishing URL**
  A link made to look like a trusted site in order to steal logins or money.

- **Shortcut**
  A feature that predicts the label in a dataset for a reason that will not hold in real use.

- **Single-feature test**
  Training on one feature alone: a near-perfect score is a warning sign.

- **LIME**
  An explanation method that fits a simple model around one prediction by trying small changes to the input.

- **Distribution shift**
  When new data differ from the training data, such as links collected a year later.

- **Domain**
  The part of a link that names the site, such as example.com, which readers check first.

### Datasets

- [PhiUSIIL phishing URL dataset](https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset) 235,795 legitimate and phishing URLs with 54 features. **In this project:** The dataset under audit, with ready-made features and the raw URLs.

## Background

**

Links are text that anyone can read, so phishing detection is an easy place to start with explainability: the model's reasons can be checked against your own. It is also a place where shortcuts hide. Large URL datasets are built by collecting legitimate and phishing pages from different sources, and features that reflect the collection rather than the attack can make a detector look almost perfect. This connects to the leak-free benchmark project, which asks the same question for network traffic.

## Research questions

1. Which PhiUSIIL features score near perfectly in a one-feature model, and is each one a real warning sign or an artifact of how the data were collected?

- **Hypothesis**
  Some ready-made features score near perfectly alone because of how legitimate and phishing pages were collected.
- **How we would test it**
  Train one-feature models on each feature, then read samples of the flagged ones to explain why they work.

2. For fifty links, how often do the top features from SHAP and LIME fall on the part of the link that two security-aware readers mark as suspicious?

- **Hypothesis**
  The methods agree with each other more than with readers, who look at the domain first.
- **How we would test it**
  Have two readers mark the suspicious part of fifty links, and compare with each method's top features.

3. How much accuracy does a URL-only detector trained on PhiUSIIL lose on a newer, separately collected list of links, and which features lose their weight?

- **Hypothesis**
  Accuracy drops on newer links, and the explanations show which features stopped working.
- **How we would test it**
  Train on the public dataset, test on a separately collected, newer list of links, and compare explanations.

### Expected contributions

- A shortcut audit of a large phishing URL dataset.
- A comparison of model explanations with what readers point to.
- A notebook that later students can start from.

## Milestones

One semester in four checkpoints. Each has something to show and a plain test for when it is done.

1. Weeks 1–2 **Baseline**

  - A phishing detector on PhiUSIIL from the URL text, and one on the ready-made features.

Done when you report both accuracies.

2. Weeks 3–6 **Shortcuts**

  - The shortcut check on all ready-made features, with a reason for each flagged one.

Done when every flagged feature has a one-line explanation.

3. Weeks 7–10 **Explain**

  - SHAP explanations for fifty URLs, compared with what a person would point to.

Done when you have a table of agreement between the model's reasons and a reader's.

4. Weeks 11–15 **Paper draft**

  - A short paper or poster and the notebook.

Done when every figure regenerates with one command.

## Approach, step by step

**

1. **Baseline** Detectors from the URL text and from the ready-made features.
2. **Shortcut check** Flag features that are nearly perfect alone, and explain why.
3. **Explain** SHAP and LIME for single links.
4. **Readers** Compare the model's reasons with what people mark.
5. **Newer links** Test on a separately collected, newer list.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

A detector decides; the stress test is whether its reasons are real.

### If it works

Detectors that rely on warning signs people also recognize, and a dataset audit others can reuse.

### Where it could fail

- Reader annotations are subjective and few.
- A newer list of links may differ in ways that are hard to control.

### How we will know

Flagged shortcut features with reasons, agreement with readers, and accuracy on newer links.

## Head start

Work done before the first student joins, so you start from running code and a short reading list.

### Starter code

Builds features from the URL text alone, explains single decisions with SHAP, and runs a shortcut check that flags any one feature that alone scores almost perfectly.

**Real data:** PhiUSIIL phishing URL dataset (235,795 URLs).

[Download planned-xai-phishing.py](https://gkar87.github.io/research/code/planned-xai-phishing.py)

One Python file; the instructions are at the top. Without real data it runs on a built-in synthetic sample. That checks your setup; the numbers it prints are not results.

### First open questions

- Which ready-made features pass the shortcut check, and why?
- Do explanations built from the URL alone match what a security analyst would point to?

### Recent work

1. Does phishing detection transfer? A cross-dataset audit of lexical URL classifiers, dataset artifacts and calibrated abstention

A. U. R. Butt, M. Asif, M. Waris, A. M. Talib, S. Alshuhri, A. Alomran

International Journal of Advanced Computer Science and Applications, 2026

Finds a template in PhiUSIIL's legitimate URLs that models learn as a shortcut: the kind of flaw your shortcut check should catch.

[Read](https://thesai.org/Downloads/Volume17No11/Paper_97-Does_Phishing_Detection_Transfer_A_Cross_Dataset_Audit.pdf)

2. Can features for phishing URL detection be trusted across diverse datasets? A case study with explainable AI

M. Mia, D. Derakhshan, M. M. A. Pritom

arXiv preprint, 2024

Accuracy falls to near chance across datasets, and SHAP shows the same feature pushing in opposite directions.

[Read](https://arxiv.org/abs/2411.09813)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** A phishing detector with explanations, and a list of dataset features that are too good to be true.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Run the starter**

  - Download PhiUSIIL and run `planned-xai-phishing.py --data` with `--given`.
  - Write down every feature the shortcut check flags.

You are done when you have the flagged list and the URL-only accuracy.

2. Step 2 · Weeks 2 and 3 **Explain the flags**

  - Read twenty URLs on each side of the threshold for every flagged feature.
  - Write one line per feature on why it separates the classes.

You are done when each flagged feature has a written reason.

3. Step 3 · Week 4 **Plan the reader test**

  - Pick fifty URLs, and agree with a second person on how to mark the suspicious part.
  - Mark them, and compare with the SHAP top features.

You are done when you have a first agreement number between readers and the model.

### Tools and data

- [PhiUSIIL phishing URL dataset](https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset) 235,795 legitimate and phishing URLs with 54 features.
- [scikit-learn](https://scikit-learn.org/stable/getting_started.html) Classical machine learning, pipelines and cross-validation.
- [SHAP](https://shap.readthedocs.io/en/latest/) Explanations based on Shapley values.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Skills you will use and learn

- Python, scikit-learn
- URL and web basics
- SHAP and LIME
- Dataset auditing

## Papers to read first

1. PhiUSIIL: A diverse security profile empowered phishing URL detection framework based on similarity index and incremental learning

Prasad, Chandra

Computers & Security, 2024

The phishing URL dataset this project uses.

[Read](https://doi.org/10.1016/j.cose.2023.103545)

2. A unified approach to interpreting model predictions

S. M. Lundberg, S.-I. Lee

NeurIPS (NIPS), 2017

SHAP: feature contributions grounded in Shapley values.

[Read](https://arxiv.org/abs/1705.07874)

3. "Why should I trust you?" Explaining the predictions of any classifier

M. T. Ribeiro, S. Singh, C. Guestrin

ACM SIGKDD (KDD), 2016

LIME: explain one prediction by fitting a simple model around it.

[Read](https://doi.org/10.1145/2939672.2939778)

4. Errors in the CICIDS2017 dataset and the significant differences in detection performances it makes

M. Lanvin, P.-F. Gimenez, Y. Han, F. Majorczyk, L. Mé, É. Totel

CRiSIS 2022 (LNCS, 2023)

Shows how dataset errors alone change reported accuracy.

[Read](https://doi.org/10.1007/978-3-031-31108-6_2)

## Interested?

No student has started this project yet. If you are a UCM graduate student, or will be soon, and it fits your interests, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu) with your CV, the project's name and a few lines on which research question you would start with. Reading two of the papers on this page first will make that conversation much better.

- **You start with a plan.** The first-month steps, milestones and starter code on this page are ready before you arrive.
- **Students lead the papers.** Four of the six M.Sc. theses I have supervised became journal articles with the student as lead author.
- **No research experience needed.** Python and curiosity are enough to start, and the department's graduate assistantships are open to you after your first semester.

[Email me](mailto:kar@ucmo.edu?subject=Open%20project%3A%20Why%20is%20this%20link%20phishing%3F%20Explaining%20phishing%20detectors) [How joining my group works](https://gkar87.github.io/join.html) [All open projects](https://gkar87.github.io/join.html#projects)

## More in side channels and applied AI

[Published work Acoustic side channels on phones](https://gkar87.github.io/research/side-channels.html) [Published work Explainable and applied AI](https://gkar87.github.io/research/applied-ai.html) [Published work Sharing spectrum fairly: fractional frequency reuse](https://gkar87.github.io/research/wireless-ffr.html) [Open project Do earbuds, smart speakers and video calls leak what you type?](https://gkar87.github.io/research/planned-acoustic.html)

- **Shares a question with other areas** [Explain it, then try to break it](https://gkar87.github.io/research.html#t-explain)
- **Background to read first** [Study guide: side channels and applied AI](https://gkar87.github.io/study.html#side-channels)
- **See it work** [6 demos in side channels and applied AI](https://gkar87.github.io/tryit.html#side-channels)
