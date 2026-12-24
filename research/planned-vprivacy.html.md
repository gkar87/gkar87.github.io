# Location privacy for connected cars

> A handful of shared location points can reveal where a driver lives and works. An open project measuring that risk and testing protections.

Source: https://gkar87.github.io/research/planned-vprivacy.html (this is a plain-text copy of that page for AI assistants and readers).

[Open projects](https://gkar87.github.io/join.html#projects) / Sharing car data without giving away where you have been

Open project · Connected vehicles

Connected cars share their position to make traffic maps and safety services work. A handful of those points can reveal where a driver lives and works. This project measures that risk and tests protections that keep the shared data useful.

- Open to new graduate students
- A laptop is enough to start
- Public data
- Starter code

[Try the demo](https://gkar87.github.io/research/planned-vprivacy.html#live-vpriv)

[Interested in this project? How to start →](https://gkar87.github.io/research/planned-vprivacy.html#interested)

## The question

Can connected cars share position data for traffic services without revealing where their drivers live and work?

## Why it matters

A few points in space and time are enough to single out most people, and every morning trace starts at the same house.

## How we will test it

Re-identify pseudonymous traces in public mobility datasets, then apply noise, cloaking and trip-end hiding and plot re-identification against traffic-estimate error.

## Is this project for you?

A good fit if you enjoy privacy, maps and data you can see on a screen. No research experience is needed: the first month below is a step-by-step plan.

- **Before you start**
  Python and pandas. Map data and differential privacy are learned in the project.

- **What you need**
  A laptop. A small board later, to run the protection on a stream of points.

- **Data**
  Public GPS trajectories (GeoLife).

## Project brief

- **Goal**
  A re-identification test for shared vehicle traces, a map of how much each protection costs in traffic-estimate accuracy, and edge versions of the protections with their run times.

- **Starting argument**
  Removing names from location traces does not make them anonymous: the start and end of a morning trip point to a home and a workplace. Hiding trip ends and adding calibrated noise should block most re-identification while road-level traffic estimates, which average many cars, degrade only slowly.

- **What would prove it wrong**
  If the protections that block re-identification also ruin the traffic estimates, or if traces stay linkable after trip ends are hidden, there is no good trade-off on this data.

A starting argument is the position the project begins from. The research tests it; it is not a result. The [research questions](https://gkar87.github.io/research/planned-vprivacy.html#research-questions) split it into parts, and the [milestones](https://gkar87.github.io/research/planned-vprivacy.html#milestones) and [first month](https://gkar87.github.io/research/planned-vprivacy.html#start-here) give the steps.

### Key terms

- **Trace**
  A sequence of time-stamped positions from one vehicle or person.

- **Pseudonym**
  A replacement ID in place of a name. It hides who someone is until the trace itself gives them away.

- **Re-identification**
  Linking a nameless trace back to a person or a place such as a home.

- **Differential privacy**
  A guarantee that adding or removing one person's data changes what is released by only a bounded amount, usually achieved by adding calibrated noise.

- **Spatial cloaking**
  Reporting a region instead of an exact point.

- **Utility**
  How useful the protected data still is, here measured as traffic-estimate error.

### Datasets

- [GeoLife GPS trajectories](https://www.microsoft.com/en-us/download/details.aspx?id=52367) Public GPS traces from 182 users, Microsoft Research. **In this project:** Real GPS traces to attack and to protect.
- [Eclipse SUMO](https://eclipse.dev/sumo/) Open-source traffic simulator. **In this project:** Simulated traffic to measure what each protection costs in traffic estimates.

## Background

**

Location traces are among the most identifying data there is: a few points in space and time are enough to single out most people in a large mobility dataset. Connected cars report their position constantly, to traffic services, to automakers and to other cars. Removing names does not help much when every morning trace starts at the same house.

My dissertation at Rutgers was about making vehicle data available while keeping it private, in the group where my advisor, Marco Gruteser, had earlier introduced spatial and temporal cloaking for location privacy. Real-time traffic estimation at vehicular edge nodes (ACM/IEEE SEC 2017) showed what useful services need from the data. This project asks how little they can get by with.

## Research questions

1. On GeoLife traces with names removed, what share can a simple home-and-work attack link to a home, as the number of points the attacker sees grows?

- **Hypothesis**
  A few points near the start and end of a trip are enough to link most traces to a home or workplace, even when names are removed.
- **How we would test it**
  Re-identify pseudonymous traces in public mobility datasets with simple home-and-work linking attacks, and report how the success rate grows with the number of points.

2. At the same re-identification rate, which protection (noise, cloaking, hiding trip ends or changing pseudonyms) keeps road-level traffic estimates the most accurate?

- **Hypothesis**
  Hiding trip ends and adding calibrated noise lowers re-identification sharply while road-level traffic estimates degrade only slowly.
- **How we would test it**
  Apply noise, cloaking, trip-end suppression and pseudonym changes at several strengths, and plot re-identification against the error of the traffic estimates built from the same data.

3. Can the privacy filter run on an embedded board in the car or at the roadside, at the message rates of a busy road, within delay and memory budgets fixed in advance?

- **Hypothesis**
  Privacy filtering at the vehicle or roadside unit costs little compute and removes the need to trust a central collector with raw traces.
- **How we would test it**
  Implement the filters on embedded boards and measure delay and memory at realistic message rates.

### Expected contributions

- A re-identification test for shared vehicle traces.
- A privacy-versus-utility map for common protections on traffic estimation tasks.
- Edge implementations of the protections with run-time profiles.

## Milestones

One semester in four checkpoints. Each has something to show and a plain test for when it is done.

1. Weeks 1–2 **Attack**

  - Home-location guesses for GeoLife users, and how many points they need.

Done when you report the share of users found within a few hundred meters.

2. Weeks 3–6 **Protect**

  - Noise, cloaking and trip-end hiding, each at several strengths.

Done when one chart shows attack success against protection strength.

3. Weeks 7–10 **Utility**

  - Traffic counts from protected data compared with the truth.

Done when you can name the setting that keeps counts useful and stops the attack.

4. Weeks 11–15 **Paper draft**

  - A paper draft and an edge-side version of the best protection.

Done when the protection runs on a small board on a stream of points.

## Approach, step by step

**

1. **Data** Start from public vehicle and mobility trace datasets.
2. **Attack** Link pseudonymous traces to homes and workplaces with simple, realistic attacks.
3. **Protect** Apply each protection at several strengths.
4. **Measure utility** Rebuild traffic estimates from the protected data and measure their error.
5. **Edge** Run the best protections on embedded boards at realistic message rates.

The project uses public datasets and simulated traces only, never data that could identify a real person.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

Shared positions are the signal; the stress test is how much they reveal.

### If it works

Shared car data stays useful for traffic and safety while protecting where drivers go.

### Where it could fail

- Every privacy protection costs some usefulness, and the right balance depends on the use.
- Re-identification attacks keep improving.

### How we will know

Re-identification risk and usefulness for traffic tasks, for each protection setting.

## Head start

Work done before the first student joins, so you start from running code and a short reading list.

### Starter code

Guesses each person's home from their night-time points, then tests how much noise or grid cloaking it takes to stop the guess, and how much that blurs traffic counts.

**Real data:** GeoLife GPS trajectories.

[Download planned-vprivacy.py](https://gkar87.github.io/research/code/planned-vprivacy.py)

One Python file; the instructions are at the top. Without real data it runs on a built-in synthetic sample. That checks your setup; the numbers it prints are not results.

### First open questions

- How many nights of data does the home guess need?
- At what noise level does the traffic statistic become useless?

### Recent work

1. Investigating vulnerabilities of GPS trip data to trajectory-user linking attacks

Ströbl, Kapp

arXiv preprint, 2025

How trips are linked back to people today.

[Read](https://arxiv.org/abs/2502.08217)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** A measured home-inference attack on public GPS traces, and the privacy and accuracy cost of two defenses.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Read the papers**

  - Read the papers below, starting with my dissertation.
  - Note how each paper measures re-identification.

You are done when you have one definition of success for the attack.

2. Step 2 · Weeks 2 and 3 **Guess homes**

  - Load GeoLife traces and split them into trips.
  - GeoLife has no home labels, so define a reference for each user: the place where they spend the most night-time hours.
  - Guess each user's home from trip start and end points alone, and check it against the reference.

You are done when you report how often the guess lands within a set distance of the reference, and you chose that distance before looking at the results.

3. Step 3 · Week 4 **Defend and measure**

  - Add noise with OpenDP, or hide the first and last part of each trip.
  - Measure how often the home guess still succeeds, and how much a simple traffic count changes.

You are done when one chart shows privacy against usefulness for each defense.

### Tools and data

- [GeoLife GPS trajectories](https://www.microsoft.com/en-us/download/details.aspx?id=52367) Public GPS traces from 182 users, Microsoft Research.
- [OpenDP](https://opendp.org/) Open-source differential privacy library.
- [Eclipse SUMO](https://eclipse.dev/sumo/) Open-source traffic simulator.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Skills you will use and learn

- Python
- Geospatial data (pandas, GeoPandas)
- Differential privacy
- Traffic simulation
- Embedded profiling

## Papers to read first

1. Unique in the crowd: The privacy bounds of human mobility

Y.-A. de Montjoye, C. A. Hidalgo, M. Verleysen, V. D. Blondel

Scientific Reports, 2013

How few points it takes to single someone out.

[Read](https://doi.org/10.1038/srep01376)

2. Anonymous usage of location-based services through spatial and temporal cloaking

M. Gruteser, D. Grunwald

ACM MobiSys, 2003

Cloaking, the classic protection.

[Read](https://usenix.org/legacy/events/mobisys03/tech/gruteser.html)

3. Geo-indistinguishability: Differential privacy for location-based systems

M. E. Andrés, N. E. Bordenabe, K. Chatzikokolakis, C. Palamidessi

ACM CCS, 2013

Noise with a formal privacy guarantee.

[Read](https://arxiv.org/abs/1212.1984)

4. Pseudonym schemes in vehicular networks: A survey

J. Petit, F. Schaub, M. Feiri, F. Kargl

IEEE Communications Surveys & Tutorials, 2015

How cars change identities, and how attackers link them anyway.

[Read](https://doi.org/10.1109/COMST.2014.2345420)

5. Enhancing vehicle data availability and privacy for connected cars

**G. Kar**

Ph.D. dissertation, Rutgers University, 2017

My dissertation, the starting point.

[Read](https://doi.org/10.7282/T3SB48MK)

6. Real-time traffic estimation at vehicular edge nodes

**G. Kar**, S. Jain, M. Gruteser, F. Bai, R. Govindan

ACM/IEEE SEC, 2017

What traffic estimation needs from vehicle data.

[Read](https://doi.org/10.1145/3132211.3134461)

## Interested?

No student has started this project yet. If you are a UCM graduate student, or will be soon, and it fits your interests, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu) with your CV, the project's name and a few lines on which research question you would start with. Reading two of the papers on this page first will make that conversation much better.

- **You start with a plan.** The first-month steps, milestones and starter code on this page are ready before you arrive.
- **Students lead the papers.** Four of the six M.Sc. theses I have supervised became journal articles with the student as lead author.
- **No research experience needed.** Python and curiosity are enough to start, and the department's graduate assistantships are open to you after your first semester.

[Email me](mailto:kar@ucmo.edu?subject=Open%20project%3A%20Sharing%20car%20data%20without%20giving%20away%20where%20you%20have%20been) [How joining my group works](https://gkar87.github.io/join.html) [All open projects](https://gkar87.github.io/join.html#projects)

## More in connected vehicles

[Published work Connected vehicles: sensing, identity and trust](https://gkar87.github.io/research/vehicles.html) [Published work Extending what a car can see and sense](https://gkar87.github.io/research/perception.html) [Published work Scoring and coaching drivers from in-vehicle data](https://gkar87.github.io/research/driver-behavior.html) [Open project Catching GNSS spoofing with the car's own sensors](https://gkar87.github.io/research/planned-gnss.html)

- **Background to read first** [Study guide: connected vehicles](https://gkar87.github.io/study.html#vehicles)
