"""Starter: which words make a text spam? (explaining an SMS spam filter).

What it does
  1. Loads labeled text messages (or makes a synthetic sample).
  2. Trains a TF-IDF + logistic-regression filter; its weights are a first, global explanation.
  3. Explains single messages by deleting one word at a time and measuring the drop in the
     spam score (a simple, model-agnostic method; compare it with LIME or SHAP later).
  4. Checks stability: do the explanations change when one harmless word is added?

Real data: SMS Spam Collection (Almeida, Gómez Hidalgo, Yamakami, ACM DocEng 2011; 5,574
messages). https://archive.ics.uci.edu/dataset/228/sms+spam+collection
The file SMSSpamCollection has one message per line: label<TAB>text.
  python planned-xai-spam.py --data SMSSpamCollection
Without --data the script uses a synthetic sample; the numbers only check your setup.

First open questions to settle in weeks 1-2
  - Do word-deletion explanations agree with the model's own weights?
  - How many harmless words does it take to flip a spam message, and do explanations warn of it?
"""
import argparse

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline


def synthetic(n=1500, seed=0):
    rng = np.random.default_rng(seed)
    ham = ['see you at lunch', 'running late sorry', 'call me when free', 'ok thanks', 'meeting moved to 3',
           'are you home', 'love you mom', 'bring the notes']
    spam = ['you won a free prize call now', 'claim your cash reward txt win', 'urgent your account locked click', 'free entry text win to 80082', 'cheap loans apply now']
    rows = [('spam', rng.choice(spam) + ' ' + rng.choice(ham)) if rng.random() < 0.15 else ('ham', rng.choice(ham) + ' ' + rng.choice(ham))
            for _ in range(n)]
    return pd.DataFrame(rows, columns=['label', 'text'])


def word_deletion(model, text):
    words = text.split(); base = model.predict_proba([text])[0, 1]
    drops = [(w, base - model.predict_proba([' '.join(words[:i] + words[i + 1:])])[0, 1]) for i, w in enumerate(words)]
    return base, sorted(drops, key=lambda t: -t[1])


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--data'); a = p.parse_args()
    if a.data:
        df = pd.read_csv(a.data, sep='\t', header=None, names=['label', 'text'], quoting=3)
    else:
        print('SYNTHETIC SAMPLE: checks your setup only; the numbers are not results. Use --data.')
        df = synthetic()
    y = (df['label'] == 'spam').astype(int).values
    ta, tb, ya, yb = train_test_split(df['text'].values, y, test_size=0.3, random_state=0, stratify=y)
    m = make_pipeline(TfidfVectorizer(lowercase=True), LogisticRegression(max_iter=1000, C=10)).fit(ta, ya)
    print(f'messages: {len(y)}, spam share {y.mean():.2f}, accuracy {m.score(tb, yb):.3f}')
    vec, lr = m.named_steps['tfidfvectorizer'], m.named_steps['logisticregression']
    names = np.array(vec.get_feature_names_out()); order = np.argsort(-lr.coef_[0])
    print('model weights, most spammy words:', names[order[:8]].tolist())
    s = next(t for t, l in zip(tb, yb) if l == 1)
    base, drops = word_deletion(m, s)
    print(f'message: "{s}"  spam score {base:.2f}')
    print('   words that matter most:', [(w, round(float(d), 2)) for w, d in drops[:3]])
    hams = names[np.argsort(lr.coef_[0])[:1]][0]
    padded = s
    for k in range(1, 21):
        padded += ' ' + hams
        if m.predict([padded])[0] == 0:
            print(f'stability: adding the harmless word "{hams}" {k} times flips it to ham'); break
    else:
        print(f'stability: 20 copies of "{hams}" did not flip it')
    _, drops2 = word_deletion(m, s + ' ' + hams)
    print('   top words after adding it once:', [w for w, _ in drops2[:3]])
