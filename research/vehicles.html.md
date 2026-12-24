# Connected vehicles: sensing, identity, trust

> Cars are rolling sensor platforms. This work asks what their data reveals, who is driving, and how to catch signals that put everyone on the road at risk.

Source: https://gkar87.github.io/research/vehicles.html (this is a plain-text copy of that page for AI assistants and readers).

[Published work](https://gkar87.github.io/research.html#dirs) / Connected vehicles: sensing, identity and trust

Published work

Cars are rolling sensor platforms. This line of work asks what their data can reveal, who is driving, and how to catch the signals that put everyone on the road at risk.

- ACM CCS, 2014
- ACM/IEEE SEC, 2017
- Applied Soft Computing, 2020
- IEEE VTC2019-Spring, 2019

[Try the demo](https://gkar87.github.io/research/vehicles.html#live-jam)

## The question

Can data that cars and phones already produce single out a car jamming GPS, or tell who is behind the wheel?

## Why it matters

One cheap jammer knocks out GPS for everyone nearby, and knowing who is driving matters for safety, insurance and theft.

## How we did it

Roadside monitoring points (a software-defined radio, a directional antenna and a camera) worked with the GPS signal strength phones already report, and a classifier learned the gaps between the steps a driver takes to start the car, read from the car's own data bus.

## What we found

Two roadside monitoring points together picked out the jamming car in every highway test pass, and the rhythm of starting the car identified the driver with over 90% accuracy within 20 seconds.

## Finding the car with the GPS jammer

Cheap personal GPS jammers, plugged into a car's lighter socket, knock out GPS for everyone nearby, including aircraft and emergency systems. Locating the moving source is hard because the signal is strong only for a few seconds. We built a system that combines roadside monitoring points (a software-defined radio, a directional antenna and a camera) with ordinary smartphones, which already report GPS signal strength.

*Figure: Animated highway with cars; one car emits GPS interference rings while two roadside monitoring points with cameras watch the road*

The interfering car (red) passes two monitoring points. Each point photographs the cars near the interference peak.

The key idea: cars drive at different speeds, so the group of cars near the jammer keeps changing. One monitoring point leaves a few suspects; a second point a few miles on leaves only the one car that was near the peak both times.

*Figure: Two overlapping candidate sets; only the jamming vehicle J is in both*

Intersecting the suspects seen at two points leaves the jammer (J).

### Identifying the interfering vehicle in highway tests (20 passes per point)

Point 1 alone 65%

Point 2 alone 35%

Both points together 100%

Data: Kar et al., ACM CCS 2014, field results. The jammer was emulated with a 900 MHz transmitter. Two points combined resolved all 16 passes that were ambiguous at either point.

**200 h** of passive GPS-band monitoring at five sites in New Jersey and South Carolina

**2** suspicious interference incidents recorded on real highways

Data: Kar et al., ACM CCS 2014.

## Who is driving? PredriveID and a GM patent

Before a car even moves, each driver performs the same small ritual in their own rhythm: close the door, start the engine, shift out of park, buckle up, release the brake. Working with General Motors Research, we showed that the time gaps between these events, read from the car's own data bus, identify the driver within seconds, with no camera and nothing the driver has to carry.

*Figure: Timeline of pre-trip events: door closes, ignition, shift out of park, seat belt, brake released; gaps between them form a driver fingerprint*

Pre-trip events and the gaps between them form a fingerprint that a classifier (a linear SVM) learns.

### Driver identification accuracy

Pre-trip data, within 20 s >90%

Pre-trip + 10 min driving 98%

Five mail vans, 480 trips 91%

Two-driver household 85.6%

Data: Kar et al., ACM/IEEE SEC 2017 (PredriveID), Sec. 5.2 and Figs. 13 and 16. Built with an OBD-II dongle and a phone.

This work led to [U.S. Patent No. 10,332,020](https://patents.google.com/patent/US10332020B2/en), *Method and apparatus of differentiating drivers based on driving behaviors* (GM Global Technology Operations and Rutgers, 2019).

## Traffic from dash cams at the vehicle edge

Dash-cam video from ordinary cars can estimate traffic in real time: we detect and count the vehicles in view and estimate their speed and lane on the vehicle itself, so the estimate arrives while it is still useful.

**<10%** speed estimation error across roads and traffic conditions

**>91%** lane estimation accuracy, left-most lane

**>90%** vehicle counting accuracy even at peak hours, left-most lane

Data: Kar et al., ACM/IEEE SEC 2017 (Real-time traffic estimation at vehicular edge nodes), abstract.

Detectors and trackers have changed a great deal since 2017. The open project [Counting and timing traffic from a moving dash cam](https://gkar87.github.io/research/planned-dashcam.html) rebuilds this pipeline with a current detector and tracker, and measures where counts and speeds break down.

## Distracted driving from cameras and car sensors

With my M.Sc. student Furkan Omerustaoglu, we detected nine distracted-driving behaviors with a two-stage model: convolutional networks read the driver-facing camera, and LSTM networks combine those image features with in-vehicle sensor data. Adding the sensor data significantly improved detection over images alone.

### Where this is going

Connected vehicles now trust data from roadside units, other cars and the cloud, and all three can be spoofed. The next step is detecting spoofed, jammed or manipulated sensor and V2X data in real time on the vehicle and roadside hardware itself, where latency and memory are tight.

## Key terms

- **GPS jammer**
  A cheap transmitter that drowns out satellite signals, so receivers nearby lose their position.

- **Software-defined radio**
  A radio whose signal processing runs in software, used here as a roadside monitoring point.

- **Received signal strength**
  How strong a signal arrives at a receiver; phones report it for GPS satellites, and a jammer distorts it.

- **CAN bus**
  The shared network inside a car over which its computers exchange messages, readable through the diagnostic port.

- **Driver identification**
  Telling who is driving from how the car is driven or started.

- **Edge computing**
  Running the analysis on or near the device, here in the car, so results arrive while they are still useful.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

The jammer and driver work start from signals cars and phones already produce, and run where the car is: at the roadside and on the vehicle.

### What it shows

Signals that are already there, from GPS signal strength on phones to the rhythm of a door, an ignition and a seat belt, were enough to single out a jamming car and to recognize a driver. No new sensor had to be built into the car.

### Where it falls short

- The field tests were modest: highway passes with an emulated jammer, and a few hundred trips for driver identification. Bigger and more varied fleets would show how far the results carry.
- A driver who knows about the system can change their routine, so pre-trip identification is a strong hint, not proof of identity.
- Roadside cameras that photograph suspects raise privacy questions of their own.

### What it means

For automakers and fleets, cheap signals that are already present can carry security value before new hardware is added. The open projects test the same idea against an attacker who is trying to fool the car.

## Open research questions

Questions this work leaves open. They are directions, not results; each links to the planned project that takes it up.

1. Can a vehicle catch spoofed, jammed or manipulated sensor and V2X data in real time, on hardware where latency and memory are tight?

- **Why it is open**
  Cars now trust data from roadside units, other vehicles and the cloud, and every one of those channels can be spoofed.
- **Taken up in**
  [GNSS spoofing](https://gkar87.github.io/research/planned-gnss.html) · [ghost vehicles in V2X](https://gkar87.github.io/research/planned-v2x.html) · [in-vehicle network](https://gkar87.github.io/research/planned-can.html)

2. Can behavioral signatures in raw sensor streams, like the pre-trip rhythm that identifies a driver, serve as trust anchors for the data a car relies on?

- **Why it is open**
  PredriveID showed that bus signals carry a stable signature of who is driving. Whether the same kind of signature can vouch for the data itself is open.
- **Taken up in**
  [GNSS spoofing](https://gkar87.github.io/research/planned-gnss.html) · [in-vehicle network](https://gkar87.github.io/research/planned-can.html)

3. How can cars share location data for traffic services without revealing where their drivers live and work?

- **Why it is open**
  My dissertation addressed data availability and privacy for connected cars. Location traces remain one of the most identifying kinds of data a car produces.
- **Taken up in**
  [vehicle location privacy](https://gkar87.github.io/research/planned-vprivacy.html) · [EV charging security](https://gkar87.github.io/research/planned-ev.html)

4. Do dash-cam traffic estimates hold up with today's detectors and trackers, in the dense traffic where they matter most?

- **Why it is open**
  Our 2017 system counted over 90% of vehicles in the left-most lane even at peak hours. Counting every lane, and timing cars from a moving camera, are still hard.
- **Taken up in**
  [dash-cam traffic](https://gkar87.github.io/research/planned-dashcam.html)

## Start here

A first month for a student joining this work, in 4 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** A one-page research plan for one open question on this page, backed by a real drive and a simulated road you have looked at yourself.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Read with a purpose**

  - Read the GPS-jammer (ACM CCS 2014) and PredriveID (ACM/IEEE SEC 2017) papers in the list below.
  - For each, write one paragraph: who the attacker or subject is, what they can and cannot do, and what data the system needs.

You are done when you have two paragraphs that name each paper's assumptions in your own words.

2. Step 2 · Week 2 **Look at real vehicle data**

  - Download the example segment from the comma2k19 repository and load its logs in Python.
  - Plot GNSS speed and wheel speed for the same minute of driving on one chart, with time on the x-axis.
  - Note where the two disagree and suggest why (sampling rate, lag, tire size, GNSS dropouts).

You are done when your chart is in `figures/` with a two-sentence caption explaining the gap.

3. Step 3 · Week 3 **Simulate a road**

  - Install Eclipse SUMO and build a short highway in its network editor, or use one of its tutorial networks.
  - Run it with `--fcd-output` so every vehicle's position and speed is logged at each time step.
  - Plot two vehicles' tracks from the log. This is the raw material a roadside detector would work from.

You are done when you can regenerate the log and the plot with one command.

4. Step 4 · Week 4 **Write a one-page plan**

  - Pick one open question at the bottom of this page.
  - Write one page: the question, the data you will use, the method, the baseline you will compare against, and the number that will tell you it worked.

You are done when the plan fits on one page and someone else could start from it.

### Tools and data

- [comma2k19](https://github.com/commaai/comma2k19) Driving logs with raw GNSS and all CAN data, including wheel speeds and steering.
- [Eclipse SUMO](https://eclipse.dev/sumo/) Open-source traffic simulator.
- [GNSS-SDR](https://gnss-sdr.org/) Open-source software GNSS receiver.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Papers

1. Detection of on-road vehicles emanating GPS interference

**G. Kar**, H. Mustafa, Y. Wang, Y. Chen, W. Xu, M. Gruteser, T. Vu

ACM CCS, 2014

[Paper](https://doi.org/10.1145/2660267.2660336) [Free PDF](https://par.nsf.gov/servlets/purl/10096387) [Cite](https://gkar87.github.io/publications.html#kar2014detection)

2. PredriveID: Pre-trip driver identification from in-vehicle data

**G. Kar**, S. Jain, M. Gruteser, J. Chen, F. Bai, R. Govindan

ACM/IEEE SEC, 2017

[Paper](https://doi.org/10.1145/3132211.3134462) [Free PDF](https://par.nsf.gov/servlets/purl/10096392) [Cite](https://gkar87.github.io/publications.html#kar2017predriveid)

3. Real-time traffic estimation at vehicular edge nodes

**G. Kar**, S. Jain, M. Gruteser, F. Bai, R. Govindan

ACM/IEEE SEC, 2017

[Paper](https://doi.org/10.1145/3132211.3134461) [Free PDF](https://par.nsf.gov/servlets/purl/10096391) [Cite](https://gkar87.github.io/publications.html#kar2017traffic)

4. Distracted driver detection by combining in-vehicle and image data using deep learning

F. Omerustaoglu, C. O. Sakar, **G. Kar**

Applied Soft Computing, 2020

[Paper](https://doi.org/10.1016/j.asoc.2020.106657) [Cite](https://gkar87.github.io/publications.html#omerustaoglu2020distracted)

5. Scotto: Real-time driver behavior scoring using in-vehicle data

**G. Kar**, B. Asiroglu, F. S. Bir

IEEE VTC2019-Spring, 2019

[Paper](https://doi.org/10.1109/VTCSpring.2019.8746461) [Cite](https://gkar87.github.io/publications.html#kar2019scotto)

6. Augmented vehicular reality: Enabling extended vision for future vehicles

H. Qiu, F. Ahmad, R. Govindan, M. Gruteser, F. Bai, **G. Kar**

HotMobile, 2017

[Paper](https://doi.org/10.1145/3032970.3032976) [Free PDF](https://www.winlab.rutgers.edu/~gruteser/papers/hotmobile17-final28.pdf) [Cite](https://gkar87.github.io/publications.html#qiu2017augmented)

## More in connected vehicles

[Open project Counting and timing traffic from a moving dash cam](https://gkar87.github.io/research/planned-dashcam.html) [Open project Catching GNSS spoofing with the car's own sensors](https://gkar87.github.io/research/planned-gnss.html) [Open project Spotting intruders on the car's internal network](https://gkar87.github.io/research/planned-can.html) [Open project Catching ghost vehicles in V2X messages](https://gkar87.github.io/research/planned-v2x.html)

- **Shares a question with other areas** [What signals give away](https://gkar87.github.io/research.html#t-signals) [Catching false data and fake devices](https://gkar87.github.io/research.html#t-false)
- **Background to read first** [Study guide: connected vehicles](https://gkar87.github.io/study.html#vehicles)
