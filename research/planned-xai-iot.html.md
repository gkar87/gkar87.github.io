# Explaining IoT device fingerprints

> An open student project: explain what identifies IoT devices in network traffic, with and without addresses.

Source: https://gkar87.github.io/research/planned-xai-iot.html (this is a plain-text copy of that page for AI assistants and readers).

[Open projects](https://gkar87.github.io/join.html#projects) / What gives an IoT device away? Explaining device fingerprints

Open project · IoT device identity

A network can often tell a camera from a smart plug by its traffic alone. This project explains what device classifiers rely on and checks whether they learned the device's behavior or just its addresses, which decides whether they work in another home.

- Open to new graduate students
- A laptop is enough
- Public data
- Starter code

[Interested in this project? How to start →](https://gkar87.github.io/research/planned-xai-iot.html#interested)

## The question

What does a network use to tell a camera from a smart plug?

## Why it matters

If a device classifier learned addresses instead of behavior, it will fail in the next home it is used in.

## How we will test it

Explain a device classifier on public smart-home traffic, remove identifier fields, and see what the model relies on then.

## Is this project for you?

A good fit if you enjoy networks, smart-home devices and explaining a model. No research experience is needed: the first month below is a step-by-step plan.

- **Before you start**
  Python and scikit-learn.

- **What you need**
  A laptop.

- **Data**
  Public smart-home traffic (UNSW IoT traces).

## Project brief

- **Goal**
  An explained account of what identifies each type of IoT device, with and without identifier fields, and a check of whether those explanations hold over time.

- **Starting argument**
  Packet sizes and timing should identify most devices. A classifier that leans on addresses, ports and server names will fail in the next home, so removing those fields should cost some accuracy while the model shifts to behavior. Explanations that drift after firmware updates signal when the model needs retraining.

- **What would prove it wrong**
  If accuracy collapses once identifiers are removed, the model was learning the testbed, not the devices.

A starting argument is the position the project begins from. The research tests it; it is not a result. The [research questions](https://gkar87.github.io/research/planned-xai-iot.html#research-questions) split it into parts, and the [milestones](https://gkar87.github.io/research/planned-xai-iot.html#milestones) and [first month](https://gkar87.github.io/research/planned-xai-iot.html#start-here) give the steps.

### Key terms

- **Device fingerprinting**
  Telling what kind of device is on a network from its traffic.

- **Flow**
  All packets between two endpoints in one conversation, summarized as one row.

- **Identifier fields**
  Addresses, ports and server names that point to one network rather than to device behavior.

- **Firmware update**
  New software on the device, which can change how it talks.

- **Explanation drift**
  Explanations for the same device changing over time.

- **SHAP value**
  A per-prediction share of credit for each input feature.

### Datasets

- [UNSW IoT traffic traces](https://iotanalytics.unsw.edu.au/iottraces.html) Packet captures from a smart home with a list of each device's address. **In this project:** Real smart-home traffic with the address of each device, so each flow can be labeled.

## Background

**

My IoT identity work fingerprints devices from their traffic. A known risk with such classifiers is that they learn where a device talks (its addresses and servers) rather than how it behaves, and then fail in a different network. Explanations can show which it is. The public UNSW smart-home traces give students real devices to start from without building a lab first.

## Research questions

1. On the UNSW traces, do SHAP and permutation importance agree on the top five features for each device type?

- **Hypothesis**
  Packet sizes and timing identify most devices, and the methods agree on the top features.
- **How we would test it**
  Train a device classifier on flows from the UNSW traces and compare SHAP with permutation importance.

2. How much accuracy does each device type lose when addresses, ports and server names are removed, and which features take their place?

- **Hypothesis**
  Accuracy drops for some devices, and the model shifts to sizes and timing.
- **How we would test it**
  Retrain without identifier fields and compare accuracy and top features per device.

3. When a model trained on one month of traces explains a later month, how much do each device's top features change, and is the change larger after a firmware update?

- **Hypothesis**
  Explanations drift after firmware updates, which signals when a classifier needs retraining.
- **How we would test it**
  Train on one month of traces and explain predictions on a later month.

### Expected contributions

- An explained account of what identifies each device type, with and without identifier fields.
- A check of whether those explanations hold over time.
- A notebook that later students can start from.

## Milestones

One semester in four checkpoints. Each has something to show and a plain test for when it is done.

1. Weeks 1–2 **Flows**

  - Flow features from the UNSW traces, with device labels from the MAC list.

Done when you have a flow table for at least ten devices.

2. Weeks 3–6 **Explain**

  - A device classifier and the top features per device.

Done when a chart per device shows its top features.

3. Weeks 7–10 **Shortcuts**

  - Accuracy without addresses, ports and server names, and the new top features.

Done when you can say what a device is recognized by once identifiers are gone.

4. Weeks 11–15 **Paper draft**

  - A short paper or poster and the notebook.

Done when every figure regenerates with one command.

## Approach, step by step

**

1. **Flows** Turn smart-home captures into labeled flows.
2. **Identify** Train a device classifier.
3. **Explain** Top features per device with SHAP.
4. **Remove identifiers** Drop addresses, ports and server names, and retrain.
5. **Over time** Explain a later month with the earlier model.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

Traffic is the signal; a device's behavior is its fingerprint.

### If it works

Device classifiers that rely on behavior and keep working in a new network.

### Where it could fail

- One lab's smart home is a small, specific sample.
- Flow features depend on the tool used to extract them.

### How we will know

Accuracy and top features with and without identifier fields, and over months.

## Head start

Work done before the first student joins, so you start from running code and a short reading list.

### Starter code

Names the device type from each flow, explains which features identify each device with SHAP, and checks how much accuracy is left once addresses and ports are removed.

**Real data:** UNSW IoT traffic traces, turned into one row per flow.

[Download planned-xai-iot.py](https://gkar87.github.io/research/code/planned-xai-iot.py)

One Python file; the instructions are at the top. Without real data it runs on a built-in synthetic sample. That checks your setup; the numbers it prints are not results.

### First open questions

- Which features identify a device once addresses and server names are removed?
- Do the explanations stay the same for a device recorded in a different month?

### Recent work

1. Evaluating machine learning-based IoT device identification models for security applications

E. Maali, O. Alrawi, J. McCann

NDSS Symposium, 2025

Ten device classifiers re-run under shifts in time, place and traffic, with SHAP showing which features stop working.

[Read](https://www.ndss-symposium.org/wp-content/uploads/2025-118-paper.pdf)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** A device classifier on real smart-home traffic, explained with and without address fields.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Make the flow table**

  - Download a day of the UNSW traces and the device list.
  - Turn the captures into one row per flow with a device label, and drop the MAC address column.

You are done when you have a flow table for at least ten devices.

2. Step 2 · Weeks 2 and 3 **Run the starter**

  - Run `planned-xai-iot.py --data` on the flow table.
  - Check that every identifier-like column is caught by the shortcut check; add names to the list if not.

You are done when you have accuracy and top features with and without identifiers.

3. Step 3 · Week 4 **Look across time**

  - Train on the first week, test on a later week.
  - Compare the top features per device between the two.

You are done when you can name the devices whose explanations changed.

### Tools and data

- [UNSW IoT traffic traces](https://iotanalytics.unsw.edu.au/iottraces.html) Packet captures from a smart home with a list of each device's address.
- [Scapy](https://scapy.readthedocs.io/en/latest/) Python library to read, build and send packets.
- [SHAP](https://shap.readthedocs.io/en/latest/) Explanations based on Shapley values.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Skills you will use and learn

- Python, scikit-learn
- Packet captures and flows
- SHAP
- IoT networking

## Papers to read first

1. Classifying IoT devices in smart environments using network traffic characteristics

A. Sivanathan et al.

IEEE Transactions on Mobile Computing, 2019

The UNSW traces this project uses, and the features they found useful.

[Read](https://www2.ee.unsw.edu.au/~hhabibi/pubs/jrnl/19TMC.pdf)

2. IoT Sentinel: automated device-type identification for security enforcement in IoT

M. Miettinen, S. Marchal, I. Hafeez, N. Asokan, A.-R. Sadeghi, S. Tarkoma

IEEE ICDCS, 2017

Device identification from the first packets a device sends.

[Read](https://doi.org/10.1109/ICDCS.2017.283)

3. A unified approach to interpreting model predictions

S. M. Lundberg, S.-I. Lee

NeurIPS (NIPS), 2017

SHAP: feature contributions grounded in Shapley values.

[Read](https://arxiv.org/abs/1705.07874)

## Interested?

No student has started this project yet. If you are a UCM graduate student, or will be soon, and it fits your interests, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu) with your CV, the project's name and a few lines on which research question you would start with. Reading two of the papers on this page first will make that conversation much better.

- **You start with a plan.** The first-month steps, milestones and starter code on this page are ready before you arrive.
- **Students lead the papers.** Four of the six M.Sc. theses I have supervised became journal articles with the student as lead author.
- **No research experience needed.** Python and curiosity are enough to start, and the department's graduate assistantships are open to you after your first semester.

[Email me](mailto:kar@ucmo.edu?subject=Open%20project%3A%20What%20gives%20an%20IoT%20device%20away%3F%20Explaining%20device%20fingerprints) [How joining my group works](https://gkar87.github.io/join.html) [All open projects](https://gkar87.github.io/join.html#projects)

## More in IoT device identity

[Published work IoT device identity and network incidents](https://gkar87.github.io/research/iot-identity.html) [Open project Leak-free benchmarks for IoT traffic classifiers](https://gkar87.github.io/research/planned-benchmark.html) [Open project Naming the app without reading the traffic](https://gkar87.github.io/research/planned-encrypted.html) [Open project Telling radios apart by their imperfections](https://gkar87.github.io/research/planned-rf.html)

- **Shares a question with other areas** [Explain it, then try to break it](https://gkar87.github.io/research.html#t-explain)
- **Background to read first** [Study guide: IoT device identity](https://gkar87.github.io/study.html#iot)
- **See it work** [6 demos in IoT device identity](https://gkar87.github.io/tryit.html#iot-identity)
