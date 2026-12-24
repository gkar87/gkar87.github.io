# Catching ghost vehicles in V2X messages

> Connected cars broadcast position and speed many times a second; other cars act on them. An open project catching messages about cars that are not there.

Source: https://gkar87.github.io/research/planned-v2x.html (this is a plain-text copy of that page for AI assistants and readers).

[Open projects](https://gkar87.github.io/join.html#projects) / Catching ghost vehicles in V2X messages

Open project · Connected vehicles

Connected cars broadcast their position and speed many times a second, and other cars act on those messages. This project detects messages that describe cars that are not there.

- Open to new graduate students
- A laptop is enough to start
- Public data
- Starter code

[Try the demo](https://gkar87.github.io/research/planned-v2x.html#live-v2x)

[Interested in this project? How to start →](https://gkar87.github.io/research/planned-v2x.html#interested)

## The question

Can a connected car tell when a V2X message describes a vehicle that is not there?

## Why it matters

A signature proves who sent a message, not that it is true, and a fake car braking hard ahead can trigger emergency braking behind it.

## How we will test it

Evaluate plausibility checks on public misbehavior datasets and simulated attacks, add roadside and on-board sensors, and profile each detector on embedded boards.

## Is this project for you?

A good fit if you enjoy vehicles that talk to each other, simulation and plausibility checks. No research experience is needed: the first month below is a step-by-step plan.

- **Before you start**
  Python and pandas, and the basic physics of position, speed and heading.

- **What you need**
  A laptop for the traffic simulation. An embedded board later, to profile each detector.

- **Data**
  Public misbehavior logs (VeReMi and VeReMi Extension), plus simulated traffic.

## Project brief

- **Goal**
  A layered ghost-vehicle detector that combines plausibility checks with roadside and on-board sensors, a map of where attacks can still hide, and run times on roadside and on-board hardware.

- **Starting argument**
  A digital signature proves who sent a V2X message, not that it is true. Simple physics checks (can a car really be here, at this speed, a second later?) catch crude ghosts. An attacker who obeys physics can only be caught by evidence from a sensor the attacker does not control.

- **What would prove it wrong**
  If plausibility checks alone catch physics-respecting ghosts as well as checks that add independent sensors, the extra sensors are not needed; if fused checks cannot run within the latency budget, the design has to change.

A starting argument is the position the project begins from. The research tests it; it is not a result. The [research questions](https://gkar87.github.io/research/planned-v2x.html#research-questions) split it into parts, and the [milestones](https://gkar87.github.io/research/planned-v2x.html#milestones) and [first month](https://gkar87.github.io/research/planned-v2x.html#start-here) give the steps.

### Key terms

- **V2X**
  Vehicle-to-everything: radio messages between cars, roadside units and infrastructure, such as a car broadcasting its position and speed ten times a second.

- **Basic safety message**
  The routine V2X broadcast of a vehicle's position, speed, heading and braking.

- **Ghost vehicle**
  A car that exists only in fake messages, for example one that appears to brake hard ahead.

- **Misbehavior detection**
  Checking whether a correctly signed message is believable, as opposed to checking who sent it.

- **Plausibility check**
  A test of whether a message fits physics and the previous messages: no teleporting, no impossible acceleration.

- **Roadside unit**
  A V2X radio and computer mounted by the road, often with a camera or radar.

### Datasets

- [VeReMi datasets](https://veremi-dataset.github.io/) Simulated V2X message logs with labeled misbehavior. **In this project:** Labeled misbehavior in simulated V2X logs: the benchmark for every check.
- [Eclipse SUMO](https://eclipse.dev/sumo/) Open-source traffic simulator. **In this project:** New traffic scenes for attacks the public logs do not contain.

## Background

**

Vehicle-to-everything (V2X) messages are signed, so a receiver can tell that a message came from a certified sender. A signature cannot tell whether the message is true. A compromised unit, or an insider with valid credentials, can report a ghost car braking hard ahead and trigger emergency braking behind it. Detecting that kind of misbehavior has to look at what the messages say and check it against physics and against independent sensors.

My research statement's first direction is exactly this: detecting spoofed, jammed or manipulated sensor and V2X data on vehicle and roadside hardware. It builds on our roadside detection of GPS jammers (ACM CCS 2014) and on traffic estimation at vehicular edge nodes (ACM/IEEE SEC 2017).

## Research questions

1. On VeReMi and VeReMi Extension, which plausibility checks on position, speed and heading detect each attack type, and what detection rate does each reach at a false-alarm rate fixed in advance?

- **Hypothesis**
  Simple physical checks catch crude ghosts; attackers who obey physics can only be caught with evidence from independent sensors.
- **How we would test it**
  Evaluate checks on public misbehavior datasets and on simulated attacks of rising sophistication.

2. In simulation, how much does adding roadside cameras, radar and other cars' reports raise the detection of ghosts that obey physics, and which ghosts placed outside sensor coverage go undetected?

- **Hypothesis**
  Fusing independent sensors closes most gaps, and the remaining risk sits where no independent sensor looks.
- **How we would test it**
  Simulate traffic with roadside and on-board sensor coverage, place attacks inside and outside it, and measure detection.

3. Does each detector process a message before the next broadcast arrives on an embedded board, at the message rates of dense traffic?

- **Hypothesis**
  Single-message checks fit easily on board; fusing several sensors is the costly step and belongs on roadside edge computers.
- **How we would test it**
  Profile each detector on embedded boards at realistic message rates.

### Expected contributions

- A layered ghost-vehicle detector combining plausibility checks with roadside and on-board sensors.
- A coverage analysis showing where attacks can still hide.
- Run-time profiles on roadside and on-board hardware.

## Milestones

One semester in four checkpoints. Each has something to show and a plain test for when it is done.

1. Weeks 1–2 **Checks**

  - Plausibility checks on VeReMi, with detection per attack type.

Done when one table gives detection and false alarms per attack.

2. Weeks 3–6 **Simulate**

  - A SUMO and Veins scenario with roadside sensors and ghost vehicles.

Done when the scenario runs and logs messages and sensor views.

3. Weeks 7–10 **Fuse**

  - Checks combined with roadside and other cars' views, and the gaps that remain.

Done when a map shows where a ghost can still hide.

4. Weeks 11–15 **Paper draft**

  - A paper draft with run-time figures on embedded hardware.

Done when the draft reports detection and per-message time on the target board.

## Approach, step by step

**

1. **Start from data** Use public misbehavior datasets with labeled attacks.
2. **Simulate** Add ghost vehicles of rising sophistication in a traffic and network simulator.
3. **Check plausibility** Test each message against physics and the sender's own history.
4. **Fuse sensors** Cross-check against simulated roadside cameras and on-board radar.
5. **Deploy** Profile the detectors on embedded boards at realistic message rates.

All attacks run in simulation or on recorded data. Nothing is broadcast on real V2X channels.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

Broadcast positions and speeds are the signal; the check is whether they describe a car that is really there.

### If it works

Cars can ignore messages about vehicles that do not exist, before acting on them.

### Where it could fail

- Simulated traffic is cleaner than real roads.
- Several coordinated fake senders are much harder to catch than one.

### How we will know

Detection rate and time to detect across traffic densities and attack types, with false alarms on honest traffic.

## Head start

Work done before the first student joins, so you start from running code and a short reading list.

### Starter code

Runs plausibility checks on each V2X message (impossible speed, jumps between messages, position off the road) and scores them against labeled attacks.

**Real data:** VeReMi or VeReMi Extension logs, flattened to CSV.

[Download planned-v2x.py](https://gkar87.github.io/research/code/planned-v2x.py)

One Python file; the instructions are at the top. Without real data it runs on a built-in synthetic sample. That checks your setup; the numbers it prints are not results.

### First open questions

- Which VeReMi attack types pass both checks, and why?
- How should the jump tolerance depend on GNSS error and message rate?

### Recent work

1. A survey on machine learning-based misbehavior detection systems for 5G and beyond vehicular networks

A. Boualouache, T. Engel

arXiv preprint, 2022

The detectors to compare against, in one survey.

[Read](https://arxiv.org/abs/2201.10500)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** A plausibility check that catches falsified V2X positions, tested on a public dataset and in simulation.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Read the papers**

  - Read the misbehavior detection survey and the VeReMi paper below.
  - List the attack types in VeReMi and what a simple check could catch.

You are done when each attack type has a check you could write.

2. Step 2 · Weeks 2 and 3 **Write a plausibility check**

  - Download one VeReMi dataset and parse the received messages with their ground truth.
  - Flag a message when the claimed position or speed is impossible given the sender's previous message.

You are done when your check runs over the whole dataset in one script.

3. Step 3 · Week 4 **Measure and move to simulation**

  - Report detection and false alarms per attack type.
  - Follow the Veins tutorial to run a small simulation and plan how you would run your check inside it.

You are done when you have a results table and a running Veins example.

### Tools and data

- [VeReMi datasets](https://veremi-dataset.github.io/) Simulated V2X message logs with labeled misbehavior.
- [Veins](https://veins.car2x.org/) Vehicular network simulation framework built on SUMO and OMNeT++.
- [Eclipse SUMO](https://eclipse.dev/sumo/) Open-source traffic simulator.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Skills you will use and learn

- Python
- Traffic and network simulation
- Sensor fusion
- Machine learning
- Embedded profiling
- Vehicular networking

## Papers to read first

1. Survey on misbehavior detection in cooperative intelligent transportation systems

R. W. van der Heijden, S. Dietzel, T. Leinmüller, F. Kargl

IEEE Communications Surveys & Tutorials, 2019

The map of the field: why signatures are not enough and which checks exist.

[Read](https://doi.org/10.1109/COMST.2018.2873088)

2. VeReMi: A dataset for comparable evaluation of misbehavior detection in VANETs

R. W. van der Heijden, T. Lukaseder, F. Kargl

SecureComm, 2018

The public dataset to start from.

[Read](https://doi.org/10.1007/978-3-030-01701-9_18)

3. Drift with Devil: Security of multi-sensor fusion based localization in high-level autonomous driving under GPS spoofing

J. Shen, J. Y. Won, Z. Chen, Q. A. Chen

USENIX Security Symposium, 2020

Shows that fusing sensors does not defend by itself; detection has to be designed in.

[Read](https://www.usenix.org/conference/usenixsecurity20/presentation/shen)

4. Detection of on-road vehicles emanating GPS interference

**G. Kar**, H. Mustafa, Y. Wang, Y. Chen, W. Xu, M. Gruteser, T. Vu

ACM CCS, 2014

Our roadside detection of a misbehaving vehicle.

[Read](https://doi.org/10.1145/2660267.2660336)

5. Real-time traffic estimation at vehicular edge nodes

**G. Kar**, S. Jain, M. Gruteser, F. Bai, R. Govindan

ACM/IEEE SEC, 2017

Our edge processing of vehicle sensor data, the roadside half of this project.

[Read](https://doi.org/10.1145/3132211.3134461)

## Interested?

No student has started this project yet. If you are a UCM graduate student, or will be soon, and it fits your interests, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu) with your CV, the project's name and a few lines on which research question you would start with. Reading two of the papers on this page first will make that conversation much better.

- **You start with a plan.** The first-month steps, milestones and starter code on this page are ready before you arrive.
- **Students lead the papers.** Four of the six M.Sc. theses I have supervised became journal articles with the student as lead author.
- **No research experience needed.** Python and curiosity are enough to start, and the department's graduate assistantships are open to you after your first semester.

[Email me](mailto:kar@ucmo.edu?subject=Open%20project%3A%20Catching%20ghost%20vehicles%20in%20V2X%20messages) [How joining my group works](https://gkar87.github.io/join.html) [All open projects](https://gkar87.github.io/join.html#projects)

## More in connected vehicles

[Published work Connected vehicles: sensing, identity and trust](https://gkar87.github.io/research/vehicles.html) [Published work Extending what a car can see and sense](https://gkar87.github.io/research/perception.html) [Published work Scoring and coaching drivers from in-vehicle data](https://gkar87.github.io/research/driver-behavior.html) [Open project Catching GNSS spoofing with the car's own sensors](https://gkar87.github.io/research/planned-gnss.html)

- **Shares a question with other areas** [Catching false data and fake devices](https://gkar87.github.io/research.html#t-false)
- **Background to read first** [Study guide: connected vehicles](https://gkar87.github.io/study.html#vehicles)
