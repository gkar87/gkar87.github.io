"""Starter: intrusion detection that fits on the device.

What it does
  1. Trains a small neural detector (scikit-learn MLP) on a flow table.
  2. Quantizes its weights to 8-bit integers, as a microcontroller would store them,
     runs the quantized network in NumPy, and compares accuracy and memory.
  3. Repeats for a few network sizes so you can see accuracy per kilobyte.

Real data: TON_IoT network data (https://research.unsw.edu.au/projects/toniot-datasets).
  python planned-tinyml.py --data network.csv --label label
Next step on hardware: export the same model through Edge Impulse or TensorFlow Lite Micro
and measure latency and energy on a board. Without --data the script uses a synthetic table.

First open questions to settle in weeks 1-2
  - How small can the network get before accuracy drops by more than one point?
  - Does 8-bit quantization cost anything at that size?
"""
import argparse
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler


def synthetic(n=8000, d=20, seed=0):
    rng = np.random.default_rng(seed)
    y = rng.integers(0, 2, n)
    X = rng.normal(0, 1, (n, d)) + np.outer(y, rng.normal(0, 0.6, d))
    df = pd.DataFrame(X, columns=[f'f{i}' for i in range(d)]); df['label'] = y
    return df


def quantize(w):
    scale = np.abs(w).max() / 127 if np.abs(w).max() > 0 else 1.0
    return np.round(w / scale).astype(np.int8), scale


def int8_forward(mlp, X):
    h = X
    for i, (W, b) in enumerate(zip(mlp.coefs_, mlp.intercepts_)):
        q, s = quantize(W)
        h = h @ (q.astype(np.float32) * s) + b
        if i < len(mlp.coefs_) - 1:
            h = np.maximum(h, 0)
    return (h.ravel() > 0).astype(int) if h.shape[1] == 1 else h.argmax(1)


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--data'); p.add_argument('--label', default='label')
    a = p.parse_args()
    if a.data:
        df = pd.read_csv(a.data)
    else:
        print('SYNTHETIC SAMPLE: checks your setup only; the numbers are not results. Use --data.')
        df = synthetic()
    y = df[a.label].values; X = df.drop(columns=[a.label]).select_dtypes('number').fillna(0).values
    Xa, Xb, ya, yb = train_test_split(X, y, test_size=0.3, random_state=0, stratify=y)
    sc = StandardScaler().fit(Xa); Xa, Xb = sc.transform(Xa), sc.transform(Xb)
    print('hidden  params  float32 KB  int8 KB  acc float  acc int8')
    for hidden in [(64, 32), (16,), (8,), (4,)]:
        m = MLPClassifier(hidden, max_iter=300, random_state=0).fit(Xa, ya)
        n = sum(W.size + b.size for W, b in zip(m.coefs_, m.intercepts_))
        acc_q = (int8_forward(m, Xb) == yb).mean()
        print(f'{str(hidden):>8} {n:7d} {4 * n / 1024:10.2f} {n / 1024:8.2f} {m.score(Xb, yb):10.3f} {acc_q:9.3f}')
