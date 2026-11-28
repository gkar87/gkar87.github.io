"""Starter: when chargers attack the grid (EV charging security).

What it does
  1. Builds a day of charging load from session records (arrival, departure, energy)
     or synthetic sessions.
  2. Feeds the load into a simple radial feeder model (voltage drop along the line) to
     show voltage at the end of the feeder.
  3. Simulates a coordinated attack: a share of chargers switch on at full power at once,
     and reports the worst voltage and how many minutes fall below 0.95 per unit.

Real data: ACN-Data (https://ev.caltech.edu/dataset). Export sessions to CSV with columns
connectionTime, disconnectTime, kWhDelivered:
  python planned-ev.py --data sessions.csv
Then move the same load into a pandapower test feeder (https://www.pandapower.org/).
Without --data the script uses synthetic sessions; the numbers only check your setup.

First open questions to settle in weeks 1-2
  - What share of chargers must be switched together to push the feeder end below 0.95 pu?
  - Which OCPP messages could start or stop many sessions at once?
"""
import argparse
import numpy as np
import pandas as pd


def synthetic(n=120, seed=0):
    rng = np.random.default_rng(seed)
    arr = pd.Timestamp('2026-03-02') + pd.to_timedelta(rng.normal(9, 1.5, n).clip(6, 14), unit='h')
    dur = pd.to_timedelta(rng.uniform(2, 9, n), unit='h')
    return pd.DataFrame(dict(connectionTime=arr, disconnectTime=arr + dur, kWhDelivered=rng.uniform(5, 30, n)))


def load_profile(s, rate_kw=7.2):
    day = pd.date_range(s.connectionTime.min().floor('D'), periods=24 * 60, freq='min')
    load = np.zeros(len(day))
    for _, r in s.iterrows():
        hours = r.kWhDelivered / rate_kw
        start = day.searchsorted(r.connectionTime)
        end = min(start + int(hours * 60), day.searchsorted(r.disconnectTime), len(day))
        load[start:end] += rate_kw
    return day, load


def feeder_voltage(load_kw, base_kw=400, sections=10, r_pu=9e-6):
    """End-of-feeder voltage for load spread evenly along a radial line (per unit)."""
    total = base_kw + load_kw
    per = total / sections
    drop = sum(r_pu * per * (sections - k) for k in range(sections))  # r_pu: per-unit drop per kW per section (illustrative)
    return 1.0 - drop


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--data'); a = p.parse_args()
    if a.data:
        s = pd.read_csv(a.data, parse_dates=['connectionTime', 'disconnectTime'])
    else:
        print('SYNTHETIC SAMPLE: checks your setup only; the numbers are not results. Use --data.')
        s = synthetic()
    day, load = load_profile(s)
    v = feeder_voltage(load)
    print(f'normal day: peak charging {load.max():.0f} kW, lowest voltage {v.min():.3f} pu, '
          f'minutes below 0.95 pu {(v < 0.95).sum()}')
    n = len(s)
    for share in (0.25, 0.5, 1.0):
        att = load.copy()
        t0 = 18 * 60  # attack at 18:00 for 30 minutes, on top of normal load
        att[t0:t0 + 30] += share * n * 7.2
        va = feeder_voltage(att)
        print(f'{share:.0%} of chargers switched on together: lowest voltage {va.min():.3f} pu, '
              f'minutes below 0.95 pu {(va < 0.95).sum()}')
