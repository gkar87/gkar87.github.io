"""Starter: who is driving? (explaining a driver-identification model).

What it does
  1. Loads in-car signals logged at 1 Hz (or makes a synthetic sample of four drivers).
  2. Cuts each trip into 60-second windows and summarizes every signal (mean, spread, range).
  3. Trains a random forest to name the driver from one window.
  4. Explains it two ways: permutation importance for the whole model, and which signals
     each driver is recognized by (one-vs-rest importance).
  5. Runs a privacy check: how well does the model do with only the signals an insurance
     dongle would see (speed and engine signals, no pedal or steering data)?

Real data: HCRL driving dataset (Kwak, Woo, Kim, PST 2016; 10 drivers A-J, 51 OBD-II
features at 1 Hz; academic use, cite the paper).
https://sites.google.com/hksecurity.net/hcrl/Datasets/driving-dataset
The CSV has one row per second and a 'Class' column with the driver letter.
  python planned-xai-driver.py --data driving.csv --label Class
Without --data the script uses a synthetic sample; the numbers only check your setup.

First open questions to settle in weeks 1-2
  - Is the driver recognized by habits (pedals, steering) or by the route and the car's state?
  - Do the explanations stay the same when you train on one week and test on another?
"""
import argparse

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance

WIN = 60
DONGLE = ['speed', 'engine_rpm', 'coolant_temp']   # rename to the real column names


def synthetic(n_drivers=4, secs=3600, seed=0):
    rng = np.random.default_rng(seed); rows = []
    for d in range(n_drivers):
        aggr = 0.6 + 0.3 * d; brake = 0.2 + 0.15 * (3 - d)
        for t in range(secs):
            sp = 50 + 20 * np.sin(t / 200 + d) + rng.normal(0, 3)
            rows.append({'speed': sp, 'engine_rpm': 1500 + 25 * sp + rng.normal(0, 80),
                         'coolant_temp': 85 + rng.normal(0, 1),
                         'throttle': np.clip(aggr * 30 + rng.normal(0, 8 * aggr), 0, 100),
                         'brake_pressure': np.clip(rng.normal(brake * 10, 3), 0, None),
                         'steering_angle': rng.normal(0, 5 + 3 * d), 'Class': 'ABCD'[d]})
    return pd.DataFrame(rows)


def windows(df, label):
    num = df.drop(columns=[label]).select_dtypes('number').columns
    feats, ys = [], []
    for drv, g in df.groupby(label):
        for s in range(0, len(g) - WIN + 1, WIN):
            w = g.iloc[s:s + WIN][num]
            f = pd.concat([w.mean().add_suffix('_mean'), w.std().add_suffix('_std'),
                           (w.max() - w.min()).add_suffix('_range')])
            feats.append(f); ys.append(drv)
    return pd.DataFrame(feats).fillna(0), np.array(ys)


def split(X, y, frac=0.7):
    # split in time within each driver, so neighbouring windows never sit on both sides
    tr = np.zeros(len(y), bool)
    for d in np.unique(y):
        idx = np.where(y == d)[0]; tr[idx[:int(frac * len(idx))]] = True
    return X[tr], X[~tr], y[tr], y[~tr]


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--data'); p.add_argument('--label', default='Class')
    a = p.parse_args()
    if a.data:
        df = pd.read_csv(a.data)
    else:
        print('SYNTHETIC SAMPLE: checks your setup only; the numbers are not results. Use --data.')
        df = synthetic()
    X, y = windows(df, a.label)
    Xa, Xb, ya, yb = split(X, y)
    m = RandomForestClassifier(300, random_state=0, n_jobs=1).fit(Xa.values, ya)
    print(f'windows: {len(y)}, drivers: {len(np.unique(y))}, accuracy {m.score(Xb.values, yb):.3f}')
    pi = permutation_importance(m, Xb.values, yb, n_repeats=5, random_state=0)
    top = np.argsort(-pi.importances_mean)[:6]
    print('top signals overall:', [X.columns[i] for i in top])
    for d in np.unique(y)[:4]:
        r = RandomForestClassifier(100, random_state=0).fit(Xa.values, ya == d)
        best = [X.columns[i] for i in np.argsort(-r.feature_importances_)[:3]]
        print(f'driver {d} recognized mostly by: {best}')
    keep = [c for c in X.columns if any(c.startswith(s) for s in DONGLE)]
    if keep:
        md = RandomForestClassifier(300, random_state=0).fit(Xa[keep].values, ya)
        print(f'privacy check, dongle signals only ({len(keep)} features): accuracy {md.score(Xb[keep].values, yb):.3f}')
