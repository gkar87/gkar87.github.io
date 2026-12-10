"""Starter: fairness with one knob (what does tuning a fairness setting actually buy?).

What it does
  1. Loads a tabular dataset with a binary label and a binary group column (or makes a
     synthetic sample).
  2. Trains logistic regression with one extra penalty whose mix slides between two goals:
       group parity      the gap in positive rates between the two groups, and
       benefit inequality how unevenly the benefit b = prediction - label + 1 is spread
                          across individuals (generalized entropy index with alpha = 2,
                          Speicher et al., KDD 2018).
     alpha = 0 penalizes only the group gap, alpha = 1 only benefit inequality; lam sets how
     strong the penalty is. This is a small version of the idea in our submitted paper
     (Nepal and Kar, "One knob, two objectives"), not its code.
  3. Sweeps alpha and prints accuracy, the parity gap and benefit inequality on a test split,
     so you can see the two goals pull against each other.
  4. Reliability check: picks a setting on a small validation set many times over, and
     reports how often the setting picked there is not the best one on the test split.

Real data: any CSV with a 0/1 label column and a 0/1 group column, for example the
American Community Survey tasks from the folktables package (Ding, Hardt, Miller, Schmidt,
NeurIPS 2021), saved to CSV with numeric features.
  python planned-fairness.py --data income.csv --label label --group group
Without --data the script uses a synthetic sample; the numbers only check your setup.
Needs only NumPy (and pandas for --data).

First open questions to settle in weeks 1-2
  - On real data, how far apart are the settings that minimize the parity gap and the
    ones that minimize benefit inequality?
  - How small can the validation set get before the setting picked there stops being the
    best one on fresh data?
"""
import argparse

import numpy as np


def synthetic(n=4000, seed=0):
    rng = np.random.default_rng(seed)
    g = (rng.random(n) < 0.35).astype(int)
    x = rng.normal(size=(n, 5))
    x[:, 0] += 0.8 * g                      # one feature carries group information
    z = 1.2 * x[:, 0] - 0.8 * x[:, 1] + 0.5 * x[:, 2] - 0.6 * g + rng.normal(scale=0.8, size=n)
    y = (z > 0).astype(int)
    return x, y, g


def load(path, label, group):
    import pandas as pd
    df = pd.read_csv(path)
    y = df.pop(label).astype(int).values
    g = df[group].astype(int).values
    x = df.select_dtypes('number').values.astype(float)
    return x, y, g


def sig(t):
    return 1 / (1 + np.exp(-np.clip(t, -30, 30)))


def parity_gap(p, g):
    return p[g == 1].mean() - p[g == 0].mean()


def benefit_ge2(p, y):
    b = p - y + 1
    mu = b.mean()
    return ((b / mu) ** 2 - 1).mean() / 2


def train(x, y, g, alpha, lam, steps=600, lr=0.5):
    n = len(y)
    X = np.c_[x, np.ones(n)]
    w = np.zeros(X.shape[1])
    n1, n0 = max((g == 1).sum(), 1), max((g == 0).sum(), 1)
    for _ in range(steps):
        p = sig(X @ w)
        dp = parity_gap(p, g)
        d_par = 2 * dp * np.where(g == 1, 1 / n1, -1 / n0)
        b = p - y + 1
        mu = b.mean()
        d_ge = (b / mu ** 2 - (b ** 2).sum() / (n * mu ** 3)) / n
        gp = lam * ((1 - alpha) * d_par + alpha * d_ge) * p * (1 - p)
        grad = X.T @ ((p - y) / n + gp)
        w -= lr * grad
    return w


def scores(w, x, y, g):
    p = sig(np.c_[x, np.ones(len(y))] @ w)
    return dict(acc=((p > 0.5) == y).mean(), gap=abs(parity_gap(p, g)), ge=benefit_ge2(p, y))


if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('--data'); a.add_argument('--label', default='label'); a.add_argument('--group', default='group')
    a.add_argument('--lam', type=float, default=4.0)
    a = a.parse_args()
    if a.data:
        x, y, g = load(a.data, a.label, a.group)
    else:
        print('SYNTHETIC SAMPLE: checks your setup only; the numbers are not results. Use --data.')
        x, y, g = synthetic()
    x = (x - x.mean(0)) / (x.std(0) + 1e-9)
    rng = np.random.default_rng(1)
    idx = rng.permutation(len(y))
    tr, te = idx[: len(y) // 2], idx[len(y) // 2:]
    print(f'rows {len(y)}, positive share {y.mean():.2f}, group 1 share {g.mean():.2f}')

    alphas = [0, 0.25, 0.5, 0.75, 1]
    print(f'\nlam = {a.lam}: alpha slides the penalty from group parity (0) to benefit inequality (1)')
    print('setting        accuracy  parity gap  benefit inequality')
    base = train(x[tr], y[tr], g[tr], 0, 0)
    s = scores(base, x[te], y[te], g[te])
    print(f'no penalty     {s["acc"]:.3f}     {s["gap"]:.3f}       {s["ge"]:.4f}')
    models = {}
    for al in alphas:
        models[al] = train(x[tr], y[tr], g[tr], al, a.lam)
        s = scores(models[al], x[te], y[te], g[te])
        print(f'alpha = {al:<4}    {s["acc"]:.3f}     {s["gap"]:.3f}       {s["ge"]:.4f}')

    # reliability: pick alpha on a small validation set, compare with the best alpha on the rest
    def goal(s):
        return s['acc'] - s['gap']           # one simple target; change it and see what moves
    rest = te
    best_test = max(alphas, key=lambda al: goal(scores(models[al], x[rest], y[rest], g[rest])))
    print(f'\nbest alpha on the whole test half (accuracy minus parity gap): {best_test}')
    for size in (100, 300, 1000):
        miss = 0
        for r in range(30):
            v = np.random.default_rng(100 + r).choice(rest, size=min(size, len(rest)), replace=False)
            pick = max(alphas, key=lambda al: goal(scores(models[al], x[v], y[v], g[v])))
            miss += pick != best_test
        print(f'validation set of {size:>4}: picked a different alpha in {miss} of 30 draws')
