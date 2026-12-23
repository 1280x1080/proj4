#!/usr/bin/env python3
"""Cuts, whole-screen flashes with colour, white hits, b/w blinks and blur transitions of a video. usage: visual_events.py VIDEO [out.json]"""
import sys, json, subprocess, numpy as np, cv2
W, H, F = 108, 192, 60
def med(x, k=42): p = np.pad(x, (k, k), 'edge'); return np.median(np.lib.stride_tricks.sliding_window_view(p, 2 * k + 1), axis=1)
def events(path):
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'quiet', '-i', path, '-vf', f'fps={F},scale={W}:{H}', '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'], capture_output=True).stdout, np.uint8).reshape(-1, H, W, 3); N = len(a)
    m = a.reshape(N, -1, 3).mean(1); mx = a.max(3).astype(int); sat = ((mx - a.min(3)) / (mx + 1)).reshape(N, -1).mean(1); g = [cv2.cvtColor(f, cv2.COLOR_RGB2GRAY) for f in a]
    lap = np.array([cv2.Laplacian(x, cv2.CV_32F).var() for x in g]); d = np.r_[0, [np.abs(g[i].astype(int) - g[i - 1]).mean() for i in range(1, N)]]
    r = m / (m.sum(1, keepdims=True) + 1e-6); rr = np.stack([r[:, c] - med(r[:, c]) for c in range(3)], 1); L = m.mean(1) - med(m.mean(1)); S = sat - med(sat); sc = np.abs(rr).max(1); ev = []
    def runs(k, gap=3):
        i = 0
        while i < N:
            if k[i]:
                j = i
                while j + 1 < N and k[j + 1:j + 1 + gap].any(): j += 1
                yield i, j; i = j + 1
            else: i += 1
    C = {(1, 0, 0): 'red', (0, 1, 0): 'green', (0, 0, 1): 'blue', (1, 1, 0): 'yellow', (1, 0, 1): 'purple', (0, 1, 1): 'cyan'}
    for i, j in runs(sc > .07):
        if 2 <= j - i <= 60: k = i + int(sc[i:j + 1].argmax()); ev.append((i / F, 'flash ' + C.get(tuple(int(v > .015) for v in rr[k]), '?')))
    ev += [(i / F, 'white') for i, j in runs(L > 38) if 1 <= j - i < 50] + [(i / F, 'b/w') for i, j in runs((S < -.13) & (sat < .12)) if 2 <= j - i < 90]
    ev += [(i / F, 'cut') for i in range(2, N - 2) if d[i] > 14 and d[i] == d[max(0, i - 5):i + 6].max() and d[i] > 3 * np.median(d[max(0, i - 8):i + 9]) + 4]
    lm = med(lap, 30); ev += [(i / F, 'blur') for i, j in runs(lap < lm * .3, 4) if 4 <= j - i < 60]; ev.sort(); out = []
    for t, k in ev:
        if out and t - out[-1][2] < .17: out[-1][1] += [k] if k not in out[-1][1] else []; out[-1][2] = t
        else: out.append([t, [k], t])
    return [dict(t=round(t, 2), what=k) for t, k, _ in out]
if __name__ == '__main__':
    R = events(sys.argv[1])
    for r in R: print(f"{r['t']:6.2f}  {' + '.join(r['what'])}")
    if len(sys.argv) > 2: json.dump(R, open(sys.argv[2], 'w'), indent=1)
