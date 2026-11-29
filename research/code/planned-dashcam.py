"""Starter: counting and timing traffic from a moving dash cam.

What it does
  1. Takes vehicle detections from a forward-facing dash cam: either your detector's output
     (MOT text format) or a built-in synthetic highway drive with a simple detector model
     that misses far and hidden cars and jitters its boxes.
  2. Turns the bottom middle of each box into a position on the road with a flat-ground
     camera model (focal length, camera height, horizon row).
  3. Links detections across frames with a small two-stage tracker in the spirit of
     ByteTrack (confident boxes first, then the weak ones).
  4. For each track: its lane, and its speed = the speed it moves relative to us + our own
     speed (from the car's speedometer or GPS).
  5. On the synthetic drive it scores counting, lane and speed error by traffic level and
     distance, the measures our SEC 2017 paper reported.

Real data
  Run any detector on a dash-cam video and save one line per box (MOT format):
     frame,-1,x,y,w,h,score        (pixels, top-left corner, frames numbered from 1)
  YOLO or RF-DETR with the supervision library does this in a few lines (see Roboflow's
  speed-estimation tutorial by Piotr Skalski). Then
     python planned-dashcam.py --detections det.txt --fps 30 --ego ego.csv --camera cam.json
  ego.csv: frame,speed_mps    cam.json: {"f": 1000, "u0": 640, "v0": 360, "height": 1.3,
  "lane_width": 3.6, "ego_lane_offset": 0}. Without --detections the script uses a synthetic
  drive so you can check your setup; those numbers are not results.

First open questions to settle in weeks 1-2
  - How fast does speed error grow with distance, and beyond what distance should a track
    not report a speed at all?
  - How many cars does an ID switch add to the count at peak hours, and does the second,
    low-confidence matching stage fix it?
"""
import argparse
import csv
import json

import numpy as np

CAM = dict(f=1000.0, u0=640.0, v0=360.0, height=1.3, lane_width=3.6, ego_lane_offset=0.0, W=1280, H=720)


# ------------------------------------------------------------------ camera model (flat road)
def to_road(u, v, cam):
    """Image point (u, v) on the road surface -> (lateral X, forward Y) in metres."""
    dv = np.maximum(v - cam['v0'], 1e-3)
    Y = cam['f'] * cam['height'] / dv
    X = (u - cam['u0']) * Y / cam['f']
    return X, Y


def to_image(X, Y, cam):
    return cam['u0'] + cam['f'] * X / Y, cam['v0'] + cam['f'] * cam['height'] / Y


# ------------------------------------------------------------------ synthetic drive
def synthetic(level, seconds=120, fps=10, seed=0):
    """A four-lane one-way highway; we drive in lane 1 (lanes 0-3, left to right).
    level: 'light' or 'peak'. Returns detections, ego speed per frame and the truth."""
    rng = np.random.default_rng(seed + (0 if level == 'light' else 1))
    gap = 70.0 if level == 'light' else 22.0              # mean spacing between cars, m
    ego_v = 29.0 if level == 'light' else 14.0           # our speed, m/s
    cars = []
    for lane in range(4):
        y = -150.0
        while y < 150 + ego_v * seconds * 0 + 400:
            y += rng.exponential(gap) + 6
            mean_v = ego_v + (lane - 1) * (2.5 if level == 'light' else 1.0)
            cars.append(dict(lane=lane, y0=y - 150, v=max(3.0, rng.normal(mean_v, 2.0))))
    n = int(seconds * fps)
    det, truth_seen = [], {}
    for k in range(n):
        t = k / fps
        vis = []
        for i, c in enumerate(cars):
            Y = c['y0'] + (c['v'] - ego_v) * t          # forward distance from our camera
            X = (c['lane'] - 1) * CAM['lane_width']
            if 6 < Y < 90:
                u, vb = to_image(X, Y, CAM)
                w = CAM['f'] * 1.8 / Y; h = CAM['f'] * 1.5 / Y
                if 0 < u - w / 2 and u + w / 2 < CAM['W']:
                    vis.append((Y, i, u, vb, w, h))
        vis.sort()                                       # nearest first: they hide the ones behind
        shadow = []
        for Y, i, u, vb, w, h in vis:
            hidden = sum(max(0, min(u + w / 2, su + sw / 2) - max(u - w / 2, su - sw / 2)) / w
                         for su, sw in shadow)
            shadow.append((u, w))
            p = 0.97 * np.exp(-Y / 140) * (1 - min(0.9, hidden))   # far and hidden cars are missed more
            if hidden < 0.85 and Y < 50:
                truth_seen.setdefault(i, []).append(k)
            if rng.random() < p:
                s = float(np.clip(0.9 - Y / 200 - 0.5 * hidden + rng.normal(0, .05), 0.05, 0.99))
                jit = rng.normal(0, 1.2, 2)                 # pixel jitter of the box bottom
                det.append((k + 1, u - w / 2 + jit[0], vb - h + jit[1], w, h, s))
        if rng.random() < 0.05:                           # an occasional false box
            u, vb = rng.uniform(100, 1180), rng.uniform(380, 520)
            det.append((k + 1, u - 30, vb - 25, 60, 25, float(rng.uniform(0.1, 0.5))))
    seen = {i: v for i, v in truth_seen.items() if len(v) >= fps}   # in view, within 50 m, for 1 s or more
    truth = dict(cars=cars, seen=seen)
    return np.array(det), np.full(n, ego_v), truth, fps


# ------------------------------------------------------------------ tracker
def iou(a, b):
    """Overlap of two boxes given as (x, y, w, h)."""
    x1, y1 = max(a[0], b[0]), max(a[1], b[1])
    x2, y2 = min(a[0] + a[2], b[0] + b[2]), min(a[1] + a[3], b[1] + b[3])
    inter = max(0.0, x2 - x1) * max(0.0, y2 - y1)
    return inter / (a[2] * a[3] + b[2] * b[3] - inter + 1e-9)


def track(det, fps, cam, hi=0.5, min_iou=0.2, max_miss=10):
    """Two-stage matching by box overlap, as in ByteTrack: confident boxes first, then the weak
    ones; each track's box is moved by its recent pixel motion before matching."""
    tracks, done, nid = [], [], 0
    frames = det[:, 0].astype(int)
    for k in range(1, frames.max() + 1):
        d = det[frames == k, 1:]
        used = np.zeros(len(d), bool)
        for stage in ('hi', 'lo'):
            cand = [j for j in range(len(d)) if not used[j] and ((d[j, 4] >= hi) == (stage == 'hi'))]
            pairs = []
            for ti, tr in enumerate(tracks):
                if tr['last'] == k:
                    continue
                gap = k - tr['f'][-1]
                pred = tr['box'][-1] + tr['vel'] * gap
                for j in cand:
                    o = iou(pred, d[j, :4])
                    if o > min_iou:
                        pairs.append((-o, ti, j))
            for _, ti, j in sorted(pairs):
                tr = tracks[ti]
                if used[j] or tr['last'] == k:
                    continue
                used[j] = True
                gap = k - tr['f'][-1]
                tr['vel'] = 0.6 * tr['vel'] + 0.4 * (d[j, :4] - tr['box'][-1]) / gap
                tr['last'] = k; tr['f'].append(k); tr['box'].append(d[j, :4].copy())
        for j in range(len(d)):        # new tracks start from confident boxes only
            if not used[j] and d[j, 4] >= hi:
                tracks.append(dict(id=nid, f=[k], box=[d[j, :4].copy()], vel=np.zeros(4), last=k)); nid += 1
        keep = []
        for tr in tracks:
            (keep if k - tr['f'][-1] <= max_miss else done).append(tr)
        tracks = keep
    out = []
    for tr in done + tracks:
        if len(tr['f']) >= max(3, int(fps) // 2):      # drop very short tracks
            b = np.array(tr['box'])
            tr['X'], tr['Y'] = to_road(b[:, 0] + b[:, 2] / 2, b[:, 1] + b[:, 3], cam)
            out.append(tr)
    return out


def summarize(tracks, ego, fps, cam, max_dist=50.0):
    """Lane and speed per track. Only positions closer than max_dist are used: a pixel of error
    far away is metres of error on the road."""
    out = []
    for tr in tracks:
        f, Y, X = np.array(tr['f']), np.array(tr['Y']), np.array(tr['X'])
        near = Y < max_dist
        if near.sum() < 3:
            continue
        rel = np.polyfit(f[near] / fps, Y[near], 1)[0]
        lane = int(np.round(np.median(X[near]) / cam['lane_width'] + 1 - cam['ego_lane_offset']))
        out.append(dict(id=tr['id'], first=int(f[0]), last=int(f[-1]), lane=lane,
                        dist=float(np.median(Y[near])), speed=float(rel + ego[min(len(ego), f[0]) - 1])))
    return out


def score(est, truth, fps):
    cars, seen = truth['cars'], truth['seen']
    # match each track to the true car whose path is closest over the track's frames
    errs, lane_ok, by_dist = [], [], []
    for e in est:
        best = min(seen, key=lambda i: abs(np.median(seen[i]) - (e['first'] + e['last']) / 2)
                   + 50 * abs(cars[i]['lane'] - e['lane'])) if seen else None
        if best is None:
            continue
        c = cars[best]
        errs.append(abs(e['speed'] - c['v']) / c['v']); lane_ok.append(e['lane'] == c['lane'])
        by_dist.append((e['dist'], errs[-1]))
    count_acc = 1 - abs(len(est) - len(seen)) / max(1, len(seen))
    return dict(true_cars=len(seen), tracks=len(est), count_acc=count_acc,
                speed_err=float(np.median(errs)) if errs else np.nan,
                lane_acc=float(np.mean(lane_ok)) if lane_ok else np.nan, by_dist=by_dist)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--detections'); ap.add_argument('--fps', type=float, default=30)
    ap.add_argument('--ego'); ap.add_argument('--camera'); ap.add_argument('--out', default='dashcam_tracks.csv')
    a = ap.parse_args()
    if a.detections:
        cam = dict(CAM, **(json.load(open(a.camera)) if a.camera else {}))
        raw = np.loadtxt(a.detections, delimiter=',', ndmin=2)
        det = raw[:, [0, 2, 3, 4, 5, 6]]
        n = int(det[:, 0].max())
        ego = np.zeros(n)
        if a.ego:
            e = np.loadtxt(a.ego, delimiter=',', ndmin=2, skiprows=1)
            ego = np.interp(np.arange(1, n + 1), e[:, 0], e[:, 1])
        est = summarize(track(det, int(a.fps), cam), ego, a.fps, cam)
        with open(a.out, 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=list(est[0].keys()) if est else ['id']); w.writeheader(); w.writerows(est)
        print(f'{len(est)} vehicles tracked; per lane:',
              {l: sum(e["lane"] == l for e in est) for l in sorted({e["lane"] for e in est})})
        print('tracks written to', a.out)
        return
    print('Synthetic drive (a setup check, not a result).')
    print(f'{"traffic":8} {"cars in view":>12} {"tracks":>7} {"count acc":>9} {"speed err":>9} {"lane acc":>8}')
    for level in ('light', 'peak'):
        det, ego, truth, fps = synthetic(level)
        r = score(summarize(track(det, fps, CAM), ego, fps, CAM), truth, fps)
        print(f'{level:8} {r["true_cars"]:12d} {r["tracks"]:7d} {r["count_acc"]:9.0%} {r["speed_err"]:9.1%} {r["lane_acc"]:8.0%}')
        bd = np.array(r['by_dist'])
        if len(bd):
            for lo, hi in ((0, 20), (20, 35), (35, 50)):
                m = (bd[:, 0] >= lo) & (bd[:, 0] < hi)
                if m.any():
                    print(f'         median speed error for cars {lo}-{hi} m away: {np.median(bd[m, 1]):.1%} ({m.sum()} tracks)')


if __name__ == '__main__':
    main()
