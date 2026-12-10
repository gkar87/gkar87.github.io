# Study guide

> Free readings, videos, datasets and tools for students who want to work on vehicle, network and IoT security, side channels and applied AI with Gorkem Kar.

Source: https://gkar87.github.io/study.html (this is a plain-text copy of that page for AI assistants and readers).

For students

What to read, watch and try if you want to work on the problems my group studies. Everything here is free to read or use, and I opened every link in November 2026.

## How to use this guide

Pick the area closest to the project you want, and work down its path: **start here**, then **go deeper**, then the **data and tools** you will use, then my papers and open projects in the same area. You do not need to finish everything; a few items from each step is a good first month. If Python or machine learning is new to you, begin with the foundations and the videos. When you start a project of your own, turn to the research and publishing section.

Beginner no background needed Intermediate assumes a first course in the topic Advanced for when you are working on a project. Times are rough.

## Foundations for every area

### Programming and tools

- [Python for Everybody](https://www.py4e.com/book) Beginner 20–30 hours

Charles Severance, University of Michigan · free book

If Python is new to you, start here. It moves from variables to files, web data and databases at a gentle pace.

- [The Missing Semester of Your CS Education](https://missing.csail.mit.edu/) Beginner about 12 hours

MIT CSAIL · lecture series

The shell, Git, editors, debugging and scripting: the everyday tools that research code depends on and courses rarely teach.

- [Wireshark User’s Guide](https://www.wireshark.org/docs/wsug_html_chunked/) Beginner 3–4 hours

Wireshark project · documentation

Capture traffic from your own laptop and read it packet by packet. Every network and IoT project starts with this skill.

### Machine learning

- [Mathematics for Machine Learning](https://mml-book.github.io/) Intermediate dip in as needed

Deisenroth, Faisal and Ong, Cambridge University Press · free PDF

Linear algebra, probability and optimization, written for people who will train models. Read the chapter you need when a paper loses you.

- [Introduction to Deep Learning (6.S191)](https://introtodeeplearning.com/) Beginner about 15 hours

MIT · lectures, slides and labs

A fast, well-produced tour of neural networks, vision, sequence models and generative models, with labs you can run in a browser.

- [My course notes: Machine Learning (CS 5710)](https://cs5710.netlify.app/) Intermediate a semester

My course at UCM · interactive notes

The notes I teach from, with code that runs as you read. Good for filling gaps in the methods the projects use.

- [My course notes: Neural Networks and Deep Learning (CS 5720)](https://cs5720fall2025.netlify.app/) Intermediate a semester

My course at UCM · interactive notes

The follow-on course: training, convolutional and recurrent networks, and transformers.

- [Common pitfalls and recommended practices](https://scikit-learn.org/stable/common_pitfalls.html) Beginner 1 hour

scikit-learn documentation

How information from the test set leaks into training, and how pipelines prevent it. Leakage is the most common reason a security result does not hold up.

### Security

- [Security Engineering, third edition](https://www.cl.cam.ac.uk/~rja14/book.html) Intermediate read by chapter

Ross Anderson, University of Cambridge · every chapter free

The best single book on how real systems fail. Start with the chapters on threat models and on the area you pick, such as phones, cars or network attacks.

## Videos and channels

Free lecture series and channels for the skills under every project. Watch to get the idea, then read and try it yourself.

### Machine learning and AI

Most useful for every area.

- [StatQuest with Josh Starmer](https://www.youtube.com/channel/UCtYLUTtgS3k1Fg4y5tAhLbw) Beginner short videos

Josh Starmer · YouTube channel

Statistics and machine learning one idea at a time, from p-values to random forests and neural networks. Watch the video on a method before you use it.

- [Neural networks](https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi) Beginner 10 videos

3Blue1Brown · YouTube playlist

Animated explanations of how a network learns, backpropagation and transformers. The best picture of what is going on inside.

- [Neural Networks: Zero to Hero](https://karpathy.ai/zero-to-hero.html) Intermediate about 8 long lectures

Andrej Karpathy · video course

Build a neural network, then a small GPT, from scratch in Python. You will never treat a model as a black box again.

- [Stanford CS229: Machine Learning (Autumn 2018)](https://youtube.com/playlist?cbrd=1&list=PLoROMvodv4rMiGQp3WXShtMGgzqpfVfbU) Intermediate 21 lectures

Andrew Ng, Stanford Online · YouTube playlist

The full graduate course with the mathematics behind each method. Watch the lecture on a method when a paper uses it.

- [Stanford CS224N: NLP with Deep Learning (Spring 2024)](https://www.youtube.com/playlist?list=PLoROMvodv4rOaMFbaqxPDoLWjDaRAdP9D) Intermediate 23 lectures

Christopher Manning, Stanford Online · YouTube playlist

Word vectors to transformers and large language models. The background for the spam, phishing, chatbot and alert-triage projects.

### Security

Most useful for every area.

- [MIT 6.858 Computer Systems Security (Fall 2014)](https://www.youtube.com/playlist?list=PLUl4u3cNGP62K2DjQLRxDNRi0z2IRWnNh) Intermediate 22 lectures

MIT OpenCourseWare · YouTube playlist

Threat models, memory attacks, web and network security, and a lecture on side channels. Older, but the ideas have not changed.

- [Computerphile](https://www.youtube.com/@Computerphile/videos) Beginner short videos

YouTube channel

Ten-minute explanations of security and computing ideas by the people who work on them. A good way to meet a topic before reading about it.

- [Binary Exploitation / Memory Corruption](https://www.youtube.com/playlist?list=PLhixgUqwRTjxglIswKp9mpkfPNfHkzyeN) Intermediate 59 videos

LiveOverflow · YouTube playlist

How attackers actually break programs, shown step by step from the first reversing exercise to real exploits. It teaches you to think like the attacker in your threat model.

- [CompTIA Security+ (SY0-701) Training Course](https://www.youtube.com/playlist?list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv) Beginner 121 short videos

Professor Messer · YouTube playlist

A complete, free tour of security vocabulary: attacks, controls, cryptography and operations. Use it to fill gaps, one short video at a time.

### Networking and packets

Most useful for intrusion detection and IoT device identity.

- [Practical Networking Fundamentals](https://m.youtube.com/playlist?list=PLwwAN0Pru-1-Kj6thocL8lBDf_f2hN6Eb) Beginner 23 videos

Practical Networking · YouTube playlist

How a packet really moves: switches, routers, ARP and IP, explained clearly. Do this before you train a model on network traffic.

- [CompTIA Network+ (N10-009) Training Course](https://www.youtube.com/playlist?list=PLG49S3nxzAnl_tQe3kvnmeMid0mjF8Le8) Beginner 87 short videos

Professor Messer · YouTube playlist

Every protocol and port you will meet in an intrusion dataset, in short videos you can look up when a feature name puzzles you.

- [Chris Greer](https://www.youtube.com/@ChrisGreer) Beginner short videos

Chris Greer · YouTube channel

Wireshark and TCP, taught by a packet-analysis instructor. Watch along with your own capture open.

### Signals and radio

Most useful for IoT device identity, side channels and GNSS.

- [Iain Explains Signals, Systems, and Digital Comms](https://www.youtube.com/@iain_explains) Beginner short videos

YouTube channel

Sampling, Fourier transforms, modulation and receivers, each explained in a few minutes with a whiteboard. Pairs well with PySDR.

- [Fourier Analysis](https://www.youtube.com/watch?v=jNC0jxb0OxE) Intermediate start with the overview

Steve Brunton, University of Washington · lecture series

Fourier series, the FFT and spectrograms with code. The tools behind audio side channels and radio fingerprints.

- [Software Defined Radio with HackRF](https://greatscottgadgets.com/sdr/) Intermediate 11 lessons

Michael Ossmann, Great Scott Gadgets · free video course

Capture, filter and replay real radio signals with GNU Radio. Some block names have changed since it was recorded; the lesson pages note where.

### Vehicles and robots

Most useful for connected vehicles.

- [CAN Bus Explained: A Simple Intro](https://www.youtube.com/watch?v=oYps7vT708E) Beginner 13 minutes

CSS Electronics · video, about 13 minutes

Frames, IDs and how cars use the CAN bus, with clear diagrams. The company sells data loggers, but the explanation stands on its own.

- [Mobile Robotics online training](https://www.ipb.uni-bonn.de/online-training-robotics/) Intermediate about 40 lectures

Cyrill Stachniss, University of Bonn · lecture videos

Kalman and particle filters, SLAM and scan matching: how a vehicle knows where it is. The background for the GNSS spoofing project.

- [Car Hacking Village](https://www.youtube.com/channel/UCxjGg2eMS1xJJPl-sBL7GJw) Intermediate conference talks

DEF CON Car Hacking Village · YouTube channel

Talks by people who attack real cars and chargers. Good for project ideas and for seeing what attacks are practical.

- [VehicleSec 2023: Automotive and Autonomous Driving Defense](https://www.youtube.com/playlist?list=PLfUWWM-POgQuRhr1Aq_u_cZbeqXZyu6n6) Advanced 6 talks

NDSS Symposium · YouTube playlist

Short research talks from the main academic vehicle-security workshop. Watch how authors present a defense in fifteen minutes.

### More full courses

Most useful for every area.

- [MIT OpenCourseWare](https://www.youtube.com/@mitocw) Beginner whole courses

MIT · YouTube channel

Complete MIT courses, including linear algebra, probability and algorithms. Search it whenever the math in a paper loses you.

## Getting better at research and publishing

How to read and find papers, design an experiment that holds up, write and draw it clearly, pick a venue and present it.

### Reading papers

- [How to Read a Paper](https://www.cs.princeton.edu/courses/archive/fall10/cos597B/papers/howtoread-keshav.pdf) Beginner 20 minutes

S. Keshav, ACM SIGCOMM CCR 2007 · 2 pages

The three-pass method: skim, read for content, then read to rebuild the argument. Use it on every paper in this guide.

- [How to Read a Technical Paper](https://www.cs.jhu.edu/~jason/advice/how-to-read-a-paper.html) Beginner 15 minutes

Jason Eisner, Johns Hopkins University · short guide

Read in several passes, write a short summary of each paper, and follow its references. Keep those summaries; they become your related work.

- [Career Advice / Reading Research Papers (CS230, Lecture 8)](https://www.youtube.com/watch?v=733m6qBH-jI) Beginner 65 minutes

Andrew Ng, Stanford Online · lecture video

How to get through a pile of papers on a new topic and which parts to read first. The first half is about reading.

### Finding papers and keeping track of them

- [Google Scholar search help](https://scholar.google.com/intl/en/scholar/help.html) Beginner 20 minutes

Google · help page

Search operators, finding a free full-text version, and email alerts. Set an alert for your topic and for the key paper in it.

- [Semantic Scholar](https://www.semanticscholar.org/) Beginner

Allen Institute for AI · free search engine

Search with short summaries of each paper and lists of the papers that cite it. Good for finding what came after a classic paper.

- [arXiv: Cryptography and Security, recent](https://arxiv.org/list/cs.CR/recent) Intermediate

arXiv · preprint list

New security papers every weekday, before review. Skim the titles once a week; remember that preprints are not yet peer reviewed.

- [Zotero](https://www.zotero.org/download/) Beginner 30 minutes to set up

Digital Scholar, a nonprofit · free reference manager

Save a paper from your browser in one click, keep your notes with it and export BibTeX for Overleaf. Start using it with your first paper.

### Research methods and experiment design

- [How to Do Great Research](https://noise-lab.net/research-course/) Intermediate a few weeks

Nick Feamster and Alex Gray · free course, slides and exercises

Picking problems, getting ideas, managing time, reviewing, writing and talks, as a course for new researchers.

- [How to Do Research](https://visionbook.mit.edu/how_to_do_research.html) Beginner 30 minutes

Torralba, Isola and Freeman, Foundations of Computer Vision (MIT) · free chapter

Advice from three advisors to a new graduate student: start with a toy version, check every step and go slowly to go fast.

- [Dos and Don’ts of Machine Learning in Computer Security](https://www.usenix.org/conference/usenixsecurity22/presentation/arp) Intermediate 2 hours

Arp et al., USENIX Security 2022 · paper

Ten mistakes that quietly inflate results in security ML, from biased data to the wrong baseline. Read it before your first experiment and again before you write.

- [Leakage and the Reproducibility Crisis in ML-based Science](https://reproducible.cs.princeton.edu/) Intermediate 1–2 hours

Kapoor and Narayanan, Princeton University · project page and paper

Eight kinds of data leakage found across hundreds of published results. Check your own pipeline against the list.

- [REFORMS checklist](https://reforms.cs.princeton.edu/) Intermediate 1 hour

Kapoor, Narayanan et al., Science Advances 2024 · checklist

A 32-item checklist of what a machine learning paper must report. Fill it in before you send me a draft.

### Reproducible code and data

- [Good Enough Practices in Scientific Computing](https://pmc.ncbi.nlm.nih.gov/articles/PMC5480810/) Beginner 1 hour

Wilson et al., PLOS Computational Biology 2017 · paper

Simple habits for data, code, project folders and tracking changes. Set up your project this way on day one.

- [The Turing Way: Guide for Reproducible Research](https://book.the-turing-way.org/reproducible-research/reproducible-research/) Intermediate read by chapter

The Turing Way community · free online book

Version control, environments, testing and sharing code and data, so that someone else can rerun your results. Read the chapters on Git and environments first.

### Writing

- [How to Write a Great Research Paper](https://www.microsoft.com/en-us/research/?p=186470) Beginner 1 hour

Simon Peyton Jones, Microsoft Research · talk

Write the paper early, lead with your idea, and state your contributions up front. Short, practical and widely used.

- [Ten Simple Rules for Structuring Papers](https://journals.plos.org/ploscompbiol/article?id=10.1371%2Fjournal.pcbi.1005619) Beginner 30 minutes

Mensh and Kording, PLOS Computational Biology 2017 · paper

One central contribution, and context, content, conclusion in every paragraph and section. Use it to plan your outline.

- [My LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) Beginner 1–2 hours

This site

How my group sets up a paper in Overleaf: templates, figures, references and the checks I run before a draft reaches me.

- [Learn LaTeX in 30 minutes](https://www.overleaf.com/learn/latex/Learn_LaTeX_in_30_minutes) Beginner 30 minutes

Overleaf · tutorial

Sections, math, figures, tables and references, if LaTeX is new to you. Read it before my guide.

### Figures

- [Ten Simple Rules for Better Figures](https://journals.plos.org/ploscompbiol/article?id=10.1371%2Fjournal.pcbi.1003833) Beginner 30 minutes

Rougier, Droettboom and Bourne, PLOS Computational Biology 2014 · paper

Know the message, do not trust the defaults, and use color with care. Check every figure against these rules.

- [Fundamentals of Data Visualization](https://clauswilke.com/dataviz/) Intermediate read by chapter

Claus O. Wilke · free online book

Which chart fits which data, and how to make it honest and readable. The chapters on color and on visualizing uncertainty help most.

- [Matplotlib tutorials](https://matplotlib.org/stable/tutorials/) Beginner 2–3 hours

Matplotlib documentation

The plotting library most of our code uses. Learn the object-oriented style so that you can control every part of a figure.

### Peer review and choosing a venue

- [Ten Simple Rules for Reviewers](https://pmc.ncbi.nlm.nih.gov/articles/PMC1584310/) Beginner 20 minutes

Bourne and Korngreen, PLOS Computational Biology 2006 · paper

What a fair, useful review looks like. Knowing how reviewers read makes you a better writer.

- [NeurIPS 2025 Reviewer Guidelines](https://neurips.cc/Conferences/2025/ReviewerGuidelines) Intermediate 30 minutes

NeurIPS · guidelines

The questions a large machine learning conference asks its reviewers. Answer them about your own paper before you submit.

- [Security and Privacy Conference Deadlines](https://sec-deadlines.github.io) Beginner

Community-maintained list · open source

Upcoming deadlines for security conferences and workshops, with a filter by rank. Use it to plan a submission months ahead.

- [ICORE Conference Portal](https://portal.core.edu.au/conf-ranks/) Beginner

CORE · conference rankings

Look up how a computing conference is ranked (A*, A, B or C) before you decide where to send a paper.

- [Security Conference Ranking and Statistic](https://people.engr.tamu.edu/guofei/sec_conf_stat.htm) Intermediate

Guofei Gu, Texas A&M University · personal page

A widely shared, unofficial ranking of security venues with acceptance rates. The author says it is his own opinion, and the statistics stop in 2022.

### Presenting your work

- [How to Speak](https://ocw.mit.edu/courses/res-tll-005-how-to-speak-january-iap-2018/pages/how-to-speak/) Beginner about 1 hour

Patrick Winston, MIT OpenCourseWare · lecture video

How to start a talk, use slides and boards, and end it. The most useful hour you can spend before your first presentation.

- [How to Give a Great Research Talk](https://www.microsoft.com/en-us/research/video/phd-how-to-give-a-great-research-talk/) Beginner 1 hour

Simon Peyton Jones, Microsoft Research · talk

The companion to his writing talk: one idea per talk, examples before theory, and no outline slide.

### Before you write to me

1. Pick one of the [open projects](https://gkar87.github.io/join.html#projects) and work through the start of its learning path below.
2. Read two papers from the project’s “Papers to read first” list, using the three-pass method above.
3. Write the research question from the project page that you would begin with, in a few lines of your own words.
4. Email me your CV, the project you picked and that question, as [What to send me](https://gkar87.github.io/join.html#apply) explains.

How the first semester works is on [Join my group](https://gkar87.github.io/join.html#how-it-works); other ways to work together are on [Work with me](https://gkar87.github.io/work-with-me.html#students).

## Learning paths by research area

01

### Connected vehicles

Can a car trust its GPS, its camera, its internal network and the messages of other cars?

#### 1 Start here

  - [Self-Driving Cars](https://uni-tuebingen.de/fakultaeten/mathematisch-naturwissenschaftliche-fakultaet/fachbereiche/informatik/lehrstuehle/autonomous-vision/lectures/self-driving-cars/) Intermediate about 25 hours

Andreas Geiger, University of Tübingen · lecture videos and slides

How a car perceives, localizes, plans and controls, taught by a leading autonomous-driving researcher. Watch the perception and localization lectures first.

  - [Comprehensive Experimental Analyses of Automotive Attack Surfaces](https://static.usenix.org/event/sec11/tech/full_papers/Checkoway.pdf) Beginner 2 hours

Checkoway et al., USENIX Security 2011 · paper

The classic study of how a car can be reached from outside: the diagnostic port, CD player, Bluetooth and cellular link. Very readable.

  - [The Car Hacker’s Handbook (2014 edition)](https://opengarages.org/handbook/) Beginner read by chapter

Craig Smith, Open Garages · free under Creative Commons

A hands-on introduction to the CAN bus and the tools for listening to it. Read the chapters on bus protocols and on reverse engineering the bus.

#### 2 Go deeper

  - [GNSS Spoofing and Detection](https://rnl.ae.utexas.edu/images/stories/files/papers/gnss_spoofing_detection.pdf) Intermediate 3 hours

Psiaki and Humphreys, Proceedings of the IEEE 2016 · survey

How satellite-navigation signals are faked and the main ways a receiver can notice. The background for the GNSS spoofing project.

  - [A comprehensive guide to CAN IDS data and the ROAD dataset](https://arxiv.org/abs/2012.14600) Intermediate 2 hours

Verma et al., Oak Ridge National Laboratory, PLOS ONE 2024 · paper

A careful review of public in-vehicle attack datasets, why many make detection look too easy, and a more realistic one recorded on a real car.

  - [Robust Physical-World Attacks on Deep Learning Models](https://arxiv.org/abs/1707.08945) Intermediate 2 hours

Eykholt et al., CVPR 2018 · paper

Stickers on a stop sign make a classifier read it as a speed limit. The starting point for attacks on a car’s camera.

  - [Fooling automated surveillance cameras: adversarial patches to attack person detection](https://arxiv.org/abs/1904.08653) Advanced 2 hours

Thys, Van Ranst and Goedemé, CVPR Workshops 2019 · paper

A printed patch that hides a person from an object detector. The baseline for the pedestrian-patch project.

  - [Deep Learning for Computer Vision (CS231n)](https://cs231n.stanford.edu/) Intermediate a semester

Stanford University · course notes and assignments

Convolutional networks and detection from the ground up. The public notes and assignments are enough for the camera projects.

#### 3 Data and tools

  - [ROAD CAN intrusion dataset](https://zenodo.org/records/10462796) Intermediate

Oak Ridge National Laboratory · dataset, CC BY 4.0

Real in-vehicle traffic with attacks recorded on a dynamometer.

  - [VeReMi Extension](https://veremi-dataset.github.io/veremi-extension) Intermediate

Kamel et al., IEEE ICC 2020 · simulated V2X dataset

Vehicle-to-vehicle messages with labelled misbehaviour, such as ghost vehicles and false positions.

  - [CARLA](https://carla.org/) Intermediate

Open-source driving simulator

Simulate cameras, GPS and traffic to test an idea before real data.

  - [SUMO](https://sumo.dlr.de/docs/) Intermediate

German Aerospace Center (DLR) · traffic simulator

City-scale traffic, often paired with network simulators for V2X studies.

  - [Supervision: tracking objects in video](https://supervision.roboflow.com/latest/how_to/track_objects/) Beginner

Roboflow · library documentation

Detect, track and count vehicles in video, as the dash-cam starter code does.

#### 4 Where this leads

**My papers**

  - [Finding cars that jam GPS from the roadside (ACM CCS 2014)](https://gkar87.github.io/publications.html#kar2014detection)
  - [Telling drivers apart before the trip starts (ACM/IEEE SEC 2017)](https://gkar87.github.io/publications.html#kar2017predriveid)
  - [Traffic estimates from dash-cam video at the edge (ACM/IEEE SEC 2017)](https://gkar87.github.io/publications.html#kar2017traffic)

**Published project pages**

  - [Connected vehicles](https://gkar87.github.io/research/vehicles.html)
  - [Extending what a car can see](https://gkar87.github.io/research/perception.html)
  - [Scoring and coaching drivers](https://gkar87.github.io/research/driver-behavior.html)

**Open projects you could join**

  - [GNSS spoofing](https://gkar87.github.io/research/planned-gnss.html)
  - [Intruders on the car network](https://gkar87.github.io/research/planned-can.html)
  - [Ghost vehicles in V2X](https://gkar87.github.io/research/planned-v2x.html)
  - [Traffic from a dash cam](https://gkar87.github.io/research/planned-dashcam.html)
  - [Patches that hide people](https://gkar87.github.io/research/planned-patch.html)

[See every open project in this area →](https://gkar87.github.io/join.html?topic=vehicles#projects)

02

### Intrusion detection

Can a small, possibly quantum-enhanced model catch attacks in network traffic, and can we trust the result?

#### 1 Start here

  - [Outside the Closed World: On Using Machine Learning for Network Intrusion Detection](https://www1.icsi.berkeley.edu/pubs/networking/outsidethe10.pdf) Beginner 2 hours

Sommer and Paxson, IEEE Symposium on Security and Privacy 2010 · paper

Why intrusion detection is harder for machine learning than spam or image recognition. Still the best first paper in the area.

  - [Zeek Quick Start Guide](https://docs.zeek.org/en/current/quickstart.html) Beginner 2–3 hours

Zeek project · documentation

Turn raw packet captures into connection logs, the form most intrusion datasets and detectors work from.

#### 2 Go deeper

  - [Troubleshooting an Intrusion Detection Dataset: the CICIDS2017 Case Study](https://lirias.kuleuven.be/retrieve/713070) Intermediate 2 hours

Engelen, Rimmer and Joosen, IEEE Security and Privacy Workshops 2021 · paper

Labelling and flow errors in the most-used intrusion dataset, and how they distort results. Read it before you train on CIC-IDS2017.

  - [Adversarial Machine Learning: A Taxonomy and Terminology (NIST AI 100-2 E2025)](https://csrc.nist.gov/pubs/ai/100/2/e2025/final) Intermediate read by section

NIST, 2025 · report

A clear map of evasion, poisoning and privacy attacks on models, and the defences. The vocabulary for the evasion project.

  - [TinyML and Efficient Deep Learning Computing (6.5940)](https://hanlab.mit.edu/courses/2024-fall-65940) Advanced about 30 hours

Song Han, MIT · lecture videos and slides

Pruning, quantization and distillation: how to shrink a model to fit a gateway or a microcontroller.

  - [Flower documentation and tutorials](https://flower.ai/docs/) Intermediate 3–4 hours

Flower Labs · federated learning framework

Train one model across many sites without pooling their data. The tutorial series is the fastest way into the federated project.

  - [Basics of Quantum Information](https://quantum.cloud.ibm.com/learning/courses/basics-of-quantum-information) Intermediate about 15 hours

John Watrous, IBM Quantum Learning · course

Qubits, measurement and circuits, taught carefully from the start. Enough quantum to read the quantum machine learning papers.

  - [Better than classical? The subtle art of benchmarking quantum machine learning models](https://arxiv.org/abs/2403.07059) Advanced 3 hours

Bowles, Ahmed and Schuld, 2024 · paper

A large, fair comparison in which simple classical models usually win. Read it before claiming a quantum layer helps.

#### 3 Data and tools

  - [CIC-IDS2017](https://www.unb.ca/cic/datasets/ids-2017.html) Beginner

Canadian Institute for Cybersecurity, UNB · dataset

Five days of labelled attack traffic. Use it with the fixes from the troubleshooting paper above.

  - [UNSW-NB15](https://research.unsw.edu.au/projects/unsw-nb15-dataset) Beginner

UNSW Canberra · dataset, free for research

A second benchmark, so a result can be checked on data it was not tuned on.

  - [PennyLane demos](https://pennylane.ai/qml/demonstrations) Intermediate

Xanadu · quantum machine learning tutorials

Runnable notebooks for variational circuits and quantum classifiers.

#### 4 Where this leads

**My papers**

  - [Hybrid quantum-classical detection of DDoS and Android malware (EPJ Quantum Technology 2025)](https://gkar87.github.io/publications.html#sridevi2025unified)
  - [Quanvolutional networks for COVID-19 diagnosis from Raman spectra (IEEE Access 2025)](https://gkar87.github.io/publications.html#dutta2025quanvolutional)
  - [Classifying microplastics on an IonQ quantum computer (AVS Quantum Science 2026)](https://gkar87.github.io/publications.html#kulkarni2026microplastics)

**Published project pages**

  - [Quantum-classical intrusion detection](https://gkar87.github.io/research/quantum-ids.html)
  - [Quantum ML for Raman spectra](https://gkar87.github.io/research/quantum-spectra.html)

**Open projects you could join**

  - [Does a quantum layer help?](https://gkar87.github.io/research/planned-quantum.html)
  - [Explanations you can check](https://gkar87.github.io/research/planned-xai.html)
  - [Federated intrusion detection](https://gkar87.github.io/research/planned-federated.html)
  - [Evading the detector](https://gkar87.github.io/research/planned-adversarial.html)
  - [Detection on the device](https://gkar87.github.io/research/planned-tinyml.html)

[See every open project in this area →](https://gkar87.github.io/join.html?topic=networks#projects)

03

### IoT device identity

Can we tell which device is on a network, and prove it, from its traffic, its radio or its keys?

#### 1 Start here

  - [IoT Sentinel: Automated Device-Type Identification for Security Enforcement in IoT](https://arxiv.org/abs/1611.04880) Beginner 2 hours

Miettinen et al., IEEE ICDCS 2017 · paper

Naming a device type from the first packets it sends when it joins a network. The idea my group’s fingerprinting work builds on.

  - [PySDR: A Guide to SDR and DSP using Python](https://pysdr.org/) Beginner about 20 hours

Marc Lichtman · free online book

Sampling, IQ data, filters and modulation, explained with short Python examples. All the signal background the radio-fingerprint project needs.

#### 2 Go deeper

  - [A Graduate Course in Applied Cryptography](https://toc.cryptobook.us/) Advanced read by chapter

Dan Boneh and Victor Shoup · free book

The reference for keys, signatures and secure channels. Read the chapters on signatures and key exchange for the identity and post-quantum projects.

  - [Post-quantum cryptography standards (FIPS 203, 204 and 205)](https://csrc.nist.gov/news/2024/postquantum-cryptography-fips-approved) Advanced read by section

NIST, 2024 · standards

The first standardized post-quantum key exchange and signatures, ML-KEM, ML-DSA and SLH-DSA, which IoT devices will have to run.

  - [Troubleshooting an Intrusion Detection Dataset: the CICIDS2017 Case Study](https://lirias.kuleuven.be/retrieve/713070) Intermediate 2 hours

Engelen, Rimmer and Joosen, IEEE Security and Privacy Workshops 2021 · paper

Also essential here: the same dataset mistakes make device classifiers look better than they are, which the benchmark project sets out to fix.

#### 3 Data and tools

  - [UNSW IoT traffic traces](https://iotanalytics.unsw.edu.au/iottraces.html) Beginner

UNSW Sydney · dataset

Weeks of traffic from real consumer IoT devices in a lab, labelled by device.

  - [CIC IoT Dataset 2023](https://www.unb.ca/cic/datasets/iotdataset-2023.html) Intermediate

Canadian Institute for Cybersecurity, UNB · dataset

Attacks run against a large IoT testbed, for combining device identity with attack detection.

  - [ORACLE RF fingerprinting datasets](https://genesys-lab.org/oracle) Advanced

Sankhe et al., IEEE INFOCOM 2019 · dataset

Raw radio recordings from sixteen identical radios that a model must tell apart.

  - [Open Quantum Safe (liboqs)](https://openquantumsafe.org/) Advanced

Open-source library

Post-quantum algorithms you can benchmark on small devices.

#### 4 Where this leads

**My papers**

  - [Identifying network incidents with genetic-algorithm feature selection (Electronics 2024)](https://gkar87.github.io/publications.html#aksoy2024automated)
  - [Feature selection for automated IoT device fingerprinting (ICISSP 2024)](https://gkar87.github.io/publications.html#aksoy2024comparative)
  - [Hybrid blockchain platforms for the IoT: a systematic review (Sensors 2022)](https://gkar87.github.io/publications.html#alkhateeb2022hybrid)

**Published project pages**

  - [IoT device identity and incidents](https://gkar87.github.io/research/iot-identity.html)

**Open projects you could join**

  - [Leak-free benchmarks](https://gkar87.github.io/research/planned-benchmark.html)
  - [Apps in encrypted traffic](https://gkar87.github.io/research/planned-encrypted.html)
  - [Radio fingerprints](https://gkar87.github.io/research/planned-rf.html)
  - [Post-quantum IoT](https://gkar87.github.io/research/planned-pqc.html)
  - [What gives a device away](https://gkar87.github.io/research/planned-xai-iot.html)

[See every open project in this area →](https://gkar87.github.io/join.html?topic=networks#projects)

04

### Side channels and applied AI

What do sounds and other side signals give away, and can we explain and attack the AI models we deploy?

#### 1 Start here

  - [Keyboard Acoustic Emanations Revisited](https://people.eecs.berkeley.edu/~tygar/papers/Keyboard_Acoustic_Emanations_Revisited/tiss.preprint.pdf) Beginner 2 hours

Zhuang, Zhou and Tygar, ACM CCS 2005, journal version · paper

Recovering typed text from a recording of keystrokes with no training labels. The classic acoustic side-channel paper.

  - [Interpretable Machine Learning](https://christophm.github.io/interpretable-ml-book/) Beginner read by chapter

Christoph Molnar · free online book, 3rd edition

The standard introduction to explaining models: feature importance, LIME, Shapley values and their limits. Start with the chapters on SHAP and LIME.

#### 2 Go deeper

  - [A Practical Deep Learning-Based Acoustic Side Channel Attack on Keyboards](https://arxiv.org/abs/2308.01074) Intermediate 2 hours

Harrison, Toreini and Mehrnezhad, IEEE EuroS&P Workshops 2023 · paper

A phone and a video call are enough to recover keystrokes with a modern classifier. The starting point for the earbuds and calls project.

  - [An introduction to explainable AI with Shapley values](https://shap.readthedocs.io/en/latest/example_notebooks/overviews/An%20introduction%20to%20explainable%20AI%20with%20Shapley%20values.html) Beginner 2 hours

SHAP documentation · notebook

A worked notebook that builds up SHAP explanations step by step on a simple model.

  - [Sanity Checks for Saliency Maps](https://arxiv.org/abs/1810.03292) Intermediate 2 hours

Adebayo et al., NeurIPS 2018 · paper

Some popular explanation maps barely change when the model is scrambled. Simple tests every explainability project should run.

  - [Speech and Language Processing (3rd edition draft)](https://web.stanford.edu/~jurafsky/slp3/) Intermediate read by chapter

Jurafsky and Martin, Stanford · free draft book

Text classification, embeddings, transformers and large language models, kept up to date. Use it for the spam, phishing and chatbot projects.

  - [LLM Course](https://huggingface.co/learn/llm-course/chapter1/1) Beginner about 20 hours

Hugging Face · free course

Hands-on: load, fine-tune and run transformer models with the libraries the projects use.

  - [Not what you’ve signed up for: indirect prompt injection](https://arxiv.org/abs/2302.12173) Intermediate 2 hours

Greshake et al., 2023 · paper

Instructions hidden in retrieved web pages or documents take over an LLM application. The core threat for the campus chatbot project.

  - [OWASP Top 10 for LLM Applications](https://genai.owasp.org/home/resources/owasp-genai-llm-top-10-2026/) Beginner 1–2 hours

OWASP GenAI Security Project · 2026 edition

The main risks of applications built on language models, from prompt injection to excessive agency, in plain terms.

#### 3 Data and tools

  - [SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/) Beginner

UCI Machine Learning Repository · dataset

About 5,500 labelled text messages, small enough to explain every prediction.

  - [PhiUSIIL Phishing URL dataset](https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset) Beginner

UCI Machine Learning Repository · dataset

Over 235,000 labelled URLs with features, for the phishing explanation project.

  - [MITRE ATT&CK](https://attack.mitre.org/matrices/enterprise/) Intermediate

MITRE · knowledge base

The shared names for attacker tactics and techniques that security alerts are mapped to.

#### 4 Where this leads

**My papers**

  - [Snooping keystrokes with millimetre-level audio ranging on a single phone (ACM MobiCom 2015)](https://gkar87.github.io/publications.html#liu2015snooping)
  - [Food fraud detection using explainable AI (Expert Systems 2025)](https://gkar87.github.io/publications.html#buyuktepe2025food)
  - [Explainable AI for employee attrition (IEEE LA-CCI 2025)](https://gkar87.github.io/publications.html#aydogan2025attrition)

**Published project pages**

  - [Keystrokes from phone microphones](https://gkar87.github.io/research/side-channels.html)
  - [Explainable and applied AI](https://gkar87.github.io/research/applied-ai.html)

**Open projects you could join**

  - [Earbuds and calls leaking keys](https://gkar87.github.io/research/planned-acoustic.html)
  - [Attacking a campus chatbot](https://gkar87.github.io/research/planned-rag.html)
  - [Language models triaging alerts](https://gkar87.github.io/research/planned-llmsoc.html)
  - [Explaining phishing detectors](https://gkar87.github.io/research/planned-xai-phishing.html)
  - [Explaining a spam filter](https://gkar87.github.io/research/planned-xai-spam.html)
  - [Tuning fairness with one knob](https://gkar87.github.io/research/planned-fairness.html)

[See every open project in this area →](https://gkar87.github.io/join.html?topic=privacy#projects)

Links checked November 2026. If one breaks, or you find something better, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu).

## Next steps

[**Join my group** How the first semester works and what to send me.](https://gkar87.github.io/join.html) [**Browse open projects** Every project has a first-month plan and starter code.](https://gkar87.github.io/join.html#projects) [**My courses** Notes and labs that use the same tools as the projects.](https://gkar87.github.io/teaching.html)
