"""Starter: spotting intruders on the car's internal network (CAN).

What it does
  1. Loads a CAN log (timestamp, arbitration ID, label) or makes a synthetic one with an
     injection attack.
  2. Learns, from attack-free traffic, the normal gap between frames of each ID.
  3. Flags frames that arrive much sooner than their ID's normal rhythm, or carry an unseen ID.
  4. Reports detection rate and false alarms.

Real data: HCRL Car-Hacking (https://ocslab.hksecurity.net/Datasets/car-hacking-dataset) or
ROAD (Verma et al., PLOS ONE 2024). Convert a capture to CSV with columns time, id, label
(label 0 normal, 1 injected):
  python planned-can.py --data can.csv
Replay a log on a virtual bus with can-utils (canplayer) to test the detector live.
Without --data the script uses a synthetic log; the numbers only check your setup.

First open questions to settle in weeks 1-2
  - Which attack types does timing alone catch, and which (masquerade) does it miss?
  - How stable is each ID's period across drives and after an ignition cycle?
  - Why are some normal frames right after an injection flagged too, and how would you avoid it?
"""
import argparse
import numpy as np
import pandas as pd


def synthetic(seconds=60, seed=0):
    rng = np.random.default_rng(seed)
    ids = {0x0C1: 0.01, 0x1A0: 0.02, 0x2B0: 0.05, 0x316: 0.1, 0x43F: 0.5}
    rows = []
    for i, per in ids.items():
        t = rng.uniform(0, per)
        while t < seconds:
            rows.append((t, i, 0)); t += per * rng.normal(1, 0.02)
    for t in np.arange(30, 35, 0.003):        # injection: spoofed 0x0C1 frames between real ones
        rows.append((t, 0x0C1, 1))
    for t in np.arange(45, 46, 0.001):        # flooding with a high-priority unseen ID
        rows.append((t, 0x000, 1))
    return pd.DataFrame(rows, columns=['time', 'id', 'label']).sort_values('time').reset_index(drop=True)


def fit_periods(df):
    out = {}
    for i, g in df[df.label == 0].groupby('id'):
        gaps = np.diff(g.time.values)
        if len(gaps) > 5:
            out[i] = np.median(gaps)
    return out


def detect(df, periods, frac=0.5):
    last, flags = {}, np.zeros(len(df), bool)
    for k, (t, i) in enumerate(zip(df.time.values, df.id.values)):
        if i not in periods:
            flags[k] = True
        elif i in last and t - last[i] < frac * periods[i]:
            flags[k] = True
        last[i] = t
    return flags


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--data'); a = p.parse_args()
    if a.data:
        df = pd.read_csv(a.data)
    else:
        print('SYNTHETIC SAMPLE: checks your setup only; the numbers are not results. Use --data.')
        df = synthetic()
    cut = df.time.quantile(0.3)
    periods = fit_periods(df[df.time < cut])
    test = df[df.time >= cut].reset_index(drop=True)
    f = detect(test, periods)
    y = test.label.values.astype(bool)
    print(f'IDs learned: {len(periods)}; test frames: {len(test)}')
    print(f'detection rate {f[y].mean():.3f}, false-alarm rate {f[~y].mean():.4f}')
