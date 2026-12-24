# What does a sign classifier look at?

> An open student project: heat maps for a traffic-sign classifier, sanity checks, and whether the maps catch a sticker attack.

Source: https://gkar87.github.io/research/planned-xai-signs.html (this is a plain-text copy of that page for AI assistants and readers).

[Open projects](https://gkar87.github.io/join.html#projects) / What does a traffic-sign classifier look at?

Open project · Connected vehicles

A car's camera has to read signs correctly, even with stickers on them. This project draws heat maps of what a sign classifier looks at and tests whether those maps can be trusted: a good first project in explainable AI.

- Open to new graduate students
- A laptop is enough to start
- Public data
- Starter code

[Interested in this project? How to start →](https://gkar87.github.io/research/planned-xai-signs.html#interested)

## The question

When a car's camera reads a sign, what part of the image is it really looking at?

## Why it matters

Heat maps are the usual answer, but some of them look the same even for a model that learned nothing.

## How we will test it

Draw heat maps for a sign classifier, put each method through sanity checks, and test whether the maps find a sticker that fools the model.

## Is this project for you?

A good fit if you enjoy images, heat maps and seeing what a model really looks at. No research experience is needed: the first month below is a step-by-step plan.

- **Before you start**
  Python, and a first deep-learning course or some PyTorch.

- **What you need**
  A laptop runs the starter. A GPU speeds up training the image classifier.

- **Data**
  Public traffic-sign images (GTSRB).

## Project brief

- **Goal**
  Sanity-check results for common heat-map methods on a traffic-sign classifier, and a patch test that shows whether the maps notice a physical attack.

- **Starting argument**
  A heat map is only useful if it changes when the model changes. Occlusion and Grad-CAM should pass that test; some plain gradient maps look much the same even for a model with random weights. A faithful map should move to a sticker when the sticker flips the answer.

- **What would prove it wrong**
  If every method passes the sanity checks, or none of them points at the sticker, the test does not separate trustworthy maps from the rest.

A starting argument is the position the project begins from. The research tests it; it is not a result. The [research questions](https://gkar87.github.io/research/planned-xai-signs.html#research-questions) split it into parts, and the [milestones](https://gkar87.github.io/research/planned-xai-signs.html#milestones) and [first month](https://gkar87.github.io/research/planned-xai-signs.html#start-here) give the steps.

### Key terms

- **Heat map (saliency map)**
  An image that colors each pixel by how much it mattered to the prediction.

- **Grad-CAM**
  A heat-map method that uses the gradients of a network's last convolution layer.

- **Occlusion**
  Covering part of the image and measuring how much the prediction drops.

- **Sanity check**
  Randomizing the model or the labels; a trustworthy heat map must change when they do.

- **Faithfulness**
  Whether an explanation reflects what the model really used, not just what looks plausible.

- **Rank correlation**
  A number that says how similar two orderings are, used to compare heat maps.

### Datasets

- [GTSRB, German traffic sign benchmark](https://benchmark.ini.rub.de/) More than 50,000 images of 43 sign classes. **In this project:** Traffic signs to train the classifier and draw maps for every class.

## Background

**

My perception work asks how a car can see more of the road; this project asks whether we can see what the car's model sees. Heat maps are the usual explanation for image models, but Adebayo and colleagues showed that some popular maps barely change when the model is randomized, so a map can look convincing and say nothing about the model. Traffic signs are a clean place to test this: the classes are clear, the images are small enough for a laptop, and stickers on a stop sign are a known physical attack, so we can ask whether the map notices when the model is fooled.

## Research questions

1. On GTSRB, which heat-map methods change clearly when the model's weights are randomized or its labels shuffled, measured by rank correlation with the trained model's maps?

- **Hypothesis**
  Occlusion and Grad-CAM pass; some plain gradient maps look much the same for a randomized model.
- **How we would test it**
  Compare maps from the trained model, a shuffled-label model and a randomized model with rank correlation on GTSRB.

2. When a sticker-like patch flips the prediction, what share of each method's heat map falls inside the patch?

- **Hypothesis**
  Faithful methods move to the patch when it changes the answer; others stay on the sign's outline.
- **How we would test it**
  Add patches of different sizes and places, and measure the share of the map inside the patch when the prediction flips.

3. For which sign classes does a large share of the heat map fall outside the sign, and does masking the background change accuracy on those classes?

- **Hypothesis**
  For a few classes, part of the evidence comes from around the sign, not from the sign itself.
- **How we would test it**
  Measure how much of each map falls outside the sign, per class, and retrain with the background masked.

### Expected contributions

- Sanity-check results for common heat-map methods on traffic signs.
- A patch test that shows whether explanations notice a physical attack.
- A notebook that later students can start from.

## Milestones

One semester in four checkpoints. Each has something to show and a plain test for when it is done.

1. Weeks 1–2 **Heat maps**

  - A sign classifier on GTSRB and heat maps for one image of each class.

Done when the maps for ten classes are saved and you have looked at every one.

2. Weeks 3–6 **Sanity checks**

  - Occlusion and Grad-CAM maps on a CNN, with the shuffled-label and random-weights checks.

Done when you can say which method passes both checks.

3. Weeks 7–10 **Stickers**

  - Signs with sticker-like patches, and whether the maps point at the patch.

Done when a figure shows the map moving to the patch when the prediction flips, or not.

4. Weeks 11–15 **Paper draft**

  - A short paper or poster and the notebook.

Done when every figure regenerates with one command.

## Approach, step by step

**

1. **Train** A small CNN on the German traffic sign benchmark.
2. **Explain** Occlusion, Grad-CAM and gradient maps for every class.
3. **Sanity check** Compare maps from trained, shuffled-label and randomized models.
4. **Patch test** Add sticker-like patches and see whether the maps find them.
5. **Report** A short paper or poster and the notebook.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

A camera model decides; the stress test is whether its explanation can be trusted.

### If it works

Students and engineers can tell which heat maps to believe for a perception model, and see an attack in the map.

### Where it could fail

- Small, clean images make the task easier than a real camera feed.
- Heat maps can pass sanity checks and still mislead.

### How we will know

Sanity-check scores per method, and the share of heat on the patch when an attack flips the answer.

## Head start

Work done before the first student joins, so you start from running code and a short reading list.

### Starter code

Trains a small sign classifier, draws occlusion heat maps of what it looks at, and runs the sanity check: a model trained on shuffled labels should produce different maps.

**Real data:** GTSRB, the German traffic sign benchmark.

[Download planned-xai-signs.py](https://gkar87.github.io/research/code/planned-xai-signs.py)

One Python file; the instructions are at the top. Without real data it runs on a built-in synthetic sample. That checks your setup; the numbers it prints are not results.

### First open questions

- Do the maps highlight the symbol inside the sign or the border and background?
- How different are the maps of the real model and the shuffled-label model?

### Recent work

1. CAM-based methods can see through walls

M. Taimeskhanov, R. Sicre, D. Garreau

ECML PKDD, 2024

Grad-CAM can light up parts of an image the model never saw, which is why the sanity checks matter.

[Read](https://arxiv.org/abs/2404.01964)

2. Exploring explainable artificial intelligence techniques for interpretable neural networks in traffic sign recognition systems

M. A. Khan, H. Park

Electronics, 2024

LIME and Grad-CAM on a GTSRB sign classifier: a baseline for the heat maps you will draw.

[Read](https://doi.org/10.3390/electronics13020306)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** A sign classifier with heat maps for every class, and a sanity check showing which maps you can trust.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Run the starter**

  - Download GTSRB and run `planned-xai-signs.py --data` on the training folder.
  - Open `signs_heatmaps.png` and write one line on what each map shows.

You are done when the script runs on the real images and you have looked at every map.

2. Step 2 · Weeks 2 and 3 **Move to a CNN**

  - Train a small CNN in PyTorch and get Grad-CAM and occlusion maps with Captum.
  - Repeat the shuffled-label sanity check for both methods.

You are done when you have a table of map correlation for each method and each check.

3. Step 3 · Week 4 **Plan the patch test**

  - Read the stop-sign sticker paper below.
  - Write a one-page plan: patch sizes and places, and how you will measure whether the map finds the patch.

You are done when the plan fits on one page and names the measure.

### Tools and data

- [GTSRB, German traffic sign benchmark](https://benchmark.ini.rub.de/) More than 50,000 images of 43 sign classes.
- [PyTorch](https://pytorch.org/get-started/locally/) Deep learning framework.
- [Captum](https://captum.ai/) Model interpretability for PyTorch.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Skills you will use and learn

- Python, PyTorch
- Image classification
- Grad-CAM and occlusion maps
- Experiment design

## Papers to read first

1. Man vs. computer: benchmarking machine learning algorithms for traffic sign recognition

J. Stallkamp, M. Schlipsing, J. Salmen, C. Igel

Neural Networks, 2012

The German traffic sign benchmark (GTSRB) this project uses.

[Read](https://doi.org/10.1016/j.neunet.2012.02.016)

2. Grad-CAM: visual explanations from deep networks via gradient-based localization

R. R. Selvaraju et al.

IEEE ICCV, 2017

The heat-map method most image papers use.

[Read](https://arxiv.org/abs/1610.02391)

3. Sanity checks for saliency maps

J. Adebayo, J. Gilmer, M. Muelly, I. Goodfellow, M. Hardt, B. Kim

NeurIPS, 2018

A simple test every explanation should pass: it must change when the model does.

[Read](https://arxiv.org/abs/1810.03292)

4. Robust physical-world attacks on deep learning visual classification

K. Eykholt et al.

IEEE CVPR, 2018

Stickers on a stop sign that fool a classifier.

[Read](https://arxiv.org/abs/1707.08945)

5. "Why should I trust you?" Explaining the predictions of any classifier

M. T. Ribeiro, S. Singh, C. Guestrin

ACM SIGKDD (KDD), 2016

LIME: explain one prediction by fitting a simple model around it.

[Read](https://doi.org/10.1145/2939672.2939778)

## Interested?

No student has started this project yet. If you are a UCM graduate student, or will be soon, and it fits your interests, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu) with your CV, the project's name and a few lines on which research question you would start with. Reading two of the papers on this page first will make that conversation much better.

- **You start with a plan.** The first-month steps, milestones and starter code on this page are ready before you arrive.
- **Students lead the papers.** Four of the six M.Sc. theses I have supervised became journal articles with the student as lead author.
- **No research experience needed.** Python and curiosity are enough to start, and the department's graduate assistantships are open to you after your first semester.

[Email me](mailto:kar@ucmo.edu?subject=Open%20project%3A%20What%20does%20a%20traffic-sign%20classifier%20look%20at%3F) [How joining my group works](https://gkar87.github.io/join.html) [All open projects](https://gkar87.github.io/join.html#projects)

## More in connected vehicles

[Published work Connected vehicles: sensing, identity and trust](https://gkar87.github.io/research/vehicles.html) [Published work Extending what a car can see and sense](https://gkar87.github.io/research/perception.html) [Published work Scoring and coaching drivers from in-vehicle data](https://gkar87.github.io/research/driver-behavior.html) [Open project Catching GNSS spoofing with the car's own sensors](https://gkar87.github.io/research/planned-gnss.html)

- **Shares a question with other areas** [Explain it, then try to break it](https://gkar87.github.io/research.html#t-explain)
- **Background to read first** [Study guide: connected vehicles](https://gkar87.github.io/study.html#vehicles)
- **See it work** [11 demos in connected vehicles](https://gkar87.github.io/tryit.html#vehicles)
