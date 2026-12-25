"""Where the camera should look: finds faces in a source range, picks the one that is talking, gives a smooth path."""
import os, subprocess
os.environ.setdefault('OPENCV_LOG_LEVEL', 'ERROR')
import cv2, numpy as np
import cce

_D = {}


def detector(w, h, thr=.6):
    if 'd' not in _D: _D['d'] = cv2.FaceDetectorYN.create(os.path.join(cce.ASSETS, 'yunet.onnx'), '', (w, h), thr, .3, 300)
    _D['d'].setInputSize((w, h)); return _D['d']


def read(path, ss, dur, fps, w, h):
    cmd = ['ffmpeg', '-nostdin', '-v', 'fatal', '-ss', f'{max(0, ss):.4f}', '-i', path, '-t', f'{dur:.4f}', '-an', '-vf', f'fps={fps},scale={w}:{h}', '-pix_fmt', 'bgr24', '-f', 'rawvideo', '-']
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=w * h * 3 * 4); n = w * h * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n: break
        yield np.frombuffer(b, np.uint8).reshape(h, w, 3)
    p.stdout.close(); p.wait()


def faces(path, m, a, b, rate=8.0, box=None):
    """per sample: [(cx, cy, w, h, mouth activity)] in source fractions. `box` limits the search to one region."""
    W = 640 if m['w'] >= m['h'] else 400; W = min(W, m['w']) // 2 * 2; H = int(round(W * m['h'] / m['w'])) // 2 * 2
    if box and (box[2] - box[0]) < .5:   # small facecam: look closer
        k = min(m['w'] / W, .6 / max(.08, box[2] - box[0])); W = int(W * k) // 2 * 2; H = int(H * k) // 2 * 2
    d = detector(W, H); out = []; prev = {}
    for f in read(path, a, max(.05, b - a), rate, W, H):
        g = f
        if box: x0, y0, x1, y1 = int(box[0] * W), int(box[1] * H), int(box[2] * W), int(box[3] * H); g = f[y0:y1, x0:x1].copy(); d.setInputSize((g.shape[1], g.shape[0]))
        else: x0 = y0 = 0
        _, r = d.detect(g); row = []; now = {}
        for q in (r if r is not None else []):
            if q[2] < 14: continue
            x, y, w, h = q[:4]; mx, my = (q[10] + q[12]) / 2, (q[11] + q[13]) / 2; ex, ey = (q[4] + q[6]) / 2, (q[5] + q[7]) / 2
            def patch(cx, cy, pw, ph):
                p = cv2.getRectSubPix(g, (max(4, int(pw)), max(4, int(ph))), (float(cx), float(cy))); return cv2.resize(cv2.cvtColor(p, cv2.COLOR_BGR2GRAY), (20, 12)).astype(np.float32)
            mo, ey_ = patch(mx, my, w * .55, h * .32), patch(ex, ey, w * .7, h * .22); key = (round((x + w / 2) / 40), round((y + h / 2) / 40)); act = 0.0
            for dk in [(i, j) for i in (0, -1, 1) for j in (0, -1, 1)]:
                p = prev.get((key[0] + dk[0], key[1] + dk[1]))
                if p is not None: act = max(0.0, float(np.abs(mo - mo.mean() - p[0] + p[0].mean()).mean() - .8 * np.abs(ey_ - ey_.mean() - p[1] + p[1].mean()).mean())); break
            now[key] = (mo, ey_); row.append((float((x + w / 2 + x0) / W), float((y + h / 2 + y0) / H), float(w / W), float(h / H), act))
        prev = now; out.append(row)
    return out


def path_for(rows, rate, shots_rel, talk, prefer=None):
    """follow one face per shot. -> (x, y, face height, found) arrays at `rate`. talk[k] True while someone speaks"""
    n = len(rows); X = np.full(n, np.nan); Y = np.full(n, np.nan); FH = np.full(n, np.nan)
    edges = [0] + [int(round(s * rate)) for s in shots_rel if 0 < s * rate < n - 1] + [n]
    for a, b in zip(edges[:-1], edges[1:]):
        if b <= a: continue
        tracks = []
        for k in range(a, b):
            for (cx, cy, w, h, act) in rows[k]:
                best = None
                for t in tracks:
                    q = t[-1]
                    if q[0] < k and k - q[0] <= rate * 1.2 and abs(q[1] - cx) < max(.06, 1.1 * w) and abs(q[2] - cy) < max(.08, 1.1 * h): best = t if best is None or abs(best[-1][1] - cx) > abs(q[1] - cx) else best
                (best if best is not None else tracks.append([]) or tracks[-1]).append((k, cx, cy, w, h, act))
        if not tracks: continue
        def score(t):
            q = np.array([[c[3] * c[4], c[5] if talk is None or talk[min(c[0], len(talk) - 1)] else 0.0] for c in t]); s = np.sqrt(q[:, 0].mean()) * 4 * min(1, len(t) / max(1, .5 * (b - a))) + .05 * min(8, np.percentile(q[:, 1], 75))
            if prefer is not None: s += 1.5 * max(0, 1 - np.hypot(np.mean([c[1] for c in t]) - prefer[0], np.mean([c[2] for c in t]) - prefer[1]) / .35)
            return s
        T = max(tracks, key=score)
        if len(T) < max(1, .2 * (b - a)): continue
        k = np.array([c[0] for c in T]); idx = np.arange(a, b)
        for A, j in ((X, 1), (Y, 2), (FH, 4)): A[a:b] = np.interp(idx, k, [c[j] for c in T])
        for A, lock in ((X, .035), (Y, .05)):
            s = A[a:b]
            if np.ptp(_smooth(s, rate * .4)) < lock + .25 * np.nanmedian(FH[a:b]) * (.5): A[a:b] = np.median(s)     # head barely moves: tripod
            else: A[a:b] = _smooth(s, rate * .45)
        FH[a:b] = np.median(FH[a:b])
    return X, Y, FH, ~np.isnan(X)


def _smooth(x, sig):
    if len(x) < 3 or sig < .5: return x
    r = int(3 * sig) + 1; k = np.exp(-.5 * (np.arange(-r, r + 1) / sig) ** 2); k /= k.sum(); return np.convolve(np.pad(x, r, mode='edge'), k, 'valid')
