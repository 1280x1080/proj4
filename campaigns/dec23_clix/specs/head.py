"""follow a head: rough keys (t, x, y) every 0.25 s -> exact position on every frame. usage: python3 head.py FILE.mkv '[[t,x,y],...]' (x, y = top of the head)"""
import sys, json, cv2, numpy as np
f, K = sys.argv[1], json.loads(sys.argv[2]); v = cv2.VideoCapture(f); fps = v.get(5); v.set(0, max(0, K[0][0] - 1) * 1000); F = {}
while True:
    t = v.get(0) / 1000; ok, im = v.read()
    if not ok or t > K[-1][0] + .05: break
    if t >= K[0][0] - .02: F[t] = cv2.cvtColor(cv2.resize(im, None, fx=.5, fy=.5), cv2.COLOR_BGR2GRAY)
ts = sorted(F); near = lambda t: min(ts, key=lambda z: abs(z - t)); pw, ph = 46, 60; P = []
def patch(k): g = F[near(k[0])]; x, y = int(k[1] / 2), int(k[2] / 2); x0, y0 = max(0, x - pw), max(0, y - 6); return g[y0:y0 + ph * 2, x0:x0 + pw * 2], x - x0, y - y0
Q = [patch(k) for k in K]
for t in ts[::2]:
    i = max(0, min(len(K) - 2, int(np.searchsorted([k[0] for k in K], t, 'right')) - 1)); a, b = K[i], K[i + 1]; u = min(1, max(0, (t - a[0]) / (b[0] - a[0]))); gx, gy = (a[1] + (b[1] - a[1]) * u) / 2, (a[2] + (b[2] - a[2]) * u) / 2; best = (0, gx, gy)
    for q, dx, dy in (Q[i], Q[i + 1]):
        x0, y0 = int(max(0, gx - dx - 40)), int(max(0, gy - dy - 40)); r = F[t][y0:y0 + q.shape[0] + 80, x0:x0 + q.shape[1] + 80]
        if r.shape[0] < q.shape[0] or r.shape[1] < q.shape[1]: continue
        m = cv2.matchTemplate(r, q, cv2.TM_CCOEFF_NORMED); _, s, _, l = cv2.minMaxLoc(m)
        if s > best[0]: best = (s, x0 + l[0] + dx, y0 + l[1] + dy)
    P.append([t, best[1] * 2, best[2] * 2] if best[0] > .55 else [t, gx * 2, gy * 2])
P = np.array(P); k = np.hanning(9)[1:-1]; k /= k.sum()
for c in (1, 2): z = np.pad(P[:, c], 3, 'edge'); P[:, c] = np.convolve(z, k, 'valid')
print(json.dumps([[round(float(a), 3), round(float(b)), round(float(c))] for a, b, c in P]))
