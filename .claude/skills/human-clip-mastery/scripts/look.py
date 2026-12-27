"""Look closely at one moment: pictures, words and sound lined up on one page.

  python3 scripts/look.py work/<slug> 12.5 26            -> work/<slug>/look_12.5-26.0.jpg
  python3 scripts/look.py work/<slug> --still 14.2       -> one big frame with a 10% grid (to read crop boxes off it)
  python3 scripts/look.py work/<slug> --words w40-w62    -> same as a time range, by word numbers
  python3 scripts/look.py work/<slug> --hear 32 36       -> second opinions on an unclear line, a name or slang (text only)
Green = voice, grey = everything else, orange = word edges that run together (don't cut there)."""
import argparse, os, sys
os.environ.setdefault('OPENCV_LOG_LEVEL', 'ERROR')
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cce
from analyze import grab

F = lambda s: ImageFont.truetype(os.path.join(cce.ASSETS, 'Montserrat-SemiBold.ttf'), s)


def still(d, m, t):
    f = grab(m['path'], [t], min(1600, m['w']))[0]
    if f is None: cce.die('no picture at that time')
    h, w = f.shape[:2]
    for k in range(1, 10):
        cv2.line(f, (w * k // 10, 0), (w * k // 10, h), (0, 255, 255), 1); cv2.line(f, (0, h * k // 10), (w, h * k // 10), (0, 255, 255), 1)
        for (x, y) in ((w * k // 10 + 3, 16), (3, h * k // 10 - 4)): cv2.putText(f, f'.{k}', (x, y), cv2.FONT_HERSHEY_SIMPLEX, .55, (0, 0, 0), 3); cv2.putText(f, f'.{k}', (x, y), cv2.FONT_HERSHEY_SIMPLEX, .55, (0, 255, 255), 1)
    p = os.path.join(d, f'still_{t:.1f}.jpg'); cv2.imwrite(p, f, [cv2.IMWRITE_JPEG_QUALITY, 88]); return p


def strip(d, m, a, b, step=None):
    words = cce.jload(os.path.join(d, 'words.json')); P = cce.jload(os.path.join(d, 'pulse.json')); land = m.get('w', 16) > m.get('h', 9)
    cols = 8 if land else 12; fw = 216 if land else 144; fh = int(fw * m.get('h', 9) / max(1, m.get('w', 16))); W = cols * fw
    step = step or max(.25, min(1.0, round((b - a) / (cols * 4) * 4) / 4 or .25)); row = cols * step; rows = int(np.ceil((b - a) / row - 1e-6))
    x = cce.pcm(m['path'], cce.SR, 1, max(0, a - 1), b - a + 2) if m['audio'] else np.zeros(int((b - a + 2) * cce.SR), np.float32); o = max(0, a - 1)
    raw = cce.env_db(x, win=640); v = cce.env_db(cce.denoise(x), win=320) if m['audio'] else raw
    times = [a + k * step for k in range(rows * cols)]; pics = grab(m['path'], times, fw) if m['video'] else [None] * len(times)
    WH = 78; TH = 46; H = fh + WH + TH + 8; im = Image.new('RGB', (W, rows * H), (18, 18, 20)); dr = ImageDraw.Draw(im); f1, f2 = F(15), F(12)
    X = lambda t, r0: int((t - r0) / row * W)
    for r in range(rows):
        y0 = r * H; r0 = a + r * row
        for c in range(cols):
            k = r * cols + c; f = pics[k]
            if times[k] > b + .01: continue
            if f is not None: im.paste(Image.fromarray(cv2.cvtColor(f[:fh, :fw], cv2.COLOR_BGR2RGB)), (c * fw, y0))
            dr.rectangle((c * fw, y0, c * fw + 46, y0 + 15), fill=(0, 0, 0)); dr.text((c * fw + 3, y0), cce.tc(times[k]), font=f2, fill=(255, 235, 90))
        yb = y0 + fh + WH; sc = lambda e: int(np.clip((e + 65) / 60, 0, 1) * (WH - 4))
        for px in range(0, W, 2):
            t = r0 + px / W * row; i = int((t - o) / cce.HOP_S)
            if t > b or i >= len(raw): break
            dr.line((px, yb, px, yb - sc(raw[i])), fill=(95, 95, 100)); dr.line((px, yb, px, yb - sc(v[i])), fill=(70, 200, 110))
        for t, g in P['events']:
            h = [(k, q) for k, q in g.items() if k not in ('speech', 'music') and q >= .22]
            if h and r0 <= t + .8 < min(b, r0 + row): dr.text((X(t + .8, r0), y0 + fh + 2), ' '.join(f'{k}' for k, q in h[:2]).upper(), font=f2, fill=(255, 120, 200))
        for t in P['shots']:
            if r0 <= t < min(b, r0 + row): dr.line((X(t, r0), y0 + fh, X(t, r0), yb), fill=(255, 80, 80), width=2)
        lx = [-1, -1]
        for i, w in enumerate(words):
            if w['e'] < r0 or w['s'] >= min(b, r0 + row): continue
            xs = max(0, X(w['s'], r0)); dr.line((xs, y0 + fh + 14, xs, yb + 3), fill=(255, 160, 40) if (i and words[i - 1].get('glue')) else (120, 190, 255))
            ln = 0 if xs > lx[0] else 1 if xs > lx[1] else 0
            tx = w['w']; dr.text((xs + 1, yb + 2 + ln * 20), tx, font=f1, fill=[(255, 255, 255), (255, 225, 130), (150, 230, 255), (255, 170, 170)][(w.get('spk') or 1) % 4]); lx[ln] = xs + dr.textlength(tx, font=f1) + 5
            if i % 5 == 0: dr.text((xs + 1, y0 + fh + 14), f'w{i}', font=f2, fill=(150, 150, 160))
    p = os.path.join(d, f'look_{a:.1f}-{b:.1f}.jpg'); im.save(p, quality=86); return p


def hear(m, a, b):
    """the same seconds, heard raw, cleaned and without music, by every recogniser that is installed"""
    lang = m.get('lang', 'en'); seen = {}; print(f'{cce.tc(a)}-{cce.tc(b)}')
    for name, lo, hi in (('as cut', a, b), ('a bit wider', max(0, a - .6), min(m['duration'], b + .6))):
        raw = cce.pcm(m['path'], cce.SR, 1, lo, hi - lo)
        for how, x in (('raw', raw), ('cleaned', cce.denoise(raw)), ('no music', cce.vocals(m['path'], lo, hi - lo))):
            for who, t in (('', ' '.join(w['w'] for w in cce._decode(x, lang))), (', second recogniser', cce.second_opinion(x, lang) if lang in cce.TIMED else '')):
                if t: seen.setdefault(cce.plain(t), [t, []])[1].append(f'{name}, {how}{who}')
    for t, how in sorted(seen.values(), key=lambda q: -len(q[1])): print(f'  {len(how)}x  {t}\n       ({"; ".join(how)})')
    print('Trust what several versions agree on and what fits the picture. Still unsure: leave the line out, or ask the user.')


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('dir'); ap.add_argument('--hear', nargs=2, type=float); ap.add_argument('range', nargs='*', type=float); ap.add_argument('--still', type=float); ap.add_argument('--words'); ap.add_argument('--step', type=float)
    a = ap.parse_args(); m = cce.jload(os.path.join(a.dir, 'meta.json'))
    if a.still is not None: print(still(a.dir, m, a.still)); return
    if a.hear: hear(m, *a.hear); return
    if a.words:
        import re; p, q = [int(v) for v in re.findall(r'\d+', a.words)][:2]; w = cce.jload(os.path.join(a.dir, 'words.json')); a.range = [w[p]['s'] - .8, w[q]['e'] + 1.2]
    if len(a.range) != 2: cce.die('give a start and an end time')
    s, e = max(0, a.range[0]), min(m['duration'], a.range[1])
    while e - s > 40: print(strip(a.dir, m, s, s + 40, a.step)); s += 40
    print(strip(a.dir, m, s, e, a.step))


if __name__ == '__main__': main()
