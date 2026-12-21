# kcenter.py NAME key... : centre a portrait phone cam (bright columns between the side strips)
import sys, json, cv2, numpy as np
name = sys.argv[1]; sp = {}; exec(open(f'specs/{name}.py').read(), sp)
cap = cv2.VideoCapture(sp['KSRC']); sh = json.load(open(f'{name}_shots.json')); ov = json.load(open(f'{name}_ov.json'))
for k in sys.argv[2:]:
    si, ci = map(int, k.split('.')); t = (sh[si][ci]['t0'] + sh[si][ci]['t1']) / 2
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(round(t * 30))); f = cap.read()[1]
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)[100:900, 160:1760]
    cols = np.where((g > 30).mean(0) > 0.5)[0]
    cx = int(160 + (cols.min() + cols.max()) / 2)
    ov[k] = [cx, 485, 900]; print(k, cx)
json.dump(ov, open(f'{name}_ov.json', 'w'))
