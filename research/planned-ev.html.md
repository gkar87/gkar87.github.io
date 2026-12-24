# Securing the EV charging network

> EV chargers are networked computers on the power grid. An open project on attacks that switch many at once to stress the grid, and on catching them early.

Source: https://gkar87.github.io/research/planned-ev.html (this is a plain-text copy of that page for AI assistants and readers).

[Open projects](https://gkar87.github.io/join.html#projects) / Securing the EV charging network

Open project · Connected vehicles

Electric-vehicle chargers are networked computers connected to the power grid. If an attacker controls many of them at once, switching them together could stress the local grid. This project studies those attacks and how to detect them early.

- Open to new graduate students
- A laptop is enough
- Public data and simulation
- Starter code

[Try the demo](https://gkar87.github.io/research/planned-ev.html#live-evc)

[Interested in this project? How to start →](https://gkar87.github.io/research/planned-ev.html#interested)

## The question

Could an attacker who controls many EV chargers stress the local power grid, and can the attack be caught early?

## Why it matters

One compromised management server can reach thousands of chargers, and switching them together changes a feeder's load in seconds.

## How we will test it

Simulate charging on standard distribution test feeders as the share of compromised chargers grows, then test detectors on graded attacks for detection delay and false alarms.

## Is this project for you?

A good fit if you enjoy energy systems, simulation and anomaly detection. No research experience is needed: the first month below is a step-by-step plan.

- **Before you start**
  Python and pandas, and some time-series basics.

- **What you need**
  A laptop. Charging stations and the grid are simulated.

- **Data**
  Public charging sessions (ACN-Data) on standard distribution test feeders.

- **Safety and ethics**
  All attacks run in simulation or an isolated lab test bed, never on real chargers or grids.

## Project brief

- **Goal**
  A test bed that couples charging stations with a distribution feeder, detectors for coordinated charging attacks with their detection delay and false alarms, and a threat analysis of the charger management link.

- **Starting argument**
  One compromised management server can reach many chargers, and switching them together leaves sharp, synchronized steps in load that normal charging does not. A detector that watches each station's sessions should therefore catch the attack sooner than one that watches only total load.

- **What would prove it wrong**
  If realistic attacks cannot move a feeder's load enough to matter, the threat is smaller than argued; if per-station detectors are not faster than total-load ones, the detection argument fails.

A starting argument is the position the project begins from. The research tests it; it is not a result. The [research questions](https://gkar87.github.io/research/planned-ev.html#research-questions) split it into parts, and the [milestones](https://gkar87.github.io/research/planned-ev.html#milestones) and [first month](https://gkar87.github.io/research/planned-ev.html#start-here) give the steps.

### Key terms

- **Feeder**
  A local power line from a substation that serves a neighborhood; it has a limit on how much load it can carry.

- **OCPP**
  Open Charge Point Protocol: how chargers talk to the server that manages them.

- **Charging session**
  One car's charge: start, end and the power drawn over time.

- **Load swing**
  A sudden change in power demand on the feeder.

- **Anomaly detection**
  Learning what normal looks like and flagging what does not fit, without labeled attacks.

- **Test feeder**
  A standard model of a distribution network used so results can be compared.

### Datasets

- [ACN-Data](https://ev.caltech.edu/dataset) Public dataset of real EV charging sessions. **In this project:** Real charging sessions that drive the simulated feeder and train the detector.

## Background

**

Public chargers talk to the car, to the operator's servers and to payment systems, and the operator can start and stop charging remotely. Security reviews of this ecosystem have found weaknesses at each of those links. The grid side is what makes it more than a data breach: one compromised management server can reach thousands of chargers, and switching them together changes the load on a neighborhood feeder in seconds.

This is a new direction for my group that joins two existing lines: vehicles as networked systems (my dissertation and the GM driver-identification work) and machine-learning detection of anomalies in network and sensor data (Electronics 2024; EPJ Quantum Technology 2025).

## Research questions

1. On standard distribution test feeders driven by ACN-Data charging sessions, what share of chargers must switch together to cause voltage or load violations, and does the timing of the switching matter more than how many chargers switch?

- **Hypothesis**
  Switching a modest share of chargers at once produces load swings large enough to matter for a local feeder, and the timing of the switching matters more than its size.
- **How we would test it**
  Simulate charging stations on standard distribution test feeders with realistic charging sessions, and measure voltage and load violations as the share of compromised chargers grows.

2. Does a detector on per-station session data catch coordinated switching sooner than one on total feeder load, at the same number of false alarms per day?

- **Hypothesis**
  Coordinated switching leaves sharp, synchronized steps that normal charging does not; a detector on per-station session data catches them sooner than one on total load alone.
- **How we would test it**
  Train detectors on simulated normal days and test them on graded attacks, reporting detection delay and false alarms per day.

3. In a lab model of the protocol between chargers and their management server, which attack paths reach many chargers at once, and which hardening step blocks each one?

- **Hypothesis**
  The management link between charger and operator is the easiest place to start a coordinated attack, because one compromised server reaches many chargers.
- **How we would test it**
  Model the charger management protocol in a lab test bed with open-source charger and server software, and run a structured threat analysis with attack trees.

### Expected contributions

- A simulation test bed that couples charging stations with a distribution feeder model.
- Detectors for coordinated charging attacks, with detection delay and false alarms.
- A threat analysis of the charger management link with concrete hardening steps.

## Milestones

One semester in four checkpoints. Each has something to show and a plain test for when it is done.

1. Weeks 1–2 **Load model**

  - Daily load from ACN-Data sessions on a simple feeder model.

Done when the normal day stays within voltage limits.

2. Weeks 3–6 **Attack**

  - Coordinated switching attacks of different sizes and timing on a pandapower test feeder.

Done when you can say how many chargers it takes to break a limit.

3. Weeks 7–10 **Detect**

  - An anomaly detector on session and load data, with time to detect and false alarms.

Done when the detector flags each attack before the limit breaks, or you show why it cannot.

4. Weeks 11–15 **Paper draft**

  - A paper draft with protocol hardening steps.

Done when each hardening step is tied to an attack you ran.

## Approach, step by step

**

1. **Model the grid** Attach simulated charging stations to standard distribution test feeders.
2. **Model charging** Generate realistic sessions from public charging datasets.
3. **Attack** Simulate coordinated switching and data-manipulation attacks of growing scale.
4. **Detect** Train detectors on station and feeder data and measure delay and false alarms.
5. **Harden** Build a lab test bed with open-source charger and server software and analyze the management link.

All attacks run in simulation or in an isolated lab test bed, never on real chargers or grids.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

Charger behavior is the signal; the danger is many chargers acting together.

### If it works

An early warning when many chargers act together in a way that could stress the grid.

### Where it could fail

- Real charger data is hard to obtain, so the work relies on simulation and public data.
- Legitimate demand spikes can look like attacks.

### How we will know

Time to detect and false alarms in grid simulations with coordinated and normal charging.

## Head start

Work done before the first student joins, so you start from running code and a short reading list.

### Starter code

Builds a charging load profile from sessions, switches many chargers on at once, and checks the voltage along a simple feeder.

**Real data:** ACN-Data charging sessions.

[Download planned-ev.py](https://gkar87.github.io/research/code/planned-ev.py)

One Python file; the instructions are at the top. Without real data it runs on a built-in synthetic sample. That checks your setup; the numbers it prints are not results.

### First open questions

- What share of chargers must be switched together to push the feeder end below 0.95 pu?
- Which OCPP messages could start or stop many sessions at once?

### Recent work

1. OCPP in the spotlight: threats and countermeasures for electric vehicle charging infrastructures 4.0

C. Alcaraz, J. Cumplido, A. Triviño

International Journal of Information Security, 2023

Threats to the charger protocol, one by one.

[Read](https://doi.org/10.1007/s10207-023-00698-8)

## Start here

A first month for a student joining this work, in 4 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** A simulated feeder under real charging load, a coordinated switching attack, and a list of the protocol messages that could trigger it.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Read the papers**

  - Read the papers below.
  - Note how large a coordinated load change has to be to matter for a distribution feeder.

You are done when you can explain the attack in three sentences.

2. Step 2 · Week 2 **Build a day of charging load**

  - Download sessions for one site from ACN-Data (the site may ask you to register).
  - Add up the power of overlapping sessions to build one day of charging load.

You are done when your plot shows load over the day.

3. Step 3 · Week 3 **Put it on a feeder**

  - Attach that load to a pandapower test network.
  - Run a power flow, then switch many chargers on or off at once and record voltages.

You are done when one chart shows voltages with normal and coordinated switching.

4. Step 4 · Week 4 **Map the protocol**

  - Read the OCPP overview.
  - List the messages that could start or stop many charging sessions at once, and who is allowed to send them.

You are done when you have a table of messages, senders and safeguards.

### Tools and data

- [ACN-Data](https://ev.caltech.edu/dataset) Public dataset of real EV charging sessions.
- [pandapower](https://www.pandapower.org/) Open-source power system modeling in Python.
- [Open Charge Point Protocol (OCPP)](https://openchargealliance.org/protocols/open-charge-point-protocol/) The protocol between chargers and their management systems.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Skills you will use and learn

- Python
- Power distribution simulation
- Time-series anomaly detection
- Protocol analysis
- Threat modeling

## Papers to read first

1. A detailed security assessment of the EV charging ecosystem

J. Antoun, M. E. Kabir, B. Moussa, R. Atallah, C. Assi

IEEE Network, 2020

A map of the ecosystem and its weak links.

[Read](https://doi.org/10.1109/MNET.001.1900348)

2. Public plug-in electric vehicles + grid data: Is a new cyberattack vector viable?

S. Acharya, Y. Dvorkin, R. Karri

IEEE Transactions on Smart Grid

How public charging data could be used to plan grid attacks.

[Read](https://arxiv.org/abs/1907.08283)

3. Review of electric vehicle charger cybersecurity vulnerabilities, potential impacts, and defenses

J. Johnson, T. Berg, B. Anderson, B. Wright

Energies, 2022

A review of vulnerabilities, impacts and defenses.

[Read](https://doi.org/10.3390/en15113931)

4. Automated network incident identification through genetic algorithm-driven feature selection

A. Aksoy, L. Valle, **G. Kar**

Electronics, 2024

Our feature selection for incident detection, adaptable to charging data.

[Read](https://doi.org/10.3390/electronics13020293)

## Interested?

No student has started this project yet. If you are a UCM graduate student, or will be soon, and it fits your interests, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu) with your CV, the project's name and a few lines on which research question you would start with. Reading two of the papers on this page first will make that conversation much better.

- **You start with a plan.** The first-month steps, milestones and starter code on this page are ready before you arrive.
- **Students lead the papers.** Four of the six M.Sc. theses I have supervised became journal articles with the student as lead author.
- **No research experience needed.** Python and curiosity are enough to start, and the department's graduate assistantships are open to you after your first semester.

[Email me](mailto:kar@ucmo.edu?subject=Open%20project%3A%20Securing%20the%20EV%20charging%20network) [How joining my group works](https://gkar87.github.io/join.html) [All open projects](https://gkar87.github.io/join.html#projects)

## More in connected vehicles

[Published work Connected vehicles: sensing, identity and trust](https://gkar87.github.io/research/vehicles.html) [Published work Extending what a car can see and sense](https://gkar87.github.io/research/perception.html) [Published work Scoring and coaching drivers from in-vehicle data](https://gkar87.github.io/research/driver-behavior.html) [Open project Catching GNSS spoofing with the car's own sensors](https://gkar87.github.io/research/planned-gnss.html)

- **Shares a question with other areas** [Catching false data and fake devices](https://gkar87.github.io/research.html#t-false)
- **Background to read first** [Study guide: connected vehicles](https://gkar87.github.io/study.html#vehicles)
