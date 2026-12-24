# Sharing spectrum fairly in cellular networks

> My M.S. thesis at Bilkent: how to split a cell's subcarriers between users near the base station and users at the edge, so the network is fast and fair.

Source: https://gkar87.github.io/research/wireless-ffr.html (this is a plain-text copy of that page for AI assistants and readers).

[Published work](https://gkar87.github.io/research.html#dirs) / Sharing spectrum fairly: fractional frequency reuse

Published work

Before security, I worked on how cellular networks share spectrum. My M.S. thesis at Bilkent asked how to split a cell's subcarriers between users near the base station and users at the edge, so the network is both fast and fair.

- M.S. thesis, Bilkent University, 2011

[Try the demo](https://gkar87.github.io/research/wireless-ffr.html#live-ffr)

## The question

How should a cell split its spectrum between users near the tower and users at the edge?

## Why it matters

Giving more to the center raises total speed but starves the edge; a network has to be both fast and fair.

## How we did it

In simulation, the thesis split a cell's subcarriers between users near the tower and users at the edge, scored each split by throughput times Jain's fairness index, and let the split follow where users were.

## What we found

Adapting the split to where users actually are gave about 5% higher throughput × fairness than the best fixed split.

## The trade-off

Users near a base station have strong signals and can share the whole band with neighboring cells. Users at the cell edge hear the neighbors' interference too, so in fractional frequency reuse they are served on parts of the band that adjacent cells do not use at the same time. Every subcarrier given to the inner region raises total throughput but leaves less for edge users, so fairness falls.

The thesis measured both sides, cell throughput and Jain's fairness index, and used their product as one score for the trade-off. It compared static splits with adaptive ones that follow where users actually are.

1. **Place users** inner region or cell edge
2. **Split subcarriers** inner share versus edge share
3. **Schedule** serve each region on its part of the band
4. **Measure** cell throughput and Jain's fairness
5. **Adapt** move the split as users move

**≈5%** higher throughput × fairness from adapting the split to the user distribution, over the best fixed split

Data: Kar, M.S. thesis, Bilkent University, 2011, abstract.

### Throughput × fairness, averaged over the simulation (higher is better)

Adaptive split 0.2504

Fixed split, 90% inner 0.2390

Fixed split, 50% inner 0.2163

Reported results: Kar, M.S. thesis, Bilkent 2011, Table 4.8. "90% inner" means 90% of the subcarriers go to the inner region. Unitless; bars scaled to the best value. The adaptive scheme switched between 90% and 50% inner as users moved (Table 4.7): lower throughput than fixed 90% (0.4321 vs 0.4735) but higher fairness (0.580 vs 0.505).

### Throughput × fairness, reuse patterns compared

FFR, split by user locations 0.2080

FFR, split by sector area 0.1853

Reuse 3x3x1 0.0819

Reuse 1x3x3 0.0513

Reported results: same thesis, Table 4.4. FFR is fractional frequency reuse, shown at an inner radius of 0.8 of the cell (the best setting for each). Unitless; bars on the same scale as the chart above.

The same physical-layer facts, shared spectrum and interference, sit under my later security work on [GPS jamming](https://gkar87.github.io/research/vehicles.html) and [V2X messages](https://gkar87.github.io/research/planned-v2x.html).

## Key terms

- **Subcarrier**
  One of the many narrow frequency slices into which a cell's band is divided.

- **Frequency reuse**
  Using the same frequencies again in other cells; neighbors must avoid sharing at their edges.

- **Fractional frequency reuse**
  Cell centers reuse the whole band while cell edges get slices their neighbors do not use.

- **Interference**
  Signals from neighboring cells that drown out the wanted signal, worst at the cell edge.

- **Throughput**
  How much data the cell delivers per second.

- **Jain's fairness index**
  A number from 0 to 1 for how evenly throughput is shared; 1 means everyone gets the same.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

The decision here is how to split a cell's subcarriers between the center and the edge.

### What it shows

Adaptive splits between the cell center and the cell edge improved the product of throughput and fairness by about 5% over fixed splits.

### Where it falls short

- The results come from simulation of WiMAX networks, a standard later replaced by LTE and 5G.
- Real traffic and interference are less regular than the models.

### What it means

The trade-off between speed for most users and fairness for the worst-served returns in 5G scheduling, and in fairness work on machine learning today.

## Open research questions

Questions this work leaves open. They are directions, not results; each links to the planned project that takes it up.

1. When splits are ranked by throughput times fairness, how often is the top-ranked split one that gives edge users less throughput than another split near the top?

- **Why it is open**
  The thesis ranked every split by the product of throughput and Jain's fairness index. A single score can favor a split that gives edge users much less if the center gains enough, and machine learning faces the same question when fairness is tuned with one setting.
- **Taken up in**
  [fairness tuning](https://gkar87.github.io/research/planned-fairness.html)

2. Do Jain's fairness index and a generalized entropy index, the inequality measure used in machine learning fairness work, rank the same subcarrier splits in the same order?

- **Why it is open**
  Jain's index looks at how evenly throughput is shared; fairness work in machine learning measures how evenly benefit is spread across people. The thesis used only the first, so whether the two rank the same choices the same way is untested here.
- **Taken up in**
  [fairness tuning](https://gkar87.github.io/research/planned-fairness.html)

3. How far can one device that misreports its position or signal quality shift an adaptive split toward itself?

- **Why it is open**
  The adaptive split follows where users are. A device that misreports its position or signal quality could shift the split, the same kind of false report our vehicle work tries to catch.
- **Taken up in**
  [ghost vehicles in V2X](https://gkar87.github.io/research/planned-v2x.html) · [RF fingerprinting](https://gkar87.github.io/research/planned-rf.html)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** An ns-3 run that reproduces the fairness trade-off of fractional frequency reuse from the thesis.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Redraw the cell plan**

  - Read the thesis below.
  - Draw one cell with its inner and outer region and mark which part of the band each region uses.

You are done when your drawing matches the thesis description and names the parameters you can change.

2. Step 2 · Weeks 2 and 3 **Run the simulator**

  - Install ns-3 and run one of its LTE examples with several cells (the LTE module includes a frequency-reuse example).
  - Find where the example sets the reuse scheme and the share of the band for cell centers.

You are done when you can run the example from the command line and collect its throughput output.

3. Step 3 · Week 4 **Sweep and plot**

  - Vary the share of the band used in cell centers over several values.
  - For each value, compute total throughput and Jain's fairness index across users, and plot both on one chart.

You are done when your chart shows the trade-off and is produced by one script.

### Tools and data

- [ns-3](https://www.nsnam.org/) Discrete-event network simulator.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Thesis

1. Performance of static and adaptive subchannel allocation schemes for fractional frequency reuse in WiMAX networks

**G. Kar** (advisor: E. Karaşan)

M.S. thesis, Bilkent University, 2011

[Paper](https://hdl.handle.net/11693/15261) [Cite](https://gkar87.github.io/publications.html#kar2011performance)

## More in side channels and applied AI

[Open project Do earbuds, smart speakers and video calls leak what you type?](https://gkar87.github.io/research/planned-acoustic.html) [Open project Attacking and defending a campus chatbot](https://gkar87.github.io/research/planned-rag.html) [Open project Can a language model help triage security alerts?](https://gkar87.github.io/research/planned-llmsoc.html) [Open project Why is this link phishing? Explaining phishing detectors](https://gkar87.github.io/research/planned-xai-phishing.html)

- **Background to read first** [Study guide: side channels and applied AI](https://gkar87.github.io/study.html#side-channels)
