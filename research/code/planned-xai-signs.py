"""Starter: what does a traffic-sign classifier look at?

What it does
  1. Loads traffic-sign images (GTSRB folder layout: one subfolder per class) or makes simple
     synthetic signs, as 32x32 grayscale.
  2. Trains a small classifier (scikit-learn MLP; move to a CNN and Grad-CAM in weeks 3-6).
  3. Draws occlusion heat maps: slide a gray patch over the image and record how much the
     predicted class's probability drops. Saves them to signs_heatmaps.png.
  4. Runs a sanity check (Adebayo et al., NeurIPS 2018): the same maps for a model trained on
     shuffled labels should look different. If they look the same, the maps show the image,
     not the model.

Real data: GTSRB (https://benchmark.ini.rub.de/), Final_Training/Images/<class>/*.ppm
  python planned-xai-signs.py --data GTSRB/Final_Training/Images --classes 0,1,2,13,14
Without --data the script uses synthetic signs; the numbers only check your setup.

First open questions to settle in weeks 1-2
  - Do the maps highlight the symbol inside the sign or the border and background?
  - How different are the maps of the real model and the shuffled-label model?
"""
import argparse
import glob
import os

import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier

S = 32


def synthetic(n=900, seed=0):
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[:S, :S]
    X, y = [], []
    for k in range(n):
        c = k % 3
        img = rng.uniform(0.3, 0.7) + rng.normal(0, 0.05, (S, S))
        cx, cy = S / 2 + rng.normal(0, 1.5, 2)
        ring = np.abs(np.hypot(xx - cx, yy - cy) - 12) < 2
        img[ring] = 0.95
        if c == 0:
            img[(np.abs(yy - cy) < 2) & (np.abs(xx - cx) < 7)] = 0.05       # bar: no entry
        elif c == 1:
            img[(np.abs(xx - cx) < 2) & (np.abs(yy - cy) < 7)] = 0.05       # vertical bar
        else:
            img[np.hypot(xx - cx, yy - cy) < 4] = 0.05                      # dot
        X.append(img.ravel()); y.append(c)
    return np.array(X), np.array(y)


def load(root, classes):
    from PIL import Image
    X, y = [], []
    for c in classes:
        for f in sorted(glob.glob(os.path.join(root, f'{int(c):05d}', '*')))[:600]:
            if f.lower().endswith(('.ppm', '.png', '.jpg')):
                X.append(np.asarray(Image.open(f).convert('L').resize((S, S)), float).ravel() / 255); y.append(int(c))
    return np.array(X), np.array(y)


def occlusion_map(model, x, cls, patch=6, stride=2):
    base = model.predict_proba(x[None])[0][cls]
    img = x.reshape(S, S); heat = np.zeros((S, S)); cnt = np.zeros((S, S))
    for i in range(0, S - patch + 1, stride):
        for j in range(0, S - patch + 1, stride):
            o = img.copy(); o[i:i + patch, j:j + patch] = img.mean()
            d = base - model.predict_proba(o.ravel()[None])[0][cls]
            heat[i:i + patch, j:j + patch] += d; cnt[i:i + patch, j:j + patch] += 1
    return heat / np.maximum(cnt, 1)


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--data'); p.add_argument('--classes', default='0,1,2'); a = p.parse_args()
    if a.data:
        X, y = load(a.data, a.classes.split(','))
    else:
        print('SYNTHETIC SAMPLE: checks your setup only; the numbers are not results. Use --data.')
        X, y = synthetic()
    Xa, Xb, ya, yb = train_test_split(X, y, test_size=0.3, random_state=0, stratify=y)
    real = MLPClassifier((64,), max_iter=400, random_state=0).fit(Xa, ya)
    shuf = MLPClassifier((64,), max_iter=400, random_state=0).fit(Xa, np.random.default_rng(0).permutation(ya))
    print(f'accuracy: real model {real.score(Xb, yb):.3f}, shuffled-label model {shuf.score(Xb, yb):.3f}')
    picks = [np.where(yb == c)[0][0] for c in np.unique(yb)[:4]]
    corr = []
    maps = []
    for i in picks:
        cls = list(real.classes_).index(yb[i])
        m1, m2 = occlusion_map(real, Xb[i], cls), occlusion_map(shuf, Xb[i], cls)
        corr.append(np.corrcoef(m1.ravel(), m2.ravel())[0, 1]); maps.append((Xb[i], m1, m2))
    print('map correlation, real vs shuffled model (low is good):', np.round(corr, 2))
    try:
        import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
        fig, ax = plt.subplots(len(maps), 3, figsize=(6, 2 * len(maps)))
        for r, (x, m1, m2) in enumerate(maps):
            for c, (im, t) in enumerate(((x.reshape(S, S), 'image'), (m1, 'real model'), (m2, 'shuffled labels'))):
                ax[r, c].imshow(im, cmap='gray' if c == 0 else 'magma'); ax[r, c].set_title(t, fontsize=8); ax[r, c].axis('off')
        fig.tight_layout(); fig.savefig('signs_heatmaps.png', dpi=120); print('saved signs_heatmaps.png')
    except ImportError:
        print('pip install matplotlib to save the heat maps')
