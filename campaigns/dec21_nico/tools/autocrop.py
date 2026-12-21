# autocrop.py NAME -> NAME_crops.json: per shot crop square (cx,cy,side) of the main cam only; gallery shots flagged + sheet
import sys, json, cv2, numpy as np
from PIL import Image, ImageDraw
name = sys.argv[1]; sp = {}; exec(open(f'specs/{name}.py').read(), sp)
cap = cv2.VideoCapture(sp['KSRC']); FPS = 30
shots = json.load(open(f'{name}_shots.json'))
def frame(t):
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(round(t * FPS))); return cap.read()[1]
TOPMAX = 935   # Nico's burned subtitles sit below this
out = []; gal = []
for si, ss in enumerate(shots):
    o = []
    for ci, sh in enumerate(ss):
        f = frame((sh['t0'] + sh['t1']) / 2); g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
        m = (g > 22).astype(np.uint8)
        n, lab, st, _ = cv2.connectedComponentsWithStats(m)
        big = [i for i in range(1, n) if st[i][4] > 0.02 * 1920 * 1080]
        # main = component under the frame centre, else biggest
        c = lab[540, 960] if lab[540, 960] in big else (max(big, key=lambda i: st[i][4]) if big else 0)
        if c == 0: o.append(dict(t0=sh['t0'], cx=960, cy=470, s=930, gallery=True)); continue
        x, y, w, h, a = st[c]
        fill = a / (w * h)
        gallery = a < 0.17 * 1920 * 1080
        y1 = min(y + h, TOPMAX); hh = y1 - y
        s = min(hh, 935) if w >= hh else min(max(w, hh), 935)
        cx = x + w / 2; cy = y + hh / 2
        # keep the square off every other cam
        for i in big:
            if i == c: continue
            X, Y, W, H, _ = st[i]
            if Y < cy + s / 2 and Y + H > cy - s / 2:
                if X + W <= x + 2: s = min(s, 2 * (cx - (X + W)) - 4)
                if X >= x + w - 2: s = min(s, 2 * (X - cx) - 4)
        # vertical: stay below strips above the cam (e.g. the top filmstrip)
        top = 0
        for i in big:
            if i == c: continue
            X, Y, W, H, _ = st[i]
            if Y + H <= y + 2 and X < cx + s / 2 and X + W > cx - s / 2: top = max(top, Y + H + 3)
        s = int(min(max(s, 300), TOPMAX - top)); cy = min(max(cy, top + s / 2), TOPMAX - s / 2)
        if gallery: cx, cy, s = x + w / 2, y + min(h, TOPMAX - y) / 2, min(w, h, TOPMAX - y)   # single gallery tile: placeholder, picked by hand
        o.append(dict(t0=sh['t0'], cx=int(cx), cy=int(cy), s=int(s), gallery=bool(gallery)))
        if gallery: gal.append((si, ci, sh['t0'], f))
    out.append(o)
json.dump(out, open(f'{name}_crops.json', 'w'), indent=0)
# gallery sheet with a 100px grid so we can pick the reacting cam
ims = []
for si, ci, t0, f in gal:
    im = Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB)).resize((960, 540)); d = ImageDraw.Draw(im)
    for X in range(0, 1920, 200): d.line([(X / 2, 0), (X / 2, 540)], fill=(255, 255, 0), width=1); d.text((X / 2 + 2, 2), str(X), fill=(255, 255, 0))
    for Y in range(0, 1080, 200): d.line([(0, Y / 2), (960, Y / 2)], fill=(255, 255, 0), width=1); d.text((2, Y / 2 + 2), str(Y), fill=(255, 255, 0))
    d.rectangle([0, 520, 960, 540], fill=(0, 0, 0)); d.text((5, 522), f'{name} s{si} shot{ci} t0={t0}', fill=(255, 255, 255))
    ims.append(im)
if ims:
    M = Image.new('RGB', (1920, 540 * ((len(ims) + 1) // 2)))
    for i, im in enumerate(ims): M.paste(im, ((i % 2) * 960, (i // 2) * 540))
    M.save(f'{name}_gal.jpg', quality=80)
print(name, sum(len(o) for o in out), 'shots', len(gal), 'gallery')
