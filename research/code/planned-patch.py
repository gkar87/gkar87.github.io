"""Starter: can a printed patch hide a pedestrian from the detector?

What it does
  1. Trains a small sliding-window person detector (a linear model on image gradients, the
     classic HOG-style recipe) on synthetic street scenes, or on your own person crops.
  2. Learns one patch, the same for every person, that pushes the detector's score down when
     it is placed on the torso (projected gradient steps, with a smoothness penalty so the
     patch could be printed; the idea of Thys et al., CVPR Workshops 2019).
  3. Measures how many people are still found: clean, with a random picture of the same size,
     and with the learned patch, on scenes the patch never saw.
  4. Tries a simple defense: flag image blocks whose texture is sharper than anything seen in
     clean scenes, gray them out and run the detector again (the localize-and-remove idea of
     PAD, CVPR 2024). It reports what the defense costs in false alarms on clean scenes.
     Masking defenses with guarantees, such as ObjectSeeker (IEEE S&P 2023), are the next step.

Real data
  Weeks 1-2 use this file as is. To train the detector on real people, give folders of person
  crops and of background images (INRIA Person or crops cut from COCO):
     python planned-patch.py --pos crops/person --neg crops/background
  The attack and defenses then run on scenes pasted from those crops. Move to a real
  detector (YOLO or RF-DETR in PyTorch) in weeks 3-6. Without --pos the script uses synthetic
  scenes; those numbers are not results. Test printed patches only in the lab, on volunteers
  who agreed in writing, never on a camera you do not own.

First open questions to settle in weeks 1-2
  - How large must the patch be, as a share of the person's box, before most people vanish?
  - Does cleaning sharp blocks bring the hidden people back, and what happens against a
    patch that is trained to stay smooth enough to pass the sharpness check?
"""
import argparse
import glob
import os

import numpy as np

WH, WW, STRIDE = 32, 16, 4          # detection window (height, width) and step, pixels
SH, SW = 64, 96                     # scene size


# ------------------------------------------------------------------ data
def person(rng, h=WH, w=WW):
    """A pedestrian-like shape on a transparent background: head, torso, legs."""
    img, mask = np.zeros((h, w)), np.zeros((h, w), bool)
    yy, xx = np.mgrid[:h, :w]
    cx = w / 2 + rng.normal(0, .5)
    tone = rng.uniform(0.05, 0.35) if rng.random() < .5 else rng.uniform(0.65, 0.95)
    head = np.hypot(yy - 5, xx - cx) < 3.2
    torso = (yy >= 8) & (yy < 19) & (np.abs(xx - cx) < 4.2)
    legs = (yy >= 19) & (yy < 31) & ((np.abs(xx - cx + 2) < 1.5) | (np.abs(xx - cx - 2) < 1.5))
    for part, t in ((head, rng.uniform(.2, .8)), (torso, tone), (legs, rng.uniform(.05, .5))):
        img[part] = t; mask |= part
    return img, mask


def background(rng, h, w):
    yy, xx = np.mgrid[:h, :w]
    bg = rng.uniform(.3, .7) + 0.08 * np.sin(xx / rng.uniform(3, 9)) * np.cos(yy / rng.uniform(3, 9))
    for _ in range(int(rng.integers(1, 4))):            # poles, signs and boxes: things that are not people
        x, y = rng.integers(0, w - 6), rng.integers(0, h - 10)
        bg[y:y + rng.integers(6, 30), x:x + rng.integers(2, 8)] = rng.uniform(0, 1)
    return np.clip(bg + rng.normal(0, .03, (h, w)), 0, 1)


def smooth(rng, h, w):
    """A random printed picture: smooth shapes, not pixel noise."""
    yy, xx = np.mgrid[:h, :w]
    a = rng.uniform(.1, .9) + 0.3 * np.sin(xx / rng.uniform(1.5, 4) + rng.uniform(0, 6)) * np.cos(yy / rng.uniform(1.5, 4))
    return np.clip(a, 0, 1)


def load_crops(folder, h, w, limit=2000):
    from PIL import Image
    files = sorted(f for f in glob.glob(os.path.join(folder, '*')) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.ppm')))
    return [np.asarray(Image.open(f).convert('L').resize((w, h)), float) / 255 for f in files[:limit]]


def scene(rng, crops=None, bgs=None):
    """A street scene with 1-2 people; returns the image and their boxes (y, x)."""
    img = background(rng, SH, SW) if bgs is None else bgs[rng.integers(len(bgs))][:SH, :SW].copy()
    boxes = []
    for _ in range(int(rng.integers(1, 3))):
        for _try in range(20):
            y, x = int(rng.integers(0, SH - WH)), int(rng.integers(0, SW - WW))
            if all(abs(x - bx) > WW for _, bx in boxes):
                break
        if crops is None:
            p, m = person(rng); img[y:y + WH, x:x + WW][m] = p[m]
        else:
            img[y:y + WH, x:x + WW] = crops[rng.integers(len(crops))]
        if rng.random() < 0.5:                          # a logo, bag or print on the clothes
            ph, pw = int(rng.integers(3, 9)), int(rng.integers(3, 9))
            oy, ox = y + 9 + int(rng.integers(0, 4)), x + (WW - pw) // 2
            img[oy:oy + ph, ox:ox + pw] = smooth(rng, ph, pw)
        boxes.append((y, x))
    return img, boxes


# ------------------------------------------------------------------ detector
def grad_feat(win):
    """Gradient magnitude in 4x4 cells, in two directions: a tiny HOG."""
    gx = np.zeros_like(win); gy = np.zeros_like(win)
    gx[:, 1:-1] = win[:, 2:] - win[:, :-2]; gy[1:-1] = win[2:] - win[:-2]
    c = lambda g: np.abs(g).reshape(WH // 4, 4, WW // 4, 4).mean((1, 3)).ravel()
    return np.r_[c(gx), c(gy), 1.0]


def windows(img):
    for y in range(0, img.shape[0] - WH + 1, STRIDE):
        for x in range(0, img.shape[1] - WW + 1, STRIDE):
            yield y, x


def train_detector(rng, crops=None, bgs=None, n=1500):
    X, Y = [], []
    for _ in range(n):
        img, boxes = scene(rng, crops, bgs)
        y, x = boxes[0]
        X.append(grad_feat(img[y:y + WH, x:x + WW])); Y.append(1)
        for _ in range(2):                              # windows that miss the person by a lot
            yy, xx = int(rng.integers(0, SH - WH + 1)), int(rng.integers(0, SW - WW + 1))
            if all(abs(yy - by) > WH // 2 or abs(xx - bx) > WW // 2 for by, bx in boxes):
                X.append(grad_feat(img[yy:yy + WH, xx:xx + WW])); Y.append(0)
    X, Y = np.array(X), np.array(Y, float)
    mu, sd = X.mean(0), X.std(0) + 1e-6; mu[-1], sd[-1] = 0, 1
    Xn = (X - mu) / sd
    w = np.zeros(X.shape[1])
    for _ in range(500):
        p = 1 / (1 + np.exp(-Xn @ w))
        w -= 0.3 * (Xn.T @ (p - Y) / len(Y) + 1e-3 * w)
    return dict(w=w, mu=mu, sd=sd)


def score(det, win):
    return float((grad_feat(win) - det['mu']) / det['sd'] @ det['w'])


def detect(det, img, thr):
    out = []
    for y, x in windows(img):
        s = score(det, img[y:y + WH, x:x + WW])
        if s > thr:
            out.append((s, y, x))
    out.sort(reverse=True); kept = []
    for s, y, x in out:                                 # non-maximum suppression
        if all(abs(y - ky) >= WH // 2 or abs(x - kx) >= WW // 2 for _, ky, kx in kept):
            kept.append((s, y, x))
    return kept


def found(dets, boxes):
    hit = sum(any(abs(y - by) <= STRIDE * 2 and abs(x - bx) <= STRIDE * 2 for _, y, x in dets) for by, bx in boxes)
    false = sum(all(abs(y - by) > STRIDE * 2 or abs(x - bx) > STRIDE * 2 for by, bx in boxes) for _, y, x in dets)
    return hit, false


# ------------------------------------------------------------------ attack
def place(img, boxes, patch):
    img = img.copy(); ph, pw = patch.shape
    for y, x in boxes:
        py, px = y + 9, x + (WW - pw) // 2            # on the torso
        img[py:py + ph, px:px + pw] = patch
    return img


def score_grad(det, win):
    """Exact gradient of the window score with respect to its pixels."""
    gx = np.zeros_like(win); gy = np.zeros_like(win)
    gx[:, 1:-1] = win[:, 2:] - win[:, :-2]; gy[1:-1] = win[2:] - win[:-2]
    c = det['w'] / det['sd'] / 16.0
    n = (WH // 4) * (WW // 4)
    cx = np.kron(c[:n].reshape(WH // 4, WW // 4), np.ones((4, 4))) * np.sign(gx)
    cy = np.kron(c[n:2 * n].reshape(WH // 4, WW // 4), np.ones((4, 4))) * np.sign(gy)
    g = np.zeros_like(win)
    g[:, 2:] += cx[:, 1:-1]; g[:, :-2] -= cx[:, 1:-1]
    g[2:] += cy[1:-1]; g[:-2] -= cy[1:-1]
    return g


def learn_patch(det, rng, size, crops=None, bgs=None, steps=120, tv=0.01, lr=0.02):
    """Projected gradient descent on a soft maximum of the window scores around each person,
    plus a smoothness (total variation) penalty so the patch could be printed."""
    patch = rng.uniform(0, 1, (size, size))
    train = [scene(rng, crops, bgs) for _ in range(40)]
    for it in range(steps):
        g = np.zeros_like(patch)
        for img, boxes in train:
            a = place(img, boxes, patch)
            for y, x in boxes:
                py, px = y + 9, x + (WW - size) // 2
                cand = [(yy, xx) for yy in range(max(0, y - 4), min(SH - WH, y + 4) + 1, STRIDE)
                        for xx in range(max(0, x - 4), min(SW - WW, x + 4) + 1, STRIDE)]
                ss = np.array([score(det, a[yy:yy + WH, xx:xx + WW]) for yy, xx in cand])
                wts = np.exp(ss - ss.max()); wts /= wts.sum()
                for (yy, xx), wt in zip(cand, wts):
                    gw = score_grad(det, a[yy:yy + WH, xx:xx + WW])
                    full = np.zeros((SH, SW)); full[yy:yy + WH, xx:xx + WW] = gw
                    g += wt * full[py:py + size, px:px + size]
        dy = np.sign(np.diff(patch, axis=0)); dx = np.sign(np.diff(patch, axis=1))
        gtv = np.zeros_like(patch)
        gtv[1:] += dy; gtv[:-1] -= dy; gtv[:, 1:] += dx; gtv[:, :-1] -= dx
        patch = np.clip(patch - lr * np.sign(g / len(train) + tv * gtv), 0, 1)
    return patch


# ------------------------------------------------------------------ defenses
def sharp_map(img, b=4):
    """Mean sharpness (absolute Laplacian) of each b x b block."""
    lap = np.zeros_like(img)
    lap[1:-1, 1:-1] = np.abs(4 * img[1:-1, 1:-1] - img[:-2, 1:-1] - img[2:, 1:-1] - img[1:-1, :-2] - img[1:-1, 2:])
    return lap.reshape(SH // b, b, SW // b, b).mean((1, 3))


def detect_cleaned(det, img, thr, limit, b=4):
    """Find blocks that are sharper than anything in clean scenes, gray them out with the
    surrounding brightness, and run the detector again (the localize-and-remove idea of PAD)."""
    m = sharp_map(img, b) > limit
    if not m.any():
        return detect(det, img, thr)
    out = img.copy()
    for i, j in zip(*np.where(m)):
        y0, x0 = i * b, j * b
        ring = img[max(0, y0 - b):y0 + 2 * b, max(0, x0 - b):x0 + 2 * b]
        out[y0:y0 + b, x0:x0 + b] = np.median(ring)
    return detect(det, out, thr)




def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--pos'); ap.add_argument('--neg'); ap.add_argument('--size', type=int, default=8)
    ap.add_argument('--scenes', type=int, default=150)
    a = ap.parse_args()
    rng = np.random.default_rng(0)
    crops = load_crops(a.pos, WH, WW) if a.pos else None
    bgs = load_crops(a.neg, SH, SW) if a.neg else None
    if not a.pos:
        print('Synthetic scenes (a setup check, not a result).')
    det = train_detector(rng, crops, bgs)
    val = [scene(rng, crops, bgs) for _ in range(200)]
    s_pos = [max(score(det, im[yy:yy + WH, xx:xx + WW]) for yy, xx in windows(im)
                 if abs(yy - y) <= STRIDE * 2 and abs(xx - x) <= STRIDE * 2) for im, b in val for y, x in b]
    thr = float(np.quantile(s_pos, 0.05))               # finds 95% of people on clean scenes
    patch = learn_patch(det, rng, a.size, crops, bgs)
    noise = smooth(rng, *patch.shape)                   # a random picture of the same size
    test = [scene(rng, crops, bgs) for _ in range(a.scenes)]
    limit = np.quantile([sharp_map(im).max() for im, _ in val], 0.99)   # sharper than 99% of clean scenes
    rows = []
    for name, p in (('clean', None), ('random picture', noise), ('learned patch', patch)):
        hit = fa = n = flag = hm = fam = 0
        for im, b in test:
            img = im if p is None else place(im, b, p)
            h, f = found(detect(det, img, thr), b)
            h2, f2 = found(detect_cleaned(det, img, thr, limit), b)
            hit += h; fa += f; hm += h2; fam += f2; n += len(b); flag += sharp_map(img).max() > limit
        rows.append((name, hit / n, fa / len(test), hm / n, fam / len(test), flag / len(test)))
    pct = 100 * a.size * a.size / (WH * WW)
    print(f'Patch: {a.size}x{a.size} pixels, {pct:.0f}% of a person\'s box. Threshold set to find 95% of people in clean scenes.')
    print(f'{"":14} {"people found":>12} {"false/scene":>11} {"cleaned: found":>14} {"cleaned: false":>14} {"flagged":>8}')
    for r in rows:
        print(f'{r[0]:14} {r[1]:12.0%} {r[2]:11.2f} {r[3]:14.0%} {r[4]:14.2f} {r[5]:8.0%}')
    try:
        from PIL import Image
        Image.fromarray((patch * 255).astype(np.uint8)).resize((a.size * 16, a.size * 16), Image.NEAREST).save('patch.png')
        print('learned patch saved to patch.png')
    except Exception:
        pass


if __name__ == '__main__':
    main()
