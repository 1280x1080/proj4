"""Measure any finished Short: cuts, flashes, zooms, words with times, laughter, quiet gaps, on-screen text, plus a contact sheet.
Use it to study a reference or a hit, and to check our own video.

  python3 measure.py video.mp4 [more.mp4] --out study      -> study/<name>.json, <name>.md (one timeline), <name>.jpg (2 pictures a second)
Cuts and words are good, flashes and zooms are hints: look at the picture before you believe them. On-screen text needs the package rapidocr_onnxruntime (skipped when missing)."""
import argparse, json, os, subprocess, sys
os.environ.setdefault('OPENCV_LOG_LEVEL', 'ERROR')
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cce
_O = []


def ocr(im):
    if not _O:
        try: from rapidocr_onnxruntime import RapidOCR; _O.append(RapidOCR(intra_op_num_threads=1, inter_op_num_threads=1))
        except Exception: _O.append(None)
    if _O[0] is None: return []
    r, _ = _O[0](im); return [(' '.join(x[1].split()), float(np.mean([p[1] for p in x[0]]))) for x in (r or []) if float(x[2]) > .6 and max(p[1] for p in x[0]) - min(p[1] for p in x[0]) > 12]


def med(x, k): p = np.pad(x, (k, k), 'edge'); return np.median(np.lib.stride_tricks.sliding_window_view(p, 2 * k + 1), axis=1)


def runs(k, gap=3):
    i = 0
    while i < len(k):
        if k[i]:
            j = i
            while j + 1 < len(k) and k[j + 1:j + 1 + gap].any(): j += 1
            yield i, j; i = j + 1
        else: i += 1


def picture(path, w, h, F=30, W=180):
    """cuts, flashes and zooms in the moving part of the picture (black bars are ignored)"""
    H = int(round(W * h / w / 2) * 2); a = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'quiet', '-i', path, '-vf', f'fps={F},scale={W}:{H}:flags=area', '-pix_fmt', 'bgr24', '-f', 'rawvideo', '-'], capture_output=True).stdout, np.uint8); a = a[:len(a) // (W * H * 3) * (W * H * 3)].reshape(-1, H, W, 3); N = len(a)
    if N < 4: return dict(cuts=[], events=[], zooms=[], window=[0, 1])
    g = np.stack([cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in a]); act = np.abs(np.diff(g[::6].astype(np.int16), axis=0)).mean(0) if N > 12 else np.ones((H, W)); row = act.mean(1); on = np.where(row > max(1.0, .12 * np.percentile(row, 90)))[0]; y0, y1 = (int(on[0]), int(on[-1]) + 1) if len(on) and on[-1] - on[0] > H * .25 else (0, H)
    gw = g[:, y0:y1].astype(np.int16); d = np.r_[0, np.abs(np.diff(gw, axis=0)).reshape(N - 1, -1).mean(1)]; hist = np.stack([np.bincount(((f[y0:y1] >> 5).reshape(-1, 3) @ np.array([64, 8, 1])).astype(int), minlength=512) / ((y1 - y0) * W) for f in a]); hd = np.r_[0, np.abs(np.diff(hist, axis=0)).sum(1) / 2]; cuts = []
    for i in range(1, N):
        nb = np.r_[d[max(1, i - 6):i], d[i + 1:i + 7]]; base = np.median(nb) if len(nb) else 0; near = max([0, *d[max(1, i - 2):i], *d[i + 1:i + 3]])
        if ((d[i] > 9 and d[i] > 3.0 * base + 3 and d[i] > 1.5 * near) or (hd[i] > .42 and d[i] > 12 and d[i] > 1.4 * near)) and (not cuts or i - cuts[-1] > 3): cuts.append(i)
    m = a[:, y0:y1].reshape(N, -1, 3).mean(1); L = m.mean(1); r = m / (m.sum(1, keepdims=True) + 1e-6); rr = r - np.stack([med(r[:, c], 25) for c in range(3)], 1); Lm = L - med(L, 25); ev = []
    NAME = {(0, 0, 1): 'red', (0, 1, 0): 'green', (1, 0, 0): 'blue', (0, 1, 1): 'yellow', (1, 0, 1): 'purple', (1, 1, 0): 'cyan'}
    for i, j in runs(np.abs(rr).max(1) > .07):
        if 2 <= j - i + 1 <= 30: k = i + int(np.abs(rr[i:j + 1]).max(1).argmax()); ev.append((round(i / F, 2), 'colour flash ' + NAME.get(tuple(int(v > .015) for v in rr[k]), '?')))
    ev += [(round(i / F, 2), 'white flash') for i, j in runs(Lm > 35) if j - i < 25] + [(round(i / F, 2), 'black dip') for i, j in runs((Lm < -35) & (L < 30)) if j - i < 25]; zo = []; st = 3; S = [0] + cuts + [N]
    for a0, b0 in zip(S[:-1], S[1:]):
        sc = []
        for i in range(a0 + 1, b0 - st - 1, st):
            A, B = g[i, y0:y1], g[i + st, y0:y1]; p = cv2.goodFeaturesToTrack(A, 90, .01, 6)
            if p is None or len(p) < 12: sc.append(1.0); continue
            q, ok, _ = cv2.calcOpticalFlowPyrLK(A, B, p, None, winSize=(15, 15)); ok = ok.ravel() == 1
            Mx = cv2.estimateAffinePartial2D(p[ok], q[ok], ransacReprojThreshold=1.2) if ok.sum() >= 10 else (None, None)
            sc.append(1.0 if Mx[0] is None or Mx[1].sum() < .5 * ok.sum() else float(np.hypot(Mx[0][0, 0], Mx[0][1, 0])))
        if not sc: continue
        ls = np.log(np.clip(sc, .7, 1.4)); tot = float(np.exp(ls.sum()))
        for i, j in runs(np.abs(ls) > .025, 2):
            z = float(np.exp(ls[i:j + 1].sum()))
            if abs(z - 1) > .06: zo.append(dict(t=round((a0 + 1 + i * st) / F, 2), len=round((j - i + 1) * st / F, 2), x=round(z, 2), kind='punch zoom'))
        if abs(tot - 1) > .06 and not any(a0 / F <= z['t'] < b0 / F and abs(z['x'] - 1) > .7 * abs(tot - 1) for z in zo): zo.append(dict(t=round(a0 / F, 2), len=round((b0 - a0) / F, 2), x=round(tot, 2), kind='slow zoom'))
    return dict(cuts=[round(c / F, 2) for c in cuts], events=sorted(ev), zooms=sorted(zo, key=lambda z: z['t']), window=[round(y0 / H, 3), round(y1 / H, 3)])


def sheet(path, out, dur, w, h, step=.5, cols=12, width=150, marks=()):
    """the whole video, one picture every `step` seconds, time in the corner"""
    T = list(np.arange(.1, max(.2, dur - .03), step)); H = int(width * h / w); v = cv2.VideoCapture(path); fps = v.get(5) or 30; want = {}; k = 0; R = []
    for t in T: want.setdefault(int(t * fps), t)
    while k <= max(want):
        ok, f = v.read()
        if not ok: break
        if k in want:
            c = cv2.resize(f, (width, H), interpolation=cv2.INTER_AREA); cv2.rectangle(c, (0, 0), (40, 15), (0, 0, 0), -1); cv2.putText(c, f'{want[k]:.1f}', (2, 12), 0, .42, (0, 255, 255), 1, cv2.LINE_AA)
            if any(abs(want[k] - m) <= step / 2 for m in marks): cv2.rectangle(c, (0, 0), (width - 1, H - 1), (0, 200, 0), 3)
            R.append(c)
        k += 1
    while len(R) % cols: R.append(np.zeros((H, width, 3), np.uint8))
    cv2.imwrite(out, np.vstack([np.hstack(R[r:r + cols]) for r in range(0, len(R), cols)]), [1, 84]); return len(T)


def one(path, out, text=True):
    m = cce.probe(path); n = os.path.splitext(os.path.basename(path))[0]; os.makedirs(out, exist_ok=True); w, h, dur = m['w'], m['h'], m['duration']; P = picture(path, w, h); sheet(path, f'{out}/{n}.jpg', dur, w, h)
    x = cce.pcm(path) if m['audio'] else np.zeros(0, np.float32); W = cce.transcribe(x, 'en') if len(x) > 1600 else []; tags = cce.sound_events(x) if len(x) > 16000 else []; e = cce.env_db(x, win=1600)[::20] if len(x) > 1600 else np.zeros(1); act = np.percentile(e, 75)
    quiet = [(round(a * .1, 1), round((b + 1) * .1, 1)) for a, b in runs(e < act - 16, 1) if b - a >= 4]; txt = []; last = set()
    if text:
        v = cv2.VideoCapture(path); fps = v.get(5) or 30
        for t in [.4, 1.2] + list(np.arange(3, dur - .2, 2.5)):
            v.set(1, int(t * fps)); ok, f = v.read()
            if not ok: continue
            s = min(1, 640 / f.shape[1]); f = cv2.resize(f, None, fx=s, fy=s); now = [(a, round(y / f.shape[0], 2)) for a, y in ocr(f) if len(a) > 1]; new = [z for z in now if z[0].lower() not in last]
            if new: txt.append((round(float(t), 1), new))
            last = {z[0].lower() for z in now} | (last if t < 2 else set())
    R = dict(name=n, dur=round(dur, 2), w=w, h=h, fps=round(m['fps'], 2), **P, words=[(round(q['s'], 2), q['w']) for q in W], tags=tags, quiet=quiet, text=txt); cce.jdump(R, f'{out}/{n}.json', None); L = []; ph = []
    for t, a in R['words'] + [(1e9, '')]:
        if ph and (t - ph[-1][0] > .9 or len(ph) > 14 or ph[-1][1][-1:] in '.?!'): L.append((ph[0][0], 'SAID  "' + ' '.join(q[1] for q in ph) + '"')); ph = []
        ph.append((t, a))
    sh = [0] + P['cuts'] + [round(dur, 2)]; L += [(c, f'CUT   (shot before: {c - sh[k]:.2f} s)') for k, c in enumerate(P['cuts'])] + [(t, 'FLASH ' + a) for t, a in P['events']] + [(z['t'], f"ZOOM  {z['kind']} x{z['x']} over {z['len']} s") for z in P['zooms']] + [(a, f'QUIET {b - a:.1f} s') for a, b in quiet] + [(t, 'TEXT  ' + ' / '.join(z[0] for z in T)) for t, T in txt]; pr = {}
    for t, gz in tags:
        for k, q in gz.items():
            if k in ('laugh', 'yell', 'crowd', 'impact', 'gasp') and q >= .25:
                if t - pr.get(k, -9) > 1.7: L.append((t, f'SOUND {k} {q:.0%}'))
                pr[k] = t
    L.sort(key=lambda q: q[0]); shots_ = np.diff(sh); open(f'{out}/{n}.md', 'w', encoding='utf8').write(f'# {n}\n{dur:.1f} s, {w}x{h}, {R["fps"]} fps, {len(P["cuts"])} cuts, middle shot {np.median(shots_):.2f} s\n\n' + '\n'.join(f'{t:6.2f}  {a}' for t, a in L) + '\n'); print(f'{n}: {dur:.1f} s, {len(P["cuts"])} cuts, {len(W)} words -> {out}/{n}.md, .jpg, .json', flush=True); return R


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument('videos', nargs='+'); ap.add_argument('--out', default='study'); ap.add_argument('--no-text', action='store_true'); a = ap.parse_args()
    for v in a.videos: one(v, a.out, not a.no_text)


if __name__ == '__main__': main()
