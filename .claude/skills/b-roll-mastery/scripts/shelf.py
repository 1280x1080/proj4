#!/usr/bin/env python3
"""B-roll shelf: every source as strips of small pictures with the second on them.   python3 shelf.py OUT.jpg [--every 1.0] FILE...
Read it like a shelf in a shop: which second SHOWS the word? Then look at that second again in full size before using it."""
import sys, os, subprocess, cv2, numpy as np
a = sys.argv[1:]; ev = 1.0
if '--every' in a: i = a.index('--every'); ev = float(a[i + 1]); del a[i:i + 2]
out, files = a[0], a[1:]; COL, rows = 16, []
for f in files:
    w, h = map(int, subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', f], text=True).strip().strip(',').split(',')[:2]); W = 150; H = 268 if h > w else 84
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vf', f'fps={1 / ev},scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout, np.uint8).reshape(-1, H, W, 3).copy()
    for i, m in enumerate(x): cv2.rectangle(m, (0, 0), (52, 20), (0, 0, 0), -1); cv2.putText(m, f'{i * ev:.1f}', (3, 15), 0, .5, (0, 255, 255), 1)
    n = np.zeros((26, W * COL, 3), np.uint8); cv2.putText(n, os.path.basename(f), (6, 19), 0, .6, (255, 255, 255), 1); rows.append(n)
    for i in range(0, len(x), COL): r = x[i:i + COL]; rows.append(np.hstack([*r, *[r[0] * 0] * (COL - len(r))]))
cv2.imwrite(out, np.vstack(rows)); print(out)
