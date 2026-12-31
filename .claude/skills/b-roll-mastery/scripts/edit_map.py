#!/usr/bin/env python3
"""Learn from a finished edit: which source file + second is on screen at every moment, and which one do you HEAR?
  python3 edit_map.py EDIT.mp4 SOURCE... [--square x,y,size] [--caption x,y,w,h] [--step 0.1]
--square = where the footage sits in the edit (default 0,420,1080 = black bars style). Works through zoom, crop, colour and mirror (SIFT + affine).
Prints one line per shot: A = the picture belongs to the sound, B = b-roll. About 60 to 90 s per edit with 10 min of sources (small copies: scale to 540 wide first)."""
import cv2, sys, os, subprocess, argparse, numpy as np
from multiprocessing import Pool
cv2.setNumThreads(1); S = cv2.SIFT_create(nfeatures=350)
sh = lambda *a: subprocess.run(a, capture_output=True).stdout
def feats(g):
    k, d = S.detectAndCompute(g, None)
    if d is None or len(k) < 13: return None
    d = d / (np.abs(d).sum(1, keepdims=True) + 1e-6); return np.float32([p.pt for p in k]), np.sqrt(d).astype(np.float32)
def frames(f, fps, vf='', size=None):
    w, h = map(int, sh('ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', f).decode().strip().strip(',').split(',')[:2])
    W, H = size or ((540, round(h * 540 / w / 2) * 2) if w < h else (960, round(h * 960 / w / 2) * 2))
    return np.frombuffer(sh('ffmpeg', '-v', 'error', '-i', f, '-vf', f'{vf}fps={fps},scale={W}:{H},format=gray', '-f', 'rawvideo', '-'), np.uint8).reshape(-1, H, W)
def one(a): return a[0], a[1], feats(a[2])
def pictures(edit, src, step, sq, cap, FPS=3):
    jobs = [(f, i / FPS, g) for f in src for i, g in enumerate(frames(f, FPS))]
    with Pool(os.cpu_count()) as p: DB = [x for x in p.imap(one, jobs, 8) if x[2] is not None]
    D = np.vstack([x[2][1] for x in DB]); own = np.concatenate([[k] * len(x[2][1]) for k, x in enumerate(DB)]); loc = np.vstack([x[2][0] for x in DB])
    fl = cv2.FlannBasedMatcher(dict(algorithm=1, trees=4), dict(checks=48)); fl.add([D]); fl.train(); out = []
    for n, g in enumerate(frames(edit, 1 / step, 'crop=%d:%d:%d:%d,' % (sq[2], sq[2], sq[0], sq[1]), (480, 480))):
        g = g.copy(); x, y, w, h = [int(v * 480 / sq[2]) for v in cap]; g[y:y + h, x:x + w] = g[y:y + h, x:x + w].mean(); best = (0,)
        for mir in (0, 1):
            r = feats(g[:, ::-1].copy() if mir else g); v = {}
            if r is None: continue
            for q in fl.knnMatch(r[1], k=4):
                for z in q:
                    if z.distance < .42: v.setdefault(int(own[z.trainIdx]), []).append((z.queryIdx, z.trainIdx))
            for k in sorted(v, key=lambda k: -len(v[k]))[:6]:
                if len(v[k]) < 6: continue
                M, inl = cv2.estimateAffinePartial2D(loc[[b for _, b in v[k]]], r[0][[a for a, _ in v[k]]], ransacReprojThreshold=4)
                if M is None: continue
                n_in = int(inl.sum()); z = float(np.hypot(M[0, 0], M[1, 0]))
                if n_in > best[0] and .3 < z < 6: best = (n_in, DB[k][0], DB[k][1], mir, z)
        out.append((n * step, best))
    return out
def spec(f, sp=1.0):
    from scipy.signal import stft
    x = np.frombuffer(sh('ffmpeg', '-v', 'error', '-i', f, '-af', (f'atempo={sp},' if sp != 1 else '') + 'aresample=8000', '-ac', '1', '-f', 'f32le', '-'), np.float32)
    if len(x) < 9000: return None
    m = np.log(np.abs(stft(x, 8000, nperseg=512, noverlap=352)[2][8:200]) + 1e-4); return np.diff(m - np.convolve(m.mean(0), np.ones(5) / 5, 'same')[None], axis=1).astype(np.float32)      # 50 a second
def sounds(edit, src):
    E = spec(edit); T = [(f, sp, spec(f, sp)) for f in src for sp in (1.0, 1.05, 1.1)]; T = [t for t in T if t[2] is not None and t[2].shape[1] > 60]; n = 50; out = []
    if not T: sys.exit('no source has sound: give the original files, not copies without sound')
    for i in range(0, E.shape[1] - n + 1, 25):
        q = E[:, i:i + n]; q = (q - q.mean()) / (q.std() + 1e-6); best = (-1, '?', 1, 0)
        for f, sp, X in T:
            L = 1 << int(np.ceil(np.log2(X.shape[1] + n))); c = np.fft.irfft((np.fft.rfft(X, L, axis=1) * np.conj(np.fft.rfft(q, L, axis=1))).sum(0), L)[:X.shape[1] - n + 1]
            c = c / np.sqrt(np.convolve((X ** 2).sum(0), np.ones(n), 'valid') * q.size + 1e-6); k = int(c.argmax())
            if c[k] > best[0]: best = (float(c[k]), f, sp, k / 50 * sp)
        out.append((i / 50, best))
    return out
if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('edit'); a.add_argument('src', nargs='+'); a.add_argument('--square', default='0,420,1080'); a.add_argument('--caption', default='315,460,450,160'); a.add_argument('--step', type=float, default=.1); a = a.parse_args()
    ints = lambda s: [int(v) for v in s.split(',')]; P = pictures(a.edit, a.src, a.step, ints(a.square), ints(a.caption)); A = sounds(a.edit, a.src); nm = lambda f: os.path.basename(f).rsplit('.', 1)[0]
    def heard(t): u, b = [x for x in A if x[0] <= t + .01][-1]; return b[1], b[3] + (t - u) * b[2], b[0]
    lab = []
    for t, b in P: s = heard(t); lab.append((b[1], b[3], b[1] == s[0] and abs(b[2] - s[1]) < 1) if b[0] >= 8 else None)
    for i in range(len(lab)):
        if lab[i] is None: lab[i] = next((l for l in reversed(lab[:i]) if l), None) or next((l for l in lab[i:] if l), ('?', 0, False))
    for i in range(1, len(lab) - 1):
        if lab[i - 1] == lab[i + 1] != lab[i]: lab[i] = lab[i - 1]
    R = []
    for i, l in enumerate(lab):
        t, b = P[i]; at = b[2] if b[0] >= 8 and b[1] == l[0] else None; jump = R and at is not None and R[-1][3] is not None and not -.5 < (at - R[-1][3]) - (t - R[-1][4]) < .8
        if R and R[-1][2] == l and not jump: R[-1][1] = t + a.step; R[-1][3:5] = (at, t) if at is not None else R[-1][3:5]
        else: R.append([t, t + a.step, l, at, t, at])
    B = [r for r in R if not r[2][2]]; end = R[-1][1]; print(f'{end:.1f} s, {len(R)} shots, b-roll {sum(r[1] - r[0] for r in B) / end * 100:.0f} %')
    for r in R: s = heard(r[0]); print('%5.1f to %5.1f %s  picture %s @ %s%s   sound %s @ %.1f (%.2f)' % (r[0], r[1], 'A' if r[2][2] else 'B', nm(r[2][0]), '%.1f' % r[5] if r[5] is not None else '?', ' mirrored' if r[2][1] else '', nm(s[0]), s[1], s[2]))
