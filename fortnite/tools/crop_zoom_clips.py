"""Post-build: crop heavily zoomed clips (s > 2, e.g. full-screen facecam deagend endings) to the area that can be on screen.
Same pixels on screen, but Chrome draws a ~2200x2400 layer instead of ~9300x5300 per copy (TileMirror draws 9 copies),
which kept running the render out of RAM (15 GB) and crashing it (write ECANCELED / Target closed).
Writes the cropped clip with a keyframe every second (render optimization rule 4).
usage: python3 tools/xs/crop_zoom_clips.py <name>
"""
import json, subprocess, sys
name = sys.argv[1]
p = f'src/xs/{name}.json'
d = json.load(open(p))
W, H = 1080, 1920
for c in d['clips']:
    if c.get('s', 0) <= 2 or not c.get('file') or c.get('tops') or c.get('_cropped'):
        continue
    s, sw, sh = c['s'], c['sw'], c['sh']
    cxs = c['cx'] if isinstance(c['cx'], list) else [c['cx']]
    padx = W / s * 0.75 + 60          # half visible width + room for shake / mirror edges
    x0 = max(0, int(min(cxs) - padx)) // 2 * 2
    x1 = min(sw, int(max(cxs) + padx + 1) + 1) // 2 * 2
    vy0 = -c['top'] / s               # source row at the top of the 1920 frame
    y0 = max(0, int(vy0 - 80)) // 2 * 2
    y1 = min(sh, int(vy0 + H / s + 80) + 1) // 2 * 2
    src = 'public/' + c['file']; tmp = src[:-4] + '.crop.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', f'crop={x1-x0}:{y1-y0}:{x0}:{y0}', '-c:v', 'libx264', '-preset', 'fast',
                    '-crf', '12', '-g', '30', '-keyint_min', '30', '-sc_threshold', '0', '-pix_fmt', 'yuv420p', '-an', '-movflags', '+faststart', tmp], check=True)
    subprocess.run(['mv', tmp, src], check=True)
    c['cx'] = [round(v - x0, 2) for v in cxs] if isinstance(c['cx'], list) else c['cx'] - x0
    c['top'] = round(c['top'] + y0 * s, 2)
    c['sw'], c['sh'] = x1 - x0, y1 - y0
    c['_cropped'] = [x0, y0, x1, y1]
    assert c['sh'] * s >= 1435, 'crop too short: would switch to the wide (blurred bg) layout'
    print(name, c['file'], 'cropped to', c['_cropped'])
json.dump(d, open(p, 'w'))
