# Fairness with one knob: what does tuning buy?

> An open student project: tune a fairness penalty that slides between two fairness goals, and test whether the setting holds on new data.

Source: https://gkar87.github.io/research/planned-fairness.html (this is a plain-text copy of that page for AI assistants and readers).

[Open projects](https://gkar87.github.io/join.html#projects) / One knob for fairness: what does tuning it actually buy?

Open project · Side channels and applied AI

Many machine learning pipelines treat fairness as one more setting to tune. Our student-led study under submission slides a single fairness penalty between two goals, equal outcomes across groups and an even spread of benefit across individuals, and finds that the two pull against each other and that tuning on a small validation set can fail without warning. This project takes that to new data and asks how to tune fairness so that the result can be trusted.

- Open to new graduate students
- A laptop is enough
- Public data
- Starter code

[Interested in this project? How to start →](https://gkar87.github.io/research/planned-fairness.html#interested)

## The question

When fairness is a single setting to tune, which kind of fairness does turning it buy, and can the choice be trusted on new data?

## Why it matters

Models that decide about people are often tuned for fairness on a small validation set, and our submitted study shows that this can fail without warning.

## How we will test it

Train thousands of models with one penalty that slides between two fairness goals, then test the chosen setting on new states, new years and smaller validation sets.

## Is this project for you?

A good fit if you enjoy statistics, careful evaluation and questions about what counts as fair. No research experience is needed: the first month below is a step-by-step plan.

- **Before you start**
  Python and NumPy, and some statistics. The fairness measures are learned in the project.

- **What you need**
  A laptop.

- **Data**
  Public US census survey data (folktables), by state and year.

- **Safety and ethics**
  The data describe real people, so results are written with care for how they could be read.

## Project brief

- **Goal**
  A map of how far apart the settings that serve group parity and benefit inequality sit on census tasks from many states, a measured answer to how small a validation set can be, and a tuning procedure that reports its own uncertainty.

- **Starting argument**
  Two reasonable fairness goals, equal outcomes across groups and an even spread of benefit across individuals, should pull apart on most tasks, most of all where the groups' base rates differ. Below a few hundred rows per group, the setting picked on validation data should often not be the best one on fresh data.

- **What would prove it wrong**
  If the two goals move together, one setting serves both and the trade-off disappears; if small validation sets pick the same setting as large ones, tuning is more reliable than argued.

A starting argument is the position the project begins from. The research tests it; it is not a result. The [research questions](https://gkar87.github.io/research/planned-fairness.html#research-questions) split it into parts, and the [milestones](https://gkar87.github.io/research/planned-fairness.html#milestones) and [first month](https://gkar87.github.io/research/planned-fairness.html#start-here) give the steps.

### Key terms

- **Group parity**
  Equal rates of positive predictions across groups.

- **Benefit inequality**
  How unevenly the benefit of the predictions is spread across individuals, measured here with a generalized entropy index.

- **Base rate**
  How common the positive label is in each group.

- **Fairness penalty**
  An extra term in the training loss that pushes a model toward a fairness goal; its weight is the knob.

- **Validation set**
  Held-out data used to pick settings; if it is too small, the pick is noise.

- **Distribution shift**
  When new data, such as another state or year, differ from the data used for tuning.

### Datasets

- [folktables](https://github.com/socialfoundations/folktables) American Community Survey prediction tasks for every state and several years. **In this project:** Census prediction tasks for every state and several years, so a setting can be tested where the data shift.

## Background

**

Models that predict things about people, from loan decisions to which students may need support, are usually checked for fairness with one number and tuned with one setting. There are several reasonable definitions of fairness, and they cannot all hold at once. Our submitted study, led by UCM graduate student Tanushree Nepal, measures how strongly two of them pull against each other when a single setting slides between them, over thousands of models on six datasets.

The same tension appears in my M.S. thesis on [sharing spectrum in a cell](https://gkar87.github.io/research/wireless-ffr.html): giving more to users near the tower raises total speed but starves the edge, and the thesis scored each choice by throughput times fairness. This project asks the machine learning version of that question on public census data, where the data shift from state to state and year to year, and asks how much validation data a fairness setting really needs.

## Research questions

1. Across folktables tasks for several states, as the penalty slides from group parity toward benefit inequality, does improving one measure make the other worse?

- **Hypothesis**
  The two goals pull apart on most tasks, and the gap is widest where the groups' base rates differ most.
- **How we would test it**
  Sweep the mix and the strength of the penalty on folktables tasks for several states, and plot both measures for every model.

2. Below what validation-set size does the setting picked on validation differ from the best setting on a large held-out set in more than half of repeated draws?

- **Hypothesis**
  Below a few hundred rows per group, the setting picked on validation is often not the best one on fresh data.
- **How we would test it**
  Repeat the tuning on validation sets of many sizes and count how often the pick differs from the best setting on a large held-out set.

3. When a setting is tuned on one state and year, how much does the parity gap it buys change on other states and later years, and does the order of settings stay the same?

- **Hypothesis**
  The parity gap a setting buys shifts between states, while the order of settings stays roughly the same.
- **How we would test it**
  Tune on one state and year from folktables, then score the same setting on other states and later years.

### Expected contributions

- A map of how far apart the settings that serve group parity and benefit inequality sit, on census tasks from many states.
- A measured answer to how small a validation set can be before fairness tuning stops carrying over to new data.
- A tuning procedure that reports its own uncertainty, released as a notebook.

## Milestones

One semester in four checkpoints. Each has something to show and a plain test for when it is done.

1. Weeks 1–2 **Baseline**

  - The starter on one folktables task, matched against scikit-learn and Fairlearn's metrics.

Done when both fairness measures agree with Fairlearn's for the same predictions.

2. Weeks 3–6 **The trade-off**

  - A sweep over the mix and the strength of the penalty on three states.

Done when one chart per state shows parity gap against benefit inequality for every model.

3. Weeks 7–10 **Reliability**

  - Tuning repeated on validation sets of many sizes, and the picks scored on other states and years.

Done when a table says how often the pick holds, by validation size and by shift.

4. Weeks 11–15 **Paper draft**

  - A workshop-length paper and the notebook.

Done when every figure regenerates with one command and the draft is ready for my review.

## Approach, step by step

**

1. **Data** folktables census tasks for several states and years.
2. **Penalty** One loss that slides between group parity and benefit inequality.
3. **Sweep** Thousands of models over the mix and the strength.
4. **Tune** Pick a setting on validation sets of many sizes.
5. **Shift** Score the pick on new states and later years.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

A model decides about people; the stress test is whether its fairness setting means what we think it means.

### If it works

A practical rule for tuning fairness that says which goal a setting serves and how sure we can be about it.

### Where it could fail

- Census tasks are a stand-in for the systems that matter, such as hiring or lending.
- Group labels are simplified to two groups, which hides people who belong to several.

### How we will know

Accuracy, parity gap and benefit inequality for every setting, and how often a pick made on validation holds on new states and years.

## Head start

Work done before the first student joins, so you start from running code and a short reading list.

### Starter code

Trains logistic regression with one penalty that slides between group parity and benefit inequality, sweeps the mix, and checks how often a setting picked on a small validation set differs from the best one on the rest of the data.

**Real data:** folktables census tasks (income, employment) for several states and years, saved as CSV with a 0/1 group column.

[Download planned-fairness.py](https://gkar87.github.io/research/code/planned-fairness.py)

One Python file; the instructions are at the top. Without real data it runs on a built-in synthetic sample. That checks your setup; the numbers it prints are not results.

### First open questions

- On real data, how far apart are the settings that minimize the parity gap and the ones that minimize benefit inequality?
- How small can the validation set get before the setting picked there stops being the best one on fresh data?

### Recent work

1. A reductions approach to fair classification

A. Agarwal, A. Beygelzimer, M. Dudík, J. Langford, H. Wallach

ICML, 2018

Fairness as a constraint instead of a penalty; the method behind Fairlearn's reductions.

[Read](https://arxiv.org/abs/1803.02453)

2. Retiring Adult: New datasets for fair machine learning

F. Ding, M. Hardt, J. Miller, L. Schmidt

NeurIPS, 2021

Census tasks by state and year, so a fairness setting can be tested where the data shift.

[Read](https://arxiv.org/abs/2108.04884)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** The starter running on one real census task, with both fairness measures for every setting.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Run the starter**

  - Run `planned-fairness.py` and read the summary of our submitted paper (ask me for the draft).
  - Explain in two sentences why the parity gap and benefit inequality move in opposite directions in its table.

You are done when you can say what alpha and lam do without looking.

2. Step 2 · Weeks 2 and 3 **Real data**

  - Install folktables, download the income task for one state, and save it as a CSV with a 0/1 group column.
  - Run the starter with `--data` and compare its unpenalized model with scikit-learn's logistic regression.

You are done when both fairness measures are reported for the real task.

3. Step 3 · Week 4 **Plan the sweep**

  - Pick three states and two years, and write down which settings and validation sizes you will test.
  - Read Speicher et al. below and check the starter's benefit-inequality formula against theirs.

You are done when the plan fits on one page and the formula check is written down.

### Tools and data

- [folktables](https://github.com/socialfoundations/folktables) American Community Survey prediction tasks for every state and several years.
- [Fairlearn](https://fairlearn.org/) Open-source fairness metrics and mitigation methods for scikit-learn models.
- [scikit-learn](https://scikit-learn.org/stable/getting_started.html) Classical machine learning, pipelines and cross-validation.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Skills you will use and learn

- Python, NumPy, scikit-learn
- Fairness measures and their trade-offs
- Careful evaluation and uncertainty
- Writing about results that affect people

## Papers to read first

1. One knob, two objectives: group parity, benefit inequality, and the reliability of fairness tuning

T. Nepal, **G. Kar**

Manuscript, submitted

Our student-led study this project grows from; ask me for the draft.

[Read](https://gkar87.github.io/publications.html#sum-nepal2026knob)

2. Inherent trade-offs in the fair determination of risk scores

J. Kleinberg, S. Mullainathan, M. Raghavan

ITCS, 2017

Why common fairness goals cannot all hold at once.

[Read](https://arxiv.org/abs/1609.05807)

3. Equality of opportunity in supervised learning

M. Hardt, E. Price, N. Srebro

NeurIPS, 2016

A group fairness goal defined on error rates, and how to reach it after training.

[Read](https://arxiv.org/abs/1610.02413)

4. A unified approach to quantifying algorithmic unfairness: measuring individual and group unfairness via inequality indices

T. Speicher et al.

ACM KDD, 2018

The benefit-inequality measure the starter uses, and how it splits into within-group and between-group parts.

[Read](https://arxiv.org/abs/1807.00787)

5. Retiring Adult: New datasets for fair machine learning

F. Ding, M. Hardt, J. Miller, L. Schmidt

NeurIPS, 2021

Census tasks by state and year, so a fairness setting can be tested where the data shift.

[Read](https://arxiv.org/abs/2108.04884)

## Interested?

No student has started this project yet. If you are a UCM graduate student, or will be soon, and it fits your interests, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu) with your CV, the project's name and a few lines on which research question you would start with. Reading two of the papers on this page first will make that conversation much better.

- **You start with a plan.** The first-month steps, milestones and starter code on this page are ready before you arrive.
- **Students lead the papers.** Four of the six M.Sc. theses I have supervised became journal articles with the student as lead author.
- **No research experience needed.** Python and curiosity are enough to start, and the department's graduate assistantships are open to you after your first semester.

[Email me](mailto:kar@ucmo.edu?subject=Open%20project%3A%20One%20knob%20for%20fairness%3A%20what%20does%20tuning%20it%20actually%20buy%3F) [How joining my group works](https://gkar87.github.io/join.html) [All open projects](https://gkar87.github.io/join.html#projects)

## More in side channels and applied AI

[Published work Acoustic side channels on phones](https://gkar87.github.io/research/side-channels.html) [Published work Explainable and applied AI](https://gkar87.github.io/research/applied-ai.html) [Published work Sharing spectrum fairly: fractional frequency reuse](https://gkar87.github.io/research/wireless-ffr.html) [Open project Do earbuds, smart speakers and video calls leak what you type?](https://gkar87.github.io/research/planned-acoustic.html)

- **Shares a question with other areas** [Explain it, then try to break it](https://gkar87.github.io/research.html#t-explain)
- **Background to read first** [Study guide: side channels and applied AI](https://gkar87.github.io/study.html#side-channels)
- **See it work** [6 demos in side channels and applied AI](https://gkar87.github.io/tryit.html#side-channels)
