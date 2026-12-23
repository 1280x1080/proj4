import sys, json, cv2
from PIL import Image, ImageDraw
name = sys.argv[1]; sp = {}; exec(open(f'specs/{name}.py').read(), sp)
cap = cv2.VideoCapture(sp['KSRC']); sh = json.load(open(f'{name}_shots.json')); ims = []
for k in sys.argv[2:]:
    si, ci = map(int, k.split('.')); t = (sh[si][ci]['t0'] + sh[si][ci]['t1']) / 2
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(round(t * 30))); f = cap.read()[1]
    im = Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB)).resize((960, 540)); d = ImageDraw.Draw(im)
    for X in range(0, 1920, 100): d.line([(X / 2, 0), (X / 2, 540)], fill=(255, 255, 0) if X % 500 == 0 else (120, 120, 0), width=1)
    for Y in range(0, 1080, 100): d.line([(0, Y / 2), (960, Y / 2)], fill=(255, 255, 0) if Y % 500 == 0 else (120, 120, 0), width=1)
    d.rectangle([0, 520, 960, 540], fill=(0, 0, 0)); d.text((5, 522), f'{name} {k} t={t:.2f}  grid 100px, bright=500', fill=(255, 255, 255)); ims.append(im)
M = Image.new('RGB', (1920, 540 * ((len(ims) + 1) // 2)))
for i, im in enumerate(ims): M.paste(im, ((i % 2) * 960, (i // 2) * 540))
M.save(f'{name}_g.jpg', quality=85)
