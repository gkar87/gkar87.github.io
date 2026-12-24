# Explaining a spam filter word by word

> An open student project: compare ways of explaining a spam filter and test whether padding fools the explanations.

Source: https://gkar87.github.io/research/planned-xai-spam.html (this is a plain-text copy of that page for AI assistants and readers).

[Open projects](https://gkar87.github.io/join.html#projects) / Which words make a message spam? Explaining a text filter

Open project · Side channels and applied AI

Spam filters are one of the oldest uses of machine learning, and their inputs are words anyone can read. This project compares ways of explaining a text classifier, then tests how easily a spammer can fool both the filter and its explanation.

- Open to new graduate students
- A laptop is enough
- Public data
- Starter code

[Interested in this project? How to start →](https://gkar87.github.io/research/planned-xai-spam.html#interested)

## The question

Which words make a message spam, and can a spammer fool the explanation too?

## Why it matters

Text is the easiest place to compare explanation methods, because everyone can read the input.

## How we will test it

Compare four ways of explaining a spam filter, then pad spam with harmless words and see whether the explanations notice.

## Is this project for you?

A good fit if you enjoy text, language models and explaining a model. No research experience is needed: the first month below is a step-by-step plan.

- **Before you start**
  Python and scikit-learn. Hugging Face Transformers is learned in the project.

- **What you need**
  A laptop. A GPU helps for the transformer filter.

- **Data**
  Public SMS messages (SMS Spam Collection, 5,574 messages).

## Project brief

- **Goal**
  A side-by-side test of four explanation methods on the same text filter, and a measure of how easily added harmless words fool both the filter and its explanations.

- **Starting argument**
  Explanation methods should agree on obvious spam words and disagree on short or unusual messages. A spammer who adds a few harmless words can flip the filter while the explanations still point at the original spam words, so the explanation should reveal the trick even when the filter misses it.

- **What would prove it wrong**
  If padding changes the explanations as much as it changes the filter, explanations give no warning of the attack.

A starting argument is the position the project begins from. The research tests it; it is not a result. The [research questions](https://gkar87.github.io/research/planned-xai-spam.html#research-questions) split it into parts, and the [milestones](https://gkar87.github.io/research/planned-xai-spam.html#milestones) and [first month](https://gkar87.github.io/research/planned-xai-spam.html#start-here) give the steps.

### Key terms

- **Spam and ham**
  Unwanted messages, and legitimate ones.

- **TF-IDF**
  A word weight that grows with how often a word appears in a message and shrinks with how common it is overall.

- **Word deletion**
  Removing one word at a time and measuring how much the spam score drops.

- **Padding attack**
  Adding harmless words to a spam message until the filter lets it through.

- **Attention weights**
  Internal weights of a transformer model, sometimes read as an explanation, though they may not reflect what the model used.

- **Integrated gradients**
  An explanation method that adds up gradients along a path from a blank input to the real one.

### Datasets

- [SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection) 5,574 text messages labeled spam or ham. **In this project:** Labeled text messages for the filter, the explanations and the padding attack.

## Background

**

Spam filtering is where many people first meet machine learning, and the inputs are words, so every explanation can be read and judged. That makes it the best place to compare explanation methods side by side before using them on security data that is harder to read. Spammers also adapt: adding harmless words is an old trick to slip past filters, and a useful explanation should show it happening.

## Research questions

1. On fifty SMS messages, how closely do word deletion, LIME, SHAP and the model's own weights agree on the top three spam words, measured by rank correlation?

- **Hypothesis**
  They agree on obvious spam words and disagree on short or unusual messages.
- **How we would test it**
  Compare the top words from each method on fifty messages with rank correlation.

2. How many harmless words must be added before the filter lets a spam message through, and do the explanations still rank the original spam words first?

- **Hypothesis**
  The filter flips after a few added words, and the explanations still point at the original spam words.
- **How we would test it**
  Pad spam with common ham words until it flips, and check what the explanations say before and after.

3. Do integrated gradients and attention weights from a small fine-tuned transformer rank the same words as the explanations of the word-count model?

- **Hypothesis**
  The transformer's explanations are less stable, and its attention weights often disagree with gradient-based ones.
- **How we would test it**
  Fine-tune a small transformer, explain it with integrated gradients and attention, and compare with the word-count model.

### Expected contributions

- A side-by-side test of four explanation methods on the same text filter.
- A measure of how easily padding fools both the filter and its explanations.
- A notebook that later students can start from.

## Milestones

One semester in four checkpoints. Each has something to show and a plain test for when it is done.

1. Weeks 1–2 **Baseline**

  - A spam filter on the SMS collection and its most spammy words.

Done when you report accuracy and the top twenty words.

2. Weeks 3–6 **Explain**

  - Word deletion, LIME and the model's own weights, compared on fifty messages.

Done when a table shows how often the methods agree on the top word.

3. Weeks 7–10 **Fool it**

  - Messages padded with harmless words, and whether the explanations warn of it.

Done when you report how many words a flip takes, on average.

4. Weeks 11–15 **Paper draft**

  - A short paper or poster and the notebook.

Done when every figure regenerates with one command.

## Approach, step by step

**

1. **Filter** A word-based spam filter on the SMS collection.
2. **Explain** Word deletion, LIME, SHAP and the model's weights.
3. **Compare** How often the methods agree, message by message.
4. **Fool it** Pad spam with harmless words until it passes.
5. **Bigger model** Repeat with a small transformer.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

A text filter decides; the stress test is fooling the filter and its explanation.

### If it works

A clear, readable comparison of explanation methods, and a warning sign for padding attacks.

### Where it could fail

- Text messages are short, which makes some methods unstable.
- Results on spam may not carry to longer documents.

### How we will know

Agreement between methods, the number of words a flip takes, and what the explanations show before and after.

## Head start

Work done before the first student joins, so you start from running code and a short reading list.

### Starter code

Trains a word-based spam filter, explains single messages by deleting one word at a time, and tests how many harmless words it takes to flip a spam message to ham.

**Real data:** The SMS Spam Collection (5,574 messages).

[Download planned-xai-spam.py](https://gkar87.github.io/research/code/planned-xai-spam.py)

One Python file; the instructions are at the top. Without real data it runs on a built-in synthetic sample. That checks your setup; the numbers it prints are not results.

### First open questions

- Do word-deletion explanations agree with the model's own weights?
- How many harmless words does it take to flip a spam message, and do explanations warn of it?

### Recent work

1. Analysis of robustness and interpretability of multinomial naïve Bayes and tiny text CNN models for SMS spam detection under adversarial attacks

M. A. Rassam, R. Shaddad

Information, 2026

Filler-word attacks on the same SMS collection, and how LIME and saliency shift when they work.

[Read](https://doi.org/10.3390/info17050408)

2. Can you walk me through it? Explainable SMS phishing detection using LLM-based agents

Y. Wang, H. Zhai, C. Wang, Q. Hao, N. A. Cohen, R. Foulger, J. A. Handler, G. Wang

USENIX SOUPS, 2025

A user study of whether explanations help people judge suspicious texts, the reader's side of this project.

[Read](https://www.usenix.org/system/files/soups2025-wang.pdf)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** A spam filter with three kinds of explanation, and a first padding attack.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Run the starter**

  - Download the SMS Spam Collection and run `planned-xai-spam.py --data` on it.
  - Note the top spam words and how many padding words a flip takes.

You are done when the script runs on the real messages.

2. Step 2 · Weeks 2 and 3 **Add LIME and SHAP**

  - Explain fifty messages with LIME, SHAP and word deletion.
  - Measure how often the methods agree on the top word.

You are done when you have an agreement table.

3. Step 3 · Week 4 **Plan the bigger model**

  - Fine-tune a small transformer from Hugging Face on the same split.
  - Read the attention paper below and plan how you will compare attention with integrated gradients.

You are done when the transformer is trained and the plan fits on one page.

### Tools and data

- [SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection) 5,574 text messages labeled spam or ham.
- [scikit-learn](https://scikit-learn.org/stable/getting_started.html) Classical machine learning, pipelines and cross-validation.
- [Hugging Face Transformers](https://huggingface.co/docs/transformers/index) Library for pre-trained language and sequence models.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Skills you will use and learn

- Python, scikit-learn
- Text classification
- LIME, SHAP and integrated gradients
- Hugging Face Transformers

## Papers to read first

1. Contributions to the study of SMS spam filtering: new collection and results

T. A. Almeida, J. M. Gómez Hidalgo, A. Yamakami

ACM DocEng, 2011

The SMS spam collection this project uses.

[Read](https://doi.org/10.1145/2034691.2034742)

2. "Why should I trust you?" Explaining the predictions of any classifier

M. T. Ribeiro, S. Singh, C. Guestrin

ACM SIGKDD (KDD), 2016

LIME: explain one prediction by fitting a simple model around it.

[Read](https://doi.org/10.1145/2939672.2939778)

3. Axiomatic attribution for deep networks

M. Sundararajan, A. Taly, Q. Yan

ICML, 2017

Integrated gradients, the method to try once you move to a neural model.

[Read](https://arxiv.org/abs/1703.01365)

4. Attention is not explanation

S. Jain, B. C. Wallace

NAACL, 2019

Why attention weights are not a safe shortcut to an explanation.

[Read](https://aclanthology.org/N19-1357/)

## Interested?

No student has started this project yet. If you are a UCM graduate student, or will be soon, and it fits your interests, email me at [kar@ucmo.edu](mailto:kar@ucmo.edu) with your CV, the project's name and a few lines on which research question you would start with. Reading two of the papers on this page first will make that conversation much better.

- **You start with a plan.** The first-month steps, milestones and starter code on this page are ready before you arrive.
- **Students lead the papers.** Four of the six M.Sc. theses I have supervised became journal articles with the student as lead author.
- **No research experience needed.** Python and curiosity are enough to start, and the department's graduate assistantships are open to you after your first semester.

[Email me](mailto:kar@ucmo.edu?subject=Open%20project%3A%20Which%20words%20make%20a%20message%20spam%3F%20Explaining%20a%20text%20filter) [How joining my group works](https://gkar87.github.io/join.html) [All open projects](https://gkar87.github.io/join.html#projects)

## More in side channels and applied AI

[Published work Acoustic side channels on phones](https://gkar87.github.io/research/side-channels.html) [Published work Explainable and applied AI](https://gkar87.github.io/research/applied-ai.html) [Published work Sharing spectrum fairly: fractional frequency reuse](https://gkar87.github.io/research/wireless-ffr.html) [Open project Do earbuds, smart speakers and video calls leak what you type?](https://gkar87.github.io/research/planned-acoustic.html)

- **Shares a question with other areas** [Explain it, then try to break it](https://gkar87.github.io/research.html#t-explain)
- **Background to read first** [Study guide: side channels and applied AI](https://gkar87.github.io/study.html#side-channels)
- **See it work** [6 demos in side channels and applied AI](https://gkar87.github.io/tryit.html#side-channels)
