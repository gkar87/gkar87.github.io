"""Starter: explanations you can check (explainable intrusion and malware detection).

What it does
  1. Trains a detector on a flow or app-feature table (or a synthetic one with a planted artifact).
  2. Explains each alert with two methods: SHAP (if installed) or a local occlusion score,
     and the detector's global permutation importance.
  3. Runs a deletion test: replace the top-k features of each alert with background values,
     in ranked order and in random order. A faithful explanation makes the score drop faster.
  4. Measures how often the two methods agree on the top-3 features.

Real data: CIC-AndMal2020 (https://www.unb.ca/cic/datasets/andmal2020.html) or CIC-IDS2017.
  python planned-xai.py --data features.csv --label label
Optional: pip install shap  (the script uses it when present).
Without --data the script uses a synthetic table; the numbers only check your setup.

First open questions to settle in weeks 1-2
  - On your detector, does the ranked deletion curve fall clearly faster than random?
  - How often do the methods share a top-3 feature, and on which alerts do they disagree?
"""
import argparse
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.model_selection import train_test_split


def synthetic(n=4000, seed=0):
    rng = np.random.default_rng(seed)
    y = rng.integers(0, 2, n)
    df = pd.DataFrame({f'f{i}': rng.normal(0, 1, n) for i in range(8)})
    df['syn_rate'] = rng.normal(1.2 * y, 1, n)
    df['dst_port_entropy'] = rng.normal(0.8 * y, 1, n)
    df['capture_hour'] = np.where(y == 1, rng.integers(13, 15, n), rng.integers(0, 24, n))  # artifact
    df['label'] = y
    return df


def occlusion(model, X, bg):
    """Local score: how much the attack probability drops when one feature is set to background."""
    base = model.predict_proba(X)[:, 1]
    out = np.zeros(X.shape)
    for j, c in enumerate(X.columns):
        Xo = X.copy(); Xo[c] = bg[c]
        out[:, j] = base - model.predict_proba(Xo)[:, 1]
    return out


def shap_scores(model, X, bgX):
    try:
        import shap
    except ImportError:
        return None
    ex = shap.TreeExplainer(model, bgX)
    sv = ex.shap_values(X, check_additivity=False)
    sv = sv[1] if isinstance(sv, list) else sv
    return sv[..., 1] if sv.ndim == 3 else sv


def deletion_curve(model, X, scores, bg, order='ranked', k_max=6, seed=0):
    rng = np.random.default_rng(seed)
    curve = []
    for k in range(k_max + 1):
        Xd = X.copy().values
        for i in range(len(X)):
            idx = np.argsort(-scores[i])[:k] if order == 'ranked' else rng.permutation(X.shape[1])[:k]
            Xd[i, idx] = bg.values[idx]
        curve.append(model.predict_proba(pd.DataFrame(Xd, columns=X.columns))[:, 1].mean())
    return np.round(curve, 3)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--data'); p.add_argument('--label', default='label')
    a = p.parse_args()
    if a.data:
        df = pd.read_csv(a.data)
    else:
        print('SYNTHETIC SAMPLE: checks your setup only; the numbers are not results. Use --data.')
        df = synthetic()
    y = df[a.label]; X = df.drop(columns=[a.label]).select_dtypes('number').fillna(0)
    Xa, Xb, ya, yb = train_test_split(X, y, test_size=0.3, random_state=0, stratify=y)
    m = RandomForestClassifier(n_estimators=200, n_jobs=-1, random_state=0).fit(Xa, ya)
    print(f'detector accuracy {m.score(Xb, yb):.3f}')
    bg = Xa.median()
    alerts = Xb[m.predict(Xb) == 1].head(200)
    occ = occlusion(m, alerts, bg)
    sh = shap_scores(m, alerts, Xa.sample(min(200, len(Xa)), random_state=0))
    pi = permutation_importance(m, Xb, yb, n_repeats=5, random_state=0, n_jobs=-1)
    print('global permutation importance (top 5):')
    for j in np.argsort(-pi.importances_mean)[:5]:
        print(f'  {X.columns[j]:>18}: {pi.importances_mean[j]:.3f}')
    print('deletion test, mean attack score after removing k features (k=0..6):')
    print('  ranked by occlusion:', deletion_curve(m, alerts, occ, bg))
    print('  random order:       ', deletion_curve(m, alerts, occ, bg, order='random'))
    if sh is not None:
        print('  ranked by SHAP:     ', deletion_curve(m, alerts, sh, bg))
        top = lambda s: [set(np.argsort(-r)[:3]) for r in s]
        agree = np.mean([len(a & b) > 0 for a, b in zip(top(occ), top(sh))])
        print(f'alerts where occlusion and SHAP share a top-3 feature: {agree:.2f}')
    else:
        print('(pip install shap to add SHAP and the agreement check)')
