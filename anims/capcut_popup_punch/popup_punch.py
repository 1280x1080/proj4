#!/usr/bin/env python3
"""CapCut aggressive image pop-up: Swoosh IN 0.3 s + Fade OUT 0.6 s, measured 1:1 from a CapCut preview recording.

What CapCut does (measured frame by frame, 60 fps, against the original bg video and the popup image):
  0.0-0.3 s  Swoosh IN squeezed to 0.3 s. The popup starts pushed DOWN ~32 % of its height and snaps up
             (gap filled by the popup mirrored), strong vertical motion blur (sigma 14 % of height),
             brightness flash x2.45 that falls to x1.0 by 0.28 s. Popup is fully opaque the whole time.
  hold       popup sits still, 100 % opacity (0.1 s for a 1.0 s popup)
  last 0.6 s Fade OUT: opacity goes 1 -> 0 LINEARLY, ending exactly at the popup's end.
  The image is cover-fit into its box (scaled to fill, centre-cropped), like a CapCut crop to the window.
  SFX (shock sfx by default) starts on the popup's first frame; its first loud point lands ~0.1 s in,
  during the brightness flash.
Every value is relative to the popup box, so it works for any video size / resolution.

usage:
  python3 popup_punch.py bg.mp4 popup.png out.mp4 --at 2.45
  python3 popup_punch.py bg.mp4 popup.png out.mp4 --at 2.45 --dur 1.0 --in 0.3 --out 0.6 --box auto
        --sfx "shock sfx.mp3" --sfx-db 0      (--sfx none = no sound)
  --box  where the popup sits: auto (default) = the picture area of the bg (skips baked black bars,
         e.g. the 1:1 window y 420-1500 on a 1080x1920 canvas), full = whole frame, or x,y,w,h
In your own renderer:
  from popup_punch import prepare, frame_at
  pop = prepare(img_rgb, w, h)                 # cover-fit once
  out = frame_at(bg_box_rgb, pop, t, dur=1.0)  # t = seconds since the popup starts; returns the box
Needs: ffmpeg, python3, numpy, opencv-python.
"""
import argparse, json, os, subprocess, sys
import numpy as np, cv2

# measured swoosh keys for the 0.3 s in-anim: t, slide (frac of height, + = down), blurY, blurX (sigma, frac of height), gain
KEYS = np.array([
    [0.0000, 0.3231, 0.1410, 0.0604, 2.4495], [0.0167, 0.1186, 0.1054, 0.0127, 1.9372],
    [0.0333, 0.0696, 0.0749, 0.0075, 1.8577], [0.0500, 0.0405, 0.0507, 0.0061, 1.7975],
    [0.0667, 0.0210, 0.0348, 0.0052, 1.7140], [0.0833, 0.0097, 0.0233, 0.0038, 1.6355],
    [0.1000, 0.0032, 0.0156, 0.0025, 1.5661], [0.1167, 0.0009, 0.0098, 0.0023, 1.5004],
    [0.1333, 0.0003, 0.0061, 0.0020, 1.4354], [0.1500, 0.0000, 0.0036, 0.0020, 1.3687],
    [0.1667, 0.0000, 0.0022, 0.0017, 1.3036], [0.1833, 0.0000, 0.0016, 0.0015, 1.2390],
    [0.2000, 0.0000, 0.0015, 0.0015, 1.1760], [0.2167, 0.0000, 0.0016, 0.0013, 1.1219],
    [0.2333, 0.0000, 0.0013, 0.0012, 1.0742], [0.2500, 0.0000, 0.0013, 0.0012, 1.0393],
    [0.2667, 0.0000, 0.0011, 0.0012, 1.0089], [0.2833, 0.0000, 0.0011, 0.0011, 1.0000],
    [0.3000, 0.0000, 0.0000, 0.0000, 1.0000]])
HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_SFX = os.path.join(HERE, 'shock sfx.mp3')

def prepare(img, w, h, ax=0.5, ay=0.5, fit='auto', bg=0):
    """fit an RGB(A) image into w x h, never stretched. returns float32.
    fit='cover'  : scale to fill, crop (ax/ay 0..1 = which part stays, 0.5 = centre)
    fit='contain': whole image visible, centred, rest filled with bg (black)
    fit='auto'   : cover, unless cover would cut more than 15 % of the image -> contain (user 2026-12-21: the whole
                   pop-up must be visible, e.g. 'an iq too high' keeps the raven)"""
    ih, iw = img.shape[:2]
    if fit == 'auto':
        fit = 'contain' if min(w / iw, h / ih) / max(w / iw, h / ih) < 0.85 else 'cover'
    if fit == 'contain':
        s = min(w / iw, h / ih); nw, nh = max(1, round(iw * s)), max(1, round(ih * s))
        r = cv2.resize(img[..., :3], (nw, nh), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
        out = np.full((h, w, 3), bg, np.float32); y0 = (h - nh) // 2; x0 = (w - nw) // 2
        out[y0:y0 + nh, x0:x0 + nw] = r
        return out
    s = max(w / iw, h / ih)
    r = cv2.resize(img[..., :3], (max(w, round(iw * s)), max(h, round(ih * s))), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
    y0 = int(round((r.shape[0] - h) * ay)); x0 = int(round((r.shape[1] - w) * ax))
    return r[y0:y0 + h, x0:x0 + w].astype(np.float32)

def state(t, dur=1.0, tin=0.3, tout=0.6):
    """(slide, blurY, blurX, gain, opacity) at t seconds after the popup starts."""
    if t < 0 or t >= dur: return 0, 0, 0, 1, 0.0
    u = t * 0.3 / tin
    sl, by, bx, g = (float(np.interp(u, KEYS[:, 0], KEYS[:, i])) for i in (1, 2, 3, 4)) if u < 0.3 else (0, 0, 0, 1)
    op = 1.0 if t <= dur - tout else max(0.0, (dur - t) / tout)
    return sl, by, bx, g, op

def frame_at(bg, pop, t, dur=1.0, tin=0.3, tout=0.6):
    """bg: HxWx3 uint8 (the popup box area of the video), pop: prepare()d popup. returns the box, uint8."""
    sl, by, bx, g, op = state(t, dur, tin, tout)
    if op <= 0: return bg
    h, w = pop.shape[:2]; o = pop
    if sl: o = cv2.warpAffine(o, np.float32([[1, 0, 0], [0, 1, sl * h]]), (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    if by > 0 or bx > 0: o = cv2.GaussianBlur(o, (0, 0), sigmaX=max(bx * h, .01), sigmaY=max(by * h, .01), borderType=cv2.BORDER_REFLECT)
    if g != 1: o = o * g
    o = np.clip(o, 0, 255)
    if op < 1: o = bg.astype(np.float32) * (1 - op) + o * op
    return o.astype(np.uint8)

def probe(path):
    r = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                                            'stream=width,height,r_frame_rate', '-of', 'json', path]))['streams'][0]
    n, d = r['r_frame_rate'].split('/')
    return r['width'], r['height'], float(n) / float(d), r['r_frame_rate']

def find_box(path, w, h, at, thr=12):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', str(max(0, at)), '-i', path, '-frames:v', '8',
                                   '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'])
    fr = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3).max(0).max(2)
    rows = np.where(fr.mean(1) > thr)[0]; cols = np.where(fr.mean(0) > thr)[0]
    if len(rows) == 0 or len(cols) == 0: return (0, 0, w, h)
    return (int(cols[0]), int(rows[0]), int(cols[-1] - cols[0] + 1), int(rows[-1] - rows[0] + 1))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('bg'); ap.add_argument('img'); ap.add_argument('out')
    ap.add_argument('--at', type=float, default=0.0); ap.add_argument('--dur', type=float, default=1.0)
    ap.add_argument('--in', dest='tin', type=float, default=0.3); ap.add_argument('--out', dest='tout', type=float, default=0.6)
    ap.add_argument('--fit', default='auto'); ap.add_argument('--box', default='auto'); ap.add_argument('--sfx', default=DEFAULT_SFX); ap.add_argument('--sfx-db', type=float, default=0.0)
    a = ap.parse_args()
    w, h, fps, rate = probe(a.bg)
    box = find_box(a.bg, w, h, a.at) if a.box == 'auto' else (0, 0, w, h) if a.box == 'full' else tuple(int(v) for v in a.box.split(','))
    x0, y0, bw, bh = box; print('popup box', box, file=sys.stderr)
    pop = prepare(cv2.cvtColor(cv2.imread(a.img, cv2.IMREAD_COLOR), cv2.COLOR_BGR2RGB), bw, bh, fit=a.fit)
    has_a = bool(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=index', '-of', 'csv=p=0', a.bg],
                                capture_output=True, text=True).stdout.strip())
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}', '-r', rate, '-i', '-', '-i', a.bg]
    use_sfx = a.sfx and a.sfx.lower() != 'none'
    if use_sfx:
        cmd += ['-i', a.sfx]; d = int(round(a.at * 1000))
        sf = f'[2:a]adelay={d}|{d},volume={a.sfx_db}dB[s]'
        cmd += ['-filter_complex', (f'{sf};[1:a][s]amix=inputs=2:duration=first:normalize=0[a]' if has_a else f'{sf};[s]anull[a]'), '-map', '0:v', '-map', '[a]']
    else:
        cmd += ['-map', '0:v', '-map', '1:a?']
    cmd += ['-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', a.out]
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', a.bg, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    fsz = w * h * 3; i = 0
    while True:
        buf = dec.stdout.read(fsz)
        if len(buf) < fsz: break
        t = i / fps - a.at; fr = np.frombuffer(buf, np.uint8).reshape(h, w, 3)
        if 0 <= t < a.dur:
            fr = fr.copy(); fr[y0:y0 + bh, x0:x0 + bw] = frame_at(fr[y0:y0 + bh, x0:x0 + bw], pop, t, a.dur, a.tin, a.tout)
        enc.stdin.write(fr.tobytes()); i += 1
    enc.stdin.close(); enc.wait(); dec.wait()

if __name__ == '__main__':
    main()
