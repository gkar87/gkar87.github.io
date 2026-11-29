"""Starter: teaching a detector a new road object from a few examples.

What it does
  1. Scores detections the standard way: average precision at an overlap (IoU) of 0.5, per
     class, from COCO-format files. Use it on any detector's output.
  2. Runs a small simulated experiment on what matters in few-shot detection: a frozen
     detector proposes boxes and describes each with a feature vector, and a new class
     ("debris on the road", say) must be learned from K labeled examples. It compares
       - prototype: score each box by its similarity to the mean of the K examples,
       - probe: a small classifier trained on the K examples against old classes and background,
       - prompt: a zero-shot guess of the class, standing in for a text prompt to an
         open-vocabulary model (deliberately a little off, as real prompts are),
       - prompt + shots: the prompt nudged by the K examples.
  3. Repeats each K with different random picks of the K examples, because which examples
     you label changes the result a lot (Wang et al., ICML 2020).

Real data
  Score a detector's predictions (COCO results format) against labels:
     python planned-fewshot.py --gt instances_val.json --pred results.json
  Grounding DINO or OWLv2 give zero-shot predictions; RF-DETR or YOLO fine-tuned on K images
  per class give few-shot ones. Roboflow100-VL and BDD100K are good places to find rare
  classes. Without --gt the script runs the simulation; those numbers are not results.

First open questions to settle in weeks 1-2
  - For your new class, at what K do labeled examples beat a good text prompt?
  - How much does AP change between two different random picks of the same K examples?
"""
import argparse
import json
from collections import defaultdict

import numpy as np


# ------------------------------------------------------------------ average precision
def iou(a, b):
    """a: (4,), b: (n, 4) boxes as x1, y1, x2, y2."""
    x1, y1 = np.maximum(a[0], b[:, 0]), np.maximum(a[1], b[:, 1])
    x2, y2 = np.minimum(a[2], b[:, 2]), np.minimum(a[3], b[:, 3])
    inter = np.clip(x2 - x1, 0, None) * np.clip(y2 - y1, 0, None)
    return inter / ((a[2] - a[0]) * (a[3] - a[1]) + (b[:, 2] - b[:, 0]) * (b[:, 3] - b[:, 1]) - inter + 1e-9)


def average_precision(preds, gts, thr=0.5):
    """preds: list of (image, score, box); gts: dict image -> (n, 4) array. All-point AP."""
    npos = sum(len(g) for g in gts.values())
    if npos == 0:
        return float('nan')
    taken = {k: np.zeros(len(g), bool) for k, g in gts.items()}
    tp = []
    for img, _, box in sorted(preds, key=lambda p: -p[1]):
        g = gts.get(img)
        if g is None or len(g) == 0:
            tp.append(0); continue
        o = iou(np.asarray(box), g); j = int(o.argmax())
        if o[j] >= thr and not taken[img][j]:
            taken[img][j] = True; tp.append(1)
        else:
            tp.append(0)
    tp = np.array(tp, float)
    if not len(tp):
        return 0.0
    rec = np.cumsum(tp) / npos
    prec = np.cumsum(tp) / np.arange(1, len(tp) + 1)
    prec = np.maximum.accumulate(prec[::-1])[::-1]
    r = np.concatenate([[0], rec])
    return float(np.sum((r[1:] - r[:-1]) * prec))


def coco_ap(gt_path, pred_path):
    gt, pred = json.load(open(gt_path)), json.load(open(pred_path))
    names = {c['id']: c['name'] for c in gt['categories']}
    G = defaultdict(lambda: defaultdict(list))
    for a in gt['annotations']:
        x, y, w, h = a['bbox']; G[a['category_id']][a['image_id']].append([x, y, x + w, y + h])
    P = defaultdict(list)
    for p in pred:
        x, y, w, h = p['bbox']; P[p['category_id']].append((p['image_id'], p['score'], [x, y, x + w, y + h]))
    rows = []
    for c in sorted(G):
        g = {k: np.array(v) for k, v in G[c].items()}
        rows.append((names[c], sum(len(v) for v in g.values()), average_precision(P[c], g)))
    print(f'{"class":24} {"objects":>8} {"AP50":>6}')
    for n, k, ap in sorted(rows, key=lambda r: r[1]):
        print(f'{n[:24]:24} {k:8d} {ap:6.3f}')
    print('Rarest classes first: these are where few-shot methods are tested.')


# ------------------------------------------------------------------ simulated few-shot detection
def simulate(K, seed, d=48, n_img=150, n_base=8):
    rng = np.random.default_rng(seed)
    world = np.random.default_rng(0)                   # the same classes in every run
    means = world.normal(0, 1, (n_base + 1, d)); means /= np.linalg.norm(means, axis=1, keepdims=True)
    novel = means[-1]
    bg = world.normal(0, 1, d); bg /= np.linalg.norm(bg)
    prompt = novel + 0.9 * world.normal(0, 1, d) / np.sqrt(d) + 0.5 * means[0]   # off target, and close to an old class
    prompt /= np.linalg.norm(prompt)

    def feat(cls_mean, q, n=1):
        # q: how well the box covers the object (its IoU); poor boxes look more like background
        v = q * cls_mean + (1 - q) * bg + rng.normal(0, 0.55, (n, d)) / np.sqrt(d) * 3
        return v / np.linalg.norm(v, axis=1, keepdims=True)

    # the K labeled examples of the new class, and examples of old classes and background
    shots = feat(novel, 0.95, K)
    neg = np.vstack([feat(means[c], 0.95, 20) for c in range(n_base)] + [feat(bg, 1.0, 60)])

    # test images: each has 0-2 new objects and 2-4 old ones; the detector proposes jittered boxes
    props, gts = [], {}
    for im in range(n_img):
        boxes = []
        objs = [(n_base, rng.random() < 0.6)] + [(int(rng.integers(n_base)), True) for _ in range(int(rng.integers(2, 5)))]
        for cls, present in objs:
            if not present:
                continue
            x, y = rng.uniform(0, 500, 2); w, h = rng.uniform(30, 120, 2)
            box = np.array([x, y, x + w, y + h])
            if cls == n_base:
                boxes.append(box)
            for _ in range(4):                          # several proposals per object, of varying quality
                j = box + rng.normal(0, 0.18, 4) * np.array([w, h, w, h])
                q = float(iou(j, box[None])[0])
                props.append((im, j, feat(means[cls], q)[0]))
        for _ in range(6):                              # proposals on background
            x, y = rng.uniform(0, 500, 2)
            props.append((im, np.array([x, y, x + 60, y + 60]), feat(bg, 1.0)[0]))
        gts[im] = np.array(boxes).reshape(-1, 4)
    F = np.array([p[2] for p in props])

    proto = shots.mean(0); proto /= np.linalg.norm(proto)
    # probe: logistic regression on the K shots against old classes and background
    Xt = np.vstack([shots, neg]); yt = np.r_[np.ones(K), np.zeros(len(neg))]
    wgt = np.r_[np.full(K, len(neg) / K), np.ones(len(neg))]
    w, b = np.zeros(d), 0.0
    for _ in range(300):
        p = 1 / (1 + np.exp(-(Xt @ w + b)))
        g = (p - yt) * wgt
        w -= 0.5 * (Xt.T @ g / len(yt) + 1e-3 * w); b -= 0.5 * g.mean()
    alpha = K / (K + 4)                                  # trust the examples more as K grows
    mix = (1 - alpha) * prompt + alpha * proto; mix /= np.linalg.norm(mix)
    scores = {'prototype': F @ proto, 'probe': F @ w + b, 'prompt': F @ prompt, 'prompt + shots': F @ mix}
    out = {}
    for name, s in scores.items():
        preds = nms([(p[0], float(sc), p[1]) for p, sc in zip(props, s)])
        out[name] = average_precision(preds, gts)
    return out


def nms(preds, thr=0.5):
    keep, by_img = [], defaultdict(list)
    for p in preds:
        by_img[p[0]].append(p)
    for ps in by_img.values():
        ps.sort(key=lambda p: -p[1])
        kept = []
        for p in ps:
            if not kept or iou(p[2], np.array([k[2] for k in kept])).max() < thr:
                kept.append(p)
        keep += kept
    return keep


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--gt'); ap.add_argument('--pred'); ap.add_argument('--runs', type=int, default=8)
    a = ap.parse_args()
    if a.gt:
        coco_ap(a.gt, a.pred)
        return
    print('Simulated few-shot detection (a setup check, not a result). AP50 for the new class,')
    print(f'mean and spread over {a.runs} random picks of the K examples.')
    names = ['prompt', 'prototype', 'probe', 'prompt + shots']
    print(f'{"K":>3} ' + ' '.join(f'{n:>16}' for n in names))
    for K in (1, 2, 5, 10, 30):
        res = [simulate(K, seed) for seed in range(a.runs)]
        cells = []
        for n in names:
            v = np.array([r[n] for r in res])
            cells.append(f'{v.mean():.2f} ± {v.std():.2f}'.rjust(16))
        print(f'{K:3d} ' + ' '.join(cells))


if __name__ == '__main__':
    main()
