# Spotting intruders on a car's internal network

> Dozens of computers in every car talk over one shared bus with no sender authentication. An open project detecting messages that do not belong.

Source: https://gkar87.github.io/research/planned-can.html (this is a plain-text copy of that page for AI assistants and readers).

[Open projects](https://gkar87.github.io/join.html#projects) / Spotting intruders on the car's internal network

Open project · Connected vehicles

Inside every car, dozens of computers talk over one shared bus with no sender authentication. This project builds detectors that notice when a message on that bus does not belong there.

- Open to new graduate students
- A laptop is enough to start
- Public data
- Starter code

[Try the demo](https://gkar87.github.io/research/planned-can.html#live-can)

[Interested in this project? How to start →](https://gkar87.github.io/research/planned-can.html#interested)

## The question

Can a detector notice when a message on a car's internal bus does not belong there?

## Why it matters

Dozens of control units share one bus with no sender authentication, and an attacker who reaches it can control brakes, engine and locks.

## How we will test it

Benchmark timing, content and learning detectors on public in-vehicle datasets, test them on another car or software version, and profile them on gateway-class hardware.

## Is this project for you?

A good fit if you enjoy cars, embedded systems and time-series data. No research experience is needed: the first month below is a step-by-step plan.

- **Before you start**
  Python and pandas, and a Linux terminal for the virtual-bus step.

- **What you need**
  A laptop running Linux (or a Linux virtual machine). A Raspberry Pi-class board later, to time the detector.

- **Data**
  Public in-vehicle captures (HCRL Car-Hacking, then ROAD).

## Project brief

- **Goal**
  A common benchmark of timing, content and learned detectors for the car's internal network, a test of how they carry over to another car, and a gateway-sized detector shown flagging a replayed attack live.

- **Starting argument**
  Most messages on a car's bus repeat at a steady rhythm, so injected and flooding messages break that rhythm and a cheap timing detector catches them. An attacker who impersonates a control unit and keeps its rhythm is the hard case, and needs what the message says or who physically sent it.

- **What would prove it wrong**
  If timing detectors miss most injections on the newer ROAD data, or if learned detectors transfer between cars as well as they work on the car they were trained on, the starting picture is wrong.

A starting argument is the position the project begins from. The research tests it; it is not a result. The [research questions](https://gkar87.github.io/research/planned-can.html#research-questions) split it into parts, and the [milestones](https://gkar87.github.io/research/planned-can.html#milestones) and [first month](https://gkar87.github.io/research/planned-can.html#start-here) give the steps.

### Key terms

- **CAN bus**
  Controller Area Network: the shared wire over which a car's computers exchange short messages. Messages carry no proof of who sent them.

- **ECU**
  Electronic control unit: one of the dozens of small computers in a car, such as the engine or brake controller.

- **Arbitration ID**
  The number at the start of each CAN message that says what kind of message it is. Each ID usually repeats at a fixed period.

- **Injection, flooding, masquerade**
  Adding extra messages; sending so many high-priority messages that others are blocked; and pretending to be a real ECU while keeping its rhythm.

- **Gateway**
  The unit that connects the car's internal networks to each other and to the outside, and a natural place for a detector.

- **False alarms per hour**
  How often the detector fires on normal driving. In a car, even a few an hour is too many.

### Datasets

- [HCRL Car-Hacking dataset](https://ocslab.hksecurity.net/Datasets/car-hacking-dataset) CAN traffic from a real car with injection attacks. **In this project:** The first benchmark: flooding, fuzzing and spoofing attacks with labels.
- [ROAD dataset](https://doi.org/10.1371/journal.pone.0296879) Newer CAN captures with stealthier attacks; the link is the paper that introduces it. **In this project:** The harder test, where attacks keep closer to normal timing.

## Background

**

Researchers have shown that an attacker who reaches a car's internal network can control brakes, engine and locks. Messages on that network carry no proof of who sent them, so detection has to come from patterns: when messages arrive, what they contain and which control unit produced them. My PredriveID work with General Motors Research read exactly this kind of bus data to tell drivers apart, using low-cost hardware. This project turns the same skills toward catching intrusions.

*Figure: Electronic control units for the engine, brakes and steering share one in-vehicle bus; their messages travel along it on a steady rhythm; a rogue device plugged into the diagnostic port injects extra messages, which break the rhythm and trigger an alert*

Normal messages repeat on a steady rhythm; injected ones break it. Illustration, not results.

## Research questions

1. On HCRL Car-Hacking and ROAD, what detection rate do timing-based, content-based and learned detectors reach for each attack type (injection, flooding, impersonation) at the same false-alarm rate?

- **Hypothesis**
  Timing detectors catch flooding and most injections cheaply; impersonation that keeps the rhythm needs content or sender features.
- **How we would test it**
  Benchmark the three families with one common split, fix the false-alarm rate on normal driving, and report the detection rate per attack type.

2. How much detection rate does each detector lose when it is trained on one vehicle or software version and tested on another, and how many minutes of clean driving does it need to recover?

- **Hypothesis**
  Learned detectors transfer poorly across vehicles; timing baselines recover after recalibrating on a short drive.
- **How we would test it**
  Train on one vehicle or software version, test on another, and measure how much clean driving each detector needs to recover.

3. Can a detector that fits a gateway's memory name the control unit that sent an injected message, and how often is it right?

- **Hypothesis**
  Timing and electrical traits together can point to the sending control unit for many attacks.
- **How we would test it**
  Add sender attribution and test it on data with known sources, then profile it on gateway-class hardware.

### Expected contributions

- A common benchmark of in-vehicle intrusion detectors across attack types.
- Measurements of how detectors transfer across vehicles and software updates.
- A gateway-sized detector that also points to the sending control unit.

## Milestones

One semester in four checkpoints. Each has something to show and a plain test for when it is done.

1. Weeks 1–2 **Timing baseline**

  - The timing detector run on HCRL Car-Hacking, with results per attack type.

Done when one table covers flooding, fuzzing and spoofing.

2. Weeks 3–6 **Harder data**

  - The same detector and one learned model on ROAD, where attacks are stealthier.

Done when you can explain each attack the timing detector misses.

3. Weeks 7–10 **Cross-car**

  - Train on one vehicle or capture, test on another, and a gateway-sized model.

Done when a table shows how much accuracy survives the move, with memory and time per frame.

4. Weeks 11–15 **Paper draft**

  - A paper draft and a replay demo on a virtual CAN bus.

Done when the demo replays an attack live and the detector flags it.

## Approach, step by step

**

1. **Datasets** Start from public in-vehicle attack datasets, then log our own drives with an OBD-II interface.
2. **Baselines** Reimplement entropy, clock-skew and neural detectors from the reading list.
3. **Cross-car tests** Train on one vehicle or time period, test on another.
4. **Lightweight model** Shrink the best detector for a low-cost embedded board.
5. **Report** Detection rate, false alarms per hour of driving and attribution accuracy.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

Message timing on the bus is the signal, and the detector must fit the car's gateway.

### If it works

A detector small enough for a car's gateway catches injected messages quickly.

### Where it could fail

- Public bus datasets cover few cars and simple attacks, and a careful attacker can copy normal timing.
- A false alarm in a car is costly, so thresholds have to be conservative.

### How we will know

Detection and false-alarm rates across attack types, and latency on embedded hardware.

## Head start

Work done before the first student joins, so you start from running code and a short reading list.

### Starter code

Learns the normal period of every CAN identifier and flags frames that arrive much too early, then reports detection and false alarms per attack type.

**Real data:** HCRL Car-Hacking or ROAD captures, converted to time, identifier and label.

[Download planned-can.py](https://gkar87.github.io/research/code/planned-can.py)

One Python file; the instructions are at the top. Without real data it runs on a built-in synthetic sample. That checks your setup; the numbers it prints are not results.

### First open questions

- Which attack types does timing alone catch, and which (masquerade) does it miss?
- How stable is each ID's period across drives and after an ignition cycle?
- Why are some normal frames right after an injection flagged too, and how would you avoid it?

### Recent work

1. A comprehensive guide to CAN IDS data and introduction of the ROAD dataset

Verma et al.

PLOS ONE, 2024

Why older CAN datasets mislead, and a more realistic one.

[Read](https://doi.org/10.1371/journal.pone.0296879)

## Start here

A first month for a student joining this work, in 4 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** A timing-based intrusion detector for the car's internal network, tested offline and on a live virtual bus.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Read the papers**

  - Read the papers below.
  - Write down which attacks each detector catches and which it misses.

You are done when you have a table of attacks vs detectors.

2. Step 2 · Week 2 **Look at message timing**

  - Download the HCRL Car-Hacking dataset.
  - For each CAN identifier in the normal data, plot the time between consecutive frames.

You are done when you can see that most identifiers repeat at a steady period.

3. Step 3 · Week 3 **Write the detector**

  - Flag a frame when its identifier arrives much sooner than its normal period.
  - Report detection rate and false alarms for each attack type in the dataset (DoS, fuzzy, spoofing).

You are done when one table gives results per attack type.

4. Step 4 · Week 4 **Test it live**

  - Set up a virtual CAN interface on Linux and replay a log onto it with can-utils.
  - Run your detector on the live stream and confirm it raises the same alarms as offline.

You are done when live and offline alarms match on the same log.

### Tools and data

- [HCRL Car-Hacking dataset](https://ocslab.hksecurity.net/Datasets/car-hacking-dataset) CAN traffic from a real car with injection attacks.
- [can-utils](https://github.com/linux-can/can-utils) Linux SocketCAN tools for logging and replaying CAN traffic.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Skills you will use and learn

- Python, pandas, PyTorch
- CAN bus and OBD-II basics
- Time-series anomaly detection
- Embedded boards (Raspberry Pi or similar)
- Careful experiment design

## Papers to read first

1. Experimental security analysis of a modern automobile

K. Koscher, A. Czeskis, F. Roesner, S. Patel, T. Kohno, S. Checkoway, D. McCoy, B. Kantor, D. Anderson, H. Shacham, S. Savage

IEEE S&P, 2010

The paper that showed what an attacker on the car's network can do.

[Read](https://doi.org/10.1109/SP.2010.34)

2. Entropy-based anomaly detection for in-vehicle networks

M. Müter, N. Asaj

IEEE Intelligent Vehicles Symposium, 2011

An early, simple detector that is still a useful baseline.

[Read](https://doi.org/10.1109/IVS.2011.5940552)

3. Fingerprinting electronic control units for vehicle intrusion detection

K.-T. Cho, K. G. Shin

USENIX Security, 2016

Uses the timing of periodic messages to fingerprint the sender.

[Read](https://www.usenix.org/conference/usenixsecurity16/technical-sessions/presentation/cho)

4. GIDS: GAN based intrusion detection system for in-vehicle network

E. Seo, H. M. Song, H. K. Kim

PST, 2018

A learning-based detector that can flag attacks it never saw.

[Read](https://doi.org/10.1109/PST.2018.8514157)

5. In-vehicle network intrusion detection using deep convolutional neural network

H. M. Song, J. Woo, H. K. Kim

Vehicular Communications, 2020

A deep detector evaluated on a widely used public dataset.

[Read](https://doi.org/10.1016/j.vehcom.2019.100198)

6. PredriveID: Pre-trip driver identification from in-vehicle data

**G. Kar**, S. Jain, M. Gruteser, J. Chen, F. Bai, R. Govindan

ACM/IEEE SEC, 2017

How we collected and used in-vehicle bus data.

[Read](https://doi.org/10.1145/3132211.3134462)

## Interested?

No student has started this project yet. If you are a UCM graduate student, or will be soon, and it fits your interests, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu) with your CV, the project's name and a few lines on which research question you would start with. Reading two of the papers on this page first will make that conversation much better.

- **You start with a plan.** The first-month steps, milestones and starter code on this page are ready before you arrive.
- **Students lead the papers.** Four of the six M.Sc. theses I have supervised became journal articles with the student as lead author.
- **No research experience needed.** Python and curiosity are enough to start, and the department's graduate assistantships are open to you after your first semester.

[Email me](mailto:kar@ucmo.edu?subject=Open%20project%3A%20Spotting%20intruders%20on%20the%20car%27s%20internal%20network) [How joining my group works](https://gkar87.github.io/join.html) [All open projects](https://gkar87.github.io/join.html#projects)

## More in connected vehicles

[Published work Connected vehicles: sensing, identity and trust](https://gkar87.github.io/research/vehicles.html) [Published work Extending what a car can see and sense](https://gkar87.github.io/research/perception.html) [Published work Scoring and coaching drivers from in-vehicle data](https://gkar87.github.io/research/driver-behavior.html) [Open project Catching GNSS spoofing with the car's own sensors](https://gkar87.github.io/research/planned-gnss.html)

- **Shares a question with other areas** [Catching false data and fake devices](https://gkar87.github.io/research.html#t-false)
- **Background to read first** [Study guide: connected vehicles](https://gkar87.github.io/study.html#vehicles)
