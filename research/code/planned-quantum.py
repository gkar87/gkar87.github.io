"""Starter: does a quantum layer really help? (fair benchmarks for quantum intrusion detection)

What it does
  1. Reduces a flow table to 4 features (PCA), the input size of a 4-qubit circuit.
  2. Trains a variational quantum classifier (PennyLane, if installed) and a classical twin
     with about the same number of trainable parameters.
  3. Repeats both over several random splits and reports mean accuracy with a 95% interval,
     not single numbers.

Real data: CIC-IDS2017 or CICIoT2023 (see the project page).
  pip install pennylane
  python planned-quantum.py --data flows.csv --label label
Without --data the script uses a synthetic table; the numbers only check your setup.

First open questions to settle in weeks 1-2
  - With matched parameters and tuning, is there any gap between the two at all?
  - Does removing the entangling gates change the quantum model's accuracy?
"""
import argparse
import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import MinMaxScaler, StandardScaler


def synthetic(n=600, d=10, seed=0):
    rng = np.random.default_rng(seed)
    y = rng.integers(0, 2, n)
    X = rng.normal(0, 1, (n, d)) + np.outer(y, rng.normal(0, 0.8, d))
    df = pd.DataFrame(X, columns=[f'f{i}' for i in range(d)]); df['label'] = y
    return df


def vqc(Xa, ya, Xb, yb, layers=2, entangle=True, epochs=25, seed=0):
    import pennylane as qml
    from pennylane import numpy as pnp
    n = Xa.shape[1]
    dev = qml.device('default.qubit', wires=n)

    @qml.qnode(dev)
    def circuit(w, x):
        qml.AngleEmbedding(x, wires=range(n))
        for l in range(layers):
            for q in range(n):
                qml.RY(w[l, q, 0], wires=q); qml.RZ(w[l, q, 1], wires=q)
            if entangle:
                for q in range(n):
                    qml.CNOT(wires=[q, (q + 1) % n])
        return qml.expval(qml.PauliZ(0))

    rng = np.random.default_rng(seed)
    w = pnp.array(rng.normal(0, 0.1, (layers, n, 2)), requires_grad=True)
    b = pnp.array(0.0, requires_grad=True)
    opt = qml.AdamOptimizer(0.1)
    t = 2 * ya - 1
    for _ in range(epochs):
        idx = rng.choice(len(Xa), 32, replace=False)
        def cost(w, b):
            return sum((circuit(w, Xa[i]) + b - t[i]) ** 2 for i in idx) / len(idx)
        w, b = opt.step(cost, w, b)
    pred = np.array([circuit(w, x) + b for x in Xb]) > 0
    return (pred.astype(int) == yb).mean(), w.size + 1


def ci(v):
    v = np.array(v); return v.mean(), 1.96 * v.std(ddof=1) / np.sqrt(len(v))


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--data'); p.add_argument('--label', default='label'); p.add_argument('--seeds', type=int, default=5)
    a = p.parse_args()
    if a.data:
        df = pd.read_csv(a.data).sample(n=600, random_state=0)
    else:
        print('SYNTHETIC SAMPLE: checks your setup only; the numbers are not results. Use --data.')
        df = synthetic()
    y = df[a.label].values; X = df.drop(columns=[a.label]).select_dtypes('number').fillna(0).values
    res = {'logistic regression (5 params)': [], 'classical twin MLP': [], 'quantum, entangled': [], 'quantum, no entanglement': []}
    try:
        import pennylane  # noqa: F401
        have_q = True
    except ImportError:
        have_q = False; print('pennylane not installed: classical models only.')
    for s in range(a.seeds):
        Xa, Xb, ya, yb = train_test_split(X, y, test_size=0.3, random_state=s, stratify=y)
        pre = PCA(4, random_state=s).fit(StandardScaler().fit_transform(Xa))
        sc = StandardScaler().fit(Xa)
        Za, Zb = pre.transform(sc.transform(Xa)), pre.transform(sc.transform(Xb))
        mm = MinMaxScaler((0, np.pi)).fit(Za); Qa, Qb = mm.transform(Za), np.clip(mm.transform(Zb), 0, np.pi)
        res['logistic regression (5 params)'].append(LogisticRegression().fit(Za, ya).score(Zb, yb))
        # 4 inputs -> 3 hidden -> 1 output has 4*3+3+3+1 = 19 parameters, close to the 17 of the circuit
        res['classical twin MLP'].append(MLPClassifier((3,), max_iter=2000, random_state=s).fit(Za, ya).score(Zb, yb))
        if have_q:
            res['quantum, entangled'].append(vqc(Qa, ya, Qb, yb, seed=s)[0])
            res['quantum, no entanglement'].append(vqc(Qa, ya, Qb, yb, entangle=False, seed=s)[0])
    for k, v in res.items():
        if v:
            m, h = ci(v); print(f'{k:>32}: {m:.3f} ± {h:.3f} over {len(v)} splits')
