# Explaining driver identification from car data

> An open student project: which in-car signals identify the driver, explained, and how much a dongle or app could learn.

Source: https://gkar87.github.io/research/planned-xai-driver.html (this is a plain-text copy of that page for AI assistants and readers).

[Open projects](https://gkar87.github.io/join.html#projects) / Who is driving, and what gives them away?

Open project · Connected vehicles

Cars log dozens of signals every second, and those signals can identify the driver. This project trains a driver-identification model on a public dataset and explains which signals give each driver away, which matters for theft protection and for privacy.

- Open to new graduate students
- A laptop is enough
- Public data
- Starter code

[Interested in this project? How to start →](https://gkar87.github.io/research/planned-xai-driver.html#interested)

## The question

Which of a car's signals give away who is driving?

## Why it matters

Telling drivers apart protects against theft, but the same signals can identify people who never agreed to it.

## How we will test it

Train a driver classifier on a public dataset, explain it, and check how much a dongle or phone app could learn.

## Is this project for you?

A good fit if you enjoy cars, privacy and explaining a model's decisions. No research experience is needed: the first month below is a step-by-step plan.

- **Before you start**
  Python, pandas and scikit-learn.

- **What you need**
  A laptop.

- **Data**
  Public in-car data (HCRL driving dataset: ten drivers, 51 signals).

- **Safety and ethics**
  Public data only. No one's driving is recorded without their written consent.

## Project brief

- **Goal**
  A ranked, explained list of the in-car signals that identify drivers, a check of whether they describe the driver or the trip, and a measured answer to how much a dongle or phone app could learn.

- **Starting argument**
  Pedal and steering habits carry most of a driver's identity, and explanation methods should agree on the top few signals. Some highly ranked signals, such as engine temperature, describe the trip rather than the person and should lose value on new trips. Even the few signals a dongle collects should tell drivers apart well above chance.

- **What would prove it wrong**
  If the top signals are all trip conditions, the model recognizes trips, not people; if dongle signals alone are near chance, the privacy risk is smaller than argued.

A starting argument is the position the project begins from. The research tests it; it is not a result. The [research questions](https://gkar87.github.io/research/planned-xai-driver.html#research-questions) split it into parts, and the [milestones](https://gkar87.github.io/research/planned-xai-driver.html#milestones) and [first month](https://gkar87.github.io/research/planned-xai-driver.html#start-here) give the steps.

### Key terms

- **Driver identification**
  Telling who is driving from how the car is driven.

- **SHAP value**
  A per-prediction share of credit for each input, from Shapley values in game theory.

- **Permutation importance**
  How much accuracy drops when one signal's values are shuffled.

- **Data leakage**
  When a test sample is too close to the training data, such as two seconds from the same drive, so scores look better than they are.

- **OBD-II dongle**
  A small device plugged into the car's diagnostic port, used by insurers and apps to read a few signals.

- **Correlated features**
  Signals that move together, which makes explanation methods split credit in confusing ways.

### Datasets

- [HCRL driving dataset](https://sites.google.com/hksecurity.net/hcrl/Datasets/driving-dataset) Ten drivers, 51 in-car signals logged once a second; cite the paper when you use it. **In this project:** Ten drivers on fixed routes: who drove is the label.

## Background

**

Our PredriveID work showed that the rhythm of starting a car is enough to tell drivers apart. A public dataset of ten drivers lets students take the next step: train a driver classifier on in-car signals, then explain which signals carry the identity. That answer matters twice. It helps anti-theft systems pick reliable signals, and it tells privacy rules which signals should not leave the car, because a dongle or app that sees them can identify people.

## Research questions

1. On the HCRL driving data split in time, do permutation importance, SHAP and drop-and-retrain put the same signals in their top five?

- **Hypothesis**
  Pedal and steering behavior carry most of the identity, and the methods agree on the top few signals.
- **How we would test it**
  Compare permutation importance, SHAP and drop-and-retrain on the HCRL data with a split in time.

2. Do the top signals stay on top when the model is tested on separate stretches of driving rather than nearby seconds, or are they trip conditions such as engine temperature?

- **Hypothesis**
  Some top signals describe the trip (engine temperature, fuel) rather than the person, and lose value on new trips.
- **How we would test it**
  Explain models tested on nearby and on separate stretches of driving, and compare which signals stay on top.

3. Using only the signals an insurance dongle or phone app collects, how far above chance can a model tell the ten drivers apart?

- **Hypothesis**
  A handful of signals still tells drivers apart well above chance.
- **How we would test it**
  Retrain with only the signals a dongle or phone app would see and report accuracy and the signals it uses.

### Expected contributions

- A ranked, explained list of the signals that identify drivers.
- A measured answer to how much a dongle or app could learn about who drives.
- A notebook that later students can start from.

## Milestones

One semester in four checkpoints. Each has something to show and a plain test for when it is done.

1. Weeks 1–2 **Identify**

  - Driver identification on the HCRL data with a split in time.

Done when you report accuracy for neighboring and separated windows.

2. Weeks 3–6 **Explain**

  - Which signals identify each driver, from two explanation methods.

Done when a chart per driver shows the top signals, and the methods are compared.

3. Weeks 7–10 **Privacy**

  - How well drivers are identified from the few signals a dongle or app sees.

Done when you can say whether a dongle alone gives drivers away.

4. Weeks 11–15 **Paper draft**

  - A short paper or poster and the notebook.

Done when every figure regenerates with one command.

## Approach, step by step

**

1. **Windows** Cut each drive into one-minute windows of summary statistics.
2. **Identify** Train a driver classifier with a split in time.
3. **Explain** Rank signals per driver with three methods.
4. **Habits or trips** Test which signals survive on separate stretches of driving.
5. **Privacy check** Retrain on dongle-visible signals only.

The project uses the public dataset only; record no one's driving without their written consent.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

In-car signals are the input; the driver's habits are the fingerprint.

### If it works

A clear account of which signals identify drivers, useful for anti-theft design and for privacy rules.

### Where it could fail

- Ten drivers on fixed routes is a small, tidy sample.
- Explanations of correlated signals can split credit in confusing ways.

### How we will know

Accuracy on separated stretches of driving, agreement between methods, and accuracy from dongle signals alone.

## Head start

Work done before the first student joins, so you start from running code and a short reading list.

### Starter code

Cuts drives into one-minute windows, names the driver from each, and shows which signals give each driver away. A privacy check asks how well it works with only what an insurance dongle sees.

**Real data:** HCRL driving dataset: ten drivers, 51 in-car signals at one sample per second.

[Download planned-xai-driver.py](https://gkar87.github.io/research/code/planned-xai-driver.py)

One Python file; the instructions are at the top. Without real data it runs on a built-in synthetic sample. That checks your setup; the numbers it prints are not results.

### First open questions

- Is the driver recognized by habits (pedals, steering) or by the route and the car's state?
- Do the explanations stay the same when you train on one week and test on another?

### Recent work

1. A critical roadmap to driver authentication via CAN bus: dataset review, introduction of the Kidmose CANid Dataset (KCID), and proof of concept

B. E. Kidmose, A. B. Kidmose, C. C. Zou

arXiv preprint, 2025

Reviews the public driver datasets, this one included: one fixed route, decoded OBD-II signals at 1 Hz. Know these limits before you trust an explanation.

[Read](https://arxiv.org/abs/2510.25856)

2. Continual learning for behavior-based driver identification

M. Fanan, D. Dalle Pezze, E. Efatinasab, R. Carli, M. Rampazzo, G. A. Susto

Engineering Applications of Artificial Intelligence, 2025

Driving habits drift over time on the same dataset, a reason to split by time and to check whether explanations drift too.

[Read](https://doi.org/10.1016/j.engappai.2025.110459)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** A driver classifier with explanations, and a first answer to how much a dongle could learn.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Run the starter**

  - Download the HCRL driving dataset and run `planned-xai-driver.py --data` on it.
  - Rename the dongle signal list in the script to the real column names.

You are done when the script reports accuracy, top signals and the dongle-only accuracy.

2. Step 2 · Weeks 2 and 3 **Make the split honest**

  - Leave a gap of several minutes between training and test windows for each driver.
  - Compare accuracy and top signals with and without the gap.

You are done when you can say which signals survive the stricter split.

3. Step 3 · Week 4 **Compare explanations**

  - Add SHAP and drop-and-retrain importance.
  - Make one chart per driver with the top signals from each method.

You are done when the charts are saved and you have written what they agree on.

### Tools and data

- [HCRL driving dataset](https://sites.google.com/hksecurity.net/hcrl/Datasets/driving-dataset) Ten drivers, 51 in-car signals logged once a second; cite the paper when you use it.
- [scikit-learn](https://scikit-learn.org/stable/getting_started.html) Classical machine learning, pipelines and cross-validation.
- [SHAP](https://shap.readthedocs.io/en/latest/) Explanations based on Shapley values.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Skills you will use and learn

- Python, pandas, scikit-learn
- Time-series features
- SHAP and permutation importance
- Privacy thinking

## Papers to read first

1. Know your master: driver profiling-based anti-theft method

B. I. Kwak, J. Woo, H. K. Kim

PST, 2016

The driving dataset this project uses, and its first driver classifier.

[Read](https://doi.org/10.1109/PST.2016.7906929)

2. Automobile driver fingerprinting

M. Enev, A. Takakuwa, K. Koscher, T. Kohno

Proceedings on Privacy Enhancing Technologies, 2016

How few signals it takes to tell drivers apart, and why that is a privacy risk.

[Read](https://doi.org/10.1515/popets-2015-0029)

3. A unified approach to interpreting model predictions

S. M. Lundberg, S.-I. Lee

NeurIPS (NIPS), 2017

SHAP: feature contributions grounded in Shapley values.

[Read](https://arxiv.org/abs/1705.07874)

4. "Why should I trust you?" Explaining the predictions of any classifier

M. T. Ribeiro, S. Singh, C. Guestrin

ACM SIGKDD (KDD), 2016

LIME: explain one prediction by fitting a simple model around it.

[Read](https://doi.org/10.1145/2939672.2939778)

## Interested?

No student has started this project yet. If you are a UCM graduate student, or will be soon, and it fits your interests, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu) with your CV, the project's name and a few lines on which research question you would start with. Reading two of the papers on this page first will make that conversation much better.

- **You start with a plan.** The first-month steps, milestones and starter code on this page are ready before you arrive.
- **Students lead the papers.** Four of the six M.Sc. theses I have supervised became journal articles with the student as lead author.
- **No research experience needed.** Python and curiosity are enough to start, and the department's graduate assistantships are open to you after your first semester.

[Email me](mailto:kar@ucmo.edu?subject=Open%20project%3A%20Who%20is%20driving%2C%20and%20what%20gives%20them%20away%3F) [How joining my group works](https://gkar87.github.io/join.html) [All open projects](https://gkar87.github.io/join.html#projects)

## More in connected vehicles

[Published work Connected vehicles: sensing, identity and trust](https://gkar87.github.io/research/vehicles.html) [Published work Extending what a car can see and sense](https://gkar87.github.io/research/perception.html) [Published work Scoring and coaching drivers from in-vehicle data](https://gkar87.github.io/research/driver-behavior.html) [Open project Catching GNSS spoofing with the car's own sensors](https://gkar87.github.io/research/planned-gnss.html)

- **Shares a question with other areas** [What signals give away](https://gkar87.github.io/research.html#t-signals)
- **Background to read first** [Study guide: connected vehicles](https://gkar87.github.io/study.html#vehicles)
- **See it work** [11 demos in connected vehicles](https://gkar87.github.io/tryit.html#vehicles)
