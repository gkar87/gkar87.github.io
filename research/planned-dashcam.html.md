# Counting and timing traffic from a dash cam

> An open student project: count vehicles and estimate their lane and speed from a moving dash cam with a modern detector and tracker.

Source: https://gkar87.github.io/research/planned-dashcam.html (this is a plain-text copy of that page for AI assistants and readers).

[Open projects](https://gkar87.github.io/join.html#projects) / Counting and timing traffic from a moving dash cam

Open project · Connected vehicles

In our SEC 2017 work, a car's dash cam counted the vehicles around it and estimated their lanes and speeds, so every car could act as a traffic sensor. Detectors and trackers have improved enormously since. This project rebuilds that pipeline with today's open-source tools and measures how far a moving camera can be trusted.

- Open to new graduate students
- Needs a GPU
- Public data
- Starter code

[Try the demo](https://gkar87.github.io/research/planned-dashcam.html#live-dashcam)

[Interested in this project? How to start →](https://gkar87.github.io/research/planned-dashcam.html#interested)

## The question

Can an ordinary dash cam count the cars around it and time how fast they go?

## Why it matters

Traffic maps rely on phones and fixed cameras; every car with a dash cam could add counts and speeds where there are neither.

## How we will test it

Run a modern detector and tracker on dash-cam video, turn boxes into road positions, and measure count, lane and speed error against ground truth.

## Is this project for you?

A good fit if you enjoy video, object detection and tracking. No research experience is needed: the first month below is a step-by-step plan.

- **Before you start**
  Python and PyTorch. An introduction to computer vision helps.

- **What you need**
  A computer with a GPU (or lab GPU time) to run detectors on video, and a Jetson-class board for the real-time milestone.

- **Data**
  Public driving videos (BDD100K).

## Project brief

- **Goal**
  Count, lane and speed error from a moving dash cam, by distance and traffic level, with today's detectors and trackers, and a measured answer to whether it runs in real time on in-car hardware.

- **Starting argument**
  Counting and lane placement stay accurate near the car, but a pixel of box jitter far away becomes meters of position error, so speed error grows quickly with distance. A distance cut-off should matter more than which detector is used, and lost tracks, not missed boxes, should cause most counting error in dense traffic.

- **What would prove it wrong**
  If speed error stays flat with distance, or if better detectors fix most of the error, the bottleneck is not geometry and tracking as argued.

A starting argument is the position the project begins from. The research tests it; it is not a result. The [research questions](https://gkar87.github.io/research/planned-dashcam.html#research-questions) split it into parts, and the [milestones](https://gkar87.github.io/research/planned-dashcam.html#milestones) and [first month](https://gkar87.github.io/research/planned-dashcam.html#start-here) give the steps.

### Key terms

- **Object detector**
  A model that draws a box around each car, person or sign in an image and names it.

- **Tracker**
  Code that links boxes across frames so each car keeps one ID.

- **ID switch**
  When a tracker gives one car a new ID or swaps two cars' IDs.

- **Flat-road camera model**
  Turning a box's bottom edge into a distance by assuming the road is flat and knowing the camera's height and angle.

- **Ground truth**
  The true count, lane or speed that an estimate is scored against.

- **MOT format**
  A plain text format for tracking results: frame, ID and box per line.

### Datasets

- [BDD100K](https://github.com/bdd100k/bdd100k) Dash-cam videos from many cities, with boxes and tracks at five frames a second. **In this project:** Dash-cam video with boxes and tracks to score counts and lanes.
- [BrnoCompSpeed](https://arxiv.org/abs/1702.06441) Video with car speeds measured by laser gates; the link is the paper. **In this project:** Shows how to check a speed estimate honestly against measured speeds.

## Background

**

Static traffic cameras cover only some roads, and navigation apps estimate traffic from the phones in moving cars, which says little about how many vehicles are on the road or in which lane. In our SEC 2017 work we used dash-cam video to fill that gap: detect the vehicles in view, count them and estimate their lane and speed on the car itself, so the estimate arrives while it is still useful.

Detectors such as YOLO and RF-DETR and trackers such as ByteTrack are now far better and freely available. Piotr Skalski's tutorial at Roboflow shows the modern recipe for a fixed camera: detect, track, and map pixels to the road with a perspective transform. A dash cam moves, so the road mapping has to come from the camera's height and angle and our own speed, and small errors far away become large errors in speed. That is the research question.

## Research questions

1. On BDD100K video from a moving car, how do count, lane and speed error grow with the distance between the dash cam and the vehicle it sees?

- **Hypothesis**
  Counts and lanes stay accurate near the car; speed error grows quickly with distance, so a distance cut-off matters more than the detector.
- **How we would test it**
  Run two detectors and a tracker on BDD100K video, estimate speeds from a flat-road camera model plus our own speed, and score them by distance and traffic level.

2. In dense traffic, what share of counting error comes from missed detections, from hidden cars and from lost or restarted tracks?

- **Hypothesis**
  Lost and restarted tracks, not missed boxes, cause most of the counting error in dense traffic.
- **How we would test it**
  Count ID switches and fragmented tracks per minute, and compare one-stage and two-stage matching on the same detections.

3. What is the smallest detector size and input resolution that keeps up with the video frame rate on a Jetson-class board, and how much accuracy does it lose against the full model?

- **Hypothesis**
  A small detector at reduced resolution keeps up with the video on an embedded board while losing little accuracy.
- **How we would test it**
  Measure frames per second, power and accuracy for small detector sizes and input resolutions on a Jetson-class board.

### Expected contributions

- Count, lane and speed error from a moving camera, by distance and traffic level, with today's detectors and trackers.
- A measured answer to whether this runs on in-car hardware in real time.
- An open pipeline later students can run on new video.

## Milestones

One semester in four checkpoints. Each has something to show and a plain test for when it is done.

1. Weeks 1–2 **Baseline**

  - The starter running on detections from three BDD100K videos, with every track drawn on the video.

Done when you can show a video with track IDs, lanes and speeds overlaid.

2. Weeks 3–6 **Ground truth**

  - Count and lane accuracy against BDD100K labels, and speeds checked on a staged drive with a GPS logger in a second car.

Done when a table gives count, lane and speed error by distance band.

3. Weeks 7–10 **Peak hours and the edge**

  - Error broken down into misses, hidden cars and lost tracks in dense traffic, and frames per second on an embedded board.

Done when one chart per question, and you can say what limits accuracy and speed.

4. Weeks 11–15 **Paper draft**

  - A workshop-length paper and the released pipeline.

Done when every figure regenerates with one command and the draft is ready for my review.

## Approach, step by step

**

1. **Detect** RF-DETR or YOLO on dash-cam frames.
2. **Track** ByteTrack-style matching across frames.
3. **Map to the road** A flat-road camera model plus our own speed.
4. **Score** Count, lane and speed error by distance and traffic.
5. **Run in the car** Speed and accuracy on an embedded board.

Use public video or video you recorded yourself. Do not publish plates or faces; blur them before sharing any frame.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

A camera already in many cars is the sensor; a detector, a tracker and the car's own speed turn it into traffic data at the edge.

### If it works

Every car with a dash cam becomes a traffic sensor that reports counts and speeds for every lane it sees, not only its own.

### Where it could fail

- A flat-road camera model breaks on hills and when the car brakes and pitches.
- Ground-truth speeds of other cars are scarce for moving cameras, so part of the test has to be staged.

### How we will know

Count, lane and speed error against ground truth by distance and traffic level, and frames per second on in-car hardware.

## Head start

Work done before the first student joins, so you start from running code and a short reading list.

### Starter code

Reads detector boxes from dash-cam video (or makes a synthetic highway drive), tracks them with a two-stage ByteTrack-style matcher, and turns each track into a lane and a speed with a flat-road camera model and the car's own speed.

**Real data:** BDD100K tracking videos, with boxes from RF-DETR or YOLO saved in MOT format.

[Download planned-dashcam.py](https://gkar87.github.io/research/code/planned-dashcam.py)

One Python file; the instructions are at the top. Without real data it runs on a built-in synthetic sample. That checks your setup; the numbers it prints are not results.

### First open questions

- How fast does speed error grow with distance, and beyond what distance should a track not report a speed at all?
- How many cars does an ID switch add to the count at peak hours, and does the second, low-confidence matching stage fix it?

### Recent work

1. RF-DETR: Neural architecture search for real-time detection transformers

I. Robinson, P. Robicheaux, M. Popov, D. Ramanan, N. Peri

arXiv preprint, 2025

A real-time transformer detector built to be fine-tuned; small sizes are open source.

[Read](https://arxiv.org/abs/2511.09554)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** The starter running on real dash-cam detections, with lanes and speeds for every track.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Run the starter**

  - Read our SEC 2017 paper and Skalski's speed-estimation tutorial below, and run `planned-dashcam.py` on its built-in drive.
  - Write down which distance band has the largest speed error, and why a pixel matters more far away.

You are done when you can explain every column the starter prints.

2. Step 2 · Weeks 2 and 3 **Real detections**

  - Download a few BDD100K tracking videos and run RF-DETR (Small) on them with supervision.
  - Save the boxes in the MOT format the starter reads, and run it with `--detections`.

You are done when the starter writes a track file for one real video.

3. Step 3 · Week 4 **Calibrate**

  - Estimate the camera's focal length, horizon row and height for one video from lane markings.
  - Compare the starter's lanes with BDD100K's labels for twenty tracks.

You are done when you have a lane agreement number and a plan for checking speeds.

### Tools and data

- [BDD100K](https://github.com/bdd100k/bdd100k) Dash-cam videos from many cities, with boxes and tracks at five frames a second.
- [supervision](https://supervision.roboflow.com/) Roboflow's open-source (MIT) tools for detections, tracking, zones and counting.
- [RF-DETR](https://rfdetr.roboflow.com) Real-time transformer detector; code and the Nano, Small, Medium and Large weights are Apache 2.0.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Skills you will use and learn

- Python, PyTorch
- Object detection and tracking
- Camera geometry
- Embedded deployment

## Papers to read first

1. Real-time traffic estimation at vehicular edge nodes

**G. Kar**, S. Jain, M. Gruteser, F. Bai, R. Govindan

ACM/IEEE Symposium on Edge Computing (SEC), 2017

Our dash-cam work: count vehicles and estimate their lane and speed on the car itself.

[Read](https://doi.org/10.1145/3132211.3134461)

2. How to estimate speed with computer vision

P. Skalski

Roboflow blog, Jan 19, 2024

Detector, tracker and perspective transform for a fixed camera; this project moves the camera.

[Read](https://roboflow.com/blog/estimate-speed-computer-vision)

3. ByteTrack: Multi-object tracking by associating every detection box

Y. Zhang et al.

ECCV, 2022

Keeps low-confidence boxes for a second round of matching, the idea the starter copies.

[Read](https://arxiv.org/abs/2110.06864)

4. BDD100K: A diverse driving dataset for heterogeneous multitask learning

F. Yu et al.

IEEE/CVF CVPR, 2020

Dash-cam video with boxes and tracks, the data this project starts from.

[Read](https://arxiv.org/abs/1805.04687)

5. Comprehensive data set for automatic single camera visual speed measurement

J. Sochor et al.

IEEE Transactions on Intelligent Transportation Systems, 2018

Video with speeds measured by laser gates: how to check a speed estimate honestly.

[Read](https://arxiv.org/abs/1702.06441)

## Interested?

No student has started this project yet. If you are a UCM graduate student, or will be soon, and it fits your interests, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu) with your CV, the project's name and a few lines on which research question you would start with. Reading two of the papers on this page first will make that conversation much better.

- **You start with a plan.** The first-month steps, milestones and starter code on this page are ready before you arrive.
- **Students lead the papers.** Four of the six M.Sc. theses I have supervised became journal articles with the student as lead author.
- **No research experience needed.** Python and curiosity are enough to start, and the department's graduate assistantships are open to you after your first semester.

[Email me](mailto:kar@ucmo.edu?subject=Open%20project%3A%20Counting%20and%20timing%20traffic%20from%20a%20moving%20dash%20cam) [How joining my group works](https://gkar87.github.io/join.html) [All open projects](https://gkar87.github.io/join.html#projects)

## More in connected vehicles

[Published work Connected vehicles: sensing, identity and trust](https://gkar87.github.io/research/vehicles.html) [Published work Extending what a car can see and sense](https://gkar87.github.io/research/perception.html) [Published work Scoring and coaching drivers from in-vehicle data](https://gkar87.github.io/research/driver-behavior.html) [Open project Catching GNSS spoofing with the car's own sensors](https://gkar87.github.io/research/planned-gnss.html)

- **Shares a question with other areas** [Small enough for the device](https://gkar87.github.io/research.html#t-small)
- **Background to read first** [Study guide: connected vehicles](https://gkar87.github.io/study.html#vehicles)
