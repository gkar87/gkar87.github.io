# Catching GNSS spoofing with car sensors

> Can a car notice that its GPS is lying, using only data it already has? An open project building a lightweight spoofing detector from vehicle motion data.

Source: https://gkar87.github.io/research/planned-gnss.html (this is a plain-text copy of that page for AI assistants and readers).

[Open projects](https://gkar87.github.io/join.html#projects) / Catching GNSS spoofing with the car's own sensors

Open project · Connected vehicles

Can a car notice that its GPS is lying, using only the data it already has? This project builds a lightweight spoofing detector from the vehicle's own motion data.

- Open to new graduate students
- A laptop is enough to start
- Public data
- Starter code

[Try the demo](https://gkar87.github.io/research/planned-gnss.html#live-gnss)

[Interested in this project? How to start →](https://gkar87.github.io/research/planned-gnss.html#interested)

## The question

Can a car notice that its GPS is lying, using only the motion data it already has?

## Why it matters

A spoofer feeds the receiver fake signals and quietly moves the car to the wrong place.

## How we will test it

Replay recorded drives with injected attacks of graded speed, plot detection delay against false alarms per hour, and run the detector in real time on a phone and an embedded board.

## Is this project for you?

A good fit if you enjoy cars, GPS and sensor data, and checking one signal against another. No research experience is needed: the first month below is a step-by-step plan.

- **Before you start**
  Python and NumPy. The Kalman filter and the alarm test are learned in the project.

- **What you need**
  A laptop. A phone and an embedded board come in later, to time the detector in real time.

- **Data**
  Public driving logs (comma2k19). Every spoofing attack is simulated in recorded data.

- **Safety and ethics**
  Transmitting on GPS frequencies is illegal and is never part of the project.

## Project brief

- **Goal**
  A spoofing detector that uses only the car's own motion data, with its detection delay and false alarms measured for every attack type and its run time measured on a phone and an embedded board.

- **Starting argument**
  A car already knows roughly how it moved from its wheel speeds, steering and yaw rate. A GPS fix that disagrees with that motion is suspect, so spoofing can be caught without new hardware. Crude jumps should show up within seconds; slow drift is the hard case, because it hides inside the error that dead reckoning builds up as the car drives.

- **What would prove it wrong**
  If slow, road-following drift cannot be caught before it moves the car a useful distance, at a false-alarm rate a driver would accept, the car's own sensors are not enough on their own.

A starting argument is the position the project begins from. The research tests it; it is not a result. The [research questions](https://gkar87.github.io/research/planned-gnss.html#research-questions) split it into parts, and the [milestones](https://gkar87.github.io/research/planned-gnss.html#milestones) and [first month](https://gkar87.github.io/research/planned-gnss.html#start-here) give the steps.

### Key terms

- **GNSS**
  Global navigation satellite systems: GPS and its European, Russian and Chinese counterparts.

- **Spoofing**
  Sending fake satellite signals so a receiver computes a wrong position. Jamming only blocks the signal; spoofing lies.

- **Dead reckoning**
  Working out where you are from where you started plus how far and in which direction you moved. Its error grows with distance.

- **Kalman filter**
  A method that blends a motion model with noisy measurements to track a position. Its residual, the gap between prediction and measurement, is what the detector watches.

- **Yaw rate**
  How fast the car is turning, in degrees per second, measured by the car's own sensors.

- **Detection delay**
  The time from the start of an attack until the alarm. The project trades it against false alarms per hour.

### Datasets

- [comma2k19](https://github.com/commaai/comma2k19) Driving logs with raw GNSS and all CAN data, including wheel speeds and steering. **In this project:** Real drives with GPS and the car's own signals. Every attack is simulated on top of these recordings.

## Background

**

A GPS jammer blocks satellite signals; a spoofer is worse, because it feeds the receiver fake signals and quietly moves the car to the wrong place. Researchers have shown that spoofed routes can fool location tracking on real roads and can take over the sensor-fusion localization used in autonomous driving. Meanwhile every modern car already measures how it actually moves: wheel speeds, steering angle and yaw rate travel on its internal data bus.

My earlier work located cars that jam GPS from the roadside (ACM CCS 2014) and read in-vehicle data to identify drivers (ACM/IEEE SEC 2017). This project joins the two: check every GPS fix against the car's own motion, on hardware cheap enough to ship.

*Figure: A car drives along a road; satellites send real signals while a spoofer sends fake ones; the GPS position (dashed) drifts away from where the wheel-speed and steering data say the car really is, and an alarm lights up*

The idea: the path computed from wheel speed and steering keeps going straight while the spoofed GPS position drifts away. When the gap grows faster than normal sensor error explains, raise an alarm.

## Research questions

1. On recorded comma2k19 drives with injected spoofing, how many seconds after an attack starts does a test on the car's own wheel-speed, steering and yaw-rate data raise the alarm, at a false-alarm rate fixed in advance on clean drives?

- **Hypothesis**
  Crude position jumps show up within seconds; slow drift is caught only once it outgrows the dead-reckoning error, which itself grows with distance driven.
- **How we would test it**
  Inject position jumps and drifts of graded speed into recorded drives, fix the alarm threshold on clean drives, and report the detection delay for each attack type.

2. Does the detector finish each GPS fix before the next one arrives on a phone and on an embedded board, and how much memory and energy does it use per fix?

- **Hypothesis**
  A Kalman-filter residual test is cheap; any learned component is what has to be sized carefully.
- **How we would test it**
  Replay drives at real speed on a phone and an embedded board, and record latency, memory and energy per fix; the test passes if no fix is still being processed when the next one arrives.

3. How far off its true route can an attacker who knows the detector move the car, by drifting slowly or by following real roads, before the alarm fires?

- **Hypothesis**
  To stay under the alarm, a road-following attacker has to mirror the car's real turns, which limits how far it can take the car.
- **How we would test it**
  Build an adaptive attacker that knows the detector, and measure how far off route it gets before the alarm.

### Expected contributions

- A spoofing detector that uses only data the car already has, with its code.
- A set of recorded drives with simulated attacks, from crude jumps to road-following drift, for others to test against.
- Measured detection delay, false alarms and phone run time for each attack type.

## Milestones

One semester in four checkpoints. Each has something to show and a plain test for when it is done.

1. Weeks 1–2 **Baseline**

  - The starter running on three real comma2k19 drives, with plots of GPS against dead reckoning.

Done when the two paths overlay closely on every clean drive.

2. Weeks 3–6 **Attack set**

  - Jump, slow-drift and road-following attacks injected into the drives, with the true start time of each.

Done when one script regenerates every attacked drive from a seed.

3. Weeks 7–10 **Detector**

  - Detection delay and false alarms per attack, for the CUSUM detector and one learned model.

Done when a table and one ROC-style chart per attack type, with the slow drift included.

4. Weeks 11–15 **Paper draft**

  - A workshop-length paper and the released code and attacked drives.

Done when every figure regenerates with one command and the draft is ready for my review.

## Approach, step by step

**

1. **Collect drives** Log GNSS fixes and bus data with an OBD-II dongle and a phone, as in PredriveID.
2. **Simulate attacks** Replay recorded traces with injected spoofing paths, from crude jumps to slow, road-following drift.
3. **Model motion** Dead reckoning and a Kalman filter turn bus data into an independent path.
4. **Detect** Compare the two paths with a residual test and a small learned model.
5. **Measure** Time to detect, false alarms per hour, and run time on a phone.

All spoofing is simulated in recorded data or in a shielded lab. Transmitting on GPS frequencies on the road is illegal and is never part of this project.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

The car's own motion data is the signal; the check has to run on in-vehicle hardware and survive a careful spoofer.

### If it works

A car could flag a spoofed position with data it already has, on cheap hardware, before navigation or driver assistance acts on it.

### Where it could fail

- A patient spoofer can drift the position slowly enough to stay inside normal sensor error.
- Wheel-speed and steering data drift too, on wet roads or with tire wear, which can cause false alarms.

### How we will know

Detection rate and time to detect against spoofing of rising subtlety, false alarms per hour of normal driving, and run time on in-vehicle-class hardware.

## Head start

Work done before the first student joins, so you start from running code and a short reading list.

### Starter code

Rebuilds the car's path from wheel speed and yaw rate, compares it with each GPS fix window by window, and raises an alarm with a CUSUM test. Includes a slow-drift spoofing attack to test against.

**Real data:** comma2k19 drives, exported to a CSV of time, position, speed and yaw rate.

[Download planned-gnss.py](https://gkar87.github.io/research/code/planned-gnss.py)

One Python file; the instructions are at the top. Without real data it runs on a built-in synthetic sample. That checks your setup; the numbers it prints are not results.

### First open questions

- How fast does dead-reckoning error grow on a real drive, per minute and per km?
- Which drift rate is the slowest one this detector catches within 30 s?

### Recent work

1. Deep sequence-to-sequence models for GNSS spoofing detection

Zelinka, Kost, Hrúz

arXiv preprint, 2025

A learned detector to compare against a physics-based one.

[Read](https://arxiv.org/abs/2510.19890)

## Start here

A first month for a student joining this work, in 4 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** A first spoofing detector: a dead-reckoned path from the car's own sensors, a simulated drift, and a measured detection delay.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Read the five key papers**

  - Read the papers below, starting with ours (ACM CCS 2014 and PredriveID).
  - For each, write two sentences: what the spoofer can do, and what the defense assumes it cannot.

You are done when you can explain why sensor fusion alone does not stop a careful spoofer.

2. Step 2 · Week 2 **Rebuild the path from the car's sensors**

  - Download the comma2k19 example segment and load wheel speed, steering angle and GNSS position.
  - Integrate wheel speed with heading from steering (a simple bicycle model) or yaw rate to get a dead-reckoned path.
  - Plot it on top of the GNSS track.

You are done when the two paths overlap closely for the first stretch of the drive, and you can say how fast they drift apart.

3. Step 3 · Week 3 **Simulate a spoofer**

  - Add a synthetic drift to the GNSS track: start with a sudden jump, then a slow drift of a few meters per second.
  - Plot the gap between the GNSS path and the dead-reckoned path over time, with and without the attack.

You are done when your plot shows the gap with no attack and under both attacks.

4. Step 4 · Week 4 **Set an alarm and measure it**

  - Choose an alarm threshold from normal driving only (for example a high percentile of the no-attack gap).
  - Report how many seconds after the attack starts the alarm fires, for each attack.

You are done when you have one table of detection delay per attack and the false alarms on clean driving.

### Tools and data

- [comma2k19](https://github.com/commaai/comma2k19) Driving logs with raw GNSS and all CAN data, including wheel speeds and steering.
- [GNSS-SDR](https://gnss-sdr.org/) Open-source software GNSS receiver.
- [Eclipse SUMO](https://eclipse.dev/sumo/) Open-source traffic simulator.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Skills you will use and learn

- Python
- Signal processing
- Kalman filtering
- Machine learning
- Vehicle data (CAN, OBD-II)
- Android, optional

## Papers to read first

1. GNSS spoofing and detection

M. L. Psiaki, T. E. Humphreys

Proceedings of the IEEE, 2016

The standard survey: how spoofing works and the families of defenses.

[Read](https://doi.org/10.1109/JPROC.2016.2526658)

2. On the requirements for successful GPS spoofing attacks

N. O. Tippenhauer, C. Pöpper, K. B. Rasmussen, S. Capkun

ACM CCS, 2011

What an attacker must control to move a victim, and why that is hard.

[Read](https://doi.org/10.1145/2046707.2046719)

3. Security of GPS/INS based on-road location tracking systems

S. Narain, A. Ranganathan, G. Noubir

IEEE Symposium on Security and Privacy, 2019

Spoofing that follows the road network, the attacker this project must beat.

[Read](https://doi.org/10.1109/SP.2019.00068)

4. Drift with Devil: Security of multi-sensor fusion based localization in high-level autonomous driving under GPS spoofing

J. Shen, J. Y. Won, Z. Chen, Q. A. Chen

USENIX Security Symposium, 2020

Shows sensor fusion alone is not a defense, so detection has to be designed in.

[Read](https://www.usenix.org/conference/usenixsecurity20/presentation/shen)

5. Detection of on-road vehicles emanating GPS interference

**G. Kar**, H. Mustafa, Y. Wang, Y. Chen, W. Xu, M. Gruteser, T. Vu

ACM CCS, 2014

Our earlier work on GPS interference from vehicles.

[Read](https://doi.org/10.1145/2660267.2660336)

6. PredriveID: Pre-trip driver identification from in-vehicle data

**G. Kar**, S. Jain, M. Gruteser, J. Chen, F. Bai, R. Govindan

ACM/IEEE SEC, 2017

How we collected and used in-vehicle bus data with low-cost hardware.

[Read](https://doi.org/10.1145/3132211.3134462)

## Interested?

No student has started this project yet. If you are a UCM graduate student, or will be soon, and it fits your interests, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu) with your CV, the project's name and a few lines on which research question you would start with. Reading two of the papers on this page first will make that conversation much better.

- **You start with a plan.** The first-month steps, milestones and starter code on this page are ready before you arrive.
- **Students lead the papers.** Four of the six M.Sc. theses I have supervised became journal articles with the student as lead author.
- **No research experience needed.** Python and curiosity are enough to start, and the department's graduate assistantships are open to you after your first semester.

[Email me](mailto:kar@ucmo.edu?subject=Open%20project%3A%20Catching%20GNSS%20spoofing%20with%20the%20car%27s%20own%20sensors) [How joining my group works](https://gkar87.github.io/join.html) [All open projects](https://gkar87.github.io/join.html#projects)

## More in connected vehicles

[Published work Connected vehicles: sensing, identity and trust](https://gkar87.github.io/research/vehicles.html) [Published work Extending what a car can see and sense](https://gkar87.github.io/research/perception.html) [Published work Scoring and coaching drivers from in-vehicle data](https://gkar87.github.io/research/driver-behavior.html) [Open project Spotting intruders on the car's internal network](https://gkar87.github.io/research/planned-can.html)

- **Shares a question with other areas** [Catching false data and fake devices](https://gkar87.github.io/research.html#t-false)
- **Background to read first** [Study guide: connected vehicles](https://gkar87.github.io/study.html#vehicles)
