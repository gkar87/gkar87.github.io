"""Starter: ghost vehicles in V2X (misbehavior detection).

What it does
  1. Loads V2X basic safety messages (sender, time, position, speed) or makes synthetic ones
     where some senders report false positions.
  2. Runs two plausibility checks per message: (a) the position jump since the sender's last
     message must fit its reported speed, (b) the reported speed must be physically possible.
  3. Reports detection and false alarms per attack type.

Real data: VeReMi or VeReMi Extension (https://veremi-dataset.github.io/). Flatten the JSON
logs to CSV with columns sender, time, x, y, speed, attack (0 for honest, else attack type):
  python planned-v2x.py --data bsm.csv
Without --data the script uses synthetic messages; the numbers only check your setup.

First open questions to settle in weeks 1-2
  - Which VeReMi attack types pass both checks, and why?
  - How should the jump tolerance depend on GNSS error and message rate?
"""
import argparse
import numpy as np
import pandas as pd


def synthetic(vehicles=40, steps=100, seed=0):
    rng = np.random.default_rng(seed)
    rows = []
    for v in range(vehicles):
        kind = 0 if v >= 8 else (1 if v < 4 else 2)   # 1 = constant offset position, 2 = random position
        x, y, sp = rng.uniform(0, 1000), rng.uniform(0, 1000), rng.uniform(5, 30)
        hd = rng.uniform(0, 2 * np.pi)
        for k in range(steps):
            x += sp * np.cos(hd) * 0.1; y += sp * np.sin(hd) * 0.1
            rx, ry = x + rng.normal(0, 1.5), y + rng.normal(0, 1.5)
            if kind == 1 and k > 50:
                rx, ry = rx + 250, ry + 150
            if kind == 2 and k > 50:
                rx, ry = rng.uniform(0, 1000), rng.uniform(0, 1000)
            rows.append((v, k * 0.1, rx, ry, sp + rng.normal(0, 0.3), kind if k > 50 else 0))
    return pd.DataFrame(rows, columns=['sender', 'time', 'x', 'y', 'speed', 'attack'])


def check(df, tol=10.0, vmax=70.0):
    df = df.sort_values(['sender', 'time']).copy()
    g = df.groupby('sender')
    dt = g.time.diff(); jump = np.hypot(g.x.diff(), g.y.diff())
    allowed = df.speed.abs() * dt + tol
    df['flag'] = ((jump > allowed) | (df.speed.abs() > vmax)).fillna(False)
    return df


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--data'); a = p.parse_args()
    if a.data:
        df = pd.read_csv(a.data)
    else:
        print('SYNTHETIC SAMPLE: checks your setup only; the numbers are not results. Use --data.')
        df = synthetic()
    r = check(df)
    print(f'false alarms on honest messages: {r[r.attack == 0].flag.mean():.4f}')
    for k, g in r[r.attack != 0].groupby('attack'):
        print(f'attack type {k}: share of messages flagged {g.flag.mean():.3f}')
