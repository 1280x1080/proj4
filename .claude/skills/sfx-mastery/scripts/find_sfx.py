#!/usr/bin/env python3
"""Find which files of an SFX folder are used in a video, and when.
usage: find_sfx.py VIDEO SFX_DIR [--bg voicefree.wav] [--min 0.4] [--json out.json]
How: every 0.35 s window is compared with the whole folder. A real hit = several windows that agree on the same start time of the same file.
'sound at' = the moment you hear it (file start + silence at the start). Bass-only matches need >= 0.8, music with 808 bass gives false ones."""
import sys, os, glob, json, collections, argparse, numpy as np
from scipy.fft import rfft, irfft, next_fast_len
from scipy.signal import lfilter
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from sfx_index import load, measure
SR = 22050; HOP, WN = .1, .35; pre = lambda x: lfilter([1, -.95], [1], x)
def library(d, maxlen=20):
    Y = []; pos = []; p = 0; info = {}
    for f in sorted(glob.glob(d + '/*')):
        n = os.path.basename(f)
        if n.startswith('_') or not n.lower().endswith(('.mp3', '.wav', '.m4a', '.ogg')): continue
        x = load(f, SR).astype(float)
        if not len(x) or len(x) / SR > maxlen: continue
        info[n] = measure(load(f)); x = x / (np.abs(x).max() + 1e-9); pos.append((p, p + len(x), n)); Y += [x, np.zeros(int(.4 * SR))]; p += len(x) + int(.4 * SR)
    return np.concatenate(Y), pos, info
def scan(x, lib, kind):
    Y, pos, _ = lib; y = pre(Y) if kind == 'detail' else Y; x = pre(x) if kind == 'detail' else x; m = int(WN * SR); n = next_fast_len(len(y) + m, real=True); F = rfft(y, n)
    cs = np.r_[0, np.cumsum(y ** 2)]; e = np.sqrt(np.maximum(cs[m:] - cs[:len(y) - m + 1], 0)) + 1e-3 * np.sqrt(m); V = collections.defaultdict(list)
    def one(w):
        i = int(w * HOP * SR); q = x[i:i + m]; q = q - q.mean(); r = np.linalg.norm(q)
        if r < 1e-3 * np.sqrt(m): return []
        c = np.abs(irfft(F * np.conj(rfft(q, n)), n)[:len(e)]) / (e * r); o = []
        for a, b, nm in pos:
            lo = max(0, a - m // 2); s = c[lo:max(a + 1, b - m // 3)]
            if len(s) and s.max() >= .2: j = int(s.argmax()); o.append((nm, w * HOP - (j + lo - a) / SR, float(s[j])))
        return o
    with ThreadPoolExecutor(4) as ex:
        for o in ex.map(one, range(max(0, int((len(x) / SR - WN) / HOP)))):
            for nm, t, v in o: V[nm].append((t, v))
    H = []
    for nm, l in V.items():
        l.sort(); i = 0
        while i < len(l):
            j = i
            while j + 1 < len(l) and l[j + 1][0] - l[i][0] < .015: j += 1
            g = l[i:j + 1]; mx = max(v for _, v in g); H.append((float(np.median([t for t, _ in g])), nm, mx, len(g), sum(v for _, v in g), kind)); i = j + 1
    return H
def find(mix, bg, lib, mn=.4):
    H = scan(mix, lib, 'detail') + (scan(bg, lib, 'detail') if bg is not None else []) + scan(bg if bg is not None else mix, lib, 'bass'); K = []
    for h in sorted(H, key=lambda z: -z[2]):
        ok = h[2] >= .8 and h[3] >= 2 if h[5] == 'bass' else (h[2] >= mn and h[3] >= 2) or (h[3] >= 3 and h[4] >= .85) or h[2] >= .6
        if ok and not any(k[1] == h[1] and abs(k[0] - h[0]) < .08 for k in K): K.append(h)
    return [dict(sfx=n, file_start=round(float(t), 3), sound_at=round(float(t + lib[2][n]['start']), 3), loud_at=round(float(t + lib[2][n]['hit']), 3), peak_at=round(float(t + lib[2][n]['peak']), 3), score=round(s, 2), windows=c, by=k) for t, n, s, c, _, k in sorted(K)]
if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('video'); p.add_argument('sfx'); p.add_argument('--bg'); p.add_argument('--min', type=float, default=.4); p.add_argument('--json'); a = p.parse_args()
    R = find(load(a.video, SR).astype(float), load(a.bg, SR).astype(float) if a.bg else None, library(a.sfx), a.min)
    for r in R: print(r)
    if a.json: json.dump(R, open(a.json, 'w'), indent=1)
