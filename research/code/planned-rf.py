"""Starter: radio fingerprints that survive the channel (RF fingerprinting).

What it does
  1. Loads IQ recordings per radio (or makes synthetic ones: each radio has its own small
     hardware flaws, IQ imbalance and carrier offset).
  2. Extracts simple features from each burst (IQ imbalance, carrier offset, amplitude stats).
  3. Trains on one recording session and tests on the same session and on a second session
     with a different channel, to show how much the channel hurts.

Real data: ORACLE (https://www.genesys-lab.org/oracle). Save bursts as a .npz with arrays
iq (bursts x samples, complex), radio (labels) and session (labels):
  python planned-rf.py --data bursts.npz
Record your own with GNU Radio (https://wiki.gnuradio.org/). Without --data the script uses
synthetic bursts; the numbers only check your setup.

First open questions to settle in weeks 1-2
  - Which features stay stable across sessions, and which mostly describe the channel?
  - How many bursts per radio does a classifier need before cross-session accuracy levels off?
"""
import argparse
import numpy as np
from sklearn.ensemble import RandomForestClassifier


def synthetic(radios=8, bursts=60, n=512, seed=0):
    rng = np.random.default_rng(seed)
    flaws = [(rng.normal(1, 0.03), rng.normal(0, 0.05), rng.normal(0, 2e-3)) for _ in range(radios)]
    iq, radio, session = [], [], []
    sym = np.exp(1j * np.pi / 2 * rng.integers(0, 4, n))
    for sess in (0, 1):
        ch = rng.normal(1, 0.3) * np.exp(1j * rng.uniform(0, 2 * np.pi))   # channel differs per session
        for r, (gain, phase, cfo) in enumerate(flaws):
            for _ in range(bursts):
                s = sym * np.exp(1j * 2 * np.pi * cfo * np.arange(n))
                s = s.real + 1j * gain * (s.imag * np.cos(phase) + s.real * np.sin(phase))
                s = ch * s * rng.normal(1, 0.05) + rng.normal(0, 0.05, n) + 1j * rng.normal(0, 0.05, n)
                iq.append(s); radio.append(r); session.append(sess)
    return np.array(iq), np.array(radio), np.array(session)


def features(iq):
    f = []
    for s in iq:
        a = np.abs(s); ph = np.unwrap(np.angle(s ** 4)) / 4
        cfo = np.polyfit(np.arange(len(s)), ph, 1)[0]
        i, q = s.real, s.imag
        f.append([np.std(i) / (np.std(q) + 1e-9), np.mean(i * q) / (np.std(i) * np.std(q) + 1e-9),
                  cfo, a.mean(), a.std() / (a.mean() + 1e-9)])
    return np.array(f)


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--data'); a = p.parse_args()
    if a.data:
        d = np.load(a.data); iq, radio, session = d['iq'], d['radio'], d['session']
    else:
        print('SYNTHETIC SAMPLE: checks your setup only; the numbers are not results. Use --data.')
        iq, radio, session = synthetic()
    F = features(iq)
    s0, s1 = np.unique(session)[:2]
    tr = np.where(session == s0)[0]; rng = np.random.default_rng(0); rng.shuffle(tr)
    half = len(tr) // 2
    clf = RandomForestClassifier(n_estimators=200, random_state=0).fit(F[tr[:half]], radio[tr[:half]])
    print(f'same session accuracy:  {clf.score(F[tr[half:]], radio[tr[half:]]):.3f}')
    te = session == s1
    print(f'other session accuracy: {clf.score(F[te], radio[te]):.3f}')
    for k, name in enumerate(['IQ amplitude ratio', 'IQ correlation', 'carrier offset', 'mean amplitude', 'amplitude spread']):
        print(f'  {name:>18}: importance {clf.feature_importances_[k]:.2f}')
