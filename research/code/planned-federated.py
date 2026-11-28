"""Starter: federated intrusion detection that survives a bad participant.

What it does
  1. Splits a flow table across 10 simulated sites (each sees a different mix of traffic).
  2. Trains a logistic-regression detector with federated averaging, in plain NumPy.
  3. Makes one site malicious: it sends a scaled, sign-flipped update.
  4. Compares mean aggregation with coordinate-wise median and trimmed mean.

Real data: CICIoT2023 or TON_IoT. Then move the same experiment to Flower
(https://flower.ai/docs/) for realistic simulation.
  python planned-federated.py --data flows.csv --label label
Without --data the script uses a synthetic table; the numbers only check your setup.

First open questions to settle in weeks 1-2
  - How much does accuracy fall with one attacker under mean, median and trimmed mean?
  - Does the answer change when sites see very different traffic (non-IID)?
"""
import argparse
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


def synthetic(n=10000, d=15, seed=0):
    rng = np.random.default_rng(seed)
    y = rng.integers(0, 2, n)
    X = rng.normal(0, 1, (n, d)) + np.outer(y, rng.normal(0.5, 0.3, d))
    df = pd.DataFrame(X, columns=[f'f{i}' for i in range(d)]); df['label'] = y
    return df


def local_step(w, X, y, lr=0.1, epochs=5):
    for _ in range(epochs):
        p = 1 / (1 + np.exp(-(X @ w)))
        w = w - lr * X.T @ (p - y) / len(y)
    return w


def aggregate(updates, rule):
    U = np.stack(updates)
    if rule == 'mean':
        return U.mean(0)
    if rule == 'median':
        return np.median(U, 0)
    k = max(1, len(U) // 10)
    S = np.sort(U, 0)
    return S[k:-k].mean(0)


def run(X, y, Xt, yt, rule, attacker=True, sites=10, rounds=30, seed=0):
    rng = np.random.default_rng(seed)
    # non-IID split: each site gets a different attack share
    order = np.argsort(y + rng.normal(0, 0.8, len(y)))
    parts = np.array_split(order, sites)
    w = np.zeros(X.shape[1])
    for _ in range(rounds):
        ups = []
        for s, idx in enumerate(parts):
            nw = local_step(w.copy(), X[idx], y[idx])
            if attacker and s == 0:
                nw = w - 10 * (nw - w)
            ups.append(nw)
        w = aggregate(ups, rule)
    return (((Xt @ w) > 0).astype(int) == yt).mean()


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--data'); p.add_argument('--label', default='label')
    a = p.parse_args()
    if a.data:
        df = pd.read_csv(a.data)
    else:
        print('SYNTHETIC SAMPLE: checks your setup only; the numbers are not results. Use --data.')
        df = synthetic()
    y = df[a.label].values.astype(float); X = df.drop(columns=[a.label]).select_dtypes('number').fillna(0).values
    Xa, Xb, ya, yb = train_test_split(X, y, test_size=0.3, random_state=0, stratify=y)
    sc = StandardScaler().fit(Xa); Xa, Xb = sc.transform(Xa), sc.transform(Xb)
    Xa, Xb = np.c_[Xa, np.ones(len(Xa))], np.c_[Xb, np.ones(len(Xb))]
    for rule in ('mean', 'median', 'trimmed'):
        print(f'{rule:>8}: no attacker {run(Xa, ya, Xb, yb, rule, False):.3f}, one attacker {run(Xa, ya, Xb, yb, rule):.3f}')
