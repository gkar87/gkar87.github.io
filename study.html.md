# Study guide

> Free readings, courses, datasets and tools for students who want to work on vehicle, network and IoT security, side channels and applied AI with Gorkem Kar.

Source: https://gkar87.github.io/study.html (this is a plain-text copy of that page for AI assistants and readers).

For students

What to read, watch and try if you want to work on the problems my group studies. Everything here is free to read or use, and I opened every link in November 2026.

## How to use this guide

Pick the area closest to the project you want, and work down its path: **start here**, then **go deeper**, then the **data and tools** you will use, then my papers and open projects in the same area. You do not need to finish everything; a few items from each step is a good first month. If Python or machine learning is new to you, begin with the foundations.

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

## Research skills

How to read a paper, how to avoid the mistakes that sink security results, and how to write it up.

- [How to Read a Paper](https://www.cs.princeton.edu/courses/archive/fall10/cos597B/papers/howtoread-keshav.pdf) Beginner 20 minutes

S. Keshav, ACM SIGCOMM CCR 2007 · 2 pages

The three-pass method: skim, read for content, then read to rebuild the argument. Use it on every paper in this guide.

- [Dos and Don’ts of Machine Learning in Computer Security](https://www.usenix.org/conference/usenixsecurity22/presentation/arp) Intermediate 2 hours

Arp et al., USENIX Security 2022 · paper

Ten mistakes that quietly inflate results in security ML, from biased data to the wrong baseline. Read it before your first experiment and again before you write.

- [How to Write a Great Research Paper](https://www.microsoft.com/en-us/research/?p=186470) Beginner 1 hour

Simon Peyton Jones, Microsoft Research · talk

Write the paper early, lead with your idea, and state your contributions up front. Short, practical and widely used.

- [My LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) Beginner 1–2 hours

This site

How my group sets up a paper in Overleaf: templates, figures, references and the checks I run before a draft reaches me.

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

[See every open project in this area →](https://gkar87.github.io/join.html?topic=privacy#projects)

Links checked November 2026. If one breaks, or you find something better, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu).

## Next steps

[**Join my group** How the first semester works and what to send me.](https://gkar87.github.io/join.html) [**Browse open projects** Every project has a first-month plan and starter code.](https://gkar87.github.io/join.html#projects) [**My courses** Notes and labs that use the same tools as the projects.](https://gkar87.github.io/teaching.html)
