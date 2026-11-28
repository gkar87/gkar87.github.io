"""Starter: what gives a device away? (explaining an IoT device classifier).

What it does
  1. Loads per-flow traffic features with a device label (or makes a synthetic sample).
  2. Trains a random forest to name the device type from one flow.
  3. Explains it with SHAP: which features identify each device.
  4. Runs a shortcut check: drops identifier-like columns (addresses, ports, server names)
     and measures how much accuracy falls. A big fall means the model learned the network,
     not the device's behavior, and will not carry over to another home.

Real data: UNSW IoT traffic traces (Sivanathan et al., IEEE TMC 2019).
https://iotanalytics.unsw.edu.au/iottraces.html
The traces are pcap files. Turn them into one row per flow first (for example with
CICFlowMeter or a short scapy script), add a 'device' column from the MAC address list on the
dataset page, and drop the MAC column itself.
  python planned-xai-iot.py --data flows.csv --label device
Without --data the script uses a synthetic sample; the numbers only check your setup.

First open questions to settle in weeks 1-2
  - Which features identify a device once addresses and server names are removed?
  - Do the explanations stay the same for a device recorded in a different month?
"""
import argparse

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

ID_LIKE = ('ip', 'port', 'mac', 'dns', 'host', 'server', 'addr')


def synthetic(n=2400, seed=0):
    rng = np.random.default_rng(seed)
    dev = {'camera': (1200, 0.03, 443), 'plug': (120, 30.0, 8883), 'speaker': (600, 2.0, 443), 'hub': (300, 5.0, 1883)}
    rows = []
    for _ in range(n):
        d = rng.choice(list(dev)); size, gap, port = dev[d]
        rows.append({'mean_pkt_bytes': rng.normal(size, size * 0.15), 'mean_gap_s': rng.exponential(gap),
                     'pkts': rng.poisson(40 if d == 'camera' else 8) + 1, 'up_down_ratio': rng.normal(1.5 if d == 'speaker' else 0.5, 0.2),
                     'dst_port': port, 'dst_ip_last_octet': 10 + 40 * list(dev).index(d), 'device': d})
    return pd.DataFrame(rows)


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--data'); p.add_argument('--label', default='device')
    a = p.parse_args()
    if a.data:
        df = pd.read_csv(a.data)
    else:
        print('SYNTHETIC SAMPLE: checks your setup only; the numbers are not results. Use --data.')
        df = synthetic()
    y = df[a.label].values; X = df.drop(columns=[a.label]).select_dtypes('number').fillna(0)
    Xa, Xb, ya, yb = train_test_split(X, y, test_size=0.3, random_state=0, stratify=y)
    m = RandomForestClassifier(200, random_state=0).fit(Xa.values, ya)
    print(f'flows: {len(y)}, devices: {len(set(y))}, accuracy with all features {m.score(Xb.values, yb):.3f}')
    try:
        import shap
        sv = np.asarray(shap.TreeExplainer(m).shap_values(Xb.values[:300]))
        if sv.ndim == 3 and sv.shape[0] != len(m.classes_): sv = np.moveaxis(sv, -1, 0)   # (class, sample, feature)
        for k, c in enumerate(m.classes_[:6]):
            top = np.argsort(-np.abs(sv[k]).mean(0))[:3]
            print(f'{c}: identified mostly by {[X.columns[i] for i in top]}')
    except ImportError:
        print('pip install shap for per-device explanations')
    ids = [c for c in X.columns if any(t in c.lower() for t in ID_LIKE)]
    if ids:
        keep = [c for c in X.columns if c not in ids]
        m2 = RandomForestClassifier(200, random_state=0).fit(Xa[keep].values, ya)
        print(f'shortcut check: without {ids} accuracy is {m2.score(Xb[keep].values, yb):.3f}')
