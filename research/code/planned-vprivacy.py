"""Starter: vehicle location privacy (who can be found from their trips).

What it does
  1. Loads GPS points per user (or makes synthetic users with home and work places).
  2. Guesses each user's home as the most common place at night.
  3. Adds Laplace noise to every point (as a simple privacy defense) at several strengths.
  4. Reports how many homes are still found within 200 m, and how much a simple
     traffic statistic (points per grid cell) is distorted.

Real data: GeoLife (https://www.microsoft.com/en-us/download/details.aspx?id=52367).
GeoLife has no home labels, so use the night-time reference location of the clean data as
the stand-in for home, as the project page explains. CSV columns: user, time (ISO), lat, lon
  python planned-vprivacy.py --data points.csv
For proper differential privacy mechanisms use OpenDP (https://opendp.org/).
Without --data the script uses synthetic users; the numbers only check your setup.

First open questions to settle in weeks 1-2
  - How many nights of data does the home guess need?
  - At what noise level does the traffic statistic become useless?
"""
import argparse
import numpy as np
import pandas as pd


def synthetic(users=60, days=10, seed=0):
    rng = np.random.default_rng(seed)
    rows = []
    for u in range(users):
        home, work = rng.uniform(0, 20000, 2), rng.uniform(0, 20000, 2)
        for d in range(days):
            for h in range(24):
                place = home if (h < 7 or h > 19) else (work if 9 <= h <= 17 else (home + work) / 2)
                for _ in range(3):
                    x, y = place + rng.normal(0, 30, 2)
                    rows.append((u, pd.Timestamp('2026-01-01') + pd.Timedelta(days=d, hours=h), x, y))
    return pd.DataFrame(rows, columns=['user', 'time', 'x', 'y'])


def to_xy(df):
    if 'x' in df:
        return df
    lat0 = np.deg2rad(df.lat.mean())
    df = df.copy(); df['x'] = df.lon * 111320 * np.cos(lat0); df['y'] = df.lat * 110540
    return df


def home_guess(df, cell=100):
    night = df[(df.time.dt.hour < 6) | (df.time.dt.hour >= 22)]
    key = (night.x // cell).astype(int).astype(str) + '_' + (night.y // cell).astype(int).astype(str)
    out = {}
    for u, g in night.assign(k=key).groupby('user'):
        top = g.k.value_counts().index[0]
        sel = g[g.k == top]
        out[u] = (sel.x.median(), sel.y.median())
    return out


def grid_counts(df, cell=1000):
    return df.groupby([(df.x // cell).astype(int), (df.y // cell).astype(int)]).size()


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--data'); a = p.parse_args()
    if a.data:
        df = pd.read_csv(a.data, parse_dates=['time'])
    else:
        print('SYNTHETIC SAMPLE: checks your setup only; the numbers are not results. Use --data.')
        df = synthetic()
    df = to_xy(df)
    truth, base = home_guess(df), grid_counts(df)
    rng = np.random.default_rng(1)
    for b in (0, 50, 200, 1000):
        noisy = df.copy()
        if b:
            noisy['x'] += rng.laplace(0, b, len(df)); noisy['y'] += rng.laplace(0, b, len(df))
        guess = home_guess(noisy)
        found = np.mean([np.hypot(*np.subtract(guess[u], truth[u])) < 200 for u in truth])
        nc = grid_counts(noisy).reindex(base.index, fill_value=0)
        err = (np.abs(nc - base).sum() / base.sum())
        print(f'Laplace scale {b:>4} m: homes found within 200 m {found:.2f}, traffic-count error {err:.2f}')
