# IoT device identity and network incidents

> A network that cannot tell which device sent a packet, or whether it was tampered with, cannot defend itself. We identify devices and attacks from headers.

Source: https://gkar87.github.io/research/iot-identity.html (this is a plain-text copy of that page for AI assistants and readers).

[Published work](https://gkar87.github.io/research.html#dirs) / IoT device identity and network incidents

Published work

A network that cannot tell which device sent a packet, or whether that device was tampered with, cannot defend itself. We identify devices and attacks from packet headers alone.

- ICISSP, 2024
- Electronics, 2024
- Sensors, 2022

[Try the demo](https://gkar87.github.io/research/iot-identity.html#live-packet)

## The question

Can a network tell which device sent a packet, and which attack it is facing, from packet headers alone?

## Why it matters

Vulnerable IoT devices have to be found and isolated quickly, without installing software on them.

## How we did it

We compared feature selection methods from four families on the header fields of single TCP/IP packets, and let a genetic algorithm evolve the small set of traffic features an attack classifier uses.

## What we found

One packet's header named the device with 95.3% weighted accuracy, and features chosen by a genetic algorithm caught two denial-of-service floods every time and DNS botnets and OS scans about 95% of the time.

## Fingerprinting IoT devices from a single packet

With Dr. Ahmet Aksoy and UCM students, we identify an IoT device's vendor and type from the header fields of just one TCP/IP packet, so vulnerable devices can be found and isolated quickly. We compared feature selection methods from four families (filter, wrapper, embedded and search optimization) to learn which header fields carry the fingerprint.

*Figure: Illustration: header fields of one TCP/IP packet, with a few highlighted as the selected fingerprint features*

A single packet header is the fingerprint; feature selection picks the fields that matter.

### Device identification with decision trees, IoT Sentinel dataset (126,209 packets)

Weighted accuracy 95.3%

Macro F1 across vendors 88.7%

Data: Aksoy et al., ICISSP 2024, abstract.

## Identifying network attacks with a genetic algorithm

Instead of experts hand-picking traffic features, a genetic algorithm evolves the feature subset: each candidate is scored on how accurately a classifier separates attack from normal traffic and on how few features it needs. The result detects DNS botnets, two kinds of denial-of-service floods and NMAP OS scanning. The code and data are public.

*Figure: Genetic algorithm loop: population of feature subsets, fitness, selection, crossover and mutation, repeated*

The genetic algorithm loop, with the settings used in the paper.

### Detection accuracy by attack type

DoS HULK 100%

DoS GoldenEye 100%

DNS botnet ≈95%

NMAP OS scanning ≈95%

Data: Aksoy, Valle and Kar, Electronics 13(2), 293 (2024), abstract ("mid 95%" for DNS botnet and OS scanning).

### Malicious packets in each dataset

DoS HULK 241,991

DNS botnet (9 botnets) 182,720

DoS GoldenEye 179,906

NMAP OS scanning 65,700

Data: Electronics 13(2), 293 (2024), dataset description. Bars scaled to the largest set.

## Hybrid blockchains for IoT

With my M.Sc. student Ahmed Alkhateeb, we systematically reviewed how hybrid blockchain platforms secure IoT data. Ethereum dominates, and most systems pair the ledger with cloud or fog computing.

### Screening the literature

Search results 985

After filtering 295

Primary studies 38

Data: Alkhateeb et al., Sensors 22(4), 1304 (2022).

### Computing paradigm used with the blockchain

Cloud 44.4%

Fog 22.2%

Telecom 16.7%

Edge 11.1%

Data: Sensors 22(4), 1304 (2022). Ethereum was used in 77.8% of the studies.

### Where this is going

Combining traffic fingerprints with ledger-based attestation, so a network knows which devices are present and whether any has been tampered with, cheaply enough for resource-constrained IoT deployments.

## Key terms

- **Device fingerprinting**
  Telling what kind of device sent traffic from the traffic itself.

- **Packet header**
  The fields at the start of a packet, such as addresses, ports and flags, readable without the payload.

- **Feature selection**
  Choosing a small set of inputs that carries most of the information; filter, wrapper, embedded and search methods are its four families.

- **Genetic algorithm**
  A search that evolves candidate solutions by keeping and mixing the best ones.

- **Weighted accuracy**
  Accuracy averaged over classes in proportion to how many samples each has.

- **Botnet**
  A network of compromised machines controlled by an attacker.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

Header fields that the network already sees become a device fingerprint, and a genetic algorithm picks the few that name each attack.

### What it shows

One packet's header fields carried enough of a device's habits to name it most of the time (95.3% in our study), and a genetic algorithm found the small set of features that tell network attacks apart.

### Where it falls short

- Header fingerprints can pick up details of the capture, such as addresses and timestamps, instead of the device itself.
- Devices change with firmware updates, so a fingerprint learned once drifts.
- More traffic is encrypted every year, which limits what headers alone can say.

### What it means

Network operators can build a device inventory from traffic they already collect, with no software on the devices. The leak-free benchmark and encrypted-traffic projects test how far that holds.

## Open research questions

Questions this work leaves open. They are directions, not results; each links to the planned project that takes it up.

1. How can traffic-fingerprint baselines be kept current cheaply enough for resource-constrained IoT deployments?

- **Why it is open**
  Device behavior drifts with firmware updates and usage, and constrained networks cannot afford constant retraining.
- **Taken up in**
  [ledger identity](https://gkar87.github.io/research/planned-blockchain.html) · [leak-free benchmarks](https://gkar87.github.io/research/planned-benchmark.html)

2. Can devices and applications be identified from encrypted-flow metadata alone, without decrypting payloads?

- **Why it is open**
  Most traffic is now encrypted, so sizes, timing and handshakes are what a privacy-respecting network can still use.
- **Taken up in**
  [encrypted traffic](https://gkar87.github.io/research/planned-encrypted.html)

3. Can a device's radio signature back up its traffic fingerprint, so that a clone has to fake both?

- **Why it is open**
  Header fingerprints identify a device's type from its packets. A cloned device can copy packets more easily than it can copy the flaws of another radio.
- **Taken up in**
  [RF fingerprinting](https://gkar87.github.io/research/planned-rf.html)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** A device classifier that names IoT devices from packet headers, and a list of the header fields it depends on.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Read our two papers**

  - Read our ICISSP 2024 and Electronics 2024 papers below.
  - List which header fields each one uses and why those fields differ between devices.

You are done when your list maps each field to a reason it identifies a device.

2. Step 2 · Week 2 **Capture your own traffic**

  - Capture a few minutes of traffic from two devices you own (a phone and a smart plug, for example) with Wireshark.
  - Load the capture with Scapy and pull out the header fields from your list into a table, one row per packet.

You are done when you have a CSV of header fields from your own two devices.

3. Step 3 · Weeks 3 and 4 **Classify and inspect**

  - Train a nearest-profile classifier on the header fields of CICIoT2023 devices.
  - Measure accuracy per device, then remove one field at a time and record the drop.

You are done when one chart shows which fields the classifier leans on most.

### Tools and data

- [Scapy](https://scapy.readthedocs.io/en/latest/) Python library to read, build and send packets.
- [Wireshark documentation](https://www.wireshark.org/docs/) The standard packet analyzer.
- [CICIoT2023 dataset](https://www.unb.ca/cic/datasets/iotdataset-2023.html) IoT attack traffic from a 105-device testbed, 33 attacks.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Papers

1. Comparative analysis of feature selection algorithms for automated IoT device fingerprinting

A. Aksoy, S. Varma, G. Moorthy, E. Pan, **G. Kar**

ICISSP, 2024

[Paper](https://doi.org/10.5220/0012379100003648) [Free PDF](https://www.scitepress.org/Papers/2024/123791/123791.pdf) [Cite](https://gkar87.github.io/publications.html#aksoy2024comparative)

2. Automated network incident identification through genetic algorithm-driven feature selection

A. Aksoy, L. Valle, **G. Kar**

Electronics, 2024 (open access)

[Paper](https://doi.org/10.3390/electronics13020293) [Cite](https://gkar87.github.io/publications.html#aksoy2024automated)

3. Hybrid blockchain platforms for the Internet of Things (IoT): A systematic literature review

A. Alkhateeb, C. Catal, **G. Kar**, A. Mishra

Sensors, 2022 (open access)

[Paper](https://doi.org/10.3390/s22041304) [Cite](https://gkar87.github.io/publications.html#alkhateeb2022hybrid)

## More in IoT device identity

[Open project Leak-free benchmarks for IoT traffic classifiers](https://gkar87.github.io/research/planned-benchmark.html) [Open project Naming the app without reading the traffic](https://gkar87.github.io/research/planned-encrypted.html) [Open project Telling radios apart by their imperfections](https://gkar87.github.io/research/planned-rf.html) [Open project Is the Internet of Things ready for post-quantum cryptography?](https://gkar87.github.io/research/planned-pqc.html)

- **Shares a question with other areas** [What signals give away](https://gkar87.github.io/research.html#t-signals)
- **Background to read first** [Study guide: IoT device identity](https://gkar87.github.io/study.html#iot)
