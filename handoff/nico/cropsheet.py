# cropsheet.py NAME -> NAME_crop.jpg: every shot as it will look (square crop) + label
import sys, json, cv2
from PIL import Image, ImageDraw
name = sys.argv[1]; sp = {}; exec(open(f'specs/{name}.py').read(), sp)
cap = cv2.VideoCapture(sp['KSRC']); cr = json.load(open(f'{name}_crops.json')); sh = json.load(open(f'{name}_shots.json'))
ov = json.load(open(f'{name}_ov.json')) if __import__('os').path.exists(f'{name}_ov.json') else {}
ims = []
for si, ss in enumerate(cr):
    for ci, c in enumerate(ss):
        k = f'{si}.{ci}'; cx, cy, s = ov.get(k, (c['cx'], c['cy'], c['s']))
        t = (sh[si][ci]['t0'] + sh[si][ci]['t1']) / 2
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(round(t * 30))); f = cap.read()[1]
        x0, y0 = int(cx - s / 2), int(cy - s / 2)
        im = Image.fromarray(cv2.cvtColor(f[max(0, y0):y0 + s, max(0, x0):x0 + s], cv2.COLOR_BGR2RGB)).resize((240, 240))
        d = ImageDraw.Draw(im); d.rectangle([0, 0, 240, 14], fill=(0, 0, 0))
        d.text((2, 1), f"{k}{'*' if k in ov else ('G' if c['gallery'] else '')} s{s}", fill=(255, 255, 0) if c['gallery'] and k not in ov else (255, 255, 255))
        ims.append(im)
cols = 10; M = Image.new('RGB', (240 * cols, 240 * ((len(ims) + cols - 1) // cols)))
for i, im in enumerate(ims): M.paste(im, ((i % cols) * 240, (i // cols) * 240))
M.save(f'{name}_crop.jpg', quality=82)
