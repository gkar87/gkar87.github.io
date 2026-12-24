# Explainable and applied AI

> The methods behind my security work applied to food safety, public safety, language and the workplace, with an emphasis on explaining why a model decides.

Source: https://gkar87.github.io/research/applied-ai.html (this is a plain-text copy of that page for AI assistants and readers).

[Published work](https://gkar87.github.io/research.html#dirs) / Explainable and applied AI

Published work

The methods behind my security work also answer questions in food safety, public safety, language and the workplace, with an emphasis on explaining why a model decides what it does.

- Expert Systems, 2025
- IEEE LA-CCI, 2025
- J. Innovative Digital Transformation, 2025
- J. Ambient Intelligence and Humanized Computing, 2023

[Try the demo](https://gkar87.github.io/research/applied-ai.html#live-shap)

## The question

When a model makes a high-stakes call, such as flagging food fraud or predicting who will quit, can it show which inputs drove it?

## Why it matters

Analysts and managers need reasons they can check, not a black-box score.

## How we did it

Each study built a model on its field's own data, from European food-safety alerts to 1,560 Turkish theses and patents, and for food fraud and attrition used explanation tools to show which inputs drove each prediction.

## What we found

We compared LIME, SHAP and the What-If Tool on a food-fraud model, explained employee attrition, reviewed 68 crime-prediction studies and sorted Turkish scientific texts with 96% accuracy.

## Explaining the model, not just scoring it

*Figure: Illustration: data goes into a deep learning model; explanation tools show which inputs drove each prediction*

Explainable AI tools show which inputs pushed a model toward its prediction.

### Food fraud detection

A deep learning model predicts food fraud risk from European rapid-alert notifications and an adulteration database, and three explanation tools (LIME, SHAP and Google's What-If Tool) are compared on it, showing what each can and cannot tell a food-safety analyst. Led by my M.Sc. student Okan Buyuktepe.

[Expert Systems, 2025](https://doi.org/10.1111/exsy.13387)

### Employee attrition

Explainable AI used to uncover which factors drive employees to leave, so HR decisions rest on reasons rather than a black-box score.

[IEEE LA-CCI, 2025](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=dz-6amUAAAAJ&citation_for_view=dz-6amUAAAAJ:0EnyYjriUFMC)

### Crime prediction

A systematic review of 68 studies (2010 to 2022) that use machine learning to predict crime. Most rely on supervised learning, which needs labeled data that real deployments often lack.

[J. Ambient Intelligence and Humanized Computing, 2023](https://doi.org/10.1007/s12652-023-04530-y)

### Turkish scientific texts

A fine-tuned Turkish BERT model (BERTurk) sorts Turkish scientific articles into five fields, from AI to signal processing, with 96% accuracy. Led by my M.Sc. student Mustafa Özkan.

[J. Engineering Sciences and Design, 2022](https://doi.org/10.21923/jesd.973181)

### Fairness as a tuning knob

One training loss whose weight slides between two fairness goals, equal outcomes across groups and an even spread of benefit across individuals, measured over thousands of models on six tabular datasets. Led by UCM graduate student Tanushree Nepal; under submission.

[Submitted, 2026 · summary](https://gkar87.github.io/publications.html#sum-nepal2026knob)

### Technology investment and resilience

How strategic investment in technological innovation helps organizations stay resilient through digital transformation.

[J. Innovative Digital Transformation, 2025](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=dz-6amUAAAAJ&citation_for_view=dz-6amUAAAAJ:LkGwnXOMwfcC)

## Results: sorting Turkish scientific texts

For the Turkish text classifier, what the model reads matters most: a title alone is too short, while the abstract carries most of the signal.

### F1 score by what the model reads (higher is better)

Title only 0.762

Abstract only 0.940

Title and abstract 0.961

Reported results: Özkan and Kar, J. Engineering Sciences and Design 10(2), 2022, Table 10 (85/15 train/validation split, after preprocessing). 1,560 Turkish theses and patents in five fields.

### Accuracy in each field

Communication and signal processing 0.97

Internet of Things 0.97

Augmented and virtual reality 0.96

AI and machine learning 0.95

Image processing 0.94

Reported results: same paper, Table 7.

## Key terms

- **Explainable AI**
  Methods that show which inputs drove a model's decision.

- **LIME**
  An explanation method that fits a simple model around one prediction by trying small changes to the input.

- **SHAP**
  An explanation method that shares credit for a prediction among the inputs, based on Shapley values.

- **What-If Tool**
  Google's tool for probing a model by changing inputs and comparing outcomes.

- **Employee attrition**
  Employees leaving an organization; predicting it is a common HR use of machine learning.

- **Fairness tuning**
  Adjusting a setting during training so that a model's decisions meet a fairness goal.

## Discussion

**

1. 01**Sense** a signal the system ignores
2. 02**Fingerprint** the behavior inside it
3. 03**Decide** with a small model
4. 04**Deploy** at the edge or on real hardware
5. 05**Stress-test** attack it, explain it, benchmark it fairly

The same modeling habits applied to new domains, with explanation tools showing which inputs drove each prediction.

### What it shows

The methods carry across food fraud, employee attrition, crime prediction and Turkish scientific text, and comparing LIME, SHAP and the What-If Tool showed what each can tell an analyst.

### Where it falls short

- Explanation tools can disagree with each other and with what the model really relies on.
- Each model was built on the data studied, and new data needs new validation.
- Predictions about people, such as attrition or crime, raise fairness questions that accuracy does not answer.

### What it means

An explanation should be checked before anyone acts on it. The checkable-explanations project turns that into a test.

## Open research questions

Questions this work leaves open. They are directions, not results; each links to the planned project that takes it up.

1. Are explanations faithful to what a model really uses, and do they help people decide better?

- **Why it is open**
  Our food-fraud work compared what LIME, SHAP and the What-If Tool can and cannot tell an analyst. Whether an explanation is faithful to the model is a separate test.
- **Taken up in**
  [checkable explanations](https://gkar87.github.io/research/planned-xai.html)

2. Can a retrieval-augmented chatbot be made robust to poisoned or misleading sources?

- **Why it is open**
  Our UCM chatbot answers from university pages; anyone who can get a page retrieved can try to steer it.
- **Taken up in**
  [campus chatbot security](https://gkar87.github.io/research/planned-rag.html)

3. When fairness is tuned as one setting, can the result be trusted, and which fairness goal does the setting really serve?

- **Why it is open**
  Our submitted study finds that equal outcomes across groups and an even spread of benefit across individuals pull against each other, and that tuning on a small validation set can fail without warning. Models that predict things about people, such as attrition or crime, make this matter.
- **Taken up in**
  [student-led paper under submission](https://gkar87.github.io/publications.html#sum-nepal2026knob) · [fairness tuning](https://gkar87.github.io/research/planned-fairness.html)

4. Can a language model help analysts triage security alerts without inventing facts?

- **Why it is open**
  Our chatbot work showed how a model grounded in retrieved pages answers questions. Security triage raises the cost of a confident wrong answer.
- **Taken up in**
  [alert triage with language models](https://gkar87.github.io/research/planned-llmsoc.html)

## Start here

A first month for a student joining this work, in 3 steps. Do them in order: each one uses what the one before produced.

**Goal for the month:** An explained model on a public tabular dataset, and a short note on where two explanation methods disagree.

**Before you start: setup for every project**

1. **Set up a workspace.** Create a private Git repository for the project with folders for `data/`, `src/`, `figures/` and `notes/`. Make a Python virtual environment (`python -m venv.venv`) and record every package you install in `requirements.txt`.
2. **Keep a lab notebook.** Add a dated entry to `notes/log.md` each time you work: what you ran (the exact command), what came out, and what surprised you. This log is the first thing to share when you ask for help, and most of your paper's method section comes from it.
3. **Make every number reproducible.** Fix random seeds, write down the dataset version and how you split it, and keep the script that produced each figure next to the figure. If you cannot regenerate a number with one command, it is not finished.
4. **Stay legal and ethical.** Work only with public datasets, data you recorded yourself with everyone's consent, or systems you own. Never test an attack on a network, car, radio band or service that is not yours, and follow the safety note on this page.
5. **When you get stuck.** Spend about an hour, then write down what you tried, what you expected and the exact error or plot, and ask. A precise question is much easier to answer than "it does not work".

1. Step 1 · Week 1 **Read the applied papers**

  - Read the food-fraud and attrition papers linked on this page.
  - For each, note the question, the data, the model, and how the authors justified trusting it.

You are done when you have a half page per paper.

2. Step 2 · Weeks 2 and 3 **Train and explain**

  - Pick a public tabular dataset and train a small scikit-learn model (a tree ensemble is a good start).
  - Explain ten individual predictions with SHAP and save the plots.

You are done when each of the ten predictions has an explanation you can describe in one sentence.

3. Step 3 · Week 4 **Compare explanations**

  - Explain the same ten predictions with a second method (for example a gradient method from Captum on a small neural network, or a different SHAP explainer).
  - Mark where the two methods rank features differently, and suggest why.

You are done when one table lists, for each prediction, the top features from both methods and whether they agree.

### Tools and data

- [SHAP](https://shap.readthedocs.io/en/latest/) Explanations based on Shapley values.
- [Captum](https://captum.ai/) Model interpretability for PyTorch.
- [scikit-learn](https://scikit-learn.org/stable/getting_started.html) Classical machine learning, pipelines and cross-validation.

Finished the month? Email me your log, your figures and one paragraph on what you would do next. Writing it up? Follow the [LaTeX and Overleaf guide](https://gkar87.github.io/research/latex-overleaf.html) for templates, citations, figures and the checks to run before you submit.

## Papers

1. Food fraud detection using explainable artificial intelligence

O. Buyuktepe, C. Catal, **G. Kar**, Y. Bouzembrak, H. Marvin, A. Gavai

Expert Systems, 2025

[Paper](https://doi.org/10.1111/exsy.13387) [Cite](https://gkar87.github.io/publications.html#buyuktepe2025food)

2. Explainable AI-driven exploration of employee attrition mechanisms

F. Aydogan, B. Aydogan, **G. Kar**, C. Catal, A. Aksoy

IEEE LA-CCI, 2025

[Paper](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=dz-6amUAAAAJ&citation_for_view=dz-6amUAAAAJ:0EnyYjriUFMC) [Cite](https://gkar87.github.io/publications.html#aydogan2025attrition)

3. Strategic technological innovation investment: Enhancing resilience in the age of digital transformation

C. Catal, **G. Kar**, M. Zarali

J. Innovative Digital Transformation, 2025

[Paper](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=dz-6amUAAAAJ&citation_for_view=dz-6amUAAAAJ:LkGwnXOMwfcC) [Cite](https://gkar87.github.io/publications.html#catal2025strategic)

4. Machine learning in crime prediction

K. Jenga, C. Catal, **G. Kar**

J. Ambient Intelligence and Humanized Computing, 2023

[Paper](https://doi.org/10.1007/s12652-023-04530-y) [Cite](https://gkar87.github.io/publications.html#jenga2023crime)

5. Multiclass classification of scientific texts written in Turkish by applying deep learning technique

M. Özkan, **G. Kar**

J. Engineering Sciences and Design, 2022

[Paper](https://doi.org/10.21923/jesd.973181) [Cite](https://gkar87.github.io/publications.html#ozkan2022multiclass)

## More in side channels and applied AI

[Open project Do earbuds, smart speakers and video calls leak what you type?](https://gkar87.github.io/research/planned-acoustic.html) [Open project Attacking and defending a campus chatbot](https://gkar87.github.io/research/planned-rag.html) [Open project Can a language model help triage security alerts?](https://gkar87.github.io/research/planned-llmsoc.html) [Open project Why is this link phishing? Explaining phishing detectors](https://gkar87.github.io/research/planned-xai-phishing.html)

- **Shares a question with other areas** [Explain it, then try to break it](https://gkar87.github.io/research.html#t-explain) [Language models as tools and targets](https://gkar87.github.io/research.html#t-language)
- **Background to read first** [Study guide: side channels and applied AI](https://gkar87.github.io/study.html#side-channels)
