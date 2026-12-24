# Tamper-evident IoT identity on a blockchain

> Recording IoT device identities on a permissioned blockchain and checking live traffic against them, to notice when a device is cloned or tampered with.

Source: https://gkar87.github.io/research/planned-blockchain.html (this is a plain-text copy of that page for AI assistants and readers).

[Open projects](https://gkar87.github.io/join.html#projects) / Tamper-evident identity for IoT devices on a blockchain

Open project · IoT device identity

A network should know which devices are allowed on it and notice when one is cloned or tampered with. This project records device identities on a permissioned blockchain and checks live traffic against them.

- Open to new graduate students
- A laptop is enough to start
- Public data
- Starter code

[Try the demo](https://gkar87.github.io/research/planned-blockchain.html#live-chain)

[Interested in this project? How to start →](https://gkar87.github.io/research/planned-blockchain.html#interested)

## The question

Can a ledger of device identities, checked against live traffic, catch cloned or tampered IoT devices?

## Why it matters

A cloned device can present a valid credential; the network should notice that it behaves like something else and revoke it everywhere.

## How we will test it

Stage cloning, spoofing and tampering attacks in an IoT testbed, compare detection by the ledger check, the traffic check and both, and load-test the ledger on fog-class hardware.

## Is this project for you?

A good fit if you enjoy distributed systems, IoT devices and threat modeling. No research experience is needed: the first month below is a step-by-step plan.

- **Before you start**
  Python, and JavaScript or Go for smart contracts (or the willingness to learn one).

- **What you need**
  A laptop runs a test ledger. Fog-class hardware and an IoT test bed come in for load tests.

- **Data**
  Public IoT traffic (CICIoT2023) or traffic you capture yourself.

## Project brief

- **Goal**
  A prototype that pairs ledger credentials with traffic fingerprints, capacity measurements on fog-class hardware, and design rules drawn from attacks on the contracts and gateways.

- **Starting argument**
  A ledger credential and a traffic fingerprint fail in different ways: a clone can copy a credential but behaves like a different device. Together they should catch clones that pass either check alone. The ledger itself should keep up if fingerprint baselines are updated in batches; the weak point is more likely a compromised gateway.

- **What would prove it wrong**
  If the combined check catches no more clones than the better single check, the ledger adds cost without adding security.

A starting argument is the position the project begins from. The research tests it; it is not a result. The [research questions](https://gkar87.github.io/research/planned-blockchain.html#research-questions) split it into parts, and the [milestones](https://gkar87.github.io/research/planned-blockchain.html#milestones) and [first month](https://gkar87.github.io/research/planned-blockchain.html#start-here) give the steps.

### Key terms

- **Permissioned blockchain**
  A shared ledger that only approved organizations can write to, such as Hyperledger Fabric.

- **Smart contract**
  Code stored on the ledger that runs the same way for every participant, here the identity rules.

- **Device cloning**
  Copying a device's credentials onto another device.

- **Fog node**
  A small computer between devices and the cloud, such as a gateway, that can run the ledger.

- **Revocation**
  Marking a credential as no longer valid, for every participant at once.

- **Traffic fingerprint**
  A summary of how a device normally talks, used to check that it is what it claims.

### Datasets

- [CICIoT2023 dataset](https://www.unb.ca/cic/datasets/iotdataset-2023.html) IoT attack traffic from a 105-device testbed, 33 attacks. **In this project:** IoT traffic for the fingerprints that the ledger check is compared with.
- **Traffic you capture** Captures from testbed devices, including staged clones. **In this project:** The cloning and tampering attacks.

## Background

**

Our systematic review of hybrid blockchain platforms for IoT (Sensors, 2022) found a fast-growing field in which most systems pair the ledger with cloud or fog computing, but few test how identity checks hold up against real attacks. Separately, my group identifies an IoT device's vendor and type from a single packet header. Putting the two together gives a concrete idea: a ledger that every gateway can read records each device's credential, firmware hash and expected traffic fingerprint, so a device that claims the right name but behaves like something else can be caught and revoked network-wide.

*Figure: A chain of blocks records each IoT device's identity: its packet fingerprint and firmware hash; a new block is added; below, three devices talk to a gateway that checks them against the ledger, and a cloned camera whose fingerprint does not match is flagged*

The ledger records who each device is; the gateway checks behavior against it and flags a clone. Illustration.

## Research questions

1. In a testbed with staged cloning, spoofing and tampering, does the combined ledger-and-fingerprint check catch more attacks than the better of the two checks alone, at the same false-alarm rate?

- **Hypothesis**
  The two checks fail in different ways, so together they catch clones that pass either one alone.
- **How we would test it**
  Stage cloning, spoofing and tampering attacks in an IoT testbed and compare detection by each check and by both.

2. As the number of devices grows, how many identity checks per second can a permissioned ledger on fog-class hardware handle before check latency passes a budget fixed in advance?

- **Hypothesis**
  Edge identity checks fit within a permissioned ledger's capacity if fingerprint baselines are updated in batches.
- **How we would test it**
  Load-test the ledger on fog-class hardware with growing device counts and update rates.

3. Which known attacks on the smart contracts and on the gateways succeed against the prototype, and which design rule stops each one?

- **Hypothesis**
  A compromised gateway, not the ledger, is the weak point.
- **How we would test it**
  Threat-model the system, run known contract and gateway attacks, and turn what succeeds into design rules.

### Expected contributions

- A prototype that pairs ledger credentials with traffic fingerprints.
- Capacity measurements on fog-class hardware.
- Design rules from attacks on the contracts and gateways.

## Milestones

One semester in four checkpoints. Each has something to show and a plain test for when it is done.

1. Weeks 1–2 **Design**

  - The identity scheme on paper and as the toy ledger, with clone and spoof cases.

Done when the toy catches a cloned credential with a wrong fingerprint.

2. Weeks 3–6 **Build**

  - The scheme on Hyperledger Fabric with one fog node and simulated devices.

Done when devices register and are checked end to end.

3. Weeks 7–10 **Measure and attack**

  - Checks per second as devices grow, and attacks on contracts and gateways.

Done when a chart shows where the ledger becomes the bottleneck.

4. Weeks 11–15 **Paper draft**

  - A paper draft with design rules from the attacks.

Done when each design rule points to the attack that motivated it.

## Approach, step by step

**

1. **Design** Choose what goes on the ledger: credential, firmware hash, fingerprint summary.
2. **Build** Smart contracts on Hyperledger Fabric, with Raspberry Pi gateways and real IoT devices.
3. **Attack** Clone, spoof and reflash devices; attack the contracts.
4. **Measure** Detection rate, false alarms, latency and throughput as devices scale.
5. **Report** Open code and a threat model others can reuse.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

Device fingerprints anchored in a tamper-evident record that the network checks.

### If it works

The network notices a cloned or tampered device by checking its behavior against a record nobody can quietly change.

### Where it could fail

- Ledger overhead may be too high for small networks.
- Fingerprints drift, so updates must be authorized without opening a door for attackers.

### How we will know

How often clones are caught, ledger latency, and the cost per device.

## Head start

Work done before the first student joins, so you start from running code and a short reading list.

### Starter code

A toy append-only ledger that stores each device's credential and traffic fingerprint, and checks both when the device reconnects, so a clone with the right key but the wrong behavior is caught.

**Real data:** CICIoT2023 or your own captured traffic for the fingerprints.

[Download planned-blockchain.py](https://gkar87.github.io/research/code/planned-blockchain.py)

One Python file; the instructions are at the top. Without real data it runs on a built-in synthetic sample. That checks your setup; the numbers it prints are not results.

### First open questions

- Which fingerprint fields stay stable for a device across days and firmware updates?
- How many record updates per second does the Fabric test network sustain on a small server?

### Recent work

1. Lightweight blockchain solutions: taxonomy, research progress, and comprehensive review

Mershad, Cheikhrouhou

Internet of Things, 2023

Which ledger designs fit small devices.

[Read](https://doi.org/10.1016/j.iot.2023.100984)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** A device registry on a permissioned blockchain, and a test of whether a traffic fingerprint catches a cloned device.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Read the review**

  - Read our hybrid blockchain review and the papers below.
  - Write down what a blockchain adds for device identity and what it does not solve.

You are done when you can explain why a valid credential alone does not prove the device is genuine.

2. Step 2 · Weeks 2 and 3 **Set up the network**

  - Install Hyperledger Fabric and bring up its test network following the official tutorial.
  - Write a smart contract (chaincode) that stores and reads a device record.

You are done when you can add a device record and read it back from the command line.

3. Step 3 · Week 4 **Add a fingerprint and test a clone**

  - Extract a small traffic fingerprint with Scapy and store it in the device record.
  - Simulate a cloned device that has the right credential but different traffic, and check whether your contract flags it.

You are done when one test shows the real device accepted and the clone flagged.

### Tools and data

- [Hyperledger Fabric](https://hyperledger-fabric.readthedocs.io/en/latest/) Permissioned blockchain platform.
- [Scapy](https://scapy.readthedocs.io/en/latest/) Python library to read, build and send packets.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Skills you will use and learn

- Go or JavaScript smart contracts
- Hyperledger Fabric
- Python for traffic analysis
- Networking and IoT devices
- Threat modeling

## Papers to read first

1. Blockchains and smart contracts for the Internet of Things

K. Christidis, M. Devetsikiotis

IEEE Access, 2016

The early case for combining the two.

[Read](https://doi.org/10.1109/ACCESS.2016.2566339)

2. Blockchain for IoT security and privacy: the case study of a smart home

A. Dorri, S. S. Kanhere, R. Jurdak, P. Gauravaram

IEEE PerCom Workshops, 2017

A lightweight design for resource-limited home devices.

[Read](https://doi.org/10.1109/PERCOMW.2017.7917634)

3. Hyperledger Fabric: a distributed operating system for permissioned blockchains

E. Androulaki, A. Barger, V. Bortnikov, C. Cachin, et al.

ACM EuroSys, 2018

The permissioned platform this project builds on.

[Read](https://doi.org/10.1145/3190508.3190538)

4. A survey of attacks on Ethereum smart contracts (SoK)

N. Atzei, M. Bartoletti, T. Cimoli

POST, 2017

The classic catalog of smart-contract mistakes to avoid.

[Read](https://doi.org/10.1007/978-3-662-54455-6_8)

5. Hybrid blockchain platforms for the Internet of Things (IoT): a systematic literature review

A. Alkhateeb, C. Catal, **G. Kar**, A. Mishra

Sensors, 2022

Our review of the field; start here.

[Read](https://doi.org/10.3390/s22041304)

6. Comparative analysis of feature selection algorithms for automated IoT device fingerprinting

A. Aksoy, S. Varma, G. Moorthy, E. Pan, **G. Kar**

ICISSP, 2024

Our single-packet fingerprints, the behavior side of the check.

[Read](https://doi.org/10.5220/0012379100003648)

## Interested?

No student has started this project yet. If you are a UCM graduate student, or will be soon, and it fits your interests, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu) with your CV, the project's name and a few lines on which research question you would start with. Reading two of the papers on this page first will make that conversation much better.

- **You start with a plan.** The first-month steps, milestones and starter code on this page are ready before you arrive.
- **Students lead the papers.** Four of the six M.Sc. theses I have supervised became journal articles with the student as lead author.
- **No research experience needed.** Python and curiosity are enough to start, and the department's graduate assistantships are open to you after your first semester.

[Email me](mailto:kar@ucmo.edu?subject=Open%20project%3A%20Tamper-evident%20identity%20for%20IoT%20devices%20on%20a%20blockchain) [How joining my group works](https://gkar87.github.io/join.html) [All open projects](https://gkar87.github.io/join.html#projects)

## More in IoT device identity

[Published work IoT device identity and network incidents](https://gkar87.github.io/research/iot-identity.html) [Open project Leak-free benchmarks for IoT traffic classifiers](https://gkar87.github.io/research/planned-benchmark.html) [Open project Naming the app without reading the traffic](https://gkar87.github.io/research/planned-encrypted.html) [Open project Telling radios apart by their imperfections](https://gkar87.github.io/research/planned-rf.html)

- **Shares a question with other areas** [Catching false data and fake devices](https://gkar87.github.io/research.html#t-false)
- **Background to read first** [Study guide: IoT device identity](https://gkar87.github.io/study.html#iot)
