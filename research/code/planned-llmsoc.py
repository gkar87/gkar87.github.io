"""Starter: can a language model help a security team triage alerts?

What it does
  1. Loads alerts with a severity, a rule name, a host and a ground-truth label saying whether
     the alert belongs to a real incident (or makes synthetic ones).
  2. Ranks alerts three ways: by severity alone, by severity plus simple context (how many
     other alerts the same host raised in the last hour), and by your own scorer, which is
     where the language model with retrieved context goes later.
  3. Reports how many real incidents land in the top 5 and top 20 of each ranking.

Real data: Boss of the SOC v3 (https://github.com/splunk/botsv3). Label twenty or more alerts
by hand with MITRE ATT&CK techniques (https://attack.mitre.org/) so the labels are consistent.
CSV columns: time, host, rule, severity (1-10), incident (0/1):
  python planned-llmsoc.py --data alerts.csv
Without --data the script uses synthetic alerts; the numbers only check your setup.

First open questions to settle in weeks 1-2
  - Which context (host history, asset value, rule precision) moves real incidents up most?
  - What would a language model need to see to beat the context baseline?
"""
import argparse
import numpy as np
import pandas as pd


def synthetic(n=400, seed=0):
    rng = np.random.default_rng(seed)
    hosts = [f'host{i}' for i in range(40)]
    t = pd.Timestamp('2026-05-01') + pd.to_timedelta(np.sort(rng.uniform(0, 48, n)), unit='h')
    df = pd.DataFrame(dict(time=t, host=rng.choice(hosts, n), rule=rng.choice(['scan', 'login_fail', 'malware', 'dns_tunnel', 'priv_esc'], n),
                           severity=rng.integers(1, 11, n), incident=0))
    bursts = []
    for h in rng.choice(hosts, 4, replace=False):            # four real incidents: a short burst on one host
        start = t.min() + pd.Timedelta(hours=rng.uniform(0, 40))
        k = 6
        bursts.append(pd.DataFrame(dict(time=start + pd.to_timedelta(np.sort(rng.uniform(0, 30, k)), unit='min'), host=h,
                                        rule=rng.choice(['login_fail', 'priv_esc', 'dns_tunnel'], k),
                                        severity=rng.integers(3, 8, k), incident=1)))   # not always high severity
    df = pd.concat([df] + bursts, ignore_index=True)
    return df


def context_score(df, window='1h'):
    df = df.sort_values('time').copy()
    df['burst'] = df.groupby('host', group_keys=False).apply(
        lambda g: g.rolling(window, on='time').severity.count(), include_groups=False)
    return df.severity + 2 * df.burst, df


def my_score(df):
    # Replace this with your scorer, for example a language model that reads the alert plus
    # retrieved context and returns a 1-10 urgency score.
    return df.severity


def report(name, score, y):
    order = np.argsort(-score.values)
    print(f'{name:>22}: incidents in top 5: {int(y.values[order[:5]].sum())}, top 20: {int(y.values[order[:20]].sum())} (of {int(y.sum())})')


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--data'); a = p.parse_args()
    if a.data:
        df = pd.read_csv(a.data, parse_dates=['time'])
    else:
        print('SYNTHETIC SAMPLE: checks your setup only; the numbers are not results. Use --data.')
        df = synthetic()
    cs, df = context_score(df)
    report('severity only', df.severity, df.incident)
    report('severity + host burst', cs, df.incident)
    report('your scorer', my_score(df), df.incident)
