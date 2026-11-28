"""Starter: do earbuds, smart speakers and video calls leak what you type?

What it does
  1. Loads a recording of typing (WAV) or makes a synthetic one with key clicks.
  2. Finds each key press with an energy onset detector.
  3. Passes the same audio through a crude "call pipeline" (8 kHz resampling, band-pass and a
     noise gate, like many voice apps) and repeats the detection.
  4. Compares how many presses survive and how sharp each press is (peak-to-background ratio).

Real data: record yourself typing with a phone, earbuds and over a video call, at the same time.
  python planned-acoustic.py --data typing.wav
librosa (https://librosa.org/) gives better onset detection and spectral features for the
next steps. Without --data the script uses a synthetic recording; the numbers only check setup.

First open questions to settle in weeks 1-2
  - Which pipeline stage (resampling, band-pass, noise suppression) removes the most?
  - Do presses that survive still differ by key in their spectrum?
"""
import argparse
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, resample_poly, sosfilt


def synthetic(sr=44100, seconds=10, seed=0):
    rng = np.random.default_rng(seed)
    x = rng.normal(0, 0.003, sr * seconds)
    times = np.sort(rng.uniform(0.5, seconds - 0.5, 40))
    for t in times:
        i = int(t * sr); n = int(0.01 * sr)
        f = rng.uniform(2000, 8000)
        x[i:i + n] += 0.2 * np.exp(-np.arange(n) / (0.002 * sr)) * np.sin(2 * np.pi * f * np.arange(n) / sr)
    return sr, x, times


def onsets(x, sr, win=0.005, k=6.0, refractory=0.08):
    n = int(win * sr); e = np.convolve(x ** 2, np.ones(n) / n, mode='same')
    thr = np.median(e) * k
    idx, last = [], -1e9
    for i in np.where(e > thr)[0]:
        if i - last > refractory * sr:
            idx.append(i); last = i
    ratio = np.median([e[i:i + n].max() for i in idx]) / (np.median(e) + 1e-12) if idx else 0.0
    return np.array(idx) / sr, ratio


def call_pipeline(x, sr):
    y = resample_poly(x, 8000, sr)
    y = sosfilt(butter(4, [300, 3400], 'bandpass', fs=8000, output='sos'), y)
    env = np.convolve(np.abs(y), np.ones(160) / 160, mode='same')   # 20 ms envelope
    gate = np.where(env > 3 * np.median(env), 1.0, 0.1)             # noise gate: quiet parts down 20 dB
    return y * gate, 8000


def match(found, truth, tol=0.03):
    return np.mean([np.any(np.abs(found - t) < tol) for t in truth]) if len(truth) else float('nan')


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--data'); a = p.parse_args()
    if a.data:
        sr, x = wavfile.read(a.data); x = x.astype(float); x = x if x.ndim == 1 else x.mean(1)
        x /= np.abs(x).max() + 1e-12; truth = None
    else:
        print('SYNTHETIC SAMPLE: checks your setup only; the numbers are not results. Use --data.')
        sr, x, truth = synthetic()
    t1, r1 = onsets(x, sr)
    y, sr2 = call_pipeline(x, sr)
    t2, r2 = onsets(y, sr2)
    ref = truth if truth is not None else t1
    print(f'original:  {len(t1)} presses found, {match(t1, ref):.2f} of reference matched, peak/background {r1:.0f}')
    print(f'call path: {len(t2)} presses found, {match(t2, ref):.2f} of reference matched, peak/background {r2:.0f}')
