"""Starter: which gates matter? (explaining a quantum circuit with Shapley values).

What it does
  1. Simulates a small variational quantum classifier in plain numpy (4 qubits, no quantum
     library needed): angle encoding, then layers of RY rotations and a CNOT ring.
  2. Trains it on two iris classes (built into scikit-learn, no download).
  3. Treats every gate after the encoding as a player and estimates its Shapley value by
     Monte Carlo: a gate that is "absent" is replaced by doing nothing (the identity).
     The value of a set of gates is the test accuracy of the circuit with only those gates.
  4. Saves a bar chart of the gate values (quantum_gate_shapley.png) and checks the sum.

This follows the idea in Heese et al., "Explaining quantum circuits with Shapley values",
Quantum Machine Intelligence 2025 (https://doi.org/10.1007/s42484-025-00254-8). It is a
small re-implementation for learning, not their code; compare with their results before
drawing conclusions.
  python planned-xai-quantum.py --layers 2 --perms 200
Iris is real data, but four flowers' worth of qubits is a toy: the numbers check your setup
and show the method; they are not research results yet.

First open questions to settle in weeks 1-2
  - Are the CNOT (entangling) gates worth anything here, or do single-qubit rotations do it all?
  - Does the ranking stay the same with another value function (loss instead of accuracy)
    or another random start?
"""
import argparse

import numpy as np
from scipy.optimize import minimize
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

N = 4
Z0 = np.array([1 if (k >> (N - 1)) & 1 == 0 else -1 for k in range(2 ** N)])


def apply_1q(state, U, q):
    s = state.reshape([2] * N); s = np.moveaxis(np.tensordot(U, np.moveaxis(s, q, 0), axes=1), 0, q)
    return s.reshape(-1)


def apply_cnot(state, c, t):
    s = state.reshape([2] * N).copy(); idx = [slice(None)] * N; idx[c] = 1
    sub = s[tuple(idx)]; ax = t if t < c else t - 1
    s[tuple(idx)] = np.flip(sub, axis=ax); return s.reshape(-1)


def ry(a):
    c, s = np.cos(a / 2), np.sin(a / 2); return np.array([[c, -s], [s, c]])


def gates(layers):
    g = []
    for l in range(layers):
        g += [('RY', q, l * N + q) for q in range(N)] + [('CNOT', q, (q + 1) % N) for q in range(N)]
    return g


def run(x, theta, G, on):
    st = np.zeros(2 ** N); st[0] = 1
    for q in range(N): st = apply_1q(st, ry(x[q]), q)
    for k, (kind, a, b) in enumerate(G):
        if not on[k]: continue
        st = apply_1q(st, ry(theta[b]), a) if kind == 'RY' else apply_cnot(st, a, b)
    return float(np.sum(Z0 * np.abs(st) ** 2))     # expectation of Z on qubit 0, in [-1, 1]


def accuracy(X, y, theta, G, on):
    return float(np.mean([(run(x, theta, G, on) < 0) == t for x, t in zip(X, y)]))


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--layers', type=int, default=2)
    p.add_argument('--perms', type=int, default=200); p.add_argument('--seed', type=int, default=0)
    a = p.parse_args(); rng = np.random.default_rng(a.seed)
    X, y = load_iris(return_X_y=True); keep = y > 0; X, y = X[keep], (y[keep] == 2)
    X = np.pi * (X - X.min(0)) / (X.max(0) - X.min(0))
    Xa, Xb, ya, yb = train_test_split(X, y, test_size=0.4, random_state=a.seed, stratify=y)
    G = gates(a.layers); full = np.ones(len(G), bool)
    loss = lambda th: np.mean([(run(x, th, G, full) - (-1 if t else 1)) ** 2 for x, t in zip(Xa, ya)])
    th = minimize(loss, rng.uniform(0, 2 * np.pi, a.layers * N), method='COBYLA', options={'maxiter': 300}).x
    v_full, v_empty = accuracy(Xb, yb, th, G, full), accuracy(Xb, yb, th, G, ~full)
    print(f'iris versicolor vs virginica, {N} qubits, {len(G)} gates: test accuracy {v_full:.3f} (no gates: {v_empty:.3f})')
    phi = np.zeros(len(G))
    for _ in range(a.perms):
        on = np.zeros(len(G), bool); prev = v_empty
        for k in rng.permutation(len(G)):
            on[k] = True; cur = accuracy(Xb, yb, th, G, on); phi[k] += cur - prev; prev = cur
    phi /= a.perms
    labels = [f'RY q{g[1]} L{g[2] // N}' if g[0] == 'RY' else f'CNOT {g[1]}>{g[2]}' for g in G]
    for k in np.argsort(-np.abs(phi))[:5]: print(f'   {labels[k]:<12} {phi[k]:+.3f}')
    print(f'check: sum of values {phi.sum():+.3f} equals full minus empty {v_full - v_empty:+.3f}')
    try:
        import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
        plt.figure(figsize=(8, 3)); plt.bar(labels, phi); plt.xticks(rotation=60, ha='right'); plt.ylabel('Shapley value')
        plt.tight_layout(); plt.savefig('quantum_gate_shapley.png', dpi=120); print('saved quantum_gate_shapley.png')
    except ImportError:
        pass
