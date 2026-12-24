# Acoustic side channels on phones

> A phone behind your keyboard can hear which keys you press. We showed how, with no training data or language model, so it works on random passwords too.

Source: https://gkar87.github.io/research/side-channels.html (this is a plain-text copy of that page for AI assistants and readers).

[Published work](https://gkar87.github.io/research.html#dirs) / Acoustic side channels on phones

Published work

A phone lying behind your keyboard can hear which keys you press. We showed how, with no training data and no language model, which means it works on random passwords too.

- ACM MobiCom, 2015

[Try the demo](https://gkar87.github.io/research/side-channels.html#live-tdoa)

## The question

Can one phone lying near a keyboard tell which keys you press, from sound alone?

## Why it matters

Microphones are everywhere, and nobody thinks of them as a way to steal a password.

## How we did it

We timed when each key's sound reached the phone's two microphones to place the key on the keyboard, then grouped keys at similar distances by how they sound.

## What we found

Yes. Timing each keystroke at the phone's two microphones placed it to within millimeters; the first guess was right for 85.5% of keystrokes at 48 kHz and 94.2% at 192 kHz on one keyboard, with no training data.

## Snooping keystrokes with millimeter-level audio ranging

Every key sits at a slightly different distance from a phone's two microphones, so its sound reaches them a fraction of a millisecond apart. Measuring that time difference of arrival places the keystroke on the keyboard. Sound features then separate keys that sit at similar distances.

*Figure: A phone behind a keyboard; a key press sends sound to the phone's two microphones, which arrive at slightly different times*

A key press reaches the two microphones over different path lengths.

1. **Detect** find each keystroke by its sound energy
2. **Time difference** cross-correlate the two microphones
3. **Group** keys with similar time differences
4. **Cluster** by sound features within each group
5. **Label** match clusters to key positions

**7.15 mm** distance resolution at 48 kHz sampling

**1.8 mm** at 192 kHz

**3,640** keystrokes on three keyboards

Data: Liu, Wang, Kar et al., ACM MobiCom 2015, Sec. 2.3 and 6.1.

### Share of keystrokes recovered, phone behind the keyboard

Top-1 guess, 48 kHz 85.5%

Top-2 guesses, 48 kHz 94.9%

Top-3 guesses, 48 kHz 97.6%

Top-1 guess, 192 kHz 94.2%

Data: MobiCom 2015, Figs. 10a and 12a (192 kHz on the Microsoft keyboard).

The lesson for defenders: sensors a system does not treat as security-relevant can leak secrets. The same thinking now drives my work on vehicle and network signals.

## Key terms

- **Side channel**
  Information leaked by a system's physical behavior, such as sound, timing or power, rather than by its data.

- **TDoA**
  Time difference of arrival: the gap between when a sound reaches two microphones, which places its source.

- **Cross-correlation**
  Sliding two signals past each other to find the lag at which they match best.

- **Sampling rate**
  How many audio samples are taken per second; higher rates give finer timing.

- **Clustering**
  Grouping similar items without labels, here keystrokes that sound alike.

- **Language model**
  A model of which words are likely; this attack needs none, so it works on random passwords.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

Sound reaches the phone's two microphones a fraction of a millisecond apart, and that difference places each key.

### What it shows

An ordinary phone's two microphones located keystrokes precisely enough to recover what was typed, with no training on the victim and no language model, so random passwords leak too.

### Where it falls short

- The attack assumed a phone close to the keyboard and a clean, high-rate recording.
- Keyboard model, typing style and background noise all change accuracy.
- Calls and earbuds compress audio and suppress noise, which may remove the cues or keep them. That is still open.

### What it means

Any microphone near a keyboard is a possible leak, and sensors a system does not treat as security-relevant deserve a threat model too.

## Open research questions

Questions this work leaves open. They are directions, not results; each links to the planned project that takes it up.

1. Do earbuds, smart speakers and video-call apps still leak keystrokes after compression and noise suppression?

- **Why it is open**
  The original attack used a phone recording at a high sample rate. Today's microphones sit in very different audio pipelines.
- **Taken up in**
  [keystrokes over calls](https://gkar87.github.io/research/planned-acoustic.html)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** Measured time differences for real key presses, checked against the geometry from our keystroke paper.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Work the geometry**

  - Read the keystroke ranging paper below (ACM MobiCom 2015).
  - For one key on a real keyboard, measure its distance to two microphone positions and compute the expected time difference at the speed of sound.

You are done when you have the expected time difference for one key, with your measurements shown.

2. Step 2 · Week 2 **Find key presses in audio**

  - Record yourself pressing a few keys with a phone placed next to the keyboard.
  - Load the audio with librosa, detect each press (for example with onset detection), and plot the waveform with the presses marked.

You are done when every press you made is marked on the plot, and no extra ones are.

3. Step 3 · Weeks 3 and 4 **Measure and compare**

  - Record the same keys with two microphones at once (for example a phone with two microphones or two synchronized recorders).
  - Measure the time difference for each press by cross-correlation and compare it with the geometry from week 1.

You are done when one table lists expected vs measured time difference for each key, with the error.

### Tools and data

- [librosa](https://librosa.org/doc/latest/index.html) Python audio analysis library.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Paper

1. Snooping keystrokes with mm-level audio ranging on a single phone

J. Liu, Y. Wang, **G. Kar**, Y. Chen, J. Yang, M. Gruteser

ACM MobiCom, 2015

[Paper](https://doi.org/10.1145/2789168.2790122) [Free PDF](https://personal.stevens.edu/~ychen6/papers/Snooping%20Keystrokes%20with%20mmlevel%20Audio%20Ranging%20on%20a%20Single%20Phone.pdf) [Cite](https://gkar87.github.io/publications.html#liu2015snooping)

## More in side channels and applied AI

[Open project Do earbuds, smart speakers and video calls leak what you type?](https://gkar87.github.io/research/planned-acoustic.html) [Open project Attacking and defending a campus chatbot](https://gkar87.github.io/research/planned-rag.html) [Open project Can a language model help triage security alerts?](https://gkar87.github.io/research/planned-llmsoc.html) [Open project Why is this link phishing? Explaining phishing detectors](https://gkar87.github.io/research/planned-xai-phishing.html)

- **Shares a question with other areas** [What signals give away](https://gkar87.github.io/research.html#t-signals)
- **Background to read first** [Study guide: side channels and applied AI](https://gkar87.github.io/study.html#side-channels)
