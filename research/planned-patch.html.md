# Can a printed patch hide a pedestrian?

> An open student project: reproduce a printed patch that hides people from a detector, and test defenses against it.

Source: https://gkar87.github.io/research/planned-patch.html (this is a plain-text copy of that page for AI assistants and readers).

[Open projects](https://gkar87.github.io/join.html#projects) / Can a printed patch hide a pedestrian from the detector?

Open project · Connected vehicles

A pattern printed on a shirt or a board can make a person detector stop seeing the person carrying it. This project reproduces that attack against a current detector, safely in simulation and in the lab, and tests which defenses bring the person back and what they cost.

- Open to new graduate students
- Needs a GPU
- Public data, then lab photos
- Starter code

[Try the demo](https://gkar87.github.io/research/planned-patch.html#live-patch)

[Interested in this project? How to start →](https://gkar87.github.io/research/planned-patch.html#interested)

## The question

Can a printed patch on a shirt make a person invisible to a car's detector, and can we catch it?

## Why it matters

Pedestrian detection is a safety function; a patch that hides people is a physical attack on it.

## How we will test it

Reproduce a patch attack on a modern detector in simulation and in the lab, then test two kinds of defense and what they cost.

## Is this project for you?

A good fit if you enjoy adversarial attacks, defenses and computer vision. No research experience is needed: the first month below is a step-by-step plan.

- **Before you start**
  Python and PyTorch, and the basics of gradient-based optimization.

- **What you need**
  A GPU to train patches, and a printer for the lab tests.

- **Data**
  Public images (COCO) to start; lab photos of volunteers later.

- **Safety and ethics**
  Volunteers are photographed only in the lab, with their written consent.

## Project brief

- **Goal**
  A reproduced patch attack on a current person detector, in simulation and printed in the lab, and a side-by-side test of two defenses with their cost in false alarms.

- **Starting argument**
  A printed patch covering part of the torso can hide a person from the detector it was optimized against, at short range. It should carry over partly to similar detectors and much less to a transformer detector, and removing unusually sharp regions should defeat plain patches at a cost in false alarms.

- **What would prove it wrong**
  If patches stop working once printed and seen from a car's distances and angles, the physical threat is smaller than argued; if a defense costs more false alarms than it recovers people, it is not worth using.

A starting argument is the position the project begins from. The research tests it; it is not a result. The [research questions](https://gkar87.github.io/research/planned-patch.html#research-questions) split it into parts, and the [milestones](https://gkar87.github.io/research/planned-patch.html#milestones) and [first month](https://gkar87.github.io/research/planned-patch.html#start-here) give the steps.

### Key terms

- **Adversarial patch**
  A printed pattern optimized so a model makes a chosen mistake, here missing a person.

- **Recall**
  The share of real people the detector finds.

- **Transfer**
  Whether an attack made for one model also works on another it never saw.

- **White-box attack**
  An attack that uses the model's own gradients, which needs full access to the model.

- **Localize-and-remove defense**
  Find the part of the image that looks like a patch and gray it out before detection.

- **Certified defense**
  A defense with a proof that no patch of a given size can hide everything.

### Datasets

- [COCO](https://cocodataset.org/) The standard detection dataset, with a person class and the AP scoring everyone uses. **In this project:** People in everyday scenes, for the baseline and the digital attack.
- **Lab photos of volunteers** Pictures taken only with written consent. **In this project:** The printed-patch test at real distances, angles and lighting.

## Background

**

Our perception work asks how a car can see more: past the truck ahead, through other cars' sensors. This project asks the opposite question: how easily can someone make a car see less? Thys and colleagues showed that a printed board held in front of the body can hide a person from a detector. Detectors have changed since, and so have defenses: ObjectSeeker masks the image so that no patch can hide everything, and PAD finds the patch by how unlike its surroundings it is.

The project is a good fit for a student who likes both deep learning and security. Everything starts in simulation on public images; printed tests happen only in the lab, on volunteers who agreed in writing.

## Research questions

1. What share of the torso must a printed patch cover to hide most people from a modern detector (person recall below one half), at the distances and angles a car sees?

- **Hypothesis**
  A patch covering a modest share of the torso hides most people from the detector it was made for, at short range.
- **How we would test it**
  Optimize patches of several sizes in simulation and on COCO people, then print the best ones and test in the lab.

2. How much does a patch optimized for one detector lower person recall on YOLO-style and RF-DETR detectors it was not trained on?

- **Hypothesis**
  Patches carry over partly between detectors of the same family and much less to a transformer detector.
- **How we would test it**
  Test each patch on YOLO-style and RF-DETR detectors it was not trained on.

3. Which defense, localize-and-remove or certified masking, recovers more hidden people, and how many false alarms and how much time does each add?

- **Hypothesis**
  Removing unusually sharp regions works against plain patches; masking with guarantees costs more but survives smoother patches.
- **How we would test it**
  Run a localize-and-remove defense and a masking defense on clean and patched images, and report people found and false alarms.

### Expected contributions

- A reproduced patch attack on a current detector, in simulation and printed in the lab.
- A side-by-side test of two defenses, with their cost in false alarms.
- A test of whether the patch survives distance, angle and lighting.

## Milestones

One semester in four checkpoints. Each has something to show and a plain test for when it is done.

1. Weeks 1–2 **Starter and baseline**

  - The starter at three patch sizes, and a pretrained detector's person recall on COCO.

Done when you have both tables and can explain the gap between them.

2. Weeks 3–6 **Digital attack**

  - A patch optimized on a real detector, tested on images and detectors it never saw.

Done when a table gives recall with no patch, a random picture and the learned patch, per detector.

3. Weeks 7–10 **Printed and defended**

  - Printed patches tested in the lab, and two defenses run on the same images.

Done when a chart shows people found and false alarms for each defense.

4. Weeks 11–15 **Paper draft**

  - A short paper or poster and the code, without the printed patches themselves.

Done when every figure regenerates with one command.

## Approach, step by step

**

1. **Baseline** Detector recall on people in COCO and lab images.
2. **Attack** Optimize a patch on the detector, in simulation.
3. **Transfer** Test it on detectors it was not made for.
4. **Print** Test printed patches in the lab, with consent.
5. **Defend** Localize-and-remove and masking defenses, with their cost.

Attacks stay in simulation and in the lab. Film only volunteers who agreed in writing, and never point a patch at a camera or car you do not own.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

The detector decides; a printed patch is the stress test.

### If it works

A measured picture of how real the patch threat is for pedestrian detection, and which defense is worth its cost.

### Where it could fail

- Lab tests with a few volunteers are far from a street at night.
- A defense tested only against known patches can be beaten by an attacker who knows it.

### How we will know

People found and false alarms per image, for each patch and defense, in simulation and printed.

## Head start

Work done before the first student joins, so you start from running code and a short reading list.

### Starter code

Trains a small sliding-window person detector on synthetic street scenes, learns a printable patch that lowers its score, and tests a localize-and-remove defense, with false alarms on clean scenes reported.

**Real data:** COCO images with people to start; lab photos of volunteers later, with written consent.

[Download planned-patch.py](https://gkar87.github.io/research/code/planned-patch.py)

One Python file; the instructions are at the top. Without real data it runs on a built-in synthetic sample. That checks your setup; the numbers it prints are not results.

### First open questions

- How large must the patch be, as a share of the person's box, before most people vanish?
- Does cleaning sharp blocks bring the hidden people back, and what happens against a patch that is trained to stay smooth enough to pass the sharpness check?

### Recent work

1. PAD: Patch-agnostic defense against adversarial patch attacks

L. Jing, R. Wang, W. Ren, X. Dong, C. Zou

IEEE/CVF CVPR, 2024

Find the patch by how it differs from the image around it, then remove it.

[Read](https://arxiv.org/abs/2404.16452)

2. ObjectSeeker: Certifiably robust object detection against patch hiding attacks via patch-agnostic masking

C. Xiang, A. Valtchanov, S. Mahloujifar, P. Mittal

IEEE Symposium on Security and Privacy, 2023

Masking a patch without knowing where it is, with a guarantee.

[Read](https://arxiv.org/abs/2202.01811)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** A patch that hides people from a small detector in simulation, and a defense that brings them back.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Run the starter**

  - Run `planned-patch.py` with patch sizes 6, 8 and 12, and open `patch.png`.
  - Read Thys et al. below and list what their attack does that the starter does not (printing, angles, a real detector).

You are done when you have a table of people found for each size.

2. Step 2 · Weeks 2 and 3 **A real detector**

  - Run a pretrained detector in PyTorch on COCO images with people, and record its recall.
  - Optimize a patch on the person class with the detector's own gradients, in simulation only.

You are done when recall drops on images the patch never saw, or you know why it does not.

3. Step 3 · Week 4 **Plan the lab test**

  - Write a one-page plan for a printed test: distances, angles, lighting and how many volunteers.
  - Get the consent form approved before anyone is filmed.

You are done when the plan and the consent form are ready for my review.

### Tools and data

- [COCO](https://cocodataset.org/) The standard detection dataset, with a person class and the AP scoring everyone uses.
- [PyTorch](https://pytorch.org/get-started/locally/) Deep learning framework.
- [RF-DETR](https://rfdetr.roboflow.com) Real-time transformer detector; code and the Nano, Small, Medium and Large weights are Apache 2.0.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Skills you will use and learn

- Python, PyTorch
- Adversarial machine learning
- Object detection
- Experiment design with people

## Papers to read first

1. Fooling automated surveillance cameras: adversarial patches to attack person detection

S. Thys, W. Van Ranst, T. Goedemé

IEEE/CVF CVPR Workshops, 2019

A printed patch held in front of the body that hides the person from a detector.

[Read](https://arxiv.org/abs/1904.08653)

2. Adversarial patch

T. B. Brown, D. Mané, A. Roy, M. Abadi, J. Gilmer

arXiv preprint, 2017

The first universal, printable patch.

[Read](https://arxiv.org/abs/1712.09665)

3. Augmented vehicular reality: Enabling extended vision for future vehicles

H. Qiu, F. Ahmad, R. Govindan, M. Gruteser, F. Bai, **G. Kar**

HotMobile, 2017

Cars sharing what their sensors see, so a detector can see past the truck ahead.

[Read](https://doi.org/10.1145/3032970.3032976)

## Interested?

No student has started this project yet. If you are a UCM graduate student, or will be soon, and it fits your interests, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu) with your CV, the project's name and a few lines on which research question you would start with. Reading two of the papers on this page first will make that conversation much better.

- **You start with a plan.** The first-month steps, milestones and starter code on this page are ready before you arrive.
- **Students lead the papers.** Four of the six M.Sc. theses I have supervised became journal articles with the student as lead author.
- **No research experience needed.** Python and curiosity are enough to start, and the department's graduate assistantships are open to you after your first semester.

[Email me](mailto:kar@ucmo.edu?subject=Open%20project%3A%20Can%20a%20printed%20patch%20hide%20a%20pedestrian%20from%20the%20detector%3F) [How joining my group works](https://gkar87.github.io/join.html) [All open projects](https://gkar87.github.io/join.html#projects)

## More in connected vehicles

[Published work Connected vehicles: sensing, identity and trust](https://gkar87.github.io/research/vehicles.html) [Published work Extending what a car can see and sense](https://gkar87.github.io/research/perception.html) [Published work Scoring and coaching drivers from in-vehicle data](https://gkar87.github.io/research/driver-behavior.html) [Open project Catching GNSS spoofing with the car's own sensors](https://gkar87.github.io/research/planned-gnss.html)

- **Shares a question with other areas** [Catching false data and fake devices](https://gkar87.github.io/research.html#t-false)
- **Background to read first** [Study guide: connected vehicles](https://gkar87.github.io/study.html#vehicles)
