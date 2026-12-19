#!/usr/bin/env python3
"""CapCut "Swoosh" IN-animation, measured 1:1 from a CapCut preview recording (60 fps, 0.5 s anim).

What CapCut does (measured frame by frame against the untouched clip):
  1. the clip starts pushed DOWN by ~46 % of its height and slides up into place (fast ease-out),
     the gap it leaves at the top is filled by the clip mirrored (that is the pink/white streak frame)
  2. strong VERTICAL motion blur (sigma ~14 % of clip height at t=0) that dies out by ~0.3 s
  3. a small horizontal blur (~2 % of height) that dies out with it
  4. a brightness flash (x1.87, clipped) that fades back to x1.0 over the full 0.5 s
Every value is relative to the clip size, so it works for any resolution / aspect ratio.

usage:  python3 swoosh_in.py in.mp4 out.mp4 [--at 0.0] [--dur 0.5] [--box auto|full|x,y,w,h]
  --at   time (s) in the video where the clip starts (animation plays from there), default 0
  --dur  animation length (s), default 0.5 = CapCut default; the measured curve is time-scaled
  --box  the clip's area inside the frame. auto (default) = detect baked-in black bars, so a 16:9 clip
         letterboxed in a 9:16 video animates only inside its picture (like CapCut does); full = whole frame
Needs: ffmpeg, python3, numpy, opencv-python.
"""
import argparse, json, subprocess, sys
import numpy as np, cv2

# measured keyframes: t (s, for a 0.5 s anim), slide (fraction of height, + = down),
# blurY / blurX (gaussian sigma, fraction of height), gain (brightness multiplier)
KEYS = [
    (0.000, 0.463, 0.1396, 0.0195, 1.869),
    (0.017, 0.204, 0.1026, 0.0165, 1.869),
    (0.033, 0.134, 0.0804, 0.0126, 1.857),
    (0.050, 0.100, 0.0663, 0.0108, 1.851),
    (0.067, 0.071, 0.0557, 0.0095, 1.827),
    (0.100, 0.051, 0.0452, 0.0086, 1.797),
    (0.117, 0.036, 0.0370, 0.0075, 1.773),
    (0.133, 0.024, 0.0313, 0.0059, 1.744),
    (0.150, 0.016, 0.0255, 0.0060, 1.703),
    (0.167, 0.010, 0.0205, 0.0046, 1.658),
    (0.183, 0.006, 0.0166, 0.0040, 1.617),
    (0.200, 0.004, 0.0134, 0.0036, 1.578),
    (0.217, 0.003, 0.0105, 0.0030, 1.537),
    (0.233, 0.003, 0.0081, 0.0028, 1.494),
    (0.250, 0.002, 0.0060, 0.0026, 1.452),
    (0.267, 0.002, 0.0042, 0.0024, 1.414),
    (0.283, 0.001, 0.0032, 0.0020, 1.366),
    (0.300, 0.000, 0.0000, 0.0015, 1.330),
    (0.350, 0.000, 0.0000, 0.0005, 1.215),
    (0.400, 0.000, 0.0000, 0.0000, 1.121),
    (0.450, 0.000, 0.0000, 0.0000, 1.043),
    (0.500, 0.000, 0.0000, 0.0000, 1.000),
]
_K = np.array(KEYS)

def params(t, dur=0.5):
    """animation state at time t (s) after the clip start."""
    u = t * 0.5 / dur
    if u >= 0.5: return 0.0, 0.0, 0.0, 1.0
    return tuple(float(np.interp(u, _K[:, 0], _K[:, i])) for i in (1, 2, 3, 4))

def apply(frame, t, dur=0.5):
    """frame: HxWx3 uint8 (the clip). returns the animated frame, same size."""
    slide, by, bx, gain = params(t, dur)
    if slide == 0 and by == 0 and bx == 0 and gain == 1.0: return frame
    h, w = frame.shape[:2]
    o = frame.astype(np.float32)
    if slide:
        M = np.float32([[1, 0, 0], [0, 1, slide * h]])
        o = cv2.warpAffine(o, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    if by > 0 or bx > 0:
        o = cv2.GaussianBlur(o, (0, 0), sigmaX=max(bx * h, 0.01), sigmaY=max(by * h, 0.01), borderType=cv2.BORDER_REFLECT)
    return np.clip(o * gain, 0, 255).astype(np.uint8)

def probe(path):
    r = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                                            'stream=width,height,r_frame_rate', '-of', 'json', path]))['streams'][0]
    n, d = r['r_frame_rate'].split('/')
    return r['width'], r['height'], float(n) / float(d), r['r_frame_rate']

def find_box(path, w, h, at, thr=12):
    """bounding box of the picture (non-black) over a few frames after the clip start."""
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', str(max(0, at + 0.6)), '-i', path, '-frames:v', '8',
                                   '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'])
    fr = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3).max(0).max(2)
    rows = np.where(fr.mean(1) > thr)[0]; cols = np.where(fr.mean(0) > thr)[0]
    if len(rows) == 0 or len(cols) == 0: return (0, 0, w, h)
    return (int(cols[0]), int(rows[0]), int(cols[-1] - cols[0] + 1), int(rows[-1] - rows[0] + 1))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('inp'); ap.add_argument('out')
    ap.add_argument('--at', type=float, default=0.0); ap.add_argument('--dur', type=float, default=0.5)
    ap.add_argument('--box', default='auto')
    a = ap.parse_args()
    w, h, fps, rate = probe(a.inp)
    box = find_box(a.inp, w, h, a.at) if a.box == 'auto' else (0, 0, w, h) if a.box == 'full' else tuple(int(v) for v in a.box.split(','))
    bx0, by0, bw, bh = box
    print('clip box', box, file=sys.stderr)
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', a.inp, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}', '-r', rate, '-i', '-',
                            '-i', a.inp, '-map', '0:v', '-map', '1:a?', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16',
                            '-pix_fmt', 'yuv420p', '-c:a', 'copy', a.out], stdin=subprocess.PIPE)
    fsz = w * h * 3; i = 0
    while True:
        buf = dec.stdout.read(fsz)
        if len(buf) < fsz: break
        t = i / fps - a.at
        fr = np.frombuffer(buf, np.uint8).reshape(h, w, 3)
        if 0 <= t < a.dur:
            fr = fr.copy(); fr[by0:by0 + bh, bx0:bx0 + bw] = apply(fr[by0:by0 + bh, bx0:bx0 + bw], t, a.dur)
        enc.stdin.write(fr.tobytes()); i += 1
    enc.stdin.close(); enc.wait(); dec.wait()

if __name__ == '__main__':
    main()
