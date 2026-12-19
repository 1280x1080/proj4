#!/usr/bin/env python3
"""CapCut "Camera Flash" TRANSITION, measured 1:1 from a CapCut preview recording (60 fps, 0.3 s transition).

How CapCut does it (measured frame by frame against the untouched footage):
  * the transition is centred on the cut: 0.15 s on the outgoing clip, 0.15 s on the incoming clip, no overlap,
    no time lost (both clips keep playing normally underneath)
  * first half (outgoing clip): fast flicker of the exposure  x1.8 x1.9 x1.3 x2.1 x2.9 x2.1 x2.8 x2.5 x0.9 x2.5
  * second half (incoming clip): one big flash x5.0 x6.4 x6.8 x6.0 x4.2 x1.6 then back to normal
  * pixel = clip(pixel * gain + lift), per frame (values below, one row per 1/60 s)
  * sfx: "camera flash sfx.mp3", trimmed to the transition (starts at transition start, plays 0.3 s of the file
    from 0.10 s in), exactly like the clip sits under the transition in the CapCut timeline
Values are relative, so any resolution / aspect / fps works.

usage
  # several clips -> one video with the transition at every join (clips are fitted to the first clip's size)
  python3 camera_flash.py out.mp4 --clips a.mp4 b.mp4 c.mp4 [--size 1080x1920] [--fps 30]
  # one video, transition at given cut times (parts of a single video)
  python3 camera_flash.py out.mp4 --video in.mp4 --cuts 1.0 4.2 7.5
options: --dur 0.3 (transition length, CapCut default)  --sfx path  --sfx-db 0  --no-sfx  --box auto|full
Needs: ffmpeg, python3, numpy.
"""
import argparse, json, os, subprocess, sys, tempfile
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
# (gain, lift) per 1/60 s for the 0.3 s transition; rows 0-8 = outgoing clip, rows 9-17 = incoming clip
CURVE = [
    (1.787, 4.0), (1.893, 6.0), (1.299, 2.7), (2.116, 6.8), (2.890, 10.1), (2.123, 6.5),
    (2.848, 9.4), (2.475, 8.0), (0.884, 1.2), (2.543, 9.0),
    (5.010, 9.5), (6.431, 14.4), (6.756, 15.9), (5.992, 12.4), (4.169, 7.2), (1.564, 2.1),
    (1.000, 0.0), (1.000, 0.0),
]
SFX_IN, SFX_LEN = 0.10, 0.30   # part of the sfx file CapCut plays under the transition

def state(t_rel, dur=0.3):
    """t_rel = time since transition start. returns (gain, lift) or None outside the transition."""
    if t_rel < 0 or t_rel >= dur: return None
    k = min(int(t_rel / dur * 18 + 1e-6), 17)
    return CURVE[k]

def apply(frame, t_rel, dur=0.3):
    s = state(t_rel, dur)
    if s is None or s == (1.0, 0.0): return frame
    g, L = s
    return np.clip(frame.astype(np.float32) * g + L, 0, 255).astype(np.uint8)

def probe(path):
    r = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,width,height,r_frame_rate:format=duration',
                                            '-of', 'json', path]))
    v = [s for s in r['streams'] if s['codec_type'] == 'video'][0]
    n, d = v['r_frame_rate'].split('/')
    return v['width'], v['height'], float(n) / float(d), float(r['format']['duration']), any(s['codec_type'] == 'audio' for s in r['streams'])

def join_clips(clips, size, fps, tmp):
    """fit every clip into size (letterbox), same fps, concat; returns path + cut times."""
    W, H = size; ins = []; fl = []; cuts = []; t = 0.0
    for i, c in enumerate(clips):
        w, h, f, d, has_a = probe(c)
        ins += ['-i', c]
        fl.append(f"[{i}:v]scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2,setsar=1,fps={fps},format=yuv420p[v{i}]")
        if has_a: fl.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo[a{i}]")
        else: fl.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{d}[a{i}]")
        t += d
        if i < len(clips) - 1: cuts.append(t)
    fl.append(''.join(f'[v{i}][a{i}]' for i in range(len(clips))) + f'concat=n={len(clips)}:v=1:a=1[v][a]')
    out = os.path.join(tmp, 'joined.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', ';'.join(fl), '-map', '[v]', '-map', '[a]',
                    '-c:v', 'libx264', '-preset', 'fast', '-crf', '12', '-c:a', 'pcm_s16le', out.replace('.mp4', '.mkv')], check=True)
    # exact cut times = cumulative frame counts
    return out.replace('.mp4', '.mkv'), cuts

def find_box(path, w, h, t, thr=12):
    """picture area (non-black) around time t: baked-in black bars are left untouched, like CapCut."""
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', f'{max(0, t):.3f}', '-i', path, '-frames:v', '6',
                                   '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'])
    if not raw: return (0, 0, w, h)
    fr = np.frombuffer(raw, np.uint8)[: (len(raw) // (w * h * 3)) * w * h * 3].reshape(-1, h, w, 3).max(0).max(2)
    rows = np.where(fr.mean(1) > thr)[0]; cols = np.where(fr.mean(0) > thr)[0]
    if len(rows) == 0 or len(cols) == 0: return (0, 0, w, h)
    return (int(cols[0]), int(rows[0]), int(cols[-1] - cols[0] + 1), int(rows[-1] - rows[0] + 1))

def render(inp, out, cuts, dur, sfx, sfx_db, boxmode='auto'):
    w, h, fps, length, has_a = probe(inp)
    starts = [c - dur / 2 for c in cuts]
    boxes = []   # (box of outgoing clip, box of incoming clip) per transition
    for c in cuts:
        if boxmode == 'full': boxes.append(((0, 0, w, h), (0, 0, w, h)))
        else: boxes.append((find_box(inp, w, h, c - dur / 2 - 0.12), find_box(inp, w, h, c + dur / 2 + 0.02)))
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', inp, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    ins = ['-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}', '-r', f'{fps}', '-i', '-']
    fl = []; mix = []; n = 1
    if has_a:
        ins += ['-i', inp]; mix.append('[1:a]'); n = 2
    if sfx:
        for st in starts:
            ins += ['-ss', f'{SFX_IN}', '-t', f'{SFX_LEN * dur / 0.3:.3f}', '-i', sfx]
            dl = max(0, int(round(st * 1000)))
            fl.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,volume={sfx_db}dB,adelay={dl}|{dl}[s{n}]"); mix.append(f'[s{n}]'); n += 1
    amap = []
    if mix:
        fl.append(''.join(mix) + f'amix=inputs={len(mix)}:normalize=0:duration=longest,atrim=0:{length:.3f}[a]')
        amap = ['-filter_complex', ';'.join(fl), '-map', '0:v', '-map', '[a]', '-c:a', 'aac', '-b:a', '192k']
    else:
        amap = ['-map', '0:v']
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y'] + ins + amap + ['-c:v', 'libx264', '-preset', 'medium', '-crf', '16',
                           '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    fsz = w * h * 3; i = 0
    while True:
        buf = dec.stdout.read(fsz)
        if len(buf) < fsz: break
        t = i / fps; fr = np.frombuffer(buf, np.uint8).reshape(h, w, 3)
        for j, st in enumerate(starts):
            if st <= t < st + dur:
                x, y, bw, bh = boxes[j][0 if t < st + dur / 2 else 1]
                fr = fr.copy(); fr[y:y + bh, x:x + bw] = apply(fr[y:y + bh, x:x + bw], t - st, dur); break
        enc.stdin.write(fr.tobytes()); i += 1
    enc.stdin.close(); enc.wait(); dec.wait()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('out')
    ap.add_argument('--clips', nargs='+'); ap.add_argument('--video'); ap.add_argument('--cuts', nargs='+', type=float)
    ap.add_argument('--size'); ap.add_argument('--fps', type=float)
    ap.add_argument('--dur', type=float, default=0.3)
    ap.add_argument('--sfx', default=os.path.join(HERE, 'camera flash sfx.mp3')); ap.add_argument('--sfx-db', type=float, default=0.0)
    ap.add_argument('--no-sfx', action='store_true')
    ap.add_argument('--box', default='auto', help='auto = skip baked-in black bars (CapCut look), full = whole frame')
    a = ap.parse_args()
    sfx = None if a.no_sfx else a.sfx
    with tempfile.TemporaryDirectory() as tmp:
        if a.clips:
            w, h, f, _, _ = probe(a.clips[0])
            size = tuple(int(v) for v in a.size.split('x')) if a.size else (w, h)
            inp, cuts = join_clips(a.clips, size, a.fps or f, tmp)
        else:
            inp, cuts = a.video, a.cuts or []
        print('transitions centred on', [round(c, 3) for c in cuts], file=sys.stderr)
        render(inp, a.out, cuts, a.dur, sfx, a.sfx_db, a.box)

if __name__ == '__main__':
    main()
