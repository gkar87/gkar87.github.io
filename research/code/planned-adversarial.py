"""Starter: attacks a network intrusion detector cannot ignore (realistic adversarial examples).

What it does
  1. Trains a detector on a flow table.
  2. Attacks each detected attack flow with a simple black-box search that nudges features
     until the detector says benign.
  3. Repeats the attack twice: once allowed to change any feature, once only the features
     an attacker really controls (for example packet sizes and timing, not the destination's
     replies), with values kept in their valid range.
  4. Reports evasion rate and how far the flows had to move.

Real data: CIC-IDS2017 (https://www.unb.ca/cic/datasets/ids-2017.html). For stronger attacks,
use the Adversarial Robustness Toolbox (https://github.com/Trusted-AI/adversarial-robustness-toolbox).
  python planned-adversarial.py --data flows.csv --label label --controllable "fwd_pkt_len_mean,flow_iat_mean"
Without --data the script uses a synthetic table; the numbers only check your setup.

First open questions to settle in weeks 1-2
  - Which columns of your dataset can an attacker change without breaking the attack?
  - How much lower is evasion when only those columns may move?
"""
import argparse
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split


def synthetic(n=6000, seed=0):
    rng = np.random.default_rng(seed)
    y = rng.integers(0, 2, n)
    df = pd.DataFrame({
        'fwd_pkt_len_mean': rng.normal(300 + 200 * y, 120, n).clip(40, 1500),
        'flow_iat_mean': rng.exponential(50 - 30 * y, n),
        'bwd_pkt_len_mean': rng.normal(500 - 250 * y, 150, n).clip(40, 1500),   # server replies
        'syn_flag_count': rng.poisson(1 + 3 * y, n),
        'label': y})
    return df


def attack(model, x, cols, lo, hi, steps=200, seed=0):
    """Random search around x, growing the step size; keeps the closest candidate the
    detector calls benign. All candidates are scored in one batch."""
    rng = np.random.default_rng(seed)
    span = hi - lo
    scale = 0.05 * (1 + np.arange(steps) / 20)[:, None]
    cand = np.repeat(x[None], steps, 0)
    cand[:, cols] += rng.normal(0, 1, (steps, len(cols))) * scale * span[cols]
    cand = np.clip(cand, lo, hi)
    ok = model.predict(cand) == 0
    if not ok.any():
        return None
    dist = np.linalg.norm((cand[ok] - x) / span, axis=1)
    return cand[ok][dist.argmin()], dist.min()


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--data'); p.add_argument('--label', default='label')
    p.add_argument('--controllable', default='fwd_pkt_len_mean,flow_iat_mean')
    a = p.parse_args()
    if a.data:
        df = pd.read_csv(a.data)
    else:
        print('SYNTHETIC SAMPLE: checks your setup only; the numbers are not results. Use --data.')
        df = synthetic()
    y = df[a.label]; X = df.drop(columns=[a.label]).select_dtypes('number').fillna(0)
    Xa, Xb, ya, yb = train_test_split(X, y, test_size=0.3, random_state=0, stratify=y)
    m = RandomForestClassifier(n_estimators=100, random_state=0).fit(Xa.values, ya)
    print(f'detector accuracy {m.score(Xb.values, yb):.3f}')
    lo, hi = Xa.min().values, Xa.max().values
    targets = Xb[(yb == 1) & (m.predict(Xb.values) == 1)].head(60).values
    ctrl = [X.columns.get_loc(c) for c in a.controllable.split(',') if c in X.columns]
    for name, cols in (('any feature', list(range(X.shape[1]))), ('attacker-controlled only', ctrl)):
        res = [attack(m, x, cols, lo, hi) for x in targets]
        ok = [r for r in res if r is not None]
        dist = np.mean([r[1] for r in ok]) if ok else float('nan')
        print(f'{name:>25}: evasion {len(ok) / len(res):.2f}, mean normalized change {dist:.2f}')
