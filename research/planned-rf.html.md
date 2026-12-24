# Telling radios apart by their imperfections

> Tiny flaws in every radio transmitter leave a signature in its signals. Can they identify IoT devices reliably as radios move and conditions change?

Source: https://gkar87.github.io/research/planned-rf.html (this is a plain-text copy of that page for AI assistants and readers).

[Open projects](https://gkar87.github.io/join.html#projects) / Telling radios apart by their imperfections

Open project · IoT device identity

No two radios are built exactly alike. Tiny flaws in each transmitter leave a signature in every signal it sends. This project asks whether those signatures can identify IoT devices reliably, even as the radio moves and conditions change.

- Open to new graduate students
- A laptop is enough to start
- Public data
- Starter code

[Try the demo](https://gkar87.github.io/research/planned-rf.html#live-rfp)

[Interested in this project? How to start →](https://gkar87.github.io/research/planned-rf.html#interested)

## The question

Can tiny flaws in each radio identify IoT devices reliably, even when the device moves and conditions change?

## Why it matters

Addresses and certificates can be copied; the analog flaws of a radio are much harder to fake.

## How we will test it

Record the same devices over days, temperatures and battery levels, train in one place and test in another, and stage cloning attacks that fake one fingerprint.

## Is this project for you?

A good fit if you enjoy radios, signals and deep learning. No research experience is needed: the first month below is a step-by-step plan.

- **Before you start**
  Python, and signal basics such as sampling and frequency.

- **What you need**
  A laptop for the public recordings. Software-defined radios to record your own.

- **Data**
  Public radio recordings (ORACLE), or bursts you record with GNU Radio.

- **Safety and ethics**
  Collecting labeled signals needs radio hardware and a careful setup.

## Project brief

- **Goal**
  A multi-day, multi-place radio fingerprint dataset from low-cost IoT radios, measurements of which radio features stay stable as conditions change, and a joint radio-and-traffic identity check tested against cloning.

- **Starting argument**
  Every radio has tiny manufacturing flaws, and frequency offset and IQ imbalance should give the most stable cues, although some shift with temperature and supply voltage. A classifier trained in one place partly learns the channel, so training across channels or removing the channel first should keep more accuracy after a move. A clone that must fake both the radio and the traffic fingerprint is much harder to build.

- **What would prove it wrong**
  If fingerprints learned on one day or in one room fall to chance on another, radio flaws are not stable enough to identify devices.

A starting argument is the position the project begins from. The research tests it; it is not a result. The [research questions](https://gkar87.github.io/research/planned-rf.html#research-questions) split it into parts, and the [milestones](https://gkar87.github.io/research/planned-rf.html#milestones) and [first month](https://gkar87.github.io/research/planned-rf.html#start-here) give the steps.

### Key terms

- **RF fingerprint**
  The pattern of a radio's analog imperfections, which can identify one device among identical models.

- **IQ samples**
  The raw in-phase and quadrature values a software-defined radio records.

- **Carrier frequency offset**
  How far a transmitter's frequency is from where it should be.

- **IQ imbalance**
  A mismatch between a radio's two signal paths, unique to each device.

- **Channel**
  Everything between the transmitter and receiver, such as walls and reflections, which also shapes the signal.

- **Software-defined radio**
  A radio whose signal processing runs in software, such as GNU Radio.

### Datasets

- [ORACLE RF fingerprinting dataset](https://www.genesys-lab.org/oracle) IQ recordings from bit-similar radios, released with the ORACLE paper. **In this project:** Recordings from bit-similar radios: the public benchmark.
- **Your own recordings** Bursts from lab IoT radios recorded with GNU Radio over days and in different rooms. **In this project:** The stability tests that no public dataset covers.

## Background

**

A device's address and certificates can be copied; the small analog flaws of its radio are much harder to copy. Radiometric fingerprinting uses those flaws to tell transmitters apart, and deep learning has made it far more accurate. It also made it fragile: a classifier can quietly learn the wireless channel instead of the radio, and fail as soon as the device moves.

My work on device identity reads fingerprints from packet headers (ICISSP 2024), and my wireless background goes back to resource allocation in cellular networks (M.S. thesis, Bilkent University) and physical-layer security in vehicles (ACM CCS 2014). This project adds the radio layer to device identity, with low-cost software-defined radios.

## Research questions

1. For low-cost IoT radios recorded over several days, temperatures and battery levels, which features (such as frequency offset and IQ imbalance) drift less than the gap between devices?

- **Hypothesis**
  Frequency offset and IQ imbalance give the most stable cues, but some of them shift with temperature and supply voltage.
- **How we would test it**
  Record the same devices over days, temperatures and battery levels, and measure how far each feature drifts compared with the gap between devices.

2. How much accuracy does a fingerprint classifier lose when it is trained in one room or on one day and tested in another, and how much of that loss does channel equalization or augmentation recover?

- **Hypothesis**
  Classifiers trained in a single environment partly learn the channel; training across channels, or removing the channel first, keeps more accuracy after a move.
- **How we would test it**
  Train in one room or day and test in another, with and without channel equalization and augmentation, and report the drop in accuracy.

3. When a clone fakes either the radio fingerprint or the traffic fingerprint, how often does requiring both to match catch it, compared with either check alone?

- **Hypothesis**
  Requiring both the radio signature and the packet-level behavior to match makes cloning a device much harder than either check alone.
- **How we would test it**
  Build both fingerprints for the same devices, then stage cloning and replay attacks that fake one of them and measure detection.

### Expected contributions

- A multi-day, multi-place RF fingerprint dataset from low-cost IoT radios.
- Measurements of which radio features stay stable as conditions change.
- A joint radio-and-traffic identity check, tested against cloning.

## Milestones

One semester in four checkpoints. Each has something to show and a plain test for when it is done.

1. Weeks 1–2 **Features**

  - Radio identification on ORACLE within one session and across sessions.

Done when you report both accuracies side by side.

2. Weeks 3–6 **Record**

  - Your own recordings of a few low-cost radios over several days and positions.

Done when the recordings are labeled by radio, day and position.

3. Weeks 7–10 **Channel-robust**

  - A model that holds across days and positions, and what it gives up.

Done when accuracy across positions is close to accuracy within one.

4. Weeks 11–15 **Paper draft**

  - A paper draft and a check of RF against traffic fingerprints.

Done when the draft shows a clone that passes one check and fails the other.

## Approach, step by step

**

1. **Record** Capture signals from many identical IoT radios with software-defined receivers.
2. **Vary** Repeat across days, rooms, distances, temperatures and battery levels.
3. **Model** Compare hand-made impairment features with deep models on raw IQ samples.
4. **Separate** Test channel equalization and augmentation to keep the channel out of the fingerprint.
5. **Combine** Pair the radio fingerprint with the device's traffic fingerprint and test against clones.

Receivers only listen to our own lab devices on unlicensed bands, within the rules for those bands.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

Tiny flaws in each transmitter are the signal, read below the software layer.

### If it works

Devices are recognized by their radios, which a cloned software identity cannot copy.

### Where it could fail

- Signatures shift with temperature, movement and receiver, so models may not transfer.
- Collecting labeled signals needs radio hardware and a careful setup.

### How we will know

Identification accuracy across days, positions and receivers, not only within one recording.

## Head start

Work done before the first student joins, so you start from running code and a short reading list.

### Starter code

Pulls frequency offset and IQ imbalance features from each burst and names the radio, testing on a different recording session than it trained on.

**Real data:** ORACLE recordings, or bursts you record with GNU Radio.

[Download planned-rf.py](https://gkar87.github.io/research/code/planned-rf.py)

One Python file; the instructions are at the top. Without real data it runs on a built-in synthetic sample. That checks your setup; the numbers it prints are not results.

### First open questions

- Which features stay stable across sessions, and which mostly describe the channel?
- How many bursts per radio does a classifier need before cross-session accuracy levels off?

### Recent work

1. Towards scalable and channel-robust radio frequency fingerprint identification for LoRa

Shen, Zhang, Marshall, Cavallaro

IEEE Transactions on Information Forensics and Security, 2022

How to keep the channel out of a radio fingerprint.

[Read](https://arxiv.org/abs/2107.02867)

## Start here

A first month for a student joining this work, in 4 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** A radio fingerprinting classifier and a measured drop when it meets a new recording session.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Read the papers**

  - Read the papers below, starting with the radiometric signatures paper.
  - Write down which hardware flaws make two radios of the same model look different.

You are done when you can name at least three such flaws.

2. Step 2 · Week 2 **Look at the signals**

  - Download part of the ORACLE dataset.
  - Plot constellations for two radios and compare them.

You are done when your plot shows a visible difference, or a note on why there is none.

3. Step 3 · Week 3 **Train and test across sessions**

  - Train a classifier on one recording session and test it on the same session and on another.
  - Record both accuracies.

You are done when one table shows same-session vs new-session accuracy.

4. Step 4 · Week 4 **Plan your own recordings**

  - Work through the GNU Radio tutorials.
  - Write a short plan for recording your own radios, cabled or in a shielded setup, without transmitting on licensed bands.

You are done when you have a one-page recording plan.

### Tools and data

- [ORACLE RF fingerprinting dataset](https://www.genesys-lab.org/oracle) IQ recordings from bit-similar radios, released with the ORACLE paper.
- [GNU Radio](https://wiki.gnuradio.org/) Open-source toolkit for software-defined radio.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Skills you will use and learn

- Python
- Software-defined radio (GNU Radio)
- Digital signal processing
- Deep learning
- Experimental design

## Papers to read first

1. Wireless device identification with radiometric signatures

V. Brik, S. Banerjee, M. Gruteser, S. Oh

ACM MobiCom, 2008

The founding paper on radiometric fingerprints.

[Read](https://www.winlab.rutgers.edu/~gruteser/papers/brik-paradis08.pdf)

2. ORACLE: Optimized radio classification through convolutional neural networks

K. Sankhe, M. Belgiovine, F. Zhou, S. Riyaz, S. Ioannidis, K. Chowdhury

IEEE INFOCOM, 2019

Deep learning on raw IQ samples from identical radios.

[Read](https://arxiv.org/abs/1812.01124)

3. Exposing the fingerprint: Dissecting the impact of the wireless channel on radio fingerprinting

A. Al-Shawabka, F. Restuccia et al.

IEEE INFOCOM, 2020

How the channel fools fingerprint classifiers, the central problem here.

[Read](https://doi.org/10.1109/INFOCOM41043.2020.9155259)

4. Comparative analysis of feature selection algorithms for automated IoT device fingerprinting

A. Aksoy, S. Varma, G. Moorthy, E. Pan, **G. Kar**

ICISSP, 2024

Our packet-level fingerprints, the other half of the joint check.

[Read](https://doi.org/10.5220/0012379100003648)

5. Performance of static and adaptive subchannel allocation schemes for fractional frequency reuse in WiMAX networks

**G. Kar** (advisor: E. Karaşan)

M.S. thesis, Bilkent University, 2011

My wireless background, for the physical-layer side.

[Read](https://hdl.handle.net/11693/15261)

## Interested?

No student has started this project yet. If you are a UCM graduate student, or will be soon, and it fits your interests, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu) with your CV, the project's name and a few lines on which research question you would start with. Reading two of the papers on this page first will make that conversation much better.

- **You start with a plan.** The first-month steps, milestones and starter code on this page are ready before you arrive.
- **Students lead the papers.** Four of the six M.Sc. theses I have supervised became journal articles with the student as lead author.
- **No research experience needed.** Python and curiosity are enough to start, and the department's graduate assistantships are open to you after your first semester.

[Email me](mailto:kar@ucmo.edu?subject=Open%20project%3A%20Telling%20radios%20apart%20by%20their%20imperfections) [How joining my group works](https://gkar87.github.io/join.html) [All open projects](https://gkar87.github.io/join.html#projects)

## More in IoT device identity

[Published work IoT device identity and network incidents](https://gkar87.github.io/research/iot-identity.html) [Open project Leak-free benchmarks for IoT traffic classifiers](https://gkar87.github.io/research/planned-benchmark.html) [Open project Naming the app without reading the traffic](https://gkar87.github.io/research/planned-encrypted.html) [Open project Is the Internet of Things ready for post-quantum cryptography?](https://gkar87.github.io/research/planned-pqc.html)

- **Shares a question with other areas** [What signals give away](https://gkar87.github.io/research.html#t-signals)
- **Background to read first** [Study guide: IoT device identity](https://gkar87.github.io/study.html#iot)
