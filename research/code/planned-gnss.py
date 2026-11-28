"""Starter: catching GNSS spoofing with the car's own sensors.

What it does
  1. Loads a drive with GNSS position and vehicle speed + yaw rate (or makes a synthetic one).
  2. In 10-second windows, compares GNSS displacement with the displacement from speed and yaw rate.
  3. Injects a slow spoofing drift into the GNSS track.
  4. Runs a CUSUM detector on that mismatch and reports detection delay
     and false alarms on the clean drive.

Real data: comma2k19 (https://github.com/commaai/comma2k19) has raw GNSS and CAN, including
wheel speeds and steering. Export one segment to a CSV with columns
  t (s), x (m, east), y (m, north), speed (m/s), yaw_rate (rad/s)
and run:  python planned-gnss.py --data drive.csv
Without --data the script uses a synthetic drive so you can check your setup;
those numbers are not results.

First open questions to settle in weeks 1-2
  - How fast does dead-reckoning error grow on a real drive, per minute and per km?
  - Which drift rate is the slowest one this detector catches within 30 s?
"""
import argparse
import numpy as np
import pandas as pd


def synthetic_drive(n=3000, dt=0.1, seed=0):
    rng = np.random.default_rng(seed)
    t = np.arange(n) * dt
    speed = 15 + 2 * np.sin(t / 20) + rng.normal(0, 0.2, n)
    yaw = 0.02 * np.sin(t / 15) + rng.normal(0, 0.003, n)
    hdg = np.cumsum(yaw) * dt
    x = np.cumsum(speed * np.cos(hdg)) * dt + rng.normal(0, 1.5, n)
    y = np.cumsum(speed * np.sin(hdg)) * dt + rng.normal(0, 1.5, n)
    return pd.DataFrame(dict(t=t, x=x, y=y, speed=speed, yaw_rate=yaw))


def window_gaps(df, window=10.0):
    """For each window, compare how far GNSS says the car moved with how far
    speed and yaw rate say it moved. Spoofing drift shows up as a growing mismatch."""
    t, v, w = df.t.values, df.speed.values, df.yaw_rate.values
    dt = np.diff(t, prepend=t[0])
    gx, gy = df.x.values, df.y.values
    j = min(np.searchsorted(t, t[0] + window), len(t) - 1)
    # initial heading from the first window of GNSS, minus the turning done inside it
    hdg = np.arctan2(gy[j] - gy[0], gx[j] - gx[0]) - np.sum(w[:j] * dt[:j]) / 2 + np.cumsum(w * dt)
    vx, vy = v * np.cos(hdg), v * np.sin(hdg)
    edges = np.searchsorted(t, np.arange(t[0], t[-1], window))
    gaps, ends = [], []
    for a, b in zip(edges[:-1], edges[1:]):
        drx, dry = np.sum(vx[a + 1:b + 1] * dt[a + 1:b + 1]), np.sum(vy[a + 1:b + 1] * dt[a + 1:b + 1])
        gaps.append(np.hypot((gx[b] - gx[a]) - drx, (gy[b] - gy[a]) - dry))
        ends.append(t[b])
    return np.array(gaps), np.array(ends)


def cusum(gap, k, h):
    s, alarms = 0.0, np.zeros(len(gap), bool)
    for i, g in enumerate(gap):
        s = max(0.0, s + g - k)
        alarms[i] = s > h
    return alarms


def run(df, start_frac=0.5, drift=0.5, k=None, h=None):
    clean_gap, _ = window_gaps(df)
    # CUSUM settings from the clean drive: allowance half a standard deviation above
    # the mean gap, alarm at four standard deviations of accumulated excess
    k = k if k is not None else clean_gap.mean() + 0.5 * clean_gap.std()
    h = h if h is not None else 4 * clean_gap.std()
    att = df.copy()
    i0 = int(len(df) * start_frac)
    t0 = att.t.values[i0]
    att.loc[i0:, 'x'] += drift * (att.t[i0:] - t0)  # spoofer drifts the fix east at `drift` m/s
    gap, ends = window_gaps(att)
    fa = cusum(clean_gap, k, h).mean()
    alarm = cusum(gap, k, h) & (ends > t0)
    delay = (ends[alarm][0] - t0) if alarm.any() else None
    return fa, delay, k


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--data')
    p.add_argument('--drift', type=float, default=0.5, help='spoofing drift in m/s')
    a = p.parse_args()
    if a.data:
        df = pd.read_csv(a.data)
    else:
        print('SYNTHETIC SAMPLE: checks your setup only; the numbers are not results. Use --data.')
        df = synthetic_drive()
    for drift in (a.drift, a.drift / 2, a.drift / 5):
        fa, delay, k = run(df, drift=drift)
        print(f'drift {drift:.2f} m/s: false-alarm share on clean drive {fa:.3f}, '
              f'detection delay {"not detected" if delay is None else f"{delay:.1f} s"}')
