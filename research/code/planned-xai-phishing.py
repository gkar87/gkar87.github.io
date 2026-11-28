"""Starter: why is this URL phishing? (explaining a phishing-URL detector).

What it does
  1. Loads URLs with labels (or makes a synthetic sample).
  2. Computes simple features from the URL text alone (length, digits, dots, hyphens, '@',
     https, subdomain depth, suspicious words).
  3. Trains a gradient-boosted model and explains single decisions with SHAP.
  4. Runs a shortcut check: any one feature that alone scores above 0.98 is printed, because
     a near-perfect single feature usually means the dataset, not the model, gives the answer.

Real data: PhiUSIIL phishing URL dataset (Prasad and Chandra, Computers & Security 2024;
235,795 URLs, CC BY 4.0). https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset
  python planned-xai-phishing.py --data PhiUSIIL_Phishing_URL_Dataset.csv
The script reads the 'URL' and 'label' columns and builds its own features. Add --given to also
run the shortcut check on the dataset's 54 ready-made features.
Without --data the script uses a synthetic sample; the numbers only check your setup.

First open questions to settle in weeks 1-2
  - Which ready-made features pass the shortcut check, and why?
  - Do explanations built from the URL alone match what a security analyst would point to?
"""
import argparse
import re
from urllib.parse import urlparse

import numpy as np
import pandas as pd
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.tree import DecisionTreeClassifier

WORDS = ['login', 'verify', 'secure', 'account', 'update', 'bank', 'confirm', 'free']


def url_features(u):
    host = urlparse(u if '://' in u else 'http://' + u).netloc
    return {'length': len(u), 'digits': sum(c.isdigit() for c in u), 'dots': u.count('.'),
            'hyphens': u.count('-'), 'at_sign': int('@' in u), 'https': int(u.startswith('https')),
            'subdomains': max(host.count('.') - 1, 0), 'ip_host': int(bool(re.fullmatch(r'[\d.:]+', host))),
            'words': sum(w in u.lower() for w in WORDS)}


def synthetic(n=3000, seed=0):
    rng = np.random.default_rng(seed); rows = []
    good = ['example', 'news', 'shop', 'univ', 'library', 'weather']
    for _ in range(n):
        if rng.random() < 0.5:
            u = f"https://www.{rng.choice(good)}.com/{rng.choice(['about','home','page','docs'])}"; lab = 1
        else:
            w = rng.choice(WORDS); d = rng.integers(10, 999)
            u = rng.choice([f"http://{w}-{rng.choice(good)}{d}.xyz/{rng.choice(WORDS)}.php",
                            f"http://192.168.{d % 255}.{d % 7}/{w}", f"https://{w}.{rng.choice(good)}.secure-{d}.top/@x"])
            lab = 0
        rows.append({'URL': u, 'label': lab})
    return pd.DataFrame(rows)   # PhiUSIIL convention: label 1 = legitimate, 0 = phishing


def shortcut_check(X, y):
    hits = []
    for c in X.columns:
        s = cross_val_score(DecisionTreeClassifier(max_depth=3), X[[c]].values, y, cv=3).mean()
        if s > 0.98: hits.append((c, round(float(s), 3)))
    return hits


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--data'); p.add_argument('--given', action='store_true')
    a = p.parse_args()
    if a.data:
        df = pd.read_csv(a.data, low_memory=False).sample(frac=1, random_state=0).head(60000)
    else:
        print('SYNTHETIC SAMPLE: checks your setup only; the numbers are not results. Use --data.')
        df = synthetic()
    X = pd.DataFrame([url_features(u) for u in df['URL']]); y = df['label'].values
    Xa, Xb, ya, yb = train_test_split(X, y, test_size=0.3, random_state=0, stratify=y)
    m = GradientBoostingClassifier(random_state=0).fit(Xa.values, ya)
    print(f'URLs: {len(y)}, accuracy from URL text alone {m.score(Xb.values, yb):.3f}')
    try:
        import shap
        sv = shap.TreeExplainer(m).shap_values(Xb.values[:200])
        print('mean |SHAP| per feature:', {c: round(float(v), 3) for c, v in sorted(zip(X.columns, np.abs(sv).mean(0)), key=lambda t: -t[1])})
        i = int(np.where(yb[:200] == 0)[0][0])
        print('why one phishing URL was flagged:', df['URL'].iloc[Xb.index[i]])
        # label 1 = legitimate, so a negative SHAP value pushes toward phishing
        for c, v in sorted(zip(X.columns, sv[i]), key=lambda t: t[1])[:3]:
            if v < 0: print(f'   {c} = {Xb.iloc[i][c]} pushes toward phishing by {-v:.2f}')
    except ImportError:
        print('pip install shap for per-URL explanations')
    print('shortcut check, URL features:', shortcut_check(X, y) or 'none above 0.98')
    if a.given:
        G = df.select_dtypes('number').drop(columns=['label'])
        print('shortcut check, ready-made features:', shortcut_check(G.fillna(0), y) or 'none above 0.98')
