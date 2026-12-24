# Few-shot detection of rare road objects

> An open student project: teach a detector a rare road object from a few examples, and compare with text-prompted detectors.

Source: https://gkar87.github.io/research/planned-fewshot.html (this is a plain-text copy of that page for AI assistants and readers).

[Open projects](https://gkar87.github.io/join.html#projects) / Teaching a car's detector a new object from a few examples

Open project · Connected vehicles

A car's detector knows the objects it was trained on: cars, people, signs. The road also brings debris, fallen cargo and vehicles that did not exist when the model was trained. This project measures how few labeled examples a detector needs to learn such an object, and when describing it in words is enough.

- Open to new graduate students
- Needs a GPU
- Public data
- Starter code

[Try the demo](https://gkar87.github.io/research/planned-fewshot.html#live-shots)

[Interested in this project? How to start →](https://gkar87.github.io/research/planned-fewshot.html#interested)

## The question

How few labeled pictures does a detector need to learn a new kind of object on the road?

## Why it matters

Debris, fallen cargo and new kinds of scooters are rare, so there are never enough labeled examples of them.

## How we will test it

Compare fine-tuning on a few examples with asking an open-vocabulary model in words, on rare road classes and a public benchmark.

## Is this project for you?

A good fit if you enjoy computer vision and vision-language models. No research experience is needed: the first month below is a step-by-step plan.

- **Before you start**
  Python and PyTorch, and having trained at least one neural network.

- **What you need**
  A GPU for fine-tuning detectors. The starter's simulation runs on a laptop.

- **Data**
  Public detection sets (Roboflow100-VL, BDD100K), plus your own photos of rare objects.

## Project brief

- **Goal**
  A comparison of few-shot fine-tuning and text prompts on rare road objects, with the spread across example picks, a small labeled set of rare road objects, and advice on how many examples to label.

- **Starting argument**
  Describing an object in words should win when only one or two labeled pictures exist, and a handful of labeled pictures should overtake words for objects that are unusual. Which few pictures were picked matters about as much as which method is used, so every result needs its spread.

- **What would prove it wrong**
  If text prompts beat fine-tuning at every number of examples, or if results barely change between picks, the starting picture is wrong.

A starting argument is the position the project begins from. The research tests it; it is not a result. The [research questions](https://gkar87.github.io/research/planned-fewshot.html#research-questions) split it into parts, and the [milestones](https://gkar87.github.io/research/planned-fewshot.html#milestones) and [first month](https://gkar87.github.io/research/planned-fewshot.html#start-here) give the steps.

### Key terms

- **Few-shot learning**
  Teaching a model a new class from a handful (K) of labeled examples.

- **Open-vocabulary detector**
  A detector that finds objects from a text prompt, such as "fallen cargo", with no labeled examples.

- **K-shot**
  The number of labeled examples per class: 1-shot, 5-shot and so on.

- **AP**
  Average precision: the standard detection score, combining how many objects are found with how many boxes are wrong.

- **Fine-tuning**
  Continuing to train a pre-trained model on new data.

- **Auto-labeling**
  Letting a large model draw the boxes, then correcting some by hand.

### Datasets

- [Roboflow100-VL](https://rf100-vl.org/) One hundred detection datasets of rare classes, for few-shot and zero-shot tests (Apache 2.0). **In this project:** Rare classes in many domains, with a protocol to copy.
- [BDD100K](https://github.com/bdd100k/bdd100k) Dash-cam videos from many cities, with boxes and tracks at five frames a second. **In this project:** Road scenes in which to find rare road objects.
- **Your own photos** Pictures of a rare road object you choose. **In this project:** A small, documented class that no benchmark has.

## Background

**

Our review of object detection, written with M. S. I. Khan and now under review, follows the field from convolutional detectors to transformers and to few-shot methods that learn new classes from a handful of examples, and names the move to foundation and vision-language models, which take a text prompt instead of examples, as an open challenge. This project tests that last step where it matters for cars: rare objects on the road.

Few-shot results are known to swing with which examples are picked, and large vision-language models still fail on classes that are rare in their training data, as Roboflow's RF100-VL benchmark shows. A careful comparison on road classes, with the spread reported, is a useful and very doable first paper. Roboflow's tutorials on labeling with Grounding DINO and then training a small detector suggest the third question: whether a big model can do the labeling.

## Research questions

1. On rare road classes and RF100-VL, at what number of labeled examples does a fine-tuned small detector first beat Grounding DINO and OWLv2 text prompts on average precision?

- **Hypothesis**
  Prompts win at one or two examples; a handful of labeled examples overtakes them for unusual objects.
- **How we would test it**
  Fine-tune small detectors on K = 1 to 30 examples and compare with Grounding DINO and OWLv2 prompts on the same test images.

2. With only a few labeled examples, is the spread in average precision across random picks of those examples as large as the gap between methods?

- **Hypothesis**
  The spread across random picks is as large as the gap between methods at small K.
- **How we would test it**
  Repeat every K with several random picks and report the mean and spread, as TFA recommends.

3. How close does a detector trained on Grounding DINO's labels, with a share of them corrected by hand, come to one trained on hand labels, measured by average precision?

- **Hypothesis**
  Auto-labels plus a few corrected boxes come close to hand labels for common shapes and fail for unusual ones.
- **How we would test it**
  Label images with Grounding DINO, correct a share of the boxes, train a small detector, and compare with hand labels.

### Expected contributions

- A comparison of few-shot fine-tuning and text prompts on rare road objects, with the spread across example picks.
- A small, documented set of rare road objects with labels.
- Advice on how many examples to label, tied to our review of the field.

## Milestones

One semester in four checkpoints. Each has something to show and a plain test for when it is done.

1. Weeks 1–2 **Zero-shot**

  - Grounding DINO and OWLv2 scored on three rare classes with the starter's AP code.

Done when a table gives AP per class and prompt.

2. Weeks 3–6 **Few shots**

  - Small detectors fine-tuned on K = 1, 5, 10 and 30 examples, with three random picks each.

Done when one chart shows AP against K with error bars, next to the prompts.

3. Weeks 7–10 **Auto-labels**

  - A detector trained on Grounding DINO's labels, with and without a share of them corrected.

Done when you can say how much correcting is worth it.

4. Weeks 11–15 **Paper draft**

  - A short paper and the labeled rare-object set.

Done when every figure regenerates with one command.

## Approach, step by step

**

1. **Pick classes** Rare road objects and RF100-VL datasets.
2. **Prompt** Grounding DINO and OWLv2 with words only.
3. **Few shots** Fine-tune a small detector on K examples, several picks.
4. **Auto-label** Let a large model label, correct some, retrain.
5. **Report** AP with its spread for every method and K.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

The detector decides; the test is how little data it needs for something new.

### If it works

A practical rule for how many examples to label for a new road object, and when a text prompt is enough.

### Where it could fail

- Rare-class test sets are small, so results have wide error bars.
- Benchmarks may contain images the large models already saw in training.

### How we will know

AP for each method at each K, with the spread across example picks, on road classes and on RF100-VL.

## Head start

Work done before the first student joins, so you start from running code and a short reading list.

### Starter code

Scores detections with average precision from COCO-format files, and runs a small simulation of few-shot detection: prototype, small classifier and text-prompt scoring of proposals, repeated over random picks of the K examples.

**Real data:** Roboflow100-VL datasets, plus rare classes from BDD100K or your own photos.

[Download planned-fewshot.py](https://gkar87.github.io/research/code/planned-fewshot.py)

One Python file; the instructions are at the top. Without real data it runs on a built-in synthetic sample. That checks your setup; the numbers it prints are not results.

### First open questions

- For your new class, at what K do labeled examples beat a good text prompt?
- How much does AP change between two different random picks of the same K examples?

### Recent work

1. Roboflow100-VL: A multi-domain object detection benchmark for vision-language models

P. Robicheaux, M. Popov, A. Madan, I. Robinson, J. Nelson, D. Ramanan, N. Peri

NeurIPS, 2025

One hundred datasets of rare classes, and a few-shot protocol to copy.

[Read](https://arxiv.org/abs/2505.20612)

2. RF-DETR: Neural architecture search for real-time detection transformers

I. Robinson, P. Robicheaux, M. Popov, D. Ramanan, N. Peri

arXiv preprint, 2025

A real-time transformer detector built to be fine-tuned; small sizes are open source.

[Read](https://arxiv.org/abs/2511.09554)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** A first few-shot result on one rare class, scored the same way as the benchmark.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Run the starter**

  - Run `planned-fewshot.py` and read the TFA paper below; match the starter's table to their argument about variance.
  - Read our review's draft (ask me) for the map of methods.

You are done when you can say why the starter repeats each K several times.

2. Step 2 · Weeks 2 and 3 **Pick a class**

  - Download one RF100-VL dataset and find one rare class in BDD100K or in your own photos.
  - Run Grounding DINO with a text prompt and score it with `planned-fewshot.py --gt --pred`.

You are done when you have a zero-shot AP for both classes.

3. Step 3 · Week 4 **Few shots**

  - Fine-tune RF-DETR (Nano) on 5 and 10 examples, three random picks each.
  - Add the results to the same table.

You are done when one table compares prompts and few-shot fine-tuning with their spread.

### Tools and data

- [Roboflow100-VL](https://rf100-vl.org/) One hundred detection datasets of rare classes, for few-shot and zero-shot tests (Apache 2.0).
- [BDD100K](https://github.com/bdd100k/bdd100k) Dash-cam videos from many cities, with boxes and tracks at five frames a second.
- [RF-DETR](https://rfdetr.roboflow.com) Real-time transformer detector; code and the Nano, Small, Medium and Large weights are Apache 2.0.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Skills you will use and learn

- Python, PyTorch
- Fine-tuning detectors
- Vision-language models
- Careful evaluation

## Papers to read first

1. The evolution of object detection: a systematic review of transformer-based and few-shot learning approaches

M. S. I. Khan, **G. Kar**

Manuscript, submitted

Our review of the two families this project compares; ask me for the draft.

[Read](https://gkar87.github.io/publications.html#submitted)

2. End-to-end object detection with transformers

N. Carion, F. Massa, G. Synnaeve, N. Usunier, A. Kirillov, S. Zagoruyko

ECCV, 2020

DETR: detection as predicting a set of boxes, the start of transformer detectors.

[Read](https://arxiv.org/abs/2005.12872)

3. Frustratingly simple few-shot object detection

X. Wang, T. E. Huang, T. Darrell, J. E. Gonzalez, F. Yu

ICML, 2020

Fine-tuning only the last layer works well, and results swing with which examples you pick.

[Read](https://arxiv.org/abs/2003.06957)

4. Grounding DINO: Marrying DINO with grounded pre-training for open-set object detection

S. Liu et al.

ECCV, 2024

Find objects from a text prompt, with no examples at all.

[Read](https://arxiv.org/abs/2303.05499)

5. Scaling open-vocabulary object detection

M. Minderer, A. Gritsenko, N. Houlsby

NeurIPS, 2023

OWLv2: a second open-vocabulary detector, which also accepts an example image as the prompt.

[Read](https://arxiv.org/abs/2306.09683)

## Interested?

No student has started this project yet. If you are a UCM graduate student, or will be soon, and it fits your interests, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu) with your CV, the project's name and a few lines on which research question you would start with. Reading two of the papers on this page first will make that conversation much better.

- **You start with a plan.** The first-month steps, milestones and starter code on this page are ready before you arrive.
- **Students lead the papers.** Four of the six M.Sc. theses I have supervised became journal articles with the student as lead author.
- **No research experience needed.** Python and curiosity are enough to start, and the department's graduate assistantships are open to you after your first semester.

[Email me](mailto:kar@ucmo.edu?subject=Open%20project%3A%20Teaching%20a%20car%27s%20detector%20a%20new%20object%20from%20a%20few%20examples) [How joining my group works](https://gkar87.github.io/join.html) [All open projects](https://gkar87.github.io/join.html#projects)

## More in connected vehicles

[Published work Connected vehicles: sensing, identity and trust](https://gkar87.github.io/research/vehicles.html) [Published work Extending what a car can see and sense](https://gkar87.github.io/research/perception.html) [Published work Scoring and coaching drivers from in-vehicle data](https://gkar87.github.io/research/driver-behavior.html) [Open project Catching GNSS spoofing with the car's own sensors](https://gkar87.github.io/research/planned-gnss.html)

- **Background to read first** [Study guide: connected vehicles](https://gkar87.github.io/study.html#vehicles)
