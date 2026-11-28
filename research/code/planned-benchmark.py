"""Starter: leak-free benchmarks for IoT traffic classifiers.

What it does
  1. Loads a flow table (or makes a synthetic one that contains a planted shortcut).
  2. Trains the same classifier with a random split and with a split by capture/time.
  3. Trains one-feature models to flag fields that alone predict the label (shortcut suspects).
  4. Drops the suspects and measures what accuracy is left.

Real data: CICIoT2023 (https://www.unb.ca/cic/datasets/iotdataset-2023.html) or TON_IoT.
Your CSV needs a label column and, for the honest split, a column that orders or groups
captures (a timestamp or a capture/file id):
  python planned-benchmark.py --data flows.csv --label label --group capture_id
Without --data the script uses a synthetic table; the numbers only check your setup.

First open questions to settle in weeks 1-2
  - Which columns of your dataset identify the capture session rather than behavior?
  - How large is the gap between random-split and group-split accuracy on it?
"""
import argparse
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import balanced_accuracy_score
from sklearn.model_selection import GroupShuffleSplit, train_test_split
from sklearn.tree import DecisionTreeClassifier


def synthetic(n=6000, seed=0):
    rng = np.random.default_rng(seed)
    capture = rng.integers(0, 12, n)
    y = (capture % 3 == 0).astype(int)                     # attacks were recorded in some captures
    df = pd.DataFrame({
        'pkt_rate': rng.normal(50 + 15 * y, 25, n),            # weak real signal
        'mean_size': rng.normal(400 - 40 * y, 150, n),
        'syn_ratio': rng.beta(2 + 2 * y, 5, n),
        'ttl': 64 - capture,                                          # shortcut: identifies the capture
        'capture_id': capture, 'label': y})
    return df


def evaluate(X, y, groups, seed=0):
    rf = RandomForestClassifier(n_estimators=150, n_jobs=-1, random_state=seed)
    Xa, Xb, ya, yb = train_test_split(X, y, test_size=0.3, random_state=seed, stratify=y)
    rnd = balanced_accuracy_score(yb, rf.fit(Xa, ya).predict(Xb))
    tr, te = next(GroupShuffleSplit(1, test_size=0.3, random_state=seed).split(X, y, groups))
    grp = balanced_accuracy_score(y.iloc[te], rf.fit(X.iloc[tr], y.iloc[tr]).predict(X.iloc[te]))
    return rnd, grp


def shortcut_suspects(X, y, groups, thresh=0.9):
    out = []
    for c in X.columns:
        Xa, Xb, ya, yb = train_test_split(X[[c]], y, test_size=0.3, random_state=0, stratify=y)
        acc = balanced_accuracy_score(yb, DecisionTreeClassifier(max_depth=6).fit(Xa, ya).predict(Xb))
        # a field that also pins down the capture is suspicious
        gpred = DecisionTreeClassifier(max_depth=8).fit(Xa, groups.loc[Xa.index]).score(Xb, groups.loc[Xb.index])
        out.append((c, acc, gpred))
    return sorted(out, key=lambda r: -r[1]), [c for c, a, g in out if a >= thresh or g >= 0.5]


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--data'); p.add_argument('--label', default='label'); p.add_argument('--group', default='capture_id')
    a = p.parse_args()
    if a.data:
        df = pd.read_csv(a.data)
    else:
        print('SYNTHETIC SAMPLE: checks your setup only; the numbers are not results. Use --data.')
        df = synthetic()
    y, g = df[a.label], df[a.group]
    X = df.drop(columns=[a.label, a.group]).select_dtypes('number').fillna(0)
    rnd, grp = evaluate(X, y, g)
    print(f'all features: random split {rnd:.3f}, split by {a.group} {grp:.3f} (balanced accuracy)')
    table, sus = shortcut_suspects(X, y, g)
    print('one-feature models (feature, label accuracy, capture accuracy):')
    for c, acc, gp in table:
        print(f'  {c:>12}: {acc:.3f}  {gp:.3f}')
    if sus:
        rnd, grp = evaluate(X.drop(columns=sus), y, g)
        print(f'without suspects {sus}: random split {rnd:.3f}, split by {a.group} {grp:.3f}')
