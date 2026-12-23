# shots.py SPEC -> per segment: scene cuts inside it, tiles (zoom cams) + faces for each shot, contact sheet
import sys, json, cv2, numpy as np, importlib.util
from PIL import Image, ImageDraw, ImageFont
sp = {}; exec(open(sys.argv[1]).read(), sp)
name = sys.argv[1].split('/')[-1][:-3]
cap = cv2.VideoCapture(sp['KSRC']); FPS = 30

def frame(t):
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(round(t * FPS))); ok, f = cap.read(); return f
def tiles(f):
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)[:930]
    m = (g > 18).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    out = []
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if w > 150 and h > 100 and a > 0.6 * w * h: out.append((int(x), int(y), int(w), int(h)))
    return sorted(out, key=lambda r: (r[1] // 60, r[0]))
res = []; sheets = []
for si, sg in enumerate(sp['SEGS']):
    a, b = sg['s0'], sg['s1']
    # scene cuts: mean abs diff of 64x36 gray
    prev = None; cuts = [a]; t = a
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(round(a * FPS)))
    k = 0
    while t < b:
        ok, f = cap.read()
        if not ok: break
        s = cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (64, 36)).astype(float)
        if prev is not None and np.abs(s - prev).mean() > 18 and t - cuts[-1] > 0.25: cuts.append(round(t, 3))
        prev = s; k += 1; t = a + k / FPS
    shots = []
    for ci, c0 in enumerate(cuts):
        c1 = cuts[ci + 1] if ci + 1 < len(cuts) else b
        f = frame((c0 + c1) / 2)
        tl = tiles(f)
        faces = []
        shots.append(dict(t0=c0, t1=round(c1, 3), tiles=tl, faces=faces))
        im = Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB)).resize((480, 270)); d = ImageDraw.Draw(im)
        for ti, (x, y, w, h) in enumerate(tl):
            d.rectangle([x / 4, y / 4, (x + w) / 4, (y + h) / 4], outline=(0, 255, 0), width=2); d.text((x / 4 + 3, y / 4 + 2), str(ti), fill=(255, 255, 0))
        for (x, y, w, h) in faces: d.rectangle([x / 4, y / 4, (x + w) / 4, (y + h) / 4], outline=(255, 0, 0), width=1)
        d.rectangle([0, 250, 480, 270], fill=(0, 0, 0)); d.text((3, 252), f's{si} shot{ci} {c0:.2f}-{c1:.2f}', fill=(255, 255, 255))
        sheets.append(im)
    res.append(shots)
json.dump(res, open(f'{name}_shots.json', 'w'))
cols = 5; rows = (len(sheets) + cols - 1) // cols
M = Image.new('RGB', (480 * cols, 270 * rows))
for i, im in enumerate(sheets): M.paste(im, ((i % cols) * 480, (i // cols) * 270))
M.save(f'{name}_shots.jpg', quality=80); print(name, len(sheets), 'shots')
