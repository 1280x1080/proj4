#!/usr/bin/env python3
"""CapCut filter "Night-view Color" (100) + effect "Sharpen Edges" (blur 0, sharpen 25, size 5, range 100, filters 0),
stacked like in the user's CapCut timeline, as ONE ffmpeg filter. Measured from a CapCut preview recording against the original video.

  * Sharpen Edges first: brightness only, every pixel = p + 5 x (p - average of its 4 neighbours) (6.5 x at 1080, see gain()). One step = 1/496 of the short side
    (1 px in the 496 px wide preview = 2.18 px at 1080). It has no edge limit, so a picture on black bars gets CapCut's thin bright border line.
  * Night-view Color after it: 33^3 colour LUT (capcut_nightview.cube). Darks go teal, greens go deep, contrast goes up, black stays black.

usage
  python3 capcut_nightview_sharpen.py in.mp4 out.mp4                 # filter + encode (audio copied)
  python3 capcut_nightview_sharpen.py --vf in.mp4                    # print the -vf string for that video, to put into your own export
  options: --sharpen 25 (CapCut slider value, 0 = off)   --color 100 (Night-view intensity, 0 = off)
python:  from capcut_nightview_sharpen import vf_for, apply;  vf_for(1080, 1920);  apply(frame_bgr)
Border line like CapCut: run it on the finished 1080x1920 canvas (picture + black bars). No border line: run it on the clip before you place it.
Text and pop-ups go on top AFTER this filter, like in CapCut.
"""
import argparse, json, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); CUBE = os.path.join(HERE, 'capcut_nightview.cube')
REF = 496.0   # preview width it was measured at (short side)
def gain(short): return 5.0 + 1.5 * min(1.0, max(0.0, (short - REF) / (1080 - REF)))   # slider 25: 5 in the preview; 6.5 at 1080 gives the same detail at the same viewing size

def _side(step):   # weights of one side of the 4-neighbour cross for a step that is not a whole pixel: {distance: weight}
    a = int(step); f = step - a; return {d: w for d, w in ((a, 1 - f), (a + 1, f)) if w > 1e-3}

def _sharpen(w, h, k):
    step = max(1.0, min(w, h) / REF); s = _side(step); n = max(s); q = 4096
    if n <= 3:   # one small kernel on the brightness plane, colour planes stay as they are
        r = 1 if n == 1 else 2 if n == 2 else 3; z = 2 * r + 1; M = [[0] * z for _ in range(z)]
        for d, wt in s.items():
            v = -round(q * k / 4 * wt); M[r][r + d] += v; M[r][r - d] += v; M[r + d][r] += v; M[r - d][r] += v
        M[r][r] = q - sum(map(sum, M)); return "convolution=0m='" + ' '.join(str(x) for row in M for x in row) + f"':0rdiv=1/{q}".replace(f'1/{q}', repr(1 / q))
    m = [0] * (2 * n + 1)   # big frames (over 1488 px): left/right and up/down average separately, in 16 bit
    for d, wt in s.items(): m[n + d] += round(q / 2 * wt); m[n - d] += round(q / 2 * wt)
    row = ' '.join(map(str, m)); r = repr(1 / sum(m))
    return (f"format=yuv420p16le,split=3[nvA][nvB][nvC];[nvB]convolution=0mode=row:0m='{row}':0rdiv={r}[nvR];[nvC]convolution=0mode=column:0m='{row}':0rdiv={r}[nvD];"
            f"[nvA][nvR][nvD]mix=inputs=3:weights='{1 + k:g} {-k / 2:g} {-k / 2:g}':scale=1")

def vf_for(w, h, sharpen=25, color=100, matrix='bt709', cube=CUBE):
    """ffmpeg -vf string for a w x h video (yuv, tv range)."""
    c = cube.replace('\\', '/').replace(':', '\\:').replace("'", "\\'"); F = 'flags=bicubic+accurate_rnd+full_chroma_int'; v = ['format=yuv420p']
    if sharpen > 0: v.append(_sharpen(w, h, gain(min(w, h)) * sharpen / 25))
    if color > 0:
        a = min(1.0, color / 100); lut = f"lut3d=file='{c}':interp=tetrahedral"
        v += [f'scale=in_color_matrix={matrix}:in_range=tv:{F}', 'format=gbrp10le', lut if a == 1 else f"split[nvX][nvY];[nvY]{lut}[nvZ];[nvX][nvZ]mix=inputs=2:weights='{1 - a:g} {a:g}'"]
        v += [f'scale=out_color_matrix=bt709:out_range=tv:{F}']
    return ','.join(v + ['format=yuv420p', 'setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709'])

_T = None
def _table():   # the LUT for every 8 bit colour, made once and shared by all render workers
    global _T
    if _T is None:
        import numpy as np
        d = '/dev/shm' if os.path.isdir('/dev/shm') else '/tmp'; f = os.path.join(d, f'nightview256_{int(os.path.getmtime(CUBE))}.npy')
        if not os.path.exists(f):
            c = np.loadtxt(CUBE, skiprows=2, dtype=np.float32).reshape(33, 33, 33, 3) * 255; g = np.linspace(0, 32, 256); i = np.minimum(g.astype(int), 31); w = (g - i).astype(np.float32)   # axes b, g, r
            for ax in range(3): sh = [1] * 4; sh[ax] = 256; c = np.take(c, i, ax) * (1 - w.reshape(sh)) + np.take(c, i + 1, ax) * w.reshape(sh)
            t = f + f'.{os.getpid()}.npy'; np.save(t, np.clip(c + .5, 0, 255).astype(np.uint8)[..., ::-1].reshape(-1, 3)); os.replace(t, f)
        _T = np.load(f, mmap_mode='r')
    return _T

def apply(bgr, short=1080, sharpen=25, line=True):
    """same filter for one frame in your own renderer (BGR uint8). short = short side of the whole canvas. line = CapCut's thin bright line on top and bottom, where the picture meets the black bars"""
    import numpy as np, cv2
    f = bgr.astype(np.float32); k = gain(short) * sharpen / 25; s = _side(max(1.0, short / REF)); n = max(s); K = np.zeros((2 * n + 1, 2 * n + 1), np.float32)
    for d, w in s.items(): K[n, n + d] += w / 4; K[n, n - d] += w / 4; K[n + d, n] += w / 4; K[n - d, n] += w / 4
    y = f @ np.array([.0722, .7152, .2126], np.float32); p = cv2.copyMakeBorder(y, n, n, 0, 0, cv2.BORDER_CONSTANT if line else cv2.BORDER_REPLICATE, value=0)
    q = np.clip(f + (k * (y - cv2.filter2D(p, -1, K, borderType=cv2.BORDER_REPLICATE)[n:-n]))[..., None] + .5, 0, 255).astype(np.uint32)
    return _table()[(q[..., 0] << 16) | (q[..., 1] << 8) | q[..., 2]]

def probe(path):
    s = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,color_space', '-of', 'json', path]))['streams'][0]
    return s['width'], s['height'], 'bt601' if s.get('color_space') in ('smpte170m', 'bt470bg') else 'bt709'

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('files', nargs='+'); p.add_argument('--vf', action='store_true'); p.add_argument('--sharpen', type=float, default=25); p.add_argument('--color', type=float, default=100); a = p.parse_args()
    w, h, m = probe(a.files[0]); vf = vf_for(w, h, a.sharpen, a.color, m)
    if a.vf: print(vf); return
    if len(a.files) != 2: p.error('give IN and OUT (or --vf IN)')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a.files[0], '-vf', vf, '-c:v', 'libx264', '-preset', 'fast', '-crf', '14', '-pix_fmt', 'yuv420p', '-c:a', 'copy', a.files[1]], check=True); print('done', a.files[1])

if __name__ == '__main__': main()
