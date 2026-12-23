# per-person mouth motion energy per 0.25 s -> who is talking (rough). args: src json_boxes
import sys, json, cv2, numpy as np
src = sys.argv[1]; boxes = json.loads(sys.argv[2])  # {name:[cx,cy]} nose pos full-res
cap = cv2.VideoCapture(src); fps = cap.get(5); prev = None; acc = {k: [] for k in boxes}
while True:
    ok, f = cap.read()
    if not ok: break
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.int16)
    if prev is not None:
        for k, (x, y) in boxes.items():
            a = g[y+20:y+90, x-45:x+45]; b = prev[y+20:y+90, x-45:x+45]
            acc[k].append(float(np.abs(a-b).mean()))
    prev = g
n = int(fps/4)
for i in range(0, len(acc[list(boxes)[0]]), n):
    row = {k: np.mean(v[i:i+n]) for k, v in acc.items()}
    top = max(row, key=row.get)
    print(f"{i/fps:5.2f} " + " ".join(f"{k}:{row[k]:4.1f}" for k in boxes) + f"  -> {top}")
