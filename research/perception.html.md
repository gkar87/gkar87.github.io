# Extending what a car can see and sense

> A car's sensors stop at the truck in front of it. This work shares views between vehicles and turns phone and car sensors into a picture of the road.

Source: https://gkar87.github.io/research/perception.html (this is a plain-text copy of that page for AI assistants and readers).

[Published work](https://gkar87.github.io/research.html#dirs) / Extending what a car can see and sense

Published work

A car's own sensors stop at the truck in front of it, and the phone in the cabin knows more about the road than it seems. This work shares views between vehicles and turns phone and car sensors into a picture of the road.

- HotMobile, 2017
- IEEE Transactions on Vehicular Technology, 2018
- Manuscript, submitted

[Try the demo](https://gkar87.github.io/research/perception.html#live-avr)

## The question

Can a car see past the truck in front of it, and can the phone in the cabin read the road?

## Why it matters

Sensors stop at line of sight, so a stopped car or a pedestrian hidden behind a truck stays invisible until it is too late.

## How we did it

Nearby cars shared what their sensors saw over a wireless link and placed it in each other's view, and we compared what sensors already in the car and in the driver's phone could detect, combining many drives over the same road.

## What we found

Nearby cars sharing their sensor views let a car see what was hidden, and phone and car sensors recognized lane changes with over 90% accuracy, more reliably when many drives were combined.

## Seeing past line of sight: augmented vehicular reality

A camera or lidar sees only what is in its line of sight, so a stopped car or a pedestrian hidden behind a truck stays invisible until it is too late. In *Augmented vehicular reality* (HotMobile 2017), with Hang Qiu, Fawad Ahmad, Ramesh Govindan, Marco Gruteser and Fan Bai, nearby vehicles share what their sensors see, so a car can effectively look through the vehicle in front of it.

1. **Sense** each car builds a view of its surroundings
2. **Share** nearby cars exchange views over a wireless link
3. **Align** place the other car's view in your own frame
4. **Extend** objects hidden from you appear in your view

Making this work means sending enough sensor data quickly over a wireless link and placing another car's view correctly in your own. The live figure above shows only the geometry: what is hidden behind the truck and what the truck's sensors can add.

## Sensing the road from phones and cars

In *Towards robust vehicular context sensing* (IEEE Transactions on Vehicular Technology, 2018), we detected lane changes, potholes, road grade and stop signs from sensors that are already in the car and in the driver's phone, and compared what phone sensors and the car's own sensors can each deliver. Combining many drives over the same road (crowd-sensing) makes the hard cases more reliable.

**>90%** accuracy of lane-change determinations

**+35%** recall for lane changes on curves when many drives are combined

Data: Qiu et al., IEEE TVT 2018, abstract.

### Lane changes on curvy roads, car sensors: share of lane changes found

One drive 47.58%

Many drives combined 83.70%

Reported results: Qiu et al., IEEE TVT 2018, Sec. IV-A (lane change). Precision rose from 87.50% to 93.38% at the same time. Numbers read from the authors' copy of the paper.

### Stop sign detection: the car's sensors versus a phone

Car sensors, precision 93.24%

Car sensors, recall 83.78%

Phone sensors, precision 90.32%

Phone sensors, recall 85.71%

Reported results: Qiu et al., IEEE TVT 2018, Sec. IV-A and Fig. 15. A phone alone did about as well as the car's own sensors.

## Where object detection is going

Seeing past the truck and reading the road both depend on finding objects in what the sensors capture. In a review now under submission, led by UCM student Md Shakiful Islam Khan, we trace how object detection moved from convolutional detectors to transformers that treat finding objects as a set-prediction problem, and to few-shot methods that learn a new kind of object from a handful of labeled examples. The review compares the main families and the benchmarks they are judged on, and sets out open challenges, including the move toward foundation and vision-language models.

Three open projects take this into the car: [counting and timing traffic from a moving dash cam](https://gkar87.github.io/research/planned-dashcam.html), [teaching a car's detector a new object from a few examples](https://gkar87.github.io/research/planned-fewshot.html), and [testing whether a printed patch can hide a pedestrian](https://gkar87.github.io/research/planned-patch.html).

## Key terms

- **Line of sight**
  The straight path a camera or lidar can see along; anything behind a truck is out of it.

- **Lidar**
  A sensor that measures distance with laser pulses and builds a 3D point cloud.

- **Augmented vehicular reality**
  Cars sharing what their sensors see so each can place hidden objects into its own view.

- **Sensor fusion**
  Combining several sensors, here phone and car sensors, into one estimate.

- **Crowd-sensing**
  Combining data from many drives or many users over the same road.

- **Few-shot detection**
  Teaching a detector a new kind of object from a handful of labeled examples.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

Both studies are about sensing more: borrowing other cars' views and reading the phone and car sensors already in the cabin.

### What it shows

Sharing sensor views lets a car see what is hidden behind the vehicle in front, and phone and car sensors together recognized lane changes, potholes, road grade and stop signs, more reliably when many drives were combined.

### Where it falls short

- Shared views only help if they arrive quickly and are placed correctly in the receiving car's frame.
- Every shared view is also a new input that an attacker could fake.
- Where the phone sits in the cabin changes what its sensors can see.

### What it means

Cooperative perception needs a trust check before a car acts on another car's view. Catching ghost vehicles in V2X messages is that check.

## Open research questions

Questions this work leaves open. They are directions, not results; each links to the planned project that takes it up.

1. When cars share what their sensors see, how does the receiving car know the shared view is real?

- **Why it is open**
  Sharing views extends vision past the truck ahead, but every shared view is also a new channel an attacker can fake.
- **Taken up in**
  [ghost vehicles in V2X](https://gkar87.github.io/research/planned-v2x.html)

2. Can a car's detector learn a new kind of road object from a few examples, and keep working when someone tampers with what its camera sees?

- **Why it is open**
  Our review of object detection traces the move to transformers and few-shot learning. How these detectors cope with rare road objects and with physical attacks is still largely untested.
- **Taken up in**
  [few-shot detection](https://gkar87.github.io/research/planned-fewshot.html) · [adversarial patches](https://gkar87.github.io/research/planned-patch.html)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** A simulated occlusion scene and a first measurement of how much a shared view helps and what it costs.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Understand the geometry**

  - Read the papers below.
  - Draw one occlusion case by hand: a car, a truck in front of it, and a pedestrian or car hidden behind the truck. Mark what each car's sensors can and cannot see.

You are done when your sketch shows the blind zone and the extra area a second car would reveal.

2. Step 2 · Weeks 2 and 3 **Build the scene in a simulator**

  - Install CARLA on a machine with a recent graphics card, and run one of its example scripts.
  - Place two cars behind a truck and attach a camera or LiDAR sensor to each.
  - Record a few seconds from both cars and save the sensor output with timestamps.

You are done when you can replay the recording and see the hidden object only in the second car's view.

3. Step 3 · Week 4 **Measure benefit and cost**

  - Estimate how much of the blind zone the shared view removes, for example the share of hidden objects that become visible.
  - Estimate the data each car would have to send per second to share that view, raw and in a compressed or object-list form.

You are done when you have one table with blind-zone coverage and bandwidth for each sharing option.

### Tools and data

- [CARLA](https://carla.org/) Open-source simulator for autonomous driving research.
- [Eclipse SUMO](https://eclipse.dev/sumo/) Open-source traffic simulator.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Papers

1. Augmented vehicular reality: Enabling extended vision for future vehicles

H. Qiu, F. Ahmad, R. Govindan, M. Gruteser, F. Bai, **G. Kar**

HotMobile, 2017

[Paper](https://doi.org/10.1145/3032970.3032976) [Free PDF](https://www.winlab.rutgers.edu/~gruteser/papers/hotmobile17-final28.pdf) [Cite](https://gkar87.github.io/publications.html#qiu2017augmented)

2. Towards robust vehicular context sensing

H. Qiu, J. Chen, S. Jain, Y. Jiang, M. McCartney, **G. Kar**, F. Bai, D. Grimm, M. Gruteser, R. Govindan

IEEE Transactions on Vehicular Technology, 2018

[Paper](https://doi.org/10.1109/TVT.2017.2771623) [Free PDF](https://www3.cs.stonybrook.edu/~jain/papers/vehiclesensing_tvt2017.pdf) [Cite](https://gkar87.github.io/publications.html#qiu2018towards)

3. The evolution of object detection: a systematic review of transformer-based and few-shot learning approaches

M. S. I. Khan, **G. Kar**

Manuscript, submitted

[Paper](https://gkar87.github.io/publications.html#khan2025detection)

## More in connected vehicles

[Open project Can a printed patch hide a pedestrian from the detector?](https://gkar87.github.io/research/planned-patch.html) [Open project Teaching a car's detector a new object from a few examples](https://gkar87.github.io/research/planned-fewshot.html) [Open project Counting and timing traffic from a moving dash cam](https://gkar87.github.io/research/planned-dashcam.html) [Open project Catching ghost vehicles in V2X messages](https://gkar87.github.io/research/planned-v2x.html)

- **Shares a question with other areas** [What signals give away](https://gkar87.github.io/research.html#t-signals)
- **Background to read first** [Study guide: connected vehicles](https://gkar87.github.io/study.html#vehicles)
