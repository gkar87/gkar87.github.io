"""Starter: what encrypted traffic still reveals.

What it does
  1. Turns each flow into packet-size, timing and direction features (no payload).
  2. Trains a classifier for the application or category.
  3. Applies a padding defense (round every packet up to a bucket size) and measures
     how much accuracy it removes and how many extra bytes it costs.

Real data: ISCX VPN-nonVPN (https://www.unb.ca/cic/datasets/vpn.html). Your CSV needs one
row per packet with columns flow_id, size (bytes, negative for server-to-client), time (s),
and a label per flow:
  python planned-encrypted.py --data packets.csv
Without --data the script makes synthetic flows; the numbers only check your setup.

First open questions to settle in weeks 1-2
  - Which feature group (sizes, timing, direction) carries most of the accuracy?
  - Which bucket size halves accuracy, and at what byte overhead?
"""
import argparse
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score


def synthetic(flows=600, seed=0):
    rng = np.random.default_rng(seed)
    apps = {'video': (1200, 0.01, 0.9), 'chat': (180, 0.5, 0.5), 'web': (700, 0.05, 0.7), 'voip': (160, 0.02, 0.5)}
    rows = []
    for f in range(flows):
        app = list(apps)[f % 4]; size, gap, down = apps[app]
        n = rng.integers(20, 80); t = 0.0
        for _ in range(n):
            t += rng.exponential(gap)
            s = int(np.clip(rng.normal(size, size * 0.3), 40, 1500))
            rows.append((f, s if rng.random() > down else -s, t, app))
    return pd.DataFrame(rows, columns=['flow_id', 'size', 'time', 'label'])


def features(pk):
    out = []
    for fid, g in pk.groupby('flow_id'):
        s = g['size'].values; a = np.abs(s); t = g['time'].values
        iat = np.diff(t) if len(t) > 1 else np.array([0.0])
        out.append(dict(flow_id=fid, label=g['label'].iloc[0], n=len(s), bytes=a.sum(), mean=a.mean(), std=a.std(),
                        p90=np.percentile(a, 90), down=(s < 0).mean(), iat_mean=iat.mean(), iat_std=iat.std()))
    return pd.DataFrame(out)


def pad(pk, bucket):
    q = pk.copy(); a = np.abs(q['size']); padded = np.minimum(np.ceil(a / bucket) * bucket, 1500)
    q['size'] = np.sign(q['size']) * padded
    return q, padded.sum() / a.sum() - 1


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--data'); a = p.parse_args()
    if a.data:
        pk = pd.read_csv(a.data)
    else:
        print('SYNTHETIC SAMPLE: checks your setup only; the numbers are not results. Use --data.')
        pk = synthetic()
    clf = RandomForestClassifier(n_estimators=150, random_state=0, n_jobs=-1)
    for bucket in (1, 256, 512, 1500):
        q, overhead = pad(pk, bucket) if bucket > 1 else (pk, 0.0)
        F = features(q)
        acc = cross_val_score(clf, F.drop(columns=['flow_id', 'label']), F['label'], cv=5).mean()
        print(f'pad to {bucket:>4} bytes: accuracy {acc:.3f}, byte overhead {overhead:+.0%}')
