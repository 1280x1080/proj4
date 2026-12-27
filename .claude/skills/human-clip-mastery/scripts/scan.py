"""Where to look: every signal of a source on one page, plus a picture every 2 seconds and at every scene change.
Run it after analyze.py. The signals only show where to look. Understanding decides.

  python3 scan.py work/<slug>                      -> signals.md + every2s_01.jpg ... of the whole source
  python3 scan.py work/<slug> --from 3600 --to 4200 --every 1    one part, closer
  python3 scan.py work/<slug> --no-pictures        only the list

Signals: laughing, screams, gasps, crowd, hits, sudden silence, volume jumps, question left hanging, short reply before a laugh,
big talk ("watch this", "I got this"), money and numbers, fast talk."""
import argparse, os, re, subprocess, sys
os.environ.setdefault('OPENCV_LOG_LEVEL', 'ERROR')
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cce

BIG = re.compile(r"\b(watch this|i got this|trust me|easy|i never|guarantee|i bet|bet you|no chance|i'm the best|i'm him|you can't|for sure|hundred percent|one hundred|dare you|if i (?:lose|win|miss))\b", re.I)
NUM = re.compile(r"(\$|\b\d[\d,.]*\b|\b(dollars?|bucks|thousand|million|billion|percent|free)\b)", re.I)


def near(words, t, back=6.0, n=12): return ' '.join(w['w'] for w in [w for w in words if t - back <= w['s'] <= t + .05][-n:])
def after(words, t, ahead=4.0, n=9): return ' '.join(w['w'] for w in [w for w in words if t < w['s'] <= t + ahead][:n])


def signals(d, a, b):
    m, W, P = cce.jload(f'{d}/meta.json'), cce.jload(f'{d}/words.json'), cce.jload(f'{d}/pulse.json'); S = []
    last = {}
    for t, g in P['events']:
        for k, q in g.items():
            if k in ('laugh', 'yell', 'gasp', 'crowd', 'impact') and q >= (.35 if k in ('laugh', 'yell') else .4):
                if t - last.get(k, -99) > 3.5: S.append((t + .8, k.upper(), f'{q:.0%}', f'said before: "{near(W, t + .4)}"'))
                last[k] = t
    x = cce.pcm(m['path'], cce.SR, 1, a, b - a) if m['audio'] else np.zeros(0, np.float32); e = cce.env_db(x, win=1600, hop=1600) if len(x) > 3200 else np.zeros(0)   # one value per 0.1 s
    if len(e):
        loud = np.percentile(e, 80)
        for i in range(40, len(e) - 10):
            bef, now = np.median(e[i - 40:i]), e[i:i + 5].mean()
            if now - bef > 12 and now > loud - 3 and (not S or all(abs(a + i / 10 - s[0]) > 3 or s[1] != 'VOLUME JUMP' for s in S[-40:])): S.append((a + i / 10, 'VOLUME JUMP', f'+{now - bef:.0f} dB', f'"{near(W, a + i / 10 + .6, 3)}"'))
        for i, w in enumerate(W[:-1]):
            gap = W[i + 1]['s'] - w['e']
            if gap >= .8 and a <= w['e'] <= b:
                q = e[int((w['e'] - a + .15) * 10):int((W[i + 1]['s'] - a - .1) * 10)]
                if len(q) and np.median(q) < loud - 16: S.append((w['e'], 'SUDDEN SILENCE' if not w['w'].endswith('?') else 'QUESTION LEFT HANGING', f'{gap:.1f} s', f'after "{near(W, w["s"])}" ... then "{after(W, w["e"] + gap - .1)}"'))
    starts = [0] + [i + 1 for i, w in enumerate(W[:-1]) if W[i + 1]['s'] - w['e'] > .45 or w['w'][-1:] in '.?!']; laughs = [t for t, g in P['events'] if g.get('laugh', 0) >= .3]
    for p, q in zip(starts, starts[1:] + [len(W)]):
        if not W[p:q]: continue
        line = ' '.join(w['w'] for w in W[p:q]); s, t = W[p]['s'], W[q - 1]['e']
        if q - p <= 6 and any(-.2 < z + .4 - t < 1.6 for z in laughs): S.append((s, 'SHORT LINE, THEN LAUGH', '', f'"{line}"'))
        if BIG.search(line): S.append((s, 'BIG TALK', '', f'"{line}" -> what happens next?'))
        if NUM.search(line) and q - p >= 3: S.append((s, 'NUMBER', '', f'"{line}"'))
        if (q - p) / max(.3, t - s) > 5.5 and q - p > 6: S.append((s, 'FAST TALK', f'{(q - p) / (t - s):.1f} words/s', f'"{line[:90]}"'))
    return m, P, sorted(s for s in S if a <= s[0] <= b)


def pictures(d, m, P, a, b, every, cols=10):
    long = b - a > 1200; w = 176 if m['w'] >= m['h'] else 120; h = int(round(w * m['h'] / m['w'] / 2) * 2); vf = f"select='isnan(prev_selected_t)+gte(t-prev_selected_t,{every}-0.02)',scale={w}:{h}"
    cmd = ['ffmpeg', '-nostdin', '-v', 'error'] + (['-skip_frame', 'nokey'] if long else []) + ['-ss', f'{a:.2f}', '-t', f'{b - a:.2f}', '-copyts', '-i', m['path'], '-an', '-vf', vf + ',showinfo', '-fps_mode', 'vfr', '-pix_fmt', 'bgr24', '-f', 'rawvideo', '-']
    r = subprocess.run([c if c != 'error' else 'info' for c in cmd], capture_output=True); T = [float(x) for x in re.findall(r'pts_time:\s*(-?[\d.]+)', r.stderr.decode(errors='ignore'))]; F = np.frombuffer(r.stdout[:len(r.stdout) // (w * h * 3) * (w * h * 3)], np.uint8).reshape(-1, h, w, 3); T = T[:len(F)] + [a + every * k for k in range(len(T), len(F))]
    items = [(t, f.copy(), 0) for t, f in zip(T, F)]; cuts = [c for c in P.get('shots', []) if a <= c <= b]
    if cuts:
        from analyze import grab
        for c, f in zip(cuts[:400], grab(m['path'], [c + .06 for c in cuts[:400]], w)):
            if f is not None: items.append((c, cv2.resize(f, (w, h)), 1))
    items.sort(key=lambda q: q[0]); out = []; per = cols * (12 if w > h else 7)
    for s in range(0, len(items), per):
        g = items[s:s + per]; rows = (len(g) + cols - 1) // cols; A = np.zeros((rows * (h + 3), cols * (w + 3), 3), np.uint8)
        for k, (t, f, cut) in enumerate(g):
            cv2.rectangle(f, (0, 0), (58, 14), (0, 0, 0), -1); cv2.putText(f, cce.tc(t), (2, 11), 0, .4, (80, 255, 255), 1, cv2.LINE_AA)
            if cut: cv2.rectangle(f, (0, 0), (w - 1, h - 1), (60, 60, 255), 2)
            y, x = divmod(k, cols); A[y * (h + 3):y * (h + 3) + h, x * (w + 3):x * (w + 3) + w] = f
        p = f'{d}/every{every:g}s_{int(a)}_{s // per + 1:02d}.jpg'; cv2.imwrite(p, A, [1, 82]); out.append(p)
    return out, len(items), len(cuts)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument('dir'); ap.add_argument('--from', dest='a', type=float, default=0); ap.add_argument('--to', dest='b', type=float); ap.add_argument('--every', type=float, default=2.0); ap.add_argument('--no-pictures', action='store_true')
    q = ap.parse_args(); d = q.dir.rstrip('/'); dur = cce.jload(f'{d}/meta.json')['duration']; b = min(dur, q.b or dur); m, P, S = signals(d, q.a, b)
    L = [f'# Where to look in {m["slug"]} ({cce.tc(q.a)} to {cce.tc(b)})', 'A map, not a ranking. Quiet jokes and visual jokes are only in the pictures and in story.md.', '']; cnt = {}
    for t, k, v, x in S: cnt[k] = cnt.get(k, 0) + 1; L.append(f'- {cce.tc(t)}  **{k}** {v}  {x}')
    L.insert(2, 'Found: ' + (', '.join(f'{v} {k.lower()}' for k, v in sorted(cnt.items(), key=lambda z: -z[1])) or 'nothing'))
    f = f'{d}/signals.md'; open(f, 'w', encoding='utf8').write('\n'.join(L) + '\n'); print(L[2]); print(f)
    if m['video'] and not q.no_pictures: o, n, c = pictures(d, m, P, q.a, b, q.every); print(f'{n} pictures ({c} scene changes, red frame) in {len(o)} sheets:', *o, sep='\n')


if __name__ == '__main__': main()
