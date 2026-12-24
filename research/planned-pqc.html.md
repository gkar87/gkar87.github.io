# Post-quantum cryptography on IoT devices

> What does moving to NIST post-quantum cryptography cost on small IoT devices, and does it quietly break the security tools that watch their traffic?

Source: https://gkar87.github.io/research/planned-pqc.html (this is a plain-text copy of that page for AI assistants and readers).

[Open projects](https://gkar87.github.io/join.html#projects) / Is the Internet of Things ready for post-quantum cryptography?

Open project · IoT device identity

NIST published its first post-quantum cryptography standards in 2024. This project measures what moving to them costs on small IoT devices, and whether it quietly breaks the security tools that watch their traffic.

- Open to new graduate students
- Needs lab boards
- Your own measurements
- Starter code

[Try the demo](https://gkar87.github.io/research/planned-pqc.html#live-pqc)

[Interested in this project? How to start →](https://gkar87.github.io/research/planned-pqc.html#interested)

## The question

What does moving to post-quantum cryptography cost on small IoT devices, and does it break the tools that watch their traffic?

## Why it matters

Traffic recorded today can be decrypted later, and the new standards use much larger keys and signatures than small sensors were built for.

## How we will test it

Measure TLS and MQTT-over-TLS handshakes on several boards with an energy meter, and run traffic models on captures from before and after the switch.

## Is this project for you?

A good fit if you enjoy cryptography, embedded boards and careful measurement. No research experience is needed: the first month below is a step-by-step plan.

- **Before you start**
  Some C, or the willingness to learn it, and Python for analysis.

- **What you need**
  A Raspberry Pi first, then a microcontroller, and an energy meter.

- **Data**
  Your own measurements on boards in the lab.

## Project brief

- **Goal**
  Measured post-quantum handshake costs on common IoT boards in a real protocol, a map of which devices can move now and which need protocol changes, and a test of how traffic-based security tools cope with post-quantum traffic.

- **Starting argument**
  Post-quantum key exchange should be affordable on mid-range boards; signatures and certificate chains, not key exchange, should dominate the bytes on the air. For the smallest radios, protocol changes such as cached or compressed certificates should matter more than faster cryptography, and fingerprinting and intrusion models trained on today's handshakes should misread post-quantum ones until retrained.

- **What would prove it wrong**
  If post-quantum key exchange is too slow or too large even on mid-range boards, the cheap path the project argues for does not exist.

A starting argument is the position the project begins from. The research tests it; it is not a result. The [research questions](https://gkar87.github.io/research/planned-pqc.html#research-questions) split it into parts, and the [milestones](https://gkar87.github.io/research/planned-pqc.html#milestones) and [first month](https://gkar87.github.io/research/planned-pqc.html#start-here) give the steps.

### Key terms

- **Post-quantum cryptography**
  Encryption and signatures designed to resist attacks by future quantum computers.

- **ML-KEM and ML-DSA**
  The NIST-standard post-quantum key exchange (FIPS 203) and signature (FIPS 204) schemes.

- **Handshake**
  The start of a secure connection, where keys are agreed and certificates checked.

- **Harvest now, decrypt later**
  Recording encrypted traffic today in order to decrypt it once quantum computers can.

- **Hybrid mode**
  Using a post-quantum and a classical algorithm together, so the connection is safe if either holds.

- **MQTT**
  A lightweight messaging protocol used by many IoT devices, often run over TLS.

### Datasets

- **Your own measurements** Handshake time, memory, energy and bytes on lab boards (Raspberry Pi first, then a microcontroller). **In this project:** The main data of the project.
- [Open Quantum Safe](https://openquantumsafe.org/) Open-source post-quantum cryptography libraries for prototyping. **In this project:** Not a dataset: the libraries that produce the post-quantum handshakes you measure.

## Background

**

A large enough quantum computer running Shor's algorithm would break the RSA and elliptic-curve cryptography that protects almost all device traffic today. Because traffic can be recorded now and decrypted later, data with a long shelf life is already at risk. NIST's new standards, ML-KEM for key exchange (FIPS 203) and ML-DSA for signatures (FIPS 204), are built on lattices and use much larger keys and signatures. Servers and browsers can absorb that. Battery-powered sensors with a few hundred kilobytes of memory may not. My group works on both sides of this question: quantum machine learning for security, and identifying IoT devices and attacks from their packet headers, which change when handshakes grow.

*Figure: An IoT sensor and a server perform a key exchange; today's small elliptic-curve key crosses quickly, while the post-quantum key is several times larger; an eavesdropper records the traffic to decrypt later with a future quantum computer*

Post-quantum keys are larger, and recorded traffic can be attacked later. Illustration, sizes not to scale.

## Research questions

1. What do ML-KEM and ML-DSA cost on common IoT boards in a real protocol (TLS or MQTT over TLS): handshake time, memory, energy and bytes on the air, alone and in hybrid with today's algorithms?

- **Hypothesis**
  Post-quantum key exchange is affordable on mid-range boards; signatures and certificate chains dominate the bytes on the air.
- **How we would test it**
  Measure TLS and MQTT-over-TLS handshakes on several boards with an energy meter, alone and in hybrid mode.

2. Which of the tested boards cannot finish a post-quantum TLS handshake within their memory, time or energy limits, and does a protocol change such as cached or compressed certificates bring them within those limits?

- **Hypothesis**
  For the smallest radios, protocol changes such as cached or compressed certificates matter more than faster cryptography.
- **How we would test it**
  Map device classes against measured costs and test cheaper protocol options on the hardest cases.

3. How much accuracy do device-fingerprinting and intrusion models trained on today's handshakes lose on post-quantum handshakes, and how much new traffic does retraining need?

- **Hypothesis**
  Fingerprinting and intrusion models trained on today's handshakes misread post-quantum ones until retrained.
- **How we would test it**
  Run trained models on traffic captured before and after the switch, and measure the drop and the retraining needed.

### Expected contributions

- Measured post-quantum handshake costs on common IoT boards.
- A map of which devices can move now and which need protocol changes.
- A test of how traffic-based security tools cope with post-quantum traffic.

## Milestones

One semester in four checkpoints. Each has something to show and a plain test for when it is done.

1. Weeks 1–2 **Desk numbers**

  - Classical and post-quantum key exchange timed on a laptop and a Raspberry Pi.

Done when a table gives time and bytes for each, with repeated runs.

2. Weeks 3–6 **In a protocol**

  - ML-KEM inside TLS or MQTT over TLS on the Pi, alone and in hybrid mode.

Done when a handshake completes and you have its time, memory and bytes.

3. Weeks 7–10 **Small boards**

  - The same measurements on one microcontroller, plus energy, and a check of traffic-based tools.

Done when you can say which boards can move now and which cannot.

4. Weeks 11–15 **Paper draft**

  - A paper draft and the measurement scripts.

Done when every number in the draft regenerates from the scripts.

## Approach, step by step

**

1. **Testbed** Set up ESP32 and Arm Cortex-M boards and a Raspberry Pi gateway running MQTT over TLS.
2. **Integrate** Add ML-KEM and ML-DSA with open libraries such as liboqs and pqm4, alone and in hybrid mode.
3. **Measure** Handshake time, memory, energy and packet sizes per device.
4. **Check the watchers** Rerun our fingerprinting and intrusion detectors on post-quantum traffic.
5. **Report** A migration guide for IoT deployments, with open measurements.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

New cryptography on small devices, and its side effects on the tools that watch them.

### If it works

IoT makers get concrete numbers on what moving to the post-quantum standards costs, and which monitoring tools need updating.

### Where it could fail

- Library implementations change fast, so measurements age.
- Larger keys and messages may break traffic fingerprints in ways that are hard to predict.

### How we will know

Handshake time, energy, memory and message sizes on real devices, and the accuracy of traffic-based tools before and after.

## Head start

Work done before the first student joins, so you start from running code and a short reading list.

### Starter code

Times a classical X25519 key exchange and, when liboqs-python is installed, ML-KEM key exchange, and reports bytes on the wire for each.

**Real data:** Your own measurements on boards in the lab (Raspberry Pi first, then a microcontroller).

[Download planned-pqc.py](https://gkar87.github.io/research/code/planned-pqc.py)

One Python file; the instructions are at the top. Without real data it runs on a built-in synthetic sample. That checks your setup; the numbers it prints are not results.

### First open questions

- How do your laptop numbers compare with the board's, and with published pqm4 results?
- How many frames does each scheme need, and what does fragmentation do to loss?

### Recent work

1. Constrained device performance benchmarking with the implementation of post-quantum cryptography

G. Fitzgibbon, C. Ottaviani

Cryptography, 2024

Measured post-quantum costs on small boards.

[Read](https://doi.org/10.3390/cryptography8020021)

2. Testing TLS 1.3 post-quantum cryptography on constrained devices and microcontrollers

Gillot, Buchanan, Turino

arXiv preprint, 2026

Post-quantum handshakes inside a real protocol on microcontrollers.

[Read](https://arxiv.org/abs/2610.27766)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** Timing and message-size measurements of post-quantum key exchange on a laptop and on a small board.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Read the standard**

  - Read the overview of NIST FIPS 203 (ML-KEM) and the papers below.
  - Write down the three ML-KEM parameter sets and their key and ciphertext sizes.

You are done when you have a table of sizes from the standard.

2. Step 2 · Weeks 2 and 3 **Time it on a laptop**

  - Build the Open Quantum Safe library (liboqs) and run its speed tests for ML-KEM.
  - Record key generation, encapsulation and decapsulation times for each parameter set.

You are done when your laptop timings are in a table with the machine described.

3. Step 3 · Week 4 **Repeat on a small board**

  - Build the same tests on a small board (for example a Raspberry Pi) and record the same timings.
  - Count how many radio frames a key exchange needs at a typical IoT frame size.

You are done when one table compares laptop, board and frame counts.

### Tools and data

- [Open Quantum Safe](https://openquantumsafe.org/) Open-source post-quantum cryptography libraries for prototyping.
- [NIST FIPS 203 (ML-KEM)](https://csrc.nist.gov/pubs/fips/203/final) The post-quantum key-encapsulation standard.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Skills you will use and learn

- C on microcontrollers
- Applied cryptography and TLS
- Python for analysis
- Energy and timing measurement
- Network traffic analysis

## Papers and standards to read first

1. Polynomial-time algorithms for prime factorization and discrete logarithms on a quantum computer

P. W. Shor

SIAM Journal on Computing, 1997

Why quantum computers threaten today's public-key cryptography.

[Read](https://doi.org/10.1137/S0097539795293172)

2. Post-quantum cryptography

D. J. Bernstein, T. Lange

Nature, 2017

A short, readable overview of the replacement families.

[Read](https://doi.org/10.1038/nature23461)

3. CRYSTALS-Kyber: a CCA-secure module-lattice-based KEM

J. Bos, L. Ducas, E. Kiltz, T. Lepoint, V. Lyubashevsky, J. M. Schanck, P. Schwabe, G. Seiler, D. Stehlé

IEEE EuroS&P, 2018

The scheme that became ML-KEM.

[Read](https://doi.org/10.1109/EuroSP.2018.00032)

4. Module-lattice-based key-encapsulation mechanism standard (FIPS 203)

National Institute of Standards and Technology

NIST, 2024

The key-exchange standard this project deploys.

[Read](https://doi.org/10.6028/NIST.FIPS.203)

5. Module-lattice-based digital signature standard (FIPS 204)

National Institute of Standards and Technology

NIST, 2024

The signature standard, which matters for firmware updates.

[Read](https://doi.org/10.6028/NIST.FIPS.204)

6. pqm4: testing and benchmarking NIST PQC on ARM Cortex-M4

M. J. Kannwischer, J. Rijneveld, P. Schwabe, K. Stoffelen

IACR Cryptology ePrint Archive, 2019

How to benchmark post-quantum schemes on a microcontroller.

[Read](https://eprint.iacr.org/2019/844)

7. Benchmarking post-quantum cryptography in TLS

C. Paquin, D. Stebila, G. Tamvada

PQCrypto, 2020

How network conditions change the cost of post-quantum TLS.

[Read](https://doi.org/10.1007/978-3-030-44223-1_5)

## Interested?

No student has started this project yet. If you are a UCM graduate student, or will be soon, and it fits your interests, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu) with your CV, the project's name and a few lines on which research question you would start with. Reading two of the papers on this page first will make that conversation much better.

- **You start with a plan.** The first-month steps, milestones and starter code on this page are ready before you arrive.
- **Students lead the papers.** Four of the six M.Sc. theses I have supervised became journal articles with the student as lead author.
- **No research experience needed.** Python and curiosity are enough to start, and the department's graduate assistantships are open to you after your first semester.

[Email me](mailto:kar@ucmo.edu?subject=Open%20project%3A%20Is%20the%20Internet%20of%20Things%20ready%20for%20post-quantum%20cryptography%3F) [How joining my group works](https://gkar87.github.io/join.html) [All open projects](https://gkar87.github.io/join.html#projects)

## More in IoT device identity

[Published work IoT device identity and network incidents](https://gkar87.github.io/research/iot-identity.html) [Open project Leak-free benchmarks for IoT traffic classifiers](https://gkar87.github.io/research/planned-benchmark.html) [Open project Naming the app without reading the traffic](https://gkar87.github.io/research/planned-encrypted.html) [Open project Telling radios apart by their imperfections](https://gkar87.github.io/research/planned-rf.html)

- **Shares a question with other areas** [Small enough for the device](https://gkar87.github.io/research.html#t-small) [Quantum, tested honestly](https://gkar87.github.io/research.html#t-quantum)
- **Background to read first** [Study guide: IoT device identity](https://gkar87.github.io/study.html#iot)
