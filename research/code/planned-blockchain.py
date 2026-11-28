"""Starter: tamper-evident identity for IoT devices.

What it does
  1. Keeps a tiny hash-chained ledger of device records: device id, credential hash, and a
     traffic fingerprint (mean packet size, mean gap between packets, top destination port).
  2. Shows that editing an old record breaks the chain.
  3. Checks new traffic against the ledger: a cloned device that holds the right credential but
     behaves differently is flagged by its fingerprint.

This is a teaching model, not a blockchain. The project moves it to Hyperledger Fabric
(https://hyperledger-fabric.readthedocs.io/en/latest/) with the record as a smart contract,
and takes fingerprints from real captures with Scapy.
  python planned-blockchain.py

First open questions to settle in weeks 1-2
  - Which fingerprint fields stay stable for a device across days and firmware updates?
  - How many record updates per second does the Fabric test network sustain on a small server?
"""
import hashlib
import json

import numpy as np


def h(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True).encode()).hexdigest()


class Ledger:
    def __init__(self):
        self.blocks = [{'i': 0, 'prev': '0' * 64, 'rec': 'genesis'}]
        self.blocks[0]['hash'] = h({k: v for k, v in self.blocks[0].items()})

    def add(self, rec):
        b = {'i': len(self.blocks), 'prev': self.blocks[-1]['hash'], 'rec': rec}
        b['hash'] = h(b); self.blocks.append(b)

    def valid(self):
        for p, b in zip(self.blocks, self.blocks[1:]):
            body = {k: v for k, v in b.items() if k != 'hash'}
            if b['prev'] != p['hash'] or b['hash'] != h(body):
                return False
        return True

    def lookup(self, dev):
        recs = [b['rec'] for b in self.blocks[1:] if b['rec']['dev'] == dev]
        return recs[-1] if recs else None


def fingerprint(sizes, gaps, ports):
    vals, counts = np.unique(ports, return_counts=True)
    return {'size': round(float(np.mean(sizes)), 1), 'gap': round(float(np.mean(gaps)), 3), 'port': int(vals[counts.argmax()])}


def matches(fp, ref, tol=0.25):
    return fp['port'] == ref['port'] and abs(fp['size'] - ref['size']) <= tol * ref['size'] and abs(fp['gap'] - ref['gap']) <= tol * ref['gap']


if __name__ == '__main__':
    rng = np.random.default_rng(0)
    L = Ledger()
    cam = fingerprint(rng.normal(900, 50, 500), rng.exponential(0.03, 500), [554] * 500)
    L.add({'dev': 'camera-01', 'cred': h('secret-key'), 'fp': cam})
    L.add({'dev': 'plug-07', 'cred': h('other-key'), 'fp': fingerprint(rng.normal(120, 10, 200), rng.exponential(5, 200), [8883] * 200)})
    print('ledger valid:', L.valid())
    L.blocks[1]['rec']['cred'] = h('attacker-key')
    print('after editing an old record, ledger valid:', L.valid())
    L.blocks[1]['rec']['cred'] = h('secret-key')
    ref = L.lookup('camera-01')
    genuine = fingerprint(rng.normal(905, 50, 300), rng.exponential(0.031, 300), [554] * 300)
    clone = fingerprint(rng.normal(300, 80, 300), rng.exponential(0.5, 300), [443] * 300)
    for name, fp in (('genuine camera', genuine), ('clone with the right credential', clone)):
        print(f"{name}: credential ok {h('secret-key') == ref['cred']}, fingerprint matches {matches(fp, ref['fp'])}")
