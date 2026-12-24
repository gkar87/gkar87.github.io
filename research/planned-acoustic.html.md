# Do earbuds and video calls leak your typing?

> One phone can tell which keys you press from their sound. Microphones are now in earbuds, speakers and video calls. How much do they leak?

Source: https://gkar87.github.io/research/planned-acoustic.html (this is a plain-text copy of that page for AI assistants and readers).

[Open projects](https://gkar87.github.io/join.html#projects) / Do earbuds, smart speakers and video calls leak what you type?

Open project · Side channels and applied AI

We showed in 2015 that one phone can tell which keys you press from their sound. Microphones are now in earbuds, speakers and every video call. This project measures how much they leak, and what stops it.

- Open to new graduate students
- A laptop, phone and earbuds
- Your own recordings
- Starter code

[Try the demo](https://gkar87.github.io/research/planned-acoustic.html#live-rate)

[Interested in this project? How to start →](https://gkar87.github.io/research/planned-acoustic.html#interested)

## The question

Do earbuds, smart speakers and video calls leak what you type, the way a phone did in our 2015 attack?

## Why it matters

People type passwords during calls every day, surrounded by more microphones than ever.

## How we will test it

Record the same typing through each device and app, run a timing attack and a deep-learning attack, and switch each audio-processing stage on and off to see which one removes the leak.

## Is this project for you?

A good fit if you enjoy audio, privacy and attacks you can hear. No research experience is needed: the first month below is a step-by-step plan.

- **Before you start**
  Python and NumPy, and signal basics.

- **What you need**
  A laptop, a phone and earbuds for recording.

- **Data**
  Your own recordings of a typing session, captured at once by a phone, earbuds and a video call.

- **Safety and ethics**
  Volunteers are recorded only with their consent, under an IRB-approved protocol, and findings are disclosed responsibly.

## Project brief

- **Goal**
  A side-by-side measurement of keystroke leakage through earbuds, smart speakers and call apps, an account of which audio-processing stages remove the leak, and cheap defenses with their cost to call quality.

- **Starting argument**
  Call compression and lower sample rates should remove much of the fine timing that ranging attacks need, while attacks on spectral features degrade less. Noise suppression and resampling should remove the most, and mixing down to mono should remove ranging entirely. Quiet masking noise in the keystroke band should cut leakage with little cost to the call.

- **What would prove it wrong**
  If keystrokes are recovered through call apps about as well as from a phone next to the keyboard, the audio pipeline does not protect users as argued.

A starting argument is the position the project begins from. The research tests it; it is not a result. The [research questions](https://gkar87.github.io/research/planned-acoustic.html#research-questions) split it into parts, and the [milestones](https://gkar87.github.io/research/planned-acoustic.html#milestones) and [first month](https://gkar87.github.io/research/planned-acoustic.html#start-here) give the steps.

### Key terms

- **Acoustic side channel**
  Information leaked by sound, here which keys are pressed.

- **TDoA**
  Time difference of arrival: the gap between when a sound reaches two microphones, which places its source.

- **Sample rate**
  How many times per second audio is measured; lower rates lose fine timing.

- **Codec**
  Software that compresses audio for a call, such as Opus.

- **Noise suppression**
  Processing that removes sounds that are not speech, often including key presses.

- **IRB**
  Institutional Review Board: approves research that records people.

### Datasets

- **Your own recordings** One typing session captured at once by a phone, earbuds and a video call, from consenting volunteers. **In this project:** The leakage measurement for every device and app.

## Background

**

Our MobiCom 2015 attack placed each keystroke by the tiny difference in when its sound reached a phone's two microphones, with no training data. Since then, deep learning has made keystroke recognition from recorded audio much easier, and the microphones around a keyboard have multiplied: wireless earbuds, smart speakers, laptops on video calls. Each of these processes sound differently, and some of that processing may blur or preserve the clues an attacker needs. Knowing which settings leak, and which simple defenses work, matters for anyone typing a password on a call.

*Figure: Fingers press keys on a keyboard; sound waves spread from the pressed key to nearby devices: earbuds, a smart speaker and a laptop on a video call; each device picks up the sound*

Every key press makes a sound that reaches the microphones around it. Illustration.

## Research questions

1. For the same typing sessions, what share of keystrokes do a ranging attack and a learning attack recover from earbuds, a smart speaker and each common call app, compared with a phone beside the keyboard?

- **Hypothesis**
  Call compression and lower sample rates remove much of the timing detail ranging needs; attacks on spectral features degrade less.
- **How we would test it**
  Record the same typing sessions through each device and app, and run ranging and learning attacks on identical keyboards and typists.

2. When each audio stage (compression, noise suppression, echo cancellation, mixing down to mono) is switched on by itself, how much does each attack's keystroke accuracy fall?

- **Hypothesis**
  Noise suppression and resampling remove the most; mixing down to mono removes ranging entirely.
- **How we would test it**
  Switch each processing stage on and off in an open audio pipeline and measure attack accuracy after each.

3. Which cheap defense lowers keystroke recovery the most while keeping a standard speech-quality score close to that of the undefended call?

- **Hypothesis**
  Quiet masking noise in the keystroke band cuts leakage with little cost to call quality.
- **How we would test it**
  Measure attack accuracy and a standard speech-quality score with each defense on.

### Expected contributions

- A side-by-side measurement of keystroke leakage through earbuds, smart speakers and call apps.
- An account of which audio-processing stages remove the leak.
- Cheap defenses with their cost to call quality.

## Milestones

One semester in four checkpoints. Each has something to show and a plain test for when it is done.

1. Weeks 1–2 **Recordings**

  - A small labeled set: the same typing captured by phone, earbuds and one call app.

Done when every key press is labeled and the three recordings line up in time.

2. Weeks 3–6 **Attack**

  - Keystroke classification accuracy on each device and call app.

Done when one table compares the phone with each pipeline.

3. Weeks 7–10 **Why it leaks**

  - Which pipeline stages (compression, noise suppression, echo cancelling) remove the clues.

Done when you can switch one stage on and off and show the change.

4. Weeks 11–15 **Defenses and draft**

  - Two cheap defenses with their cost to call quality, and a paper draft.

Done when the draft reports leakage and quality side by side for each defense.

## Approach, step by step

**

1. **Record** Collect typing sounds on several keyboards with consenting volunteers and an IRB-approved protocol.
2. **Pipelines** Capture the same typing through earbuds, a smart speaker and video-call software.
3. **Attacks** Run a ranging attack like ours and a deep learning attack from the reading list.
4. **Defenses** Test masking noise and app settings.
5. **Report** Recovery rates per device and setting, with clear advice for users.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

The 2015 attack, rerun against the audio pipelines people use today.

### If it works

A measured answer to whether everyday audio leaks typing, and which settings stop it.

### Where it could fail

- Compression and noise suppression may remove the cues entirely, which would itself be good news.
- Experiments must use consenting volunteers and made-up text.

### How we will know

Keystroke recovery across devices, codecs and noise settings, next to the original phone attack.

## Head start

Work done before the first student joins, so you start from running code and a short reading list.

### Starter code

Finds keystrokes in a recording, cuts a window around each one, and trains a classifier on the sound of each key. Includes a call-pipeline imitation (band limit, noise gate) to see what survives.

**Real data:** Your own recordings: one typing session captured at once by a phone, earbuds and a video call.

[Download planned-acoustic.py](https://gkar87.github.io/research/code/planned-acoustic.py)

One Python file; the instructions are at the top. Without real data it runs on a built-in synthetic sample. That checks your setup; the numbers it prints are not results.

### First open questions

- Which pipeline stage (resampling, band-pass, noise suppression) removes the most?
- Do presses that survive still differ by key in their spectrum?

### Recent work

1. Deep learning enabled keystroke eavesdropping attack over videoconferencing platforms

Wang, Liu, Li

IEEE INFOCOM Workshops, 2023

Keystrokes recovered through a video call, the setting this project measures.

[Read](https://doi.org/10.1109/INFOCOMWKSHPS57453.2023.10225861)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** A comparison of how much keystroke detail survives a phone, earbuds and a video call.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Read the papers**

  - Read the papers below, including our keystroke ranging paper.
  - Note what each attack needs from the audio: timing, spectrum, or both.

You are done when you can say which audio features each attack depends on.

2. Step 2 · Week 2 **Record three ways**

  - Type the same short text and record it through a phone, through earbuds, and through a video call you record on both ends.
  - Load all three with librosa and line them up in time.

You are done when you have three aligned recordings of the same typing.

3. Step 3 · Weeks 3 and 4 **Compare what survives**

  - For each recording, measure how sharp each key press is in time and plot its spectrum.
  - Note which pipeline removes the most detail (noise suppression and compression are the usual suspects).

You are done when one figure compares the three pipelines for the same key presses.

### Tools and data

- [librosa](https://librosa.org/doc/latest/index.html) Python audio analysis library.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Skills you will use and learn

- Python, NumPy, librosa
- Signal processing basics
- Deep learning for audio
- Human-subjects research (IRB)
- Responsible disclosure

## Papers to read first

1. Keyboard acoustic emanations

D. Asonov, R. Agrawal

IEEE S&P, 2004

The first paper to show keys can be told apart by sound.

[Read](https://doi.org/10.1109/SECPRI.2004.1301311)

2. Keyboard acoustic emanations revisited

L. Zhuang, F. Zhou, J. D. Tygar

ACM CCS, 2005

Recovers typed text without labeled training data, using language patterns.

[Read](https://doi.org/10.1145/1102120.1102169)

3. Context-free attacks using keyboard acoustic emanations

T. Zhu, Q. Ma, S. Zhang, Y. Liu

ACM CCS, 2014

Uses several phones and timing differences, a close cousin of our work.

[Read](https://doi.org/10.1145/2660267.2660296)

4. Snooping keystrokes with mm-level audio ranging on a single phone

J. Liu, Y. Wang, **G. Kar**, Y. Chen, J. Yang, M. Gruteser

ACM MobiCom, 2015

Our single-phone ranging attack, the starting point.

[Read](https://doi.org/10.1145/2789168.2790122)

5. A practical deep learning-based acoustic side channel attack on keyboards

J. Harrison, E. Toreini, M. Mehrnezhad

IEEE EuroS&P Workshops, 2023

A recent attack that includes audio recorded over a video call.

[Read](https://doi.org/10.1109/EuroSPW59978.2023.00034)

## Interested?

No student has started this project yet. If you are a UCM graduate student, or will be soon, and it fits your interests, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu) with your CV, the project's name and a few lines on which research question you would start with. Reading two of the papers on this page first will make that conversation much better.

- **You start with a plan.** The first-month steps, milestones and starter code on this page are ready before you arrive.
- **Students lead the papers.** Four of the six M.Sc. theses I have supervised became journal articles with the student as lead author.
- **No research experience needed.** Python and curiosity are enough to start, and the department's graduate assistantships are open to you after your first semester.

[Email me](mailto:kar@ucmo.edu?subject=Open%20project%3A%20Do%20earbuds%2C%20smart%20speakers%20and%20video%20calls%20leak%20what%20you%20type%3F) [How joining my group works](https://gkar87.github.io/join.html) [All open projects](https://gkar87.github.io/join.html#projects)

## More in side channels and applied AI

[Published work Acoustic side channels on phones](https://gkar87.github.io/research/side-channels.html) [Published work Explainable and applied AI](https://gkar87.github.io/research/applied-ai.html) [Published work Sharing spectrum fairly: fractional frequency reuse](https://gkar87.github.io/research/wireless-ffr.html) [Open project Attacking and defending a campus chatbot](https://gkar87.github.io/research/planned-rag.html)

- **Shares a question with other areas** [What signals give away](https://gkar87.github.io/research.html#t-signals)
- **Background to read first** [Study guide: side channels and applied AI](https://gkar87.github.io/study.html#side-channels)
