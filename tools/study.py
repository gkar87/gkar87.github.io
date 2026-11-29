"""Writes study.html, the study guide for students who want to work in my research areas.

Edit the lists below, then run this file and tools/site_upkeep.py. Every outside link was opened and
checked by hand when it was added (see CHECKED); tools/check_links.py checks them again each month.
Descriptions are written for this page; nothing is copied from the linked pages.
"""
import html
import os

SITE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
CHECKED = 'November 2026'

LEVEL = {'b': 'Beginner', 'i': 'Intermediate', 'a': 'Advanced'}

# Each item: (title, url, source, level, time, why)
FOUNDATIONS = [
    ('Programming and tools', [
        ('Python for Everybody', 'https://www.py4e.com/book', 'Charles Severance, University of Michigan · free book', 'b', '20–30 hours',
         'If Python is new to you, start here. It moves from variables to files, web data and databases at a gentle pace.'),
        ('The Missing Semester of Your CS Education', 'https://missing.csail.mit.edu/', 'MIT CSAIL · lecture series', 'b', 'about 12 hours',
         'The shell, Git, editors, debugging and scripting: the everyday tools that research code depends on and courses rarely teach.'),
        ('Wireshark User’s Guide', 'https://www.wireshark.org/docs/wsug_html_chunked/', 'Wireshark project · documentation', 'b', '3–4 hours',
         'Capture traffic from your own laptop and read it packet by packet. Every network and IoT project starts with this skill.'),
    ]),
    ('Machine learning', [
        ('Mathematics for Machine Learning', 'https://mml-book.github.io/', 'Deisenroth, Faisal and Ong, Cambridge University Press · free PDF', 'i', 'dip in as needed',
         'Linear algebra, probability and optimization, written for people who will train models. Read the chapter you need when a paper loses you.'),
        ('Introduction to Deep Learning (6.S191)', 'https://introtodeeplearning.com/', 'MIT · lectures, slides and labs', 'b', 'about 15 hours',
         'A fast, well-produced tour of neural networks, vision, sequence models and generative models, with labs you can run in a browser.'),
        ('My course notes: Machine Learning (CS 5710)', 'https://cs5710.netlify.app/', 'My course at UCM · interactive notes', 'i', 'a semester',
         'The notes I teach from, with code that runs as you read. Good for filling gaps in the methods the projects use.'),
        ('My course notes: Neural Networks and Deep Learning (CS 5720)', 'https://cs5720fall2025.netlify.app/', 'My course at UCM · interactive notes', 'i', 'a semester',
         'The follow-on course: training, convolutional and recurrent networks, and transformers.'),
        ('Common pitfalls and recommended practices', 'https://scikit-learn.org/stable/common_pitfalls.html', 'scikit-learn documentation', 'b', '1 hour',
         'How information from the test set leaks into training, and how pipelines prevent it. Leakage is the most common reason a security result does not hold up.'),
    ]),
    ('Security', [
        ('Security Engineering, third edition', 'https://www.cl.cam.ac.uk/~rja14/book.html', 'Ross Anderson, University of Cambridge · every chapter free', 'i', 'read by chapter',
         'The best single book on how real systems fail. Start with the chapters on threat models and on the area you pick, such as phones, cars or network attacks.'),
    ]),
]

SKILLS = [
    ('How to Read a Paper', 'https://www.cs.princeton.edu/courses/archive/fall10/cos597B/papers/howtoread-keshav.pdf', 'S. Keshav, ACM SIGCOMM CCR 2007 · 2 pages', 'b', '20 minutes',
     'The three-pass method: skim, read for content, then read to rebuild the argument. Use it on every paper in this guide.'),
    ('Dos and Don’ts of Machine Learning in Computer Security', 'https://www.usenix.org/conference/usenixsecurity22/presentation/arp', 'Arp et al., USENIX Security 2022 · paper', 'i', '2 hours',
     'Ten mistakes that quietly inflate results in security ML, from biased data to the wrong baseline. Read it before your first experiment and again before you write.'),
    ('How to Write a Great Research Paper', 'https://www.microsoft.com/en-us/research/?p=186470', 'Simon Peyton Jones, Microsoft Research · talk', 'b', '1 hour',
     'Write the paper early, lead with your idea, and state your contributions up front. Short, practical and widely used.'),
    ('My LaTeX and Overleaf guide', 'research/latex-overleaf.html', 'This site', 'b', '1–2 hours',
     'How my group sets up a paper in Overleaf: templates, figures, references and the checks I run before a draft reaches me.'),
]

# One learning path per research direction: (id, num, css, title, what, steps, mine)
# steps: list of (step name, [items]); mine: (papers [(text, href)], published pages [(text, href)], open [(text, href)], topic filter)
DIRECTIONS = [
    ('vehicles', '01', 'd1', 'Connected vehicles',
     'Can a car trust its GPS, its camera, its internal network and the messages of other cars?',
     [('Start here', [
         ('Self-Driving Cars', 'https://uni-tuebingen.de/fakultaeten/mathematisch-naturwissenschaftliche-fakultaet/fachbereiche/informatik/lehrstuehle/autonomous-vision/lectures/self-driving-cars/',
          'Andreas Geiger, University of Tübingen · lecture videos and slides', 'i', 'about 25 hours',
          'How a car perceives, localizes, plans and controls, taught by a leading autonomous-driving researcher. Watch the perception and localization lectures first.'),
         ('Comprehensive Experimental Analyses of Automotive Attack Surfaces', 'https://static.usenix.org/event/sec11/tech/full_papers/Checkoway.pdf',
          'Checkoway et al., USENIX Security 2011 · paper', 'b', '2 hours',
          'The classic study of how a car can be reached from outside: the diagnostic port, CD player, Bluetooth and cellular link. Very readable.'),
         ('The Car Hacker’s Handbook (2014 edition)', 'https://opengarages.org/handbook/', 'Craig Smith, Open Garages · free under Creative Commons', 'b', 'read by chapter',
          'A hands-on introduction to the CAN bus and the tools for listening to it. Read the chapters on bus protocols and on reverse engineering the bus.'),
     ]),
      ('Go deeper', [
          ('GNSS Spoofing and Detection', 'https://rnl.ae.utexas.edu/images/stories/files/papers/gnss_spoofing_detection.pdf',
           'Psiaki and Humphreys, Proceedings of the IEEE 2016 · survey', 'i', '3 hours',
           'How satellite-navigation signals are faked and the main ways a receiver can notice. The background for the GNSS spoofing project.'),
          ('A comprehensive guide to CAN IDS data and the ROAD dataset', 'https://arxiv.org/abs/2012.14600',
           'Verma et al., Oak Ridge National Laboratory, PLOS ONE 2024 · paper', 'i', '2 hours',
           'A careful review of public in-vehicle attack datasets, why many make detection look too easy, and a more realistic one recorded on a real car.'),
          ('Robust Physical-World Attacks on Deep Learning Models', 'https://arxiv.org/abs/1707.08945',
           'Eykholt et al., CVPR 2018 · paper', 'i', '2 hours',
           'Stickers on a stop sign make a classifier read it as a speed limit. The starting point for attacks on a car’s camera.'),
          ('Fooling automated surveillance cameras: adversarial patches to attack person detection', 'https://arxiv.org/abs/1904.08653',
           'Thys, Van Ranst and Goedemé, CVPR Workshops 2019 · paper', 'a', '2 hours',
           'A printed patch that hides a person from an object detector. The baseline for the pedestrian-patch project.'),
          ('Deep Learning for Computer Vision (CS231n)', 'https://cs231n.stanford.edu/', 'Stanford University · course notes and assignments', 'i', 'a semester',
           'Convolutional networks and detection from the ground up. The public notes and assignments are enough for the camera projects.'),
      ]),
      ('Data and tools', [
          ('ROAD CAN intrusion dataset', 'https://zenodo.org/records/10462796', 'Oak Ridge National Laboratory · dataset, CC BY 4.0', 'i', '',
           'Real in-vehicle traffic with attacks recorded on a dynamometer.'),
          ('VeReMi Extension', 'https://veremi-dataset.github.io/veremi-extension', 'Kamel et al., IEEE ICC 2020 · simulated V2X dataset', 'i', '',
           'Vehicle-to-vehicle messages with labelled misbehaviour, such as ghost vehicles and false positions.'),
          ('CARLA', 'https://carla.org/', 'Open-source driving simulator', 'i', '',
           'Simulate cameras, GPS and traffic to test an idea before real data.'),
          ('SUMO', 'https://sumo.dlr.de/docs/', 'German Aerospace Center (DLR) · traffic simulator', 'i', '',
           'City-scale traffic, often paired with network simulators for V2X studies.'),
          ('Supervision: tracking objects in video', 'https://supervision.roboflow.com/latest/how_to/track_objects/', 'Roboflow · library documentation', 'b', '',
           'Detect, track and count vehicles in video, as the dash-cam starter code does.'),
      ]),
      ],
     ([('Finding cars that jam GPS from the roadside (ACM CCS 2014)', 'publications.html#kar2014detection'),
       ('Telling drivers apart before the trip starts (ACM/IEEE SEC 2017)', 'publications.html#kar2017predriveid'),
       ('Traffic estimates from dash-cam video at the edge (ACM/IEEE SEC 2017)', 'publications.html#kar2017traffic')],
      [('Connected vehicles', 'research/vehicles.html'), ('Extending what a car can see', 'research/perception.html'),
       ('Scoring and coaching drivers', 'research/driver-behavior.html')],
      [('GNSS spoofing', 'research/planned-gnss.html'), ('Intruders on the car network', 'research/planned-can.html'),
       ('Ghost vehicles in V2X', 'research/planned-v2x.html'), ('Traffic from a dash cam', 'research/planned-dashcam.html'),
       ('Patches that hide people', 'research/planned-patch.html')],
      'vehicles')),
    ('detection', '02', 'd2', 'Intrusion detection',
     'Can a small, possibly quantum-enhanced model catch attacks in network traffic, and can we trust the result?',
     [('Start here', [
         ('Outside the Closed World: On Using Machine Learning for Network Intrusion Detection', 'https://www1.icsi.berkeley.edu/pubs/networking/outsidethe10.pdf',
          'Sommer and Paxson, IEEE Symposium on Security and Privacy 2010 · paper', 'b', '2 hours',
          'Why intrusion detection is harder for machine learning than spam or image recognition. Still the best first paper in the area.'),
         ('Zeek Quick Start Guide', 'https://docs.zeek.org/en/current/quickstart.html', 'Zeek project · documentation', 'b', '2–3 hours',
          'Turn raw packet captures into connection logs, the form most intrusion datasets and detectors work from.'),
     ]),
      ('Go deeper', [
          ('Troubleshooting an Intrusion Detection Dataset: the CICIDS2017 Case Study', 'https://lirias.kuleuven.be/retrieve/713070',
           'Engelen, Rimmer and Joosen, IEEE Security and Privacy Workshops 2021 · paper', 'i', '2 hours',
           'Labelling and flow errors in the most-used intrusion dataset, and how they distort results. Read it before you train on CIC-IDS2017.'),
          ('Adversarial Machine Learning: A Taxonomy and Terminology (NIST AI 100-2 E2025)', 'https://csrc.nist.gov/pubs/ai/100/2/e2025/final',
           'NIST, 2025 · report', 'i', 'read by section',
           'A clear map of evasion, poisoning and privacy attacks on models, and the defences. The vocabulary for the evasion project.'),
          ('TinyML and Efficient Deep Learning Computing (6.5940)', 'https://hanlab.mit.edu/courses/2024-fall-65940',
           'Song Han, MIT · lecture videos and slides', 'a', 'about 30 hours',
           'Pruning, quantization and distillation: how to shrink a model to fit a gateway or a microcontroller.'),
          ('Flower documentation and tutorials', 'https://flower.ai/docs/', 'Flower Labs · federated learning framework', 'i', '3–4 hours',
           'Train one model across many sites without pooling their data. The tutorial series is the fastest way into the federated project.'),
          ('Basics of Quantum Information', 'https://quantum.cloud.ibm.com/learning/courses/basics-of-quantum-information',
           'John Watrous, IBM Quantum Learning · course', 'i', 'about 15 hours',
           'Qubits, measurement and circuits, taught carefully from the start. Enough quantum to read the quantum machine learning papers.'),
          ('Better than classical? The subtle art of benchmarking quantum machine learning models', 'https://arxiv.org/abs/2403.07059',
           'Bowles, Ahmed and Schuld, 2024 · paper', 'a', '3 hours',
           'A large, fair comparison in which simple classical models usually win. Read it before claiming a quantum layer helps.'),
      ]),
      ('Data and tools', [
          ('CIC-IDS2017', 'https://www.unb.ca/cic/datasets/ids-2017.html', 'Canadian Institute for Cybersecurity, UNB · dataset', 'b', '',
           'Five days of labelled attack traffic. Use it with the fixes from the troubleshooting paper above.'),
          ('UNSW-NB15', 'https://research.unsw.edu.au/projects/unsw-nb15-dataset', 'UNSW Canberra · dataset, free for research', 'b', '',
           'A second benchmark, so a result can be checked on data it was not tuned on.'),
          ('PennyLane demos', 'https://pennylane.ai/qml/demonstrations', 'Xanadu · quantum machine learning tutorials', 'i', '',
           'Runnable notebooks for variational circuits and quantum classifiers.'),
      ]),
      ],
     ([('Hybrid quantum-classical detection of DDoS and Android malware (EPJ Quantum Technology 2025)', 'publications.html#sridevi2025unified'),
       ('Quanvolutional networks for COVID-19 diagnosis from Raman spectra (IEEE Access 2025)', 'publications.html#dutta2025quanvolutional'),
       ('Classifying microplastics on an IonQ quantum computer (AVS Quantum Science 2026)', 'publications.html#kulkarni2026microplastics')],
      [('Quantum-classical intrusion detection', 'research/quantum-ids.html'), ('Quantum ML for Raman spectra', 'research/quantum-spectra.html')],
      [('Does a quantum layer help?', 'research/planned-quantum.html'), ('Explanations you can check', 'research/planned-xai.html'),
       ('Federated intrusion detection', 'research/planned-federated.html'), ('Evading the detector', 'research/planned-adversarial.html'),
       ('Detection on the device', 'research/planned-tinyml.html')],
      'networks')),
    ('iot', '03', 'd3', 'IoT device identity',
     'Can we tell which device is on a network, and prove it, from its traffic, its radio or its keys?',
     [('Start here', [
         ('IoT Sentinel: Automated Device-Type Identification for Security Enforcement in IoT', 'https://arxiv.org/abs/1611.04880',
          'Miettinen et al., IEEE ICDCS 2017 · paper', 'b', '2 hours',
          'Naming a device type from the first packets it sends when it joins a network. The idea my group’s fingerprinting work builds on.'),
         ('PySDR: A Guide to SDR and DSP using Python', 'https://pysdr.org/', 'Marc Lichtman · free online book', 'b', 'about 20 hours',
          'Sampling, IQ data, filters and modulation, explained with short Python examples. All the signal background the radio-fingerprint project needs.'),
     ]),
      ('Go deeper', [
          ('A Graduate Course in Applied Cryptography', 'https://toc.cryptobook.us/', 'Dan Boneh and Victor Shoup · free book', 'a', 'read by chapter',
           'The reference for keys, signatures and secure channels. Read the chapters on signatures and key exchange for the identity and post-quantum projects.'),
          ('Post-quantum cryptography standards (FIPS 203, 204 and 205)', 'https://csrc.nist.gov/news/2024/postquantum-cryptography-fips-approved',
           'NIST, 2024 · standards', 'a', 'read by section',
           'The first standardized post-quantum key exchange and signatures, ML-KEM, ML-DSA and SLH-DSA, which IoT devices will have to run.'),
          ('Troubleshooting an Intrusion Detection Dataset: the CICIDS2017 Case Study', 'https://lirias.kuleuven.be/retrieve/713070',
           'Engelen, Rimmer and Joosen, IEEE Security and Privacy Workshops 2021 · paper', 'i', '2 hours',
           'Also essential here: the same dataset mistakes make device classifiers look better than they are, which the benchmark project sets out to fix.'),
      ]),
      ('Data and tools', [
          ('UNSW IoT traffic traces', 'https://iotanalytics.unsw.edu.au/iottraces.html', 'UNSW Sydney · dataset', 'b', '',
           'Weeks of traffic from real consumer IoT devices in a lab, labelled by device.'),
          ('CIC IoT Dataset 2023', 'https://www.unb.ca/cic/datasets/iotdataset-2023.html', 'Canadian Institute for Cybersecurity, UNB · dataset', 'i', '',
           'Attacks run against a large IoT testbed, for combining device identity with attack detection.'),
          ('ORACLE RF fingerprinting datasets', 'https://genesys-lab.org/oracle', 'Sankhe et al., IEEE INFOCOM 2019 · dataset', 'a', '',
           'Raw radio recordings from sixteen identical radios that a model must tell apart.'),
          ('Open Quantum Safe (liboqs)', 'https://openquantumsafe.org/', 'Open-source library', 'a', '',
           'Post-quantum algorithms you can benchmark on small devices.'),
      ]),
      ],
     ([('Identifying network incidents with genetic-algorithm feature selection (Electronics 2024)', 'publications.html#aksoy2024automated'),
       ('Feature selection for automated IoT device fingerprinting (ICISSP 2024)', 'publications.html#aksoy2024comparative'),
       ('Hybrid blockchain platforms for the IoT: a systematic review (Sensors 2022)', 'publications.html#alkhateeb2022hybrid')],
      [('IoT device identity and incidents', 'research/iot-identity.html')],
      [('Leak-free benchmarks', 'research/planned-benchmark.html'), ('Apps in encrypted traffic', 'research/planned-encrypted.html'),
       ('Radio fingerprints', 'research/planned-rf.html'), ('Post-quantum IoT', 'research/planned-pqc.html'),
       ('What gives a device away', 'research/planned-xai-iot.html')],
      'networks')),
    ('side-channels', '04', 'd4', 'Side channels and applied AI',
     'What do sounds and other side signals give away, and can we explain and attack the AI models we deploy?',
     [('Start here', [
         ('Keyboard Acoustic Emanations Revisited', 'https://people.eecs.berkeley.edu/~tygar/papers/Keyboard_Acoustic_Emanations_Revisited/tiss.preprint.pdf',
          'Zhuang, Zhou and Tygar, ACM CCS 2005, journal version · paper', 'b', '2 hours',
          'Recovering typed text from a recording of keystrokes with no training labels. The classic acoustic side-channel paper.'),
         ('Interpretable Machine Learning', 'https://christophm.github.io/interpretable-ml-book/', 'Christoph Molnar · free online book, 3rd edition', 'b', 'read by chapter',
          'The standard introduction to explaining models: feature importance, LIME, Shapley values and their limits. Start with the chapters on SHAP and LIME.'),
     ]),
      ('Go deeper', [
          ('A Practical Deep Learning-Based Acoustic Side Channel Attack on Keyboards', 'https://arxiv.org/abs/2308.01074',
           'Harrison, Toreini and Mehrnezhad, IEEE EuroS&P Workshops 2023 · paper', 'i', '2 hours',
           'A phone and a video call are enough to recover keystrokes with a modern classifier. The starting point for the earbuds and calls project.'),
          ('An introduction to explainable AI with Shapley values', 'https://shap.readthedocs.io/en/latest/example_notebooks/overviews/An%20introduction%20to%20explainable%20AI%20with%20Shapley%20values.html',
           'SHAP documentation · notebook', 'b', '2 hours',
           'A worked notebook that builds up SHAP explanations step by step on a simple model.'),
          ('Sanity Checks for Saliency Maps', 'https://arxiv.org/abs/1810.03292', 'Adebayo et al., NeurIPS 2018 · paper', 'i', '2 hours',
           'Some popular explanation maps barely change when the model is scrambled. Simple tests every explainability project should run.'),
          ('Speech and Language Processing (3rd edition draft)', 'https://web.stanford.edu/~jurafsky/slp3/', 'Jurafsky and Martin, Stanford · free draft book', 'i', 'read by chapter',
           'Text classification, embeddings, transformers and large language models, kept up to date. Use it for the spam, phishing and chatbot projects.'),
          ('LLM Course', 'https://huggingface.co/learn/llm-course/chapter1/1', 'Hugging Face · free course', 'b', 'about 20 hours',
           'Hands-on: load, fine-tune and run transformer models with the libraries the projects use.'),
          ('Not what you’ve signed up for: indirect prompt injection', 'https://arxiv.org/abs/2302.12173', 'Greshake et al., 2023 · paper', 'i', '2 hours',
           'Instructions hidden in retrieved web pages or documents take over an LLM application. The core threat for the campus chatbot project.'),
          ('OWASP Top 10 for LLM Applications', 'https://genai.owasp.org/home/resources/owasp-genai-llm-top-10-2026/', 'OWASP GenAI Security Project · 2026 edition', 'b', '1–2 hours',
           'The main risks of applications built on language models, from prompt injection to excessive agency, in plain terms.'),
      ]),
      ('Data and tools', [
          ('SMS Spam Collection', 'https://archive.ics.uci.edu/dataset/228/', 'UCI Machine Learning Repository · dataset', 'b', '',
           'About 5,500 labelled text messages, small enough to explain every prediction.'),
          ('PhiUSIIL Phishing URL dataset', 'https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset', 'UCI Machine Learning Repository · dataset', 'b', '',
           'Over 235,000 labelled URLs with features, for the phishing explanation project.'),
          ('MITRE ATT&CK', 'https://attack.mitre.org/matrices/enterprise/', 'MITRE · knowledge base', 'i', '',
           'The shared names for attacker tactics and techniques that security alerts are mapped to.'),
      ]),
      ],
     ([('Snooping keystrokes with millimetre-level audio ranging on a single phone (ACM MobiCom 2015)', 'publications.html#liu2015snooping'),
       ('Food fraud detection using explainable AI (Expert Systems 2025)', 'publications.html#buyuktepe2025food'),
       ('Explainable AI for employee attrition (IEEE LA-CCI 2025)', 'publications.html#aydogan2025attrition')],
      [('Keystrokes from phone microphones', 'research/side-channels.html'), ('Explainable and applied AI', 'research/applied-ai.html')],
      [('Earbuds and calls leaking keys', 'research/planned-acoustic.html'), ('Attacking a campus chatbot', 'research/planned-rag.html'),
       ('Language models triaging alerts', 'research/planned-llmsoc.html'), ('Explaining phishing detectors', 'research/planned-xai-phishing.html'),
       ('Explaining a spam filter', 'research/planned-xai-spam.html')],
      'privacy')),
]


def esc(t):
    return html.escape(t, quote=True)


def link(url, text):
    return f'<a href="{esc(url)}">{esc(text)}</a>'


def item(t):
    title, url, source, level, time, why = t
    meta = f'<span class="lv lv-{level}">{LEVEL[level]}</span>'
    if time:
        meta += f'<span class="tm">{esc(time)}</span>'
    return (f'<li class="sitem"><div class="shead">{link(url, title)}<span class="smeta">{meta}</span></div>'
            f'<p class="src">{esc(source)}</p><p>{esc(why)}</p></li>')


def items(lst):
    return '<ul class="slist">' + ''.join(item(t) for t in lst) + '</ul>'


def direction(d):
    did, num, css, title, what, steps, mine = d
    papers, pages, open_, topic = mine
    out = [f'<article class="dir2 spath {css}" id="{did}">',
           f'<div class="dtop"><span class="num">{num}</span><h3>{esc(title)}</h3><p class="what">{esc(what)}</p></div>',
           '<ol class="sp-steps">']
    for i, (name, lst) in enumerate(steps, 1):
        out.append(f'<li><h4><span class="sp-n">{i}</span>{esc(name)}</h4>{items(lst)}</li>')
    n = len(steps) + 1
    lead = ['<div class="leads">',
            '<div><b>My papers</b><ul>' + ''.join(f'<li>{link(h, t)}</li>' for t, h in papers) + '</ul></div>',
            '<div><b>Published project pages</b><ul>' + ''.join(f'<li>{link(h, t)}</li>' for t, h in pages) + '</ul></div>',
            '<div><b>Open projects you could join</b><ul class="chips">' + ''.join(f'<li>{link(h, t)}</li>' for t, h in open_) + '</ul>'
            f'<p class="small"><a href="join.html?topic={topic}#projects">See every open project in this area →</a></p></div>',
            '</div>']
    out.append(f'<li><h4><span class="sp-n">{n}</span>Where this leads</h4>' + ''.join(lead) + '</li>')
    out.append('</ol></article>')
    return '\n'.join(out)


def page():
    src = open(os.path.join(SITE, 'join.html'), encoding='utf-8').read()
    head_start = src.index('<!-- shared head')
    head_end = src.index('</head>')
    shared = src[head_start:head_end]
    header = src[src.index('<header class="site">'):src.index('</header>') + len('</header>')]
    footer = src[src.index('<footer class="site-foot">'):src.index('</html>')]
    title = 'Study guide · Gorkem Kar'
    desc = ('Free readings, courses, datasets and tools for students who want to work on vehicle, '
            'network and IoT security, side channels and applied AI with Gorkem Kar.')
    found = ''.join(f'<h3>{esc(g)}</h3>{items(lst)}' for g, lst in FOUNDATIONS)
    jump = ''.join(f'<a href="#{d[0]}">{esc(d[3])}</a>' for d in DIRECTIONS)
    body = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://gkar87.github.io/study.html">
<link rel="canonical" href="https://gkar87.github.io/study.html">
<meta name="theme-color" content="#1d4f91">
<script>document.documentElement.classList.add('js');try{{var t=localStorage.getItem('theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
{shared}</head>
<body class="sub" id="top">
<a class="skip" href="#main">Skip to content</a>

{header}

<main id="main">
<div class="page-band"><div class="wrap">
<div class="pagehead">
  <span class="kicker">For students</span>
  <h1>Study guide</h1>
  <p class="lede">What to read, watch and try if you want to work on the problems my group studies. Everything here is free to read or use, and I opened every link in {CHECKED}.</p>
  <nav class="jump" aria-label="On this page"><a href="#foundations">Foundations</a><a href="#skills">Research skills</a>{jump}</nav>
</div>
</div></div>

<div class="wrap">
<section id="use" class="suse">
  <h2>How to use this guide</h2>
  <p>Pick the area closest to the project you want, and work down its path: <b>start here</b>, then <b>go deeper</b>, then the <b>data and tools</b> you will use, then my papers and open projects in the same area. You do not need to finish everything; a few items from each step is a good first month. If Python or machine learning is new to you, begin with the foundations.</p>
  <p class="legend small"><span class="lv lv-b">Beginner</span> no background needed <span class="lv lv-i">Intermediate</span> assumes a first course in the topic <span class="lv lv-a">Advanced</span> for when you are working on a project. Times are rough.</p>
</section>

<section id="foundations">
  <h2>Foundations for every area</h2>
  {found}
</section>

<section id="skills">
  <h2>Research skills</h2>
  <p class="dirs-intro">How to read a paper, how to avoid the mistakes that sink security results, and how to write it up.</p>
  {items(SKILLS)}
</section>

<section id="paths">
  <h2>Learning paths by research area</h2>
  {''.join(direction(d) for d in DIRECTIONS)}
</section>

<section id="next">
  <p class="small muted">Links checked {CHECKED}. If one breaks, or you find something better, email me at <a href="mailto:kar@ucmo.edu">kar@ucmo.edu</a>.</p>
  <h2>Next steps</h2>
  <div class="grid3">
    <a class="ncard" href="join.html"><b>Join my group</b><span>How the first semester works and what to send me.</span></a>
    <a class="ncard" href="join.html#projects"><b>Browse open projects</b><span>Every project has a first-month plan and starter code.</span></a>
    <a class="ncard" href="teaching.html"><b>My courses</b><span>Notes and labs that use the same tools as the projects.</span></a>
  </div>
</section>
</div>

</main>

{footer}</html>
'''
    with open(os.path.join(SITE, 'study.html'), 'w', encoding='utf-8') as f:
        f.write(body)


if __name__ == '__main__':
    page()
    print('wrote study.html')
