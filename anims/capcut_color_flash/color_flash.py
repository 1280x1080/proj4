#!/usr/bin/env python3
"""CapCut COLOR FLASH (green.png / red.png overlay), measured 1:1 from a CapCut preview recording.

How it works in CapCut (measured frame by frame against the untouched footage):
  * a full-colour image (green.png = RGB 170,247,0 / red.png = RGB 255,0,0) on a track above the clip,
    sized to the picture (black bars stay black), normal blend
  * opacity keyframes, linear between them:  first frame 0%  ->  second frame 80%  ->  last frame 0%
    (CapCut timeline = 60 fps, so the 80% key sits 1/60 s after the overlay starts)
  * typical lengths: green 0.50 s (30 frames), red 0.417 s (25 frames)
  * sfx sync rule: the FIRST LOUDEST moment of the sfx (first point where it reaches 90% of its peak level)
    lands exactly on the 80% frame. green -> ding sfx, red -> fahhh sfx
Values are relative, so any resolution / aspect / fps works.

usage
  python3 color_flash.py in.mp4 out.mp4 --flash 0.283:green --flash 2.417:red
  flash = START[:COLOR[:DUR[:SFX]]]
     START  overlay start in seconds (the 80% frame is START + 1/60 s)
     COLOR  green | red | #rrggbb | path/to/image.png (its average colour)       default green
     DUR    overlay length in seconds   default: green 0.5, red 0.417, others 0.5
     SFX    ding | fah | none | path/to/sound   default: green -> ding, red -> fah, others none
options: --sfx-db 0 (sfx gain)  --peak 0.8  --box auto|full  --sfx-shift 0 (seconds, + = later)
python import:  from color_flash import alpha, apply
Needs: ffmpeg, python3, numpy.
"""
import argparse, os, subprocess, sys, tempfile
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
COLORS = {'green': (170, 247, 0), 'red': (255, 0, 0)}
DURS = {'green': 0.5, 'red': 25 / 60}
SFX = {'green': 'ding sfx.mp3', 'red': 'fahhh sfx.mp3', 'ding': 'ding sfx.mp3', 'fah': 'fahhh sfx.mp3'}
PEAK, KF = 0.80, 1 / 60          # 80% opacity on the 2nd frame of a 60 fps CapCut timeline

def alpha(t_rel, dur, peak=PEAK, kf=KF):
    """opacity of the colour overlay t_rel seconds after it starts (0 outside)."""
    if t_rel < 0 or t_rel >= dur: return 0.0
    if t_rel <= kf: return peak * t_rel / kf
    last = dur - kf                                  # last frame of the overlay = 0%
    return max(0.0, peak * (last - t_rel) / (last - kf))

def apply(frame, t_rel, color, dur, box=None, peak=PEAK):
    """frame: HxWx3 uint8 (RGB). color: (r,g,b). box: (x0,y0,x1,y1) picture area or None for the whole frame."""
    a = alpha(t_rel, dur, peak)
    if a <= 0: return frame
    out = frame.copy()
    x0, y0, x1, y1 = box if box else (0, 0, frame.shape[1], frame.shape[0])
    reg = out[y0:y1, x0:x1].astype(np.float32)
    out[y0:y1, x0:x1] = np.clip(reg * (1 - a) + np.array(color, np.float32) * a + 0.5, 0, 255).astype(np.uint8)
    return out

def parse_color(c):
    if c in COLORS: return COLORS[c]
    if c.startswith('#'): return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
    from PIL import Image
    a = np.asarray(Image.open(c).convert('RGB'), np.float32).reshape(-1, 3).mean(0)
    return tuple(int(round(v)) for v in a)

def first_loud(path, frac=0.9):
    """seconds from file start to the first point where the sound reaches frac x its peak (5 ms windows)."""
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', '48000', '-f', 'f32le', '-'],
                                     capture_output=True).stdout, np.float32)
    n = len(x) // 240; e = np.abs(x[:n * 240]).reshape(n, 240).max(1)
    return float(np.where(e >= frac * e.max())[0][0] * 0.005)

def probe(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,r_frame_rate:format=duration',
                        '-of', 'default=nw=1', path], capture_output=True, text=True).stdout
    d = dict(l.split('=', 1) for l in r.split() if '=' in l)
    n, m = d['r_frame_rate'].split('/')
    return int(d['width']), int(d['height']), float(n) / float(m), float(d['duration'])

def has_audio(path):
    return bool(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=index', '-of', 'csv=p=0', path],
                               capture_output=True, text=True).stdout.strip())

def find_box(path, w, h, thr=12):
    """picture area inside baked-in black bars (CapCut keeps the bars black)."""
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vf', 'fps=4', '-frames:v', '12', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                         capture_output=True).stdout
    f = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3).max(0).max(2)
    ys = np.where(f.max(1) > thr)[0]; xs = np.where(f.max(0) > thr)[0]
    if len(ys) == 0: return (0, 0, w, h)
    return (int(xs[0]), int(ys[0]), int(xs[-1]) + 1, int(ys[-1]) + 1)

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('inp'); ap.add_argument('out')
    ap.add_argument('--flash', action='append', required=True)
    ap.add_argument('--sfx-db', type=float, default=0.0)
    ap.add_argument('--peak', type=float, default=PEAK)
    ap.add_argument('--box', default='auto')
    ap.add_argument('--sfx-shift', type=float, default=0.0, help='move every sfx by this many seconds (+ = later)')
    a = ap.parse_args()
    w, h, fps, dur = probe(a.inp)
    box = find_box(a.inp, w, h) if a.box == 'auto' else None
    fl = []
    for s in a.flash:
        p = s.split(':'); st = float(p[0]); cn = p[1] if len(p) > 1 and p[1] else 'green'
        d = float(p[2]) if len(p) > 2 and p[2] else DURS.get(cn, 0.5)
        sx = p[3] if len(p) > 3 and p[3] else SFX.get(cn, 'none')
        sx = None if sx == 'none' else (os.path.join(HERE, SFX[sx]) if sx in SFX else sx)
        fl.append((st, parse_color(cn), d, sx))
    tmp = tempfile.mkdtemp()
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', a.inp, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}', '-r', f'{fps}', '-i', '-',
                            '-c:v', 'libx264', '-preset', 'fast', '-crf', '14', '-pix_fmt', 'yuv420p', tmp + '/v.mp4'], stdin=subprocess.PIPE)
    k = 0; n = w * h * 3
    while True:
        b = dec.stdout.read(n)
        if len(b) < n: break
        f = np.frombuffer(b, np.uint8).reshape(h, w, 3); t = k / fps
        for st, c, d, _ in fl: f = apply(f, t - st, c, d, box, a.peak)
        enc.stdin.write(f.tobytes()); k += 1
    enc.stdin.close(); enc.wait(); dec.wait()
    # audio: original + each sfx placed so its first loudest point hits the 80% frame (start + 1/60 s)
    ins = ['-i', tmp + '/v.mp4']; fc = []; mix = []
    if has_audio(a.inp):
        ins += ['-i', a.inp]; fc.append('[1:a]aformat=sample_rates=48000:channel_layouts=stereo[a0]'); mix.append('[a0]')
    for st, c, d, sx in fl:
        if not sx: continue
        off = st + KF - first_loud(sx) + a.sfx_shift      # file time 0 lands here
        i = len(ins) // 2
        ins += ['-i', sx]
        trim = f'atrim=start={-off:.4f},asetpts=PTS-STARTPTS,' if off < 0 else ''
        dl = int(round(max(0, off) * 1000))
        fc.append(f'[{i}:a]{trim}aformat=sample_rates=48000:channel_layouts=stereo,volume={a.sfx_db}dB,adelay={dl}|{dl}[s{i}]')
        mix.append(f'[s{i}]')
    if mix:
        fc.append(''.join(mix) + f'amix=inputs={len(mix)}:normalize=0:duration=longest,atrim=0:{dur:.3f}[aout]')
        cmd = ['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', ';'.join(fc), '-map', '0:v', '-map', '[aout]',
                                                     '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', a.out]
    else:
        cmd = ['ffmpeg', '-v', 'error', '-y', '-i', tmp + '/v.mp4', '-c', 'copy', a.out]
    subprocess.run(cmd, check=True)
    print('done', a.out, 'box', box, 'flashes', [(round(s, 3), c, round(d, 3)) for s, c, d, _ in fl])

if __name__ == '__main__':
    main()
